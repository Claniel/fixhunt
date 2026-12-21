# Changelog

## Unreleased

- `--bounties` (or `--preset bounties`) finds open GitHub issues with a paid bounty from Algora, Opire, BountyHub, IssueHunt, Boss, Gitpay or Open Collective. Every bounty shows its amount, platform, date, attempts, linked pull requests, difficulty and the project's AI policy, and gets a trust verdict with reasons. Bounties that break a scam or junk rule are hidden: only promised in the text, a platform that stopped paying (Bountysource, Polar), a new or tiny repository or owner account, bounty farms, AI agents only, asking for a chat on Telegram or WhatsApp, a wallet, a fee or running a download, paid in crypto tokens, archived, locked, already paid, over (the Algora bounty comment is gone, or every IssueHunt backer cancelled), or an amount out of proportion. `--min-amount` and `--platform` narrow the list. fixhunt only reads: it never claims or comments.
- A fifth live page, [bounties](https://claniel.github.io/fixhunt/bounties/), rebuilt every day, with filters for platform, amount and order and a button that loads the hidden bounties with their reasons, biggest promises first. On a phone the page list in the header scrolls to the page you are on.
- A new look for the web pages, shared by every page: a short "how to use this page" at the top, one navigation bar, a search box, and filters for difficulty, language, AI policy and tracker that work in the browser and are kept in the link. Projects show their first five bugs with a "Show more" button, bugs carry a coloured edge for their difficulty (dashed when fixhunt estimated it), and the page has a light and a dark theme, works on a phone and respects reduced motion. Everything is served from the site itself, the font included, behind a strict Content Security Policy, and every page has a canonical link, Open Graph tags and JSON-LD. `report.json` and `report.md` stay exactly as they were.
- `scripts/build_site.py` rebuilds the pages from the saved reports, and `scripts/check_site.mjs` checks them in Chromium, Firefox and WebKit with axe-core, in a new `Web pages` workflow.
- An answer from GitHub or another tracker that is cut off half way (a dropped connection) is now asked for again instead of stopping the whole scan, and a project that still cannot be read is listed as "could not scan" while the rest of the report goes on.
- New `--following-of @login` finds projects by walking who follows whom, breadth first: the people a person follows, then the people they follow (`--depth`, default 2). Nobody is looked at twice, no project is listed twice, and `--max-people` (default 60) caps the walk. Every person brings their own most starred public projects and the projects where their pull requests were merged in the last year, and projects that more people lead to come first. `--with-followers` also walks the people who follow them. Bots, organizations and private repositories are skipped, and one GraphQL call per person keeps it cheap.
- `--with-stars` adds the projects each person in a `--following-of` walk starred last (20 per person, in the same API call). A star counts half as much as owning a project or getting a pull request merged, the same filters apply, and the reports say who starred each project (`starred_by` in the JSON). `--no-stars` turns it off for a preset. The `people` preset and its live page now take stars.
- Projects found through people (`--contributors-of` and `--following-of`) now say who led to them in the terminal, JSON, Markdown and web reports.
- A `people` preset and a fourth live page that walks from five well known maintainers every day. The daily job runs the newcomers and people pages next to the popular one, so it stays quick.
- Logins that end in `-bot` or `_bot` now count as bots too.
- The `--!>` form of an HTML comment end is now left out of policy quotes too, like `-->`.
- A `popular` preset and a third live page: every day it searches GitHub for well known projects (3000+ stars) in ten languages that were pushed to in the last two weeks and have help wanted issues, and scans the top eight of each. Presets can now hold a GitHub search with `{language}` and `{since}` in it, and `--list-presets` shows the searches.
- New `--contributors-of OWNER/NAME` finds projects through people: it follows the top contributors of a repository to the other projects where their pull requests were merged in the last year, and scans those. `--contributors-of @login` starts from every project that person contributed to. `--people` and `--min-stars` tune it, private repositories are never included, and the terminal shows who led to each project.
- Projects whose contributing guide says they take no outside pull requests or code contributions at all are now detected. Their issues are hidden by default (shown with `--include-taken`), and the report quotes the line.
- "Thanks @someone for picking this up", "Mind if I take this?" and "I'd like to pick this up" now count as a claim on the issue.
- A reporter who says in the issue itself that they will send the fix ("I have a small fix and can open a PR", "I'd like to work on this") now counts as a claim too.
- GitHub issues that a commit mentions (for example "Refs #123" on a dev branch) are now marked "maybe fixed". Maintainers often fix a bug on a branch and close the issue only at release, so these were showing up as open work.

## 0.2.0 (2026-12-20)

Bugs outside GitHub, and a difficulty for every issue.

* New trackers behind one issue model: GitLab (gitlab.com and self hosted, like gitlab.gnome.org), Gitea and Forgejo (codeberg.org and others), Bugzilla (bugzilla.mozilla.org, bugs.kde.org and others), Jira (issues.apache.org/jira and others) and Launchpad. Presets can mix them.
* `fixhunt scan --source ... --host ... --project ...`, with `--product`, `--component`, `--keyword`, `--label`, `--jql` and the `--gitlab-host`, `--gitea-host`, `--bugzilla-host` and `--jira-host` shortcuts. The old form still works.
* Taken work on every tracker: merge requests, pull requests in timelines, Phabricator patches, `pull-request-available`, Patch Available and In Progress.
* Every issue is easy, normal or hard. Labels such as good first issue, good-first-bug, bitesize, newbie, low-hanging-fruit, junior-jobs and E-easy win; otherwise the level is estimated and marked with a `?`. New `--difficulty` filter and `--sort difficulty`.
* The web page has Easy, Normal and Hard tabs, and the table, JSON and Markdown show the level with its reasons.
* A curated list of project wide AI policies, each quoted from the project's official page and marked "curated" with a link: Gentoo, NetBSD, Zig, QEMU, Linux kernel, Fedora, OpenStack, Apache, curl and Firefox. `scripts/check_curated.py` checks the quotes against the live pages.
* AI policy files are read from GitLab, Gitea and Forgejo repositories too, including merge request templates.
* A `newcomers` preset with 14 newcomer friendly projects outside GitHub, and a second live page for it.
* Polite HTTP for other trackers: a clear User-Agent, a pause between calls to the same host, Retry-After support and a 30 minute cache (`--no-cache` to skip it). No credentials go to hosts other than their own, and no e-mail addresses are stored.
* Better AI policy reading: "must not be committed" and "partially or fully authored" are read as bans.
* Labels like `good-first-bug` and `bugzilla` no longer count as bug labels.

## 0.1.0 (2026-12-20)

First release.

* Scan repositories from a preset, a list or a GitHub search with the GraphQL API.
* Score open bugs and explain every point. Hide issues with an open pull request, an assignee or a fresh claim, and count them.
* Read contribution docs, pull request templates, agent files, the owner's shared `.github` repo and linked contribution pages, and label the AI policy with the lines that support it.
* Count pull requests from outside contributors merged in the last 90 days.
* Terminal, JSON, Markdown and static site output.
* A `minecraft` preset with 30 popular server plugins and tools, and a daily report on GitHub Pages.
