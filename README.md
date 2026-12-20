<div align="center">

# 🎯 fixhunt

**Find open bugs worth fixing in other people's projects, and see what each project says about AI help.**

fixhunt reads the open issues of the repositories you pick, scores the bugs that look ready to fix, explains every score,
and hides the ones somebody already took. It also reads each project's contribution docs and tells you whether the
maintainers forbid AI tools, want you to disclose them, or welcome them with rules.

[![Live report](https://img.shields.io/badge/Live_report-Minecraft_plugins-7ee787?style=for-the-badge)](https://claniel.github.io/fixhunt/)

[![Tests](https://github.com/Claniel/fixhunt/actions/workflows/test.yml/badge.svg)](https://github.com/Claniel/fixhunt/actions/workflows/test.yml)
[![Daily report](https://github.com/Claniel/fixhunt/actions/workflows/report.yml/badge.svg)](https://github.com/Claniel/fixhunt/actions/workflows/report.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab)
![No dependencies](https://img.shields.io/badge/dependencies-none-22a06b)

[**Live report**](https://claniel.github.io/fixhunt/) · [Install](#-install) · [Usage](#-usage) · [AI policy labels](#-ai-policy-labels) · [How issues are scored](#-how-issues-are-scored) · [Etiquette](#-before-you-pick-an-issue)

<a href="https://claniel.github.io/fixhunt/"><img src="docs/images/report.png" alt="The fixhunt report page: Minecraft plugin bugs with scores, reasons and AI policy badges" width="90%"></a>

</div>

---

## 🤔 Why?

Looking for a good first fix by hand is slow. You open a project, scroll through hundreds of issues, open the promising
ones, find out someone said "I'd like to work on this" last week, or that a pull request is already open, or that the
project does not want AI assisted contributions at all. Then you do it again for the next project.

fixhunt does that reading for you in seconds and shows its work, so you can spend your time on the fix itself.

## ✨ What it does

| | What | How |
|---|---|---|
| 🐛 | **Finds bugs that are ready** | Open issues with bug labels, bug templates or the Bug issue type, recently active and not locked |
| 🧮 | **Scores and explains them** | Confirmed by maintainers, steps to reproduce, a stack trace, few comments: every point comes with a reason |
| 🙋 | **Skips taken work** | Open pull requests, assignees and fresh "can I take this?" comments are flagged and hidden, and the report says how many |
| 🤖 | **Reads the AI policy** | CONTRIBUTING, pull request templates, AGENTS.md, CLAUDE.md, Copilot instructions, AI_POLICY.md, the owner's shared `.github` repo and linked contribution pages |
| 💚 | **Checks the project is alive** | How many pull requests from outside contributors were merged in the last 90 days |
| 📄 | **Shows it your way** | Terminal table, JSON, Markdown, or a static web page |

It uses the GitHub GraphQL API and batches each repository into a couple of requests, so a scan of 30 projects costs
about 85 of your 5,000 points per hour and takes under half a minute.

## 📦 Install

You need Python 3.9 or newer. There are no other dependencies.

```bash
pip install git+https://github.com/Claniel/fixhunt.git
```

fixhunt needs a GitHub token to call the API. A classic token with no scopes, or a fine grained token with public
read access, is enough. It looks in `GITHUB_TOKEN`, then `GH_TOKEN`, then asks the GitHub CLI (`gh auth token`).

```bash
export GITHUB_TOKEN=ghp_your_token
```

## 🚀 Usage

```bash
# the 30 Minecraft plugin projects behind the live report
fixhunt --preset minecraft

# your own list
fixhunt --repo dmulloy2/ProtocolLib --repo lucko/spark

# whatever a GitHub search finds
fixhunt --search "topic:minecraft-plugin stars:>300" --limit 15

# only projects that are fine with AI help, as Markdown
fixhunt --preset minecraft --skip-policy forbids,disclosure --markdown > bugs.md

# everything, including issues somebody already took, as JSON
fixhunt --preset minecraft --include-taken --json > report.json

# a static site like the live report
fixhunt --preset minecraft --site public/
```

Example output:

```text
▸ EngineHub/WorldGuard  ★ 944 · Java
  AI policy  AI disclosure required  (https://enginehub.org/contributing line 18)
    “Disclose meaningful AI involvement as part of your pull request description.”
  Outside PRs merged in 90 days: 12 by 11 people (all merged: 14)
   68  #2337  Error on player logout on a Happy Ghast
         labelled type:bug · not triaged yet (status:pending) · has steps to reproduce · a
         maintainer confirmed it in a comment · active in the last 2 weeks
         https://github.com/EngineHub/WorldGuard/issues/2337
  hidden: 15 are not bug reports, 3 have an open PR, 2 are closed off by labels
```

<details>
<summary>All options</summary>

| Option | What it does |
|---|---|
| `--preset NAME` | Scan a ready made list (`fixhunt --list-presets` shows them) |
| `--repo OWNER/NAME` | Scan one repository, repeat it for more |
| `--search QUERY` | Scan repositories from a GitHub search, `--limit` sets how many |
| `--max-issues N` | Recently updated open issues to read per repository (default 40) |
| `--days N` | Ignore issues with no activity for N days (default 365) |
| `--min-score N` | Hide issues that score below N |
| `--include-taken` | Also list issues with an open PR, a fresh claim or an assignee |
| `--all` | Also list issues that do not look like fixable bugs |
| `--skip-policy LABELS` | Hide issues from projects with these AI policy labels |
| `--no-follow` | Do not read contribution guides linked outside GitHub |
| `--claim-days N` | A claim older than N days no longer blocks an issue (default 90) |
| `--json`, `--markdown`, `--html FILE`, `--site DIR` | Output format (default: a table) |
| `--top N` | Issues per repository in the table (default 5) |
| `--jobs N` | Repositories to scan at the same time (default 4) |

</details>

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

## 🧮 How issues are scored

Every issue starts at 20 and moves up or down for reasons you can see:

| Up | Down |
|---|---|
| Bug label or Bug issue type (+20), or a bug template (+10) | Waiting on the reporter for more info (-15) |
| Maintainers marked it confirmed, accepted or approved (+15) | Not triaged yet (-5) |
| Good first issue or help wanted (+10) | A maintainer says it may be fixed or a duplicate (-30) |
| Steps to reproduce (+8), a stack trace or error log (+8) | A merged PR already mentions it (-15) |
| A maintainer confirmed it or said a PR is welcome (+10 each) | Quiet for over a year (-10) |
| Active recently (up to +10), few comments (+5) | A long thread of more than 15 comments (-10) |

Issues with an **open pull request**, an **assignee** or a **claim** from the last 90 days are hidden by default and
counted in the "hidden" line. `--include-taken` shows them with flags. Old claims with no pull request are shown with a
note, so you can ask politely before you start.

## 🧭 Before you pick an issue

fixhunt points you at candidates. The rest is on you, and it is what maintainers will judge you by.

1. **Read the whole issue** and every comment. Check the linked pull requests yourself.
2. **Reproduce the bug** before you change anything. If you cannot, say so in the issue instead of guessing.
3. **Follow CONTRIBUTING.md**: branch names, code style, tests, commit messages, which branch to target.
4. **Respect the AI policy.** If the project forbids AI tools, do not use them there. If it asks for disclosure, disclose.
5. **Test your fix** and write in the pull request how you tested it and why it works.
6. **Do not spam claims.** Only say you are working on something you will actually finish, and only a few at a time.

## 🌐 Live report

[claniel.github.io/fixhunt](https://claniel.github.io/fixhunt/) shows the latest scan of 30 popular Minecraft server
plugins and tools. A GitHub Actions workflow refreshes it every day and commits the new
[`site/report.json`](site/report.json) and [`site/report.md`](site/report.md) only when something changed.

Want another preset? Open an issue or a pull request that adds one to [`src/fixhunt/presets.py`](src/fixhunt/presets.py).

## 🛠️ Development

```bash
git clone https://github.com/Claniel/fixhunt.git
cd fixhunt
python -m unittest discover -s tests -t tests
PYTHONPATH=src python -m fixhunt --repo owner/name
```

The unit tests run without a network. Policy tests use real snippets from projects' contribution docs.

## 📜 License

[MIT](LICENSE)
