"""Find projects through people: the contributors of one project and where else their pull requests get merged,
or a walk over who follows whom."""

from __future__ import annotations

import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple

from .github import Client, GitHubError

LOGIN = re.compile(r"^@?([A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38})$")
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")

REPO_FIELDS = "nameWithOwner stargazerCount isArchived isFork isPrivate hasIssuesEnabled owner { login }"

MERGED_PRS_QUERY = """
query($q: String!, $n: Int!) {
  rateLimit { cost remaining resetAt }
  search(query: $q, type: ISSUE, first: $n) {
    nodes { ... on PullRequest { repository { %s } } }
  }
}
""" % REPO_FIELDS

# One call per person: who they follow (and who follows them), their own most starred
# public repositories, the projects of other people where their pull requests were merged,
# and the repositories they starred last.
PERSON_QUERY = """
query($login: String!, $q: String!, $expand: Boolean!, $followers: Boolean!, $collect: Boolean!, $starred: Boolean!,
      $repos: Int!, $n: Int!, $stars: Int!) {
  rateLimit { cost remaining resetAt }
  user(login: $login) {
    login
    following(first: 100) @include(if: $expand) { nodes { login followers { totalCount } } }
    followers(first: 100) @include(if: $followers) { nodes { login followers { totalCount } } }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: $repos,
                 orderBy: {field: STARGAZERS, direction: DESC}) @include(if: $collect) {
      nodes { %s }
    }
    starredRepositories(first: $stars, orderBy: {field: STARRED_AT, direction: DESC}) @include(if: $starred) {
      nodes { %s }
    }
  }
  search(query: $q, type: ISSUE, first: $n) @include(if: $collect) {
    nodes { ... on PullRequest { repository { %s } } }
  }
}
""" % (REPO_FIELDS, REPO_FIELDS, REPO_FIELDS)

# How much one person adds to a project: their own project or a merged pull request
# counts twice as much as a star, so a single star never beats a real contribution.
WORKED_ON, STARRED = 2, 1

# Accounts that are bots even though GitHub lists them as users.
BOT_LOGIN = re.compile(r"(\[bot\]|[-_]bot|[-_]robot)$", re.IGNORECASE)


def is_seed(value: str) -> bool:
    """A seed is OWNER/NAME (a repository) or @login (a person)."""
    return bool(REPO.match(value)) or (value.startswith("@") and bool(LOGIN.match(value)))


def is_bot(user: dict) -> bool:
    return user.get("type") == "Bot" or bool(BOT_LOGIN.search(user.get("login") or ""))


def contributors(client: Client, repo: str, people: int) -> List[str]:
    """The top contributors of a repository by commits, without bots."""
    found = []
    for user in client.rest(f"/repos/{repo}/contributors?per_page=100") or []:
        if user.get("type") == "User" and not is_bot(user):
            found.append(user["login"])
        if len(found) >= people:
            break
    return found


def merged_query(login: str, since: str) -> str:
    """Search for the pull requests of this person merged into other people's projects since the date."""
    return f"is:pr is:merged author:{login} -user:{login} merged:>={since} archived:false"


def repos_of_search(search: Optional[dict]) -> List[dict]:
    """The repositories of the pull requests in a search answer, each once."""
    repos: Dict[str, dict] = {}
    for node in (search or {}).get("nodes") or []:
        repo = (node or {}).get("repository")
        if repo and repo.get("nameWithOwner"):
            repos.setdefault(repo["nameWithOwner"], repo)
    return list(repos.values())


def merged_repos(client: Client, login: str, since: str, per_person: int = 50) -> List[dict]:
    """Repositories of other people where this person had a pull request merged since the date."""
    data, errors = client.graphql(MERGED_PRS_QUERY, {"q": merged_query(login, since), "n": per_person})
    if errors and not data.get("search"):
        raise GitHubError(errors[0].get("message", "search failed"))
    return repos_of_search(data.get("search"))


def usable(repo: dict, min_stars: int) -> bool:
    """Public, active projects with an issue tracker. Private ones never go into a report."""
    return (
        not repo.get("isPrivate", True)
        and not repo.get("isArchived")
        and not repo.get("isFork")
        and repo.get("hasIssuesEnabled", True)
        and (repo.get("stargazerCount") or 0) >= min_stars
    )


