<div align="center">

# 🎯 fixhunt

**Find open bugs worth fixing in other people's projects, sorted into easy, normal and hard, see what each project says about AI help, and find paid GitHub bounties with the scams filtered out.**

fixhunt is a good first issue finder for open source. It reads open issues on GitHub, GitLab, Codeberg (Gitea and
Forgejo), Bugzilla, Jira and Launchpad, scores the bugs that look ready to fix, explains every score, sorts them by
difficulty and hides the ones somebody already took. It also reads each project's contribution docs and tells you
whether the maintainers forbid AI tools, want you to disclose them, or welcome them with rules. And it finds GitHub
issues with a paid bounty from Algora, Opire, BountyHub, IssueHunt and other platforms, and hides the ones that look
like scams or junk.

[![Live report: Minecraft plugins](https://img.shields.io/badge/Live_report-Minecraft_plugins-7ee787?style=for-the-badge)](https://claniel.github.io/fixhunt/)
[![Live report: newcomer bugs outside GitHub](https://img.shields.io/badge/Live_report-Newcomers_outside_GitHub-58a6ff?style=for-the-badge)](https://claniel.github.io/fixhunt/newcomers/)
[![Live report: popular projects asking for help](https://img.shields.io/badge/Live_report-Popular_projects_asking_for_help-d2a8ff?style=for-the-badge)](https://claniel.github.io/fixhunt/popular/)
[![Live report: projects found through people](https://img.shields.io/badge/Live_report-Found_through_people-ffa657?style=for-the-badge)](https://claniel.github.io/fixhunt/people/)
[![Live report: paid bounties on GitHub](https://img.shields.io/badge/Live_report-Paid_bounties_on_GitHub-f2c14e?style=for-the-badge)](https://claniel.github.io/fixhunt/bounties/)

[![Tests](https://github.com/Claniel/fixhunt/actions/workflows/test.yml/badge.svg)](https://github.com/Claniel/fixhunt/actions/workflows/test.yml)
[![Daily report](https://github.com/Claniel/fixhunt/actions/workflows/report.yml/badge.svg)](https://github.com/Claniel/fixhunt/actions/workflows/report.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab)
![No dependencies](https://img.shields.io/badge/dependencies-none-22a06b)

[**Live report**](https://claniel.github.io/fixhunt/) · [Install](#-install) · [Usage](#-usage) · [Trackers](#-trackers) · [Difficulty](#-difficulty) · [AI policy](#-ai-policy-labels) · [Bounties](#-paid-bounties) · [Scoring](#-how-issues-are-scored) · [Etiquette](#-before-you-pick-an-issue) · [FAQ](#-faq)

<a href="https://claniel.github.io/fixhunt/newcomers/"><img src="docs/images/report.png" alt="The fixhunt report page: a search box, difficulty, AI policy and tracker filters, and bugs with scores, reasons and AI policy badges" width="90%"></a>

</div>

---

## 🤔 Why?

Looking for a good first fix by hand is slow. You open a project, scroll through hundreds of issues, open the promising
ones, find out someone said "I'd like to work on this" last week, or that a pull request is already open, or that the
project does not want AI assisted contributions at all. Then you do it again for the next project, on the next tracker.

fixhunt does that reading for you in seconds and shows its work, so you can spend your time on the fix itself. The
difficulty tabs tell you where to start and where to go when you want a real challenge.

## ✨ What it does

| | What | How |
|---|---|---|
| 🐛 | **Finds bugs that are ready** | Open issues with bug labels, bug templates or a bug type, recently active and not locked |
| 🧮 | **Scores and explains them** | Confirmed by maintainers, steps to reproduce, a stack trace, few comments: every point comes with a reason |
| 🪜 | **Sorts them by difficulty** | Easy, normal or hard, from the project's own labels when it has them and from an estimate when it does not |
| 🙋 | **Skips taken work** | Open pull requests, patches under review, assignees and fresh "can I take this?" comments are flagged and hidden, and the report says how many |
| 🤖 | **Reads the AI policy** | CONTRIBUTING, pull and merge request templates, AGENTS.md, CLAUDE.md, Copilot instructions, AI_POLICY.md, linked contribution pages, and a short list of verified project wide policies |
| 💚 | **Checks the project is alive** | How many pull or merge requests were merged in the last 90 days, and on GitHub how many came from outside contributors |
| 🧭 | **Finds projects through people** | Where the contributors of a project also get pull requests merged, or a walk over who follows whom that says who led to each project |
| 💰 | **Finds paid bounties** | GitHub issues with a bounty on Algora, Opire, BountyHub, IssueHunt, Boss, Gitpay or Open Collective, each checked against scam and junk rules that say why it passed or was hidden |
| 🌍 | **Works across trackers** | GitHub, GitLab, Gitea and Forgejo, Bugzilla, Jira and Launchpad, mixed freely in one scan |
| 📄 | **Shows it your way** | Terminal table, JSON, Markdown, or a static web page with difficulty tabs |

## 📦 Install

You need Python 3.9 or newer. There are no other dependencies.

```bash
pip install git+https://github.com/Claniel/fixhunt.git
```

Scanning GitHub needs a token. A classic token with no scopes, or a fine grained token with public read access, is
enough. fixhunt looks in `GITHUB_TOKEN`, then `GH_TOKEN`, then asks the GitHub CLI (`gh auth token`). The other
trackers need no account at all.

```bash
export GITHUB_TOKEN=ghp_your_token
```

## 🚀 Usage

```bash
# the 30 Minecraft plugin projects behind the live report
fixhunt --preset minecraft

# newcomer friendly projects on GitLab, Codeberg, Bugzilla, Jira and Launchpad, easy bugs only
fixhunt --preset newcomers --difficulty easy

# well known projects (3000+ stars, ten languages) whose maintainers label issues as help wanted
fixhunt --preset popular --skip-policy forbids,disclosure

# projects that five well known maintainers lead to through the people they follow
fixhunt --preset people

# your own list of GitHub repositories, or whatever a GitHub search finds
fixhunt --repo dmulloy2/ProtocolLib --repo lucko/spark
fixhunt --search "topic:minecraft-plugin stars:>300" --limit 15

# projects found through people: where the contributors of a project also get pull requests merged
fixhunt --contributors-of SkinsRestorer/SkinsRestorer --people 15
# start from every project you contributed to, and only show projects that are fine with AI help
fixhunt --contributors-of @your-login --skip-policy forbids,disclosure

# projects found through who follows whom: the people you follow, then the people they follow
fixhunt --following-of @your-login --max-people 30
# the same, and also the projects these people starred last
fixhunt --following-of @your-login --max-people 30 --with-stars
# start from two maintainers, one step only, and also walk the people who follow them
fixhunt --following-of @mcollina --following-of @hugovk --depth 1 --with-followers

# other trackers ("scan" is optional)
fixhunt scan --source gitlab --host gitlab.gnome.org --project GNOME/gnome-calculator
fixhunt scan --source gitea --project forgejo/forgejo --label "good first issue"
fixhunt scan --source bugzilla --host bugzilla.mozilla.org --product Firefox --keyword good-first-bug
fixhunt scan --source bugzilla --host bugs.kde.org --product okular --sort difficulty
fixhunt scan --source jira --project KAFKA
fixhunt scan --source launchpad --project nova --label low-hanging-fruit

# only projects that are fine with AI help, as Markdown
fixhunt --preset minecraft --skip-policy forbids,disclosure --markdown > bugs.md

# a static site like the live report
fixhunt --preset newcomers --site public/

# paid bounties on GitHub issues, scams and junk hidden
fixhunt --bounties
fixhunt --bounties --min-amount 100 --difficulty easy,normal --platform algora,opire
fixhunt --bounties --skip-policy forbids --json > bounties.json
```

Example output:

```text
▸ forgejo/forgejo  codeberg.org · ★ 6k · Go
  AI policy  Forbids AI  (CONTRIBUTING.md line 7)
    “Forgejo does not accept any works (code, documentation, ...) that are partially or fully…”
  PRs merged in 90 days: 39 by 18 people
   84  easy    #14742  bug: nil pointer panic in viewPullFiles when the client disconnects on a…
         labelled bug/confirmed · maintainers marked it bug/confirmed · labelled good first issue ·
         has steps to reproduce · active in the last 2 months · easy: marked good first issue by
         the project
         https://codeberg.org/forgejo/forgejo/issues/14742
  hidden: 20 are not bug reports, 3 have an open PR

▸ okular  bugs.kde.org
  AI policy  No AI policy found  (no repository files on this tracker, curated list checked)
   73  normal? bug 529949  after saving document stamp cannot be moved
         filed as a bug · status is Confirmed · has steps to reproduce · active in the last 2 weeks
         · 3 comments · normal: clear steps to reproduce
         https://bugs.kde.org/show_bug.cgi?id=529949
  hidden: 11 are not bug reports, 4 are assigned, 1 has a patch or linked fix
```

### Finding projects through people

Good projects are often one person away from the ones you already know. fixhunt has two ways to walk there:

* `--contributors-of` takes the top contributors of a project, or `@you`, and looks at where else their pull requests
  were merged in the last year.
* `--following-of` walks who follows whom. Following is a strong signal, because people tend to follow the maintainers
  whose work they use. One GraphQL call per person returns who they follow, their own most starred public projects and
  the projects that merged their pull requests, so a walk over 40 people costs about 40 API points and takes about half a
  minute. With `--with-stars` the same call also returns the 20 projects each person starred last. A star counts half as
  much as owning a project or getting a pull request merged, so a project that several of these people starred still
  rises, but a single star never beats real work on a project.

Both print who led to each project ("Found through @alice, starred by @bob"), and the JSON (`via` and `starred_by`),
Markdown and web reports keep those lists under every project.

<details>
<summary>All options</summary>

| Option | What it does |
|---|---|
| `--preset NAME` | Scan a ready made list (`fixhunt --list-presets` shows them) |
| `--repo OWNER/NAME` | Scan one GitHub repository, repeat it for more |
| `--search QUERY` | Scan repositories from a GitHub search, `--limit` sets how many per search. Repeat it to combine searches |
| `--contributors-of OWNER/NAME` | Scan the projects where the top contributors of this repository also got pull requests merged in the last year (repeatable). `@LOGIN` starts from the projects that person contributed to. Projects that more of these people lead to come first, `--limit` sets how many. Private repositories are never included |
| `--people N` | Contributors to follow per repository for `--contributors-of` (default 10, bots are skipped) |
| `--following-of @LOGIN` | Scan the projects of the people this person follows, then of the people they follow, breadth first (repeatable). Each person is looked at once and each project is listed once. Every person brings their own most starred public projects and the projects where their pull requests were merged in the last year. Projects that more people lead to come first, `--limit` sets how many. Bots, organizations, private repositories and the starting people's own projects are left out |
| `--depth N` | Steps `--following-of` walks from the people you start with (default 2) |
| `--max-people N` | Most people `--following-of` looks at, not counting the ones you start with (default 60). In each step the people that more of the previous step follow go first, then the ones with more followers |
| `--with-followers` | Also walk the people who follow them. Followers are noisier, so this is off by default and they count for less |
| `--with-stars`, `--no-stars` | Also take the 20 projects each person starred last, or leave them out even when a preset takes them. A star counts half as much as a contribution. Off by default, on in the `people` preset |
| `--min-stars N` | Skip projects with fewer stars for `--contributors-of` and `--following-of` (default 50) |
| `--bounties` | Find open GitHub issues with a paid bounty instead of bugs in a list of projects, same as `--preset bounties`. See [Paid bounties](#-paid-bounties) |
| `--min-amount DOLLARS` | For `--bounties`, hide bounties worth less |
| `--platform NAME` | For `--bounties`, only these platforms: `algora`, `opire`, `bountyhub`, `issuehunt`, `boss`, `gitpay`, `opencollective` (repeatable or comma separated) |
| `--source NAME` | Tracker for `--project`, `--product` and `--jql`: `github`, `gitlab`, `gitea`, `bugzilla`, `jira`, `launchpad` |
| `--host HOST` | Tracker host, like `gitlab.gnome.org`, `bugs.kde.org` or `issues.apache.org/jira` |
| `--gitlab-host`, `--gitea-host`, `--bugzilla-host`, `--jira-host` | Shortcuts for `--source` plus `--host` |
| `--project NAME` | `group/name` on GitLab and Gitea, a key like `KAFKA` on Jira, a name like `nova` on Launchpad (repeatable) |
| `--product`, `--component`, `--keyword` | Bugzilla product, component and keywords such as `good-first-bug` |
| `--label NAME` | Only issues with this label (a tag on Launchpad), repeatable |
| `--jql QUERY` | Any Jira search |
| `--difficulty LEVEL` | Only `easy`, `normal` or `hard` issues, comma separated or repeated |
| `--sort score\|difficulty\|updated` | Order of the issues in each project (default `score`) |
| `--max-issues N` | Recently updated open issues to read per project (default 40) |
| `--days N` | Ignore issues with no activity for N days (default 365, the newcomers preset uses 730) |
| `--min-score N` | Hide issues that score below N |
| `--include-taken` | Also list issues with an open PR or patch, a fresh claim or an assignee |
| `--all` | Also list issues that do not look like fixable bugs |
| `--skip-policy LABELS` | Hide issues from projects with these AI policy labels |
| `--no-follow` | Do not read contribution guides linked from a repository |
| `--claim-days N` | A claim older than N days no longer blocks an issue (default 90) |
| `--json`, `--markdown`, `--html FILE`, `--site DIR` | Output format (default: a table) |
| `--top N` | Issues per project in the table (default 5) |
| `--jobs N` | Projects to scan at the same time (default 4) |
| `--no-cache` | Do not reuse answers from other trackers saved in the last 30 minutes |

</details>

## 🌍 Trackers

Every tracker is read through its free public API, and every issue is turned into the same shape, so the scores,
difficulty and filters work the same everywhere.

| Source | Default host | Other hosts | Taken work it can see |
|---|---|---|---|
| `github` | github.com | | Linked and mentioning pull requests, assignees, claims in comments |
| `gitlab` | gitlab.com | gitlab.gnome.org, gitlab.freedesktop.org, any GitLab | Related merge requests, assignees, claims in comments (with a token) |
| `gitea` | codeberg.org | Any Gitea or Forgejo instance | Pull requests in the timeline and open pull requests that mention the issue, assignees, claims |
| `bugzilla` | bugzilla.mozilla.org | bugs.kde.org, any Bugzilla 5 | Patches and Phabricator reviews that are not obsolete, linked merge requests, assignees, claims |
| `jira` | issues.apache.org/jira | Any public Jira | The `pull-request-available` label, Patch Available, In Progress, assignees, claims |
| `launchpad` | launchpad.net | | In Progress, assignees, Wishlist means not a bug |

A few things to know:

* GitLab only shows issue comments to signed in users, so without a token fixhunt cannot see claims there and says so
  in the report. Set `GITLAB_TOKEN` to read them. It is only ever sent to gitlab.com, or to the single host you put in
  `GITLAB_TOKEN_HOST`.
* Your GitHub token is only sent to GitHub. Pages outside GitHub are fetched with no credentials at all.
* E-mail addresses and names that Bugzilla and Jira return are only used to tell whether an issue is assigned. They are
  never stored, printed or written to a report. On trackers other than GitHub, claims are shown without a name.

### Being a good API citizen

fixhunt sends `User-Agent: fixhunt/<version> (+https://github.com/Claniel/fixhunt)` and nothing about you. It waits
between calls to the same host, honours `Retry-After` and backs off on errors, and keeps answers from trackers other
than GitHub in a small cache (`~/.cache/fixhunt`, or `$XDG_CACHE_HOME/fixhunt`) for 30 minutes. It only reads public
data through the documented APIs and never scrapes pages behind a login. Please keep scans to a reasonable size and
respect each tracker's terms of use.

## 🪜 Difficulty

Every issue gets a level, with the reasons behind it.

**Set by the project.** Labels, keywords and tags win when they are there: `good first issue`, `good-first-bug`,
`bitesize`, `newbie`, `beginner`, `starter`, `easy`, `low-hanging-fruit`, `junior-jobs`, GNOME's `4. Newcomers`,
`E-easy`, `E-medium`, `E-hard`, `difficulty: easy`, `difficulty: medium`, `difficulty: hard` and similar. A mentored
bug with no other level counts as easy.

**Estimated by fixhunt.** Without such a label the level is an estimate, marked with a `?` in the table and a dashed
badge on the web page:

| Leans easy | Leans normal | Leans hard |
|---|---|---|
| Typos, docs, wording, messages, tooltips, tab completion | A crash in one known place | Regressions, performance, memory leaks |
| Clear steps to reproduce | A single feature that misbehaves | Concurrency, races, deadlocks, threads |
| A stack trace that points at one file | | Security issues |
| Described as a one line or trivial fix | | Protocol and networking internals |
| | | Needs design or discussion first |
| | | Long threads, very old issues with closed attempts |

Use `--difficulty easy` (or `normal,hard`) to filter and `--sort difficulty` to put the easy ones first. JSON gives
`"difficulty": {"level": "easy", "explicit": true, "reasons": [...]}` for every issue, and the web page has Easy,
Normal and Hard tabs.

## 🤖 AI policy labels

fixhunt reads every sentence of the contribution docs that talks about AI and picks the strongest rule it finds. Each
label comes with the exact lines and links, so you can check it yourself. It is a best guess, never a promise.

| Label | Meaning | Example it recognises |
|---|---|---|
| 🔴 **Forbids AI** | The project asks for contributions made without AI tools | *"I declare that I have not used an AI toolset to design or code this pull request"* |
| 🟠 **AI disclosure required** | AI help is allowed, but you have to say how much of the work it did | *"Disclose meaningful AI involvement as part of your pull request description"* |
| 🔵 **AI allowed with rules** | AI help is allowed if you review, understand and test the work yourself | *"Read it, understand it, validate it, and then write a response in your own words"* |
| 🟢 **Has agent instructions** | The project ships AGENTS.md or similar, so AI help is expected | An `AGENTS.md` with build and test steps |
| 🟣 **Mentions AI** | AI comes up, but no clear rule was found | Read the quoted lines |
| ⚪ **No AI policy found** | Nothing about AI in the docs that were checked | Read them anyway |

It tries hard not to cry wolf: "AI" only counts as a whole word in capitals (so *maintain*, *email* and *AIR* never
match), "mob AI" and other game logic is ignored, a rule about misuse ("excessive use of misused AI") is not read as a
ban, and a rule about conversation ("do not use AI as a proxy for the conversation") is not read as a ban on code.

### Curated project wide policies

Some projects state their AI policy on a website instead of in each repository, and Bugzilla, Jira and Launchpad have
no repository files to read at all. fixhunt ships a short list of such policies. Each entry quotes the project's own
official page, is marked **curated** in every report, and links to its source. `scripts/check_curated.py` downloads
every page again and checks that each quote is still there.

| Project | Label | Source |
|---|---|---|
| Gentoo | Forbids AI | [Council AI policy](https://wiki.gentoo.org/wiki/Project:Council/AI_policy) |
| NetBSD | Forbids AI | [Commit guidelines](https://www.netbsd.org/developers/commit-guidelines.html) |
| Zig | Forbids AI | [Code of conduct](https://ziglang.org/code-of-conduct/) |
| QEMU | AI disclosure required | [Use of AI generated content](https://www.qemu.org/docs/master/devel/llm-usage.html) |
| Linux kernel | AI disclosure required | [Guidelines for tool generated content](https://docs.kernel.org/process/generated-content.html) |
| Fedora | AI disclosure required | [AI assisted contributions policy](https://docs.fedoraproject.org/en-US/council/policy/ai-contribution-policy/) |
| OpenStack (OpenInfra Foundation) | AI disclosure required | [Policy for AI generated content](https://openinfra.org/legal/ai-policy/) |
| Apache Software Foundation | AI allowed with rules | [Generative tooling guidance](https://www.apache.org/legal/generative-tooling.html) |
| curl | AI allowed with rules | [Contribute to curl](https://curl.se/dev/contribute.html) |
| Firefox (Mozilla) | AI allowed with rules | [Firefox AI coding policy](https://source.firefox.dev/docs/contributing/ai-coding.html) |

Policies change. If one of these moved or a project you know is missing, please open an issue with a link to the
official page.

## 🧮 How issues are scored

Every issue starts at 20 and moves up or down for reasons you can see:

| Up | Down |
|---|---|
| Bug label, bug type or defect (+20), or a bug template (+10) | Waiting on the reporter for more info (-15) |
| Maintainers marked it confirmed, accepted or triaged (+15, or +10 for a Confirmed status) | Not triaged yet (-5) |
| Good first issue or help wanted (+10) | A maintainer says it may be fixed or a duplicate (-30) |
| Steps to reproduce (+8), a stack trace or error log (+8) | A merged PR already mentions it (-15), or only a commit does (-20) |
| A maintainer confirmed it or said a PR is welcome (+10 each) | Quiet for over a year (-10) |
| Active recently (up to +10), few comments (+5) | A long thread of more than 15 comments (-10) |

Issues with an **open pull request**, a **patch under review**, an **assignee** or a **claim** from the last 90 days
are hidden by default and counted in the "hidden" line. So are all issues of a project whose contributing guide says
it takes **no outside pull requests** at all; the JSON report quotes that line under `policy.closed`. `--include-taken` shows them with flags. Old claims with no
pull request are shown with a note, so you can ask politely before you start.

## 💰 Paid bounties

`fixhunt --bounties` (and the [bounties page](https://claniel.github.io/fixhunt/bounties/)) searches GitHub for open
issues that pay when you fix them. It only reads public GitHub data: it never claims, comments on or attempts a
bounty, and it never asks you for anything. Each bounty shows its amount, the platform, when it was posted, how many
people said they are trying it, the open pull requests linked to it, its difficulty, the project's AI policy, and a
trust verdict with the reasons for it.

### Where the bounties come from

| Platform | How fixhunt sees it | Status |
|---|---|---|
| [Algora](https://algora.io) | The `algora-pbc` bot's bounty comment, the `💎 Bounty` label and `$` amount labels, `/attempt` comments and the bot's attempt table | Pays when the fix is merged |
| [Opire](https://opire.dev) | The `opirebot` comments ("created a $20.00 reward"), rewards from several people are added up, `/try` comments | Pays when the fix is merged |
| [BountyHub](https://www.bountyhub.dev) | The `bountyhub-bot` comments, the latest total wins | Money paid in up front |
| [IssueHunt](https://oss.issuehunt.io) | The `issuehunt-oss` bot's funding comments, cancelled funding is taken off | Money paid in up front, little new activity |
| [Boss](https://www.boss.dev) | The `boss-bounty` bot's total | Pays when the issue is closed |
| [Gitpay](https://gitpay.me) | A `gitpay.me` task linked in the issue or a comment | Money paid in up front, check the amount on Gitpay |
| [Open Collective](https://opencollective.com) | A maintainer links the project's collective on an issue labelled as a bounty | Paid from the project's public budget |
| Bountysource | Its badge or bot | **Unpaid**: it stopped paying people in 2023 and its site is gone |
| Polar | Its issue funding badge | **Unpaid**: Polar removed issue funding |

Amounts in euros and pounds keep their currency.

### What gets a bounty hidden

A bounty is hidden when it breaks any of these rules. The hidden ones are still in the JSON report and at the bottom of
the page, each with its reasons and the biggest promises first, so you can check the call.

| Rule | Hidden when |
|---|---|
| `no-platform` | The money is only promised in the issue text, and no bounty platform holds or tracks it |
| `unpaid-platform` | The platform no longer pays (Bountysource, Polar) |
| `paid-out` | It was already paid out (a `💰 Rewarded` label or the platform says so) |
| `ended` | It looks over: the Algora bounty comment and label are gone, or every IssueHunt backer cancelled |
| `young-repo` | The repository is younger than 90 days |
| `few-stars` | The repository has fewer than 20 stars |
| `few-contributors` | Fewer than 3 people ever contributed to the repository |
| `young-owner` | The account that owns the repository is younger than 180 days |
| `bounty-farm` | The repository is named for bounties and is younger than a year or has under 100 stars |
| `ai-only` | A label says the bounty is for AI agents only |
| `off-platform` | It asks you to talk on Telegram, WhatsApp, a Discord DM or similar instead of on the issue |
| `wallet` | It asks for a wallet address, a seed phrase or a private key |
| `fee` | It asks you to pay a registration, verification or unlock fee, or a deposit to get paid |
| `run-unknown` | It asks you to download and run a file from outside the repository, or to pipe a download into a shell |
| `crypto` | It pays in crypto tokens or an airdrop |
| `archived`, `locked` | The repository is archived or the issue is locked |
| `amount` | The amount is zero, $5,000 or more in a repository with under 500 stars, or $1,000 or more for an issue labelled as easy |

The rules about scams read only what the issue author, the person who posted the bounty and the maintainers wrote,
and they skip code blocks and quoted replies. A stranger warning "do not DM anyone on Telegram" does not get a real
bounty hidden.

Some things never hide a bounty, but are shown on it as a warning: 10 or more people saying they are trying it, open
pull requests linked to it, claims, a bounty older than two years, an amount that is only on the platform's site, a
reward under $20, and a bounty posted by someone outside the project that only pays if the maintainers merge the fix.

The page lists the bounties nobody is close to first (no open pull request and fewer than 10 attempts), then the
biggest. You can also sort by amount, date or the fewest attempts.

### Before you take a bounty

* Read the whole issue, every comment and the bounty's page on the platform. Check who is already working on it.
* A bounty pays only when the maintainers accept the fix. On anything big, ask them first how they want it done.
* Follow the platform's own steps to claim it, from your own account. Never pay anything to get paid.
* Respect the project's AI policy, and the platform's rules about AI written work.
* Do not post `/attempt` on many bounties at once. Maintainers notice, and it buries the people who are really working.

## 🧭 Before you pick an issue

fixhunt points you at candidates. The rest is on you, and it is what maintainers will judge you by.

1. **Read the whole issue** and every comment. Check the linked pull requests and patches yourself.
2. **Reproduce the bug** before you change anything. If you cannot, say so in the issue instead of guessing.
3. **Follow the contribution guide**: branch names, code style, tests, commit messages, where to send the patch.
4. **Respect the AI policy.** If the project forbids AI tools, do not use them there. If it asks for disclosure, disclose.
5. **Leave easy bugs for people who want to learn.** Newcomer labels exist to help new contributors join a project.
   Take one if you mean to stay and learn, not to collect fixes.
6. **Test your fix** and write in the pull request how you tested it and why it works.
7. **Do not spam claims.** Only say you are working on something you will actually finish, and only a few at a time.

## 🌐 Live report

Five pages, refreshed every day by a GitHub Actions workflow that commits only when something changed:

* [claniel.github.io/fixhunt](https://claniel.github.io/fixhunt/) scans 30 popular Minecraft server plugins and tools
  on GitHub ([`site/report.json`](site/report.json), [`site/report.md`](site/report.md)).
* [claniel.github.io/fixhunt/newcomers](https://claniel.github.io/fixhunt/newcomers/) scans newcomer friendly projects
  on GitLab, Codeberg, Bugzilla, Jira and Launchpad
  ([`site/newcomers/report.json`](site/newcomers/report.json), [`site/newcomers/report.md`](site/newcomers/report.md)).
* [claniel.github.io/fixhunt/popular](https://claniel.github.io/fixhunt/popular/) searches GitHub every day for well
  known projects in Python, TypeScript, JavaScript, Go, Rust, Java, Kotlin, C++, C# and PHP that were pushed to in the
  last two weeks and have help wanted issues, and scans the top eight of each
  ([`site/popular/report.json`](site/popular/report.json), [`site/popular/report.md`](site/popular/report.md)).
* [claniel.github.io/fixhunt/people](https://claniel.github.io/fixhunt/people/) starts from five long time maintainers
  (Node.js and Fastify, CPython and Pillow, Rust, Go and Vim, Vite and Vue) who follow hundreds of other developers,
  looks at 40 of the people they follow and scans the 20 projects that most of those people work on or starred, each
  with who led there
  ([`site/people/report.json`](site/people/report.json), [`site/people/report.md`](site/people/report.md)).
* [claniel.github.io/fixhunt/bounties](https://claniel.github.io/fixhunt/bounties/) lists open GitHub issues with a paid
  bounty that passed the [scam and junk rules](#what-gets-a-bounty-hidden), with a button that shows the hidden ones and
  why ([`site/bounties/report.json`](site/bounties/report.json), [`site/bounties/report.md`](site/bounties/report.md)).

Every page has a search box and filters for difficulty, language, AI policy and tracker (on the bounties page:
platform, smallest amount and order). The filters are kept in the
link, so you can share a filtered view, and the page works on a phone, with a light and a dark theme that follows your
system unless you pick one. The pages load nothing from other sites: no trackers, no CDN, and the font
([Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next), SIL Open Font License) is
served with the pages. A strict Content Security Policy only lets the page's own style and script run.

Want another preset? Open an issue or a pull request that adds one to
[`src/fixhunt/presets.py`](src/fixhunt/presets.py). Presets can mix trackers.

## 🛠️ Development

```bash
git clone https://github.com/Claniel/fixhunt.git
cd fixhunt
python -m unittest discover -s tests -t tests
PYTHONPATH=src python -m fixhunt scan --source launchpad --project nova
python scripts/check_curated.py   # checks the curated policy quotes against the live pages
python scripts/build_site.py      # rebuilds the web pages from the reports in site/, no scan needed
```

The web pages are checked in Chromium, Firefox and WebKit, on a desktop and a phone screen, by
[`scripts/check_site.mjs`](scripts/check_site.mjs): no console errors, no requests to other sites, working filters and
theme switch, and no [axe-core](https://github.com/dequelabs/axe-core) accessibility violations in the light or the dark
theme. The `Web pages` workflow runs it in the official Playwright container on every pull request that touches them.

The unit tests run without a network. Each tracker has a parser test built from recorded API answers in
[`tests/fixtures`](tests/fixtures), and the policy tests use real snippets from projects' contribution docs.

## ❓ FAQ

**Is fixhunt free?** Yes. It is MIT licensed, has no dependencies and needs no account except a GitHub token with no
scopes for GitHub. The live report is free to read and has no ads or trackers.

**How is it different from other good first issue finders?** Many of them list the issues that carry a `good first issue` label.
fixhunt reads the whole issue, scores it with reasons, hides taken work, sorts by difficulty even when the project set
no label, works on six kinds of trackers, reads the AI policy, and checks paid bounties for scams.

**Does it claim bounties or comment for me?** No. fixhunt only reads. It never posts, claims, attempts or comments on
anything, on any tracker.

**How does it know a bounty is real?** It trusts a bounty only when a bounty platform's bot recorded it, or a maintainer
linked the project's Open Collective, and the project passes the rules above. Even then it cannot see the platform's
bank account: read the bounty's page and the issue before you start.

**My bounty is hidden. Why?** The JSON report and the bottom of the bounties page list the reasons for every hidden
bounty. Most often the repository is new or small, or the bounty is only promised in the issue text. Posting it through
a bounty platform fixes the last one.

**Can I use AI to fix these bugs?** Only where the project allows it. Every project carries its AI policy label with the
quoted lines it came from. Read them, and the platform's rules for bounties.

**How often does the live report change?** Every day at about 05:17 UTC.

## 📜 License

[MIT](LICENSE)