def find_through_people(
    client: Client,
    seeds: Iterable[str],
    people: int = 10,
    limit: int = 20,
    min_stars: int = 50,
    days: int = 365,
    now: Optional[datetime] = None,
    progress: Optional[Callable[[str], None]] = None,
) -> Tuple[List[str], Dict[str, List[str]]]:
    """Projects where the contributors of the seeds also get pull requests merged.

    A seed is OWNER/NAME, or @login to start from the projects that person contributed to.
    Projects are ranked by how many different people lead to them, then by stars.
    Returns the project names and, for each one, the people who lead to it.
    """
    since = ((now or datetime.now(timezone.utc)) - timedelta(days=days)).strftime("%Y-%m-%d")
    say = progress or (lambda _message: None)

    start_people: Set[str] = set()
    repos: List[str] = []
    for seed in seeds:
        match = LOGIN.match(seed) if seed.startswith("@") else None
        if match:
            login = match.group(1)
            start_people.add(login.lower())
            say(f"projects {login} contributed to")
            repos += [r["nameWithOwner"] for r in merged_repos(client, login, since) if not r.get("isPrivate", True)]
        else:
            repos.append(seed)
    repos = list(dict.fromkeys(repos))

    followed: Dict[str, str] = {}
    for repo in repos:
        say(f"contributors of {repo}")
        try:
            logins = contributors(client, repo, people)
        except GitHubError:
            continue
        for login in logins:
            if login.lower() not in start_people:
                followed.setdefault(login.lower(), login)

    skip = {r.lower() for r in repos}
    via: Dict[str, Set[str]] = defaultdict(set)
    stars: Dict[str, int] = {}
    for login in followed.values():
        say(f"pull requests of {login}")
        try:
            found = merged_repos(client, login, since)
        except GitHubError:
            continue
        for repo in found:
            name = repo["nameWithOwner"]
            if name.lower() in skip or repo.get("owner", {}).get("login", "").lower() in start_people:
                continue
            if usable(repo, min_stars):
                via[name].add(login)
                stars[name] = repo.get("stargazerCount") or 0

    ranked = sorted(via, key=lambda name: (-len(via[name]), -stars[name], name.lower()))[: max(1, limit)]
    return ranked, {name: sorted(via[name], key=str.lower) for name in ranked}


def person(
    client: Client,
    login: str,
    since: str,
    expand: bool = True,
    followers: bool = False,
    collect: bool = True,
    starred: bool = False,
    own_repos: int = 10,
    per_person: int = 50,
    stars: int = 20,
) -> Optional[dict]:
    """Who this person follows, the projects they own or got pull requests merged into,
    and with `starred` the projects they starred last.

    Returns None for organizations, bots and accounts that do not exist.
    """
    variables = {
        "login": login,
        "q": merged_query(login, since),
        "expand": expand,
        "followers": followers,
        "collect": collect,
        "starred": starred and collect,
        "repos": max(1, min(own_repos, 100)),
        "n": max(1, min(per_person, 100)),
        "stars": max(1, min(stars, 100)),
    }
    data, errors = client.graphql(PERSON_QUERY, variables)
    user = data.get("user")
    if not user:
        if errors and not any(e.get("type") == "NOT_FOUND" for e in errors):
            raise GitHubError(errors[0].get("message", "lookup failed"))
        return None

    def logins(key: str) -> List[Tuple[str, int]]:
        """(login, how many people follow them) for everyone in the list."""
        nodes = (user.get(key) or {}).get("nodes") or []
        return [(n["login"], ((n.get("followers") or {}).get("totalCount") or 0)) for n in nodes if n and n.get("login")]

    def repos(key: str) -> List[dict]:
        return [r for r in ((user.get(key) or {}).get("nodes") or []) if r and r.get("nameWithOwner")]

    return {
        "login": user.get("login") or login,
        "following": logins("following"),
        "followers": logins("followers"),
        "own": repos("repositories"),
        "merged": repos_of_search(data.get("search")),
        "starred": repos("starredRepositories"),
    }


def find_through_following(
    client: Client,
    seeds: Iterable[str],
    depth: int = 2,
    max_people: int = 60,
    with_followers: bool = False,
    with_stars: bool = False,
    limit: int = 20,
    min_stars: int = 50,
    days: int = 365,
    jobs: int = 4,
    reserve: int = 100,
    now: Optional[datetime] = None,
    progress: Optional[Callable[[str], None]] = None,
) -> Tuple[List[str], Dict[str, List[str]], dict]:
    """Projects of the people the seeds follow, breadth first, up to `depth` steps away.

    A seed is @login. Nobody is looked at twice, and `max_people` caps how many people are
    looked at (the seeds do not count). In each step the people that more of the previous
    step follow go first, then the people with more followers. With `with_followers` the
    people who follow them are walked too, but count for less than the ones they follow.
    Bots, organizations and accounts that do not exist are skipped.

    Every person brings their own most starred public projects and the projects where their
    pull requests were merged in the last `days`. With `with_stars` they also bring the
    projects they starred last, which count half as much. Projects are ranked by how much the
    people who lead to them add up to, then by stars, and each one is listed once. The seeds
    are where the walk starts, so their own projects are never suggested. Private projects
    never are.

    Returns the project names, the people who worked on each one, and a summary of the walk
    whose "starred_by" names the people who only starred each project.
    """
    since = ((now or datetime.now(timezone.utc)) - timedelta(days=days)).strftime("%Y-%m-%d")
    say = progress or (lambda _message: None)
    level: List[str] = []
    not_people: List[str] = []
    for seed in seeds:
        match = LOGIN.match(seed.strip())
        login = match.group(1) if match else seed.strip()
        if not match or BOT_LOGIN.search(login):
            not_people.append(login)
        elif login.lower() not in {s.lower() for s in level}:
            level.append(login)
    seeds_low = {s.lower() for s in level}
    seen: Set[str] = set(seeds_low)

    via: Dict[str, Set[str]] = defaultdict(set)  # people who own the project or got a pull request merged
    starrers: Dict[str, Set[str]] = defaultdict(set)  # people who starred it
    names: Dict[str, str] = {}
    stars: Dict[str, int] = {}
    visited: List[str] = []
    failed: List[str] = []
    last_error = ""
    tried = looked = order = 0
    stopped = ""
    jobs = max(1, jobs)

    def look(login: str, expand: bool, collect: bool) -> Tuple[str, Optional[dict], str]:
        try:
            found = person(
                client, login, since, expand=expand, followers=with_followers and expand, collect=collect, starred=with_stars
            )
            return login, found, ""
        except GitHubError as error:
            return login, None, str(error) or "lookup failed"

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for step in range(max(0, depth) + 1):
            expand, collect = step < depth, step > 0
            if collect:
                level = level[: max(0, max_people - looked)]
            if not level:
                break
            # who the people of this step lead to: [weight, their followers, place in its list, which list, login]
            ahead: Dict[str, list] = {}
            for at in range(0, len(level), jobs):
                if client_low(client, reserve):
                    stopped = "the GitHub API has few points left"
                    break
                batch = level[at : at + jobs]
                say(f"the projects of {', '.join(batch)}" if collect else f"who {', '.join(batch)} follow")
                for login, found, error in pool.map(lambda login: look(login, expand, collect), batch):
                    tried += 1
                    looked += int(collect)
                    order += 1
                    if error:
                        failed.append(login)
                        last_error = error
                        continue
                    if found is None:
                        not_people.append(login)
                        continue
                    if collect:
                        visited.append(found["login"])
                        for kind, repos in ((via, found["own"] + found["merged"]), (starrers, found["starred"])):
                            for repo in repos:
                                name = repo["nameWithOwner"]
                                owner = ((repo.get("owner") or {}).get("login") or name.split("/")[0]).lower()
                                if owner in seeds_low or not usable(repo, min_stars):
                                    continue
                                key = name.lower()
                                names.setdefault(key, name)
                                kind[key].add(found["login"])
                                stars[key] = repo.get("stargazerCount") or 0
                    # following is the strong signal, followers only add a little
                    for weight, logins in ((2, found["following"]), (1, found["followers"])):
                        for place, (other, fans) in enumerate(logins):
                            low = other.lower()
                            if low in seen or BOT_LOGIN.search(other):
                                continue
                            entry = ahead.setdefault(low, [0, fans, place, order, other])
                            entry[0] += weight
            if stopped:
                break
            level = [entry[4] for entry in sorted(ahead.values(), key=lambda e: (-e[0], -e[1], e[2], e[3]))]
            seen.update(login.lower() for login in level)

    if tried and len(failed) == tried:
        raise GitHubError(last_error)
    for key in starrers:
        starrers[key] -= via.get(key, set())  # someone who worked on it counts once, as a contributor

    def weight(key: str) -> Tuple[int, int, int, str]:
        worked, starred = len(via.get(key, ())), len(starrers.get(key, ()))
        return (-(WORKED_ON * worked + STARRED * starred), -worked, -stars[key], key)

    ranked = sorted(names, key=weight)[: max(1, limit)]
    summary = {
        "people": visited,
        "projects": len(names),
        "starred_by": {names[key]: sorted(starrers[key], key=str.lower) for key in ranked if starrers.get(key)},
        "not_people": not_people,
        "failed": failed,
        "stopped": stopped,
    }
    return [names[key] for key in ranked], {names[key]: sorted(via.get(key, ()), key=str.lower) for key in ranked}, summary


def client_low(client: Client, reserve: int) -> bool:
    """True when the GitHub API has fewer points left than we keep for the scan itself."""
    remaining = getattr(client, "remaining", None)
    return remaining is not None and remaining < reserve
