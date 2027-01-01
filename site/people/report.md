# fixhunt report

Generated 2027-01-01 by fixhunt 0.2.0 for the people preset. 122 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 82 | 0 | 6 | 0 |
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 1 | 7 | 1 |
| [swc-project/swc](#swc-projectswc) | Has agent instructions | 5 | 0 | 17 | 1 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 90 | 1 | 10 | 1 |
| [pierrecomputer/pierre](#pierrecomputerpierre) | AI disclosure required | 16 | 0 | 6 | 0 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 71 | 0 | 7 | 0 |
| [pingdotgg/t3code](#pingdotggt3code) | Has agent instructions | 26 | 1 | 17 | 0 |
| [python/cpython](#pythoncpython) | Has agent instructions | 71 | 0 | 6 | 0 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 1 | 14 | 2 |
| [oxc-project/oxc](#oxc-projectoxc) | AI disclosure required | 92 | 0 | 3 | 0 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 34 | 1 | 6 | 0 |
| [nodejs/node](#nodejsnode) | Forbids AI | 56 | 0 | 3 | 0 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 30 | 1 | 0 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 1 | 0 | 1 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 0 | 0 |
| [octanejs/octane](#octanejsoctane) | AI allowed with rules | 99 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [simonw/files-to-prompt](#simonwfiles-to-prompt) | No AI policy found | 0 | 0 | 0 | 0 |

## llvm/llvm-project

Found through @joyeecheung.

**AI policy: mentions ai.** AI is mentioned, but no clear rule was found. Read the lines below.

> LLVM AI Tool Use Policy  
> from [https://llvm.org/docs/Contributing.html line 173](https://llvm.org/docs/Contributing.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 78 | normal? (clear steps to reproduce, a crash in one known place) | [#257998 [clang] Crash on valid code: "Cannot create binary operator with two operands of differing type!" for `_Float16` arithmetic with `__real__`/`__imag__` of a complex `_Float16` rvalue (wrong code in release builds)](https://github.com/llvm/llvm-project/issues/257998) | labelled crash-on-valid, maintainers marked it crash-on-valid, has steps to reproduce, active in the last 2 weeks |
| 78 | normal? (concurrency or race condition, clear steps to reproduce) | [#257810 [X86] "Cannot emit physreg copy instruction" for volatile or atomic accesses through __ptr32](https://github.com/llvm/llvm-project/issues/257810) | labelled crash-on-valid, maintainers marked it confirmed, has steps to reproduce, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, open for 4 years) | [#56198 Front-end crash on jemalloc tests](https://github.com/llvm/llvm-project/issues/56198) | labelled llvm:crash, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 55 | normal? (a single bug with no special signs) | [#258052 Clang hangs at -O1 and above: endless SelectionDAG split/concat loop on an i8/i16 vector rotate with XOP and AVX-512](https://github.com/llvm/llvm-project/issues/258052) | issue type is Bug, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#257957 [MergeFunctions] Merging gives fast-math flags to functions without them on release/23.x](https://github.com/llvm/llvm-project/issues/257957) | issue type is Bug, active in the last 2 weeks, 3 comments |
| 55 | normal? (a single bug with no special signs) | [#257476 [LoopVectorize] Invalid IR and wrong results in LLVM 22: `vec.ind` phi placed after non-phi instructions](https://github.com/llvm/llvm-project/issues/257476) | issue type is Bug, active in the last 2 weeks, 1 comment |

Hidden: 14 have an open PR, 12 are not bug reports, 3 are assigned, 3 are claimed, 2 are closed off by labels.

## mattpocock/skills

Found through @mattpocock.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Run `claude plugin validate . --strict` after touching either manifest.  
> from [AGENTS.md line 11](https://github.com/mattpocock/skills/blob/main/AGENTS.md#L11)

> Every `SKILL.md` is either user-invoked (`disable-model-invocation: true` plus `policy.allow_implicit_invocation: false` in `agents/openai.yaml`, reachable only by the human) or model-invoked (model- or user-reachable).  
> from [AGENTS.md line 19](https://github.com/mattpocock/skills/blob/main/AGENTS.md#L19)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 65 | normal? (a single bug with no special signs) | [#966 Conflicting statements in `/to-spec`](https://github.com/mattpocock/skills/issues/966) | labelled bug, maintainers marked it ready-for-human, active in the last 2 weeks |
| 63 | easy? (described as a small change, clear steps to reproduce) | [#1662 wayfinder: charting ends at "Stop" with nothing telling the human how to continue](https://github.com/mattpocock/skills/issues/1662) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [#1644 grilling leaves subagent sources unspecified, triggering Snyk W011 for grill-me users](https://github.com/mattpocock/skills/issues/1644) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#1678 Naruto vs Sun jinwoo](https://github.com/mattpocock/skills/issues/1678) | labelled bug, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#1666 check-frontmatter accepts ---- and ---junk as the closing delimiter](https://github.com/mattpocock/skills/issues/1666) | labelled bug, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1679 pr: frontmatter doesn't follow the Agent Skills spec (`metadata.credits` is a nested map), so Copilot CLI won't load it](https://github.com/mattpocock/skills/issues/1679) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1618 triage: "Verify the claim" runs outsider PR code and reporter repro steps in the maintainer's own shell](https://github.com/mattpocock/skills/issues/1618) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 40 | hard? (needs design or discussion first) | [#1681 improve-codebase-architecture: two Mermaid classDef on one line fail to parse](https://github.com/mattpocock/skills/issues/1681) | title describes a bug, active in the last 2 weeks, 0 comments |
| 40 | normal? (a single bug with no special signs) | [#589 Update "tdd" skill description to match documented workflow](https://github.com/mattpocock/skills/issues/589) | maybe fixed, labelled bug, merged PR #761 mentions it, it may be fixed already, active in the last 2 weeks, 3 comments |

Hidden: 31 are not bug reports.

## swc-project/swc

Found through @kdy1.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/swc-project/swc/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 65 | normal? (clear steps to reproduce) | [#12454 Source maps do not account for U+2028 and U+2029 line terminators](https://github.com/swc-project/swc/issues/12454) | labelled C-bug, has steps to reproduce, a maintainer confirmed it in a comment, active in the last 6 months |
| 59 | normal? (2 earlier attempt(s) were closed) | [#12914 es/preset-env: `for ([a, b] of x)` is lowered to `for (ref of x)` with `ref` never declared (Safari/iOS <= 14 targets)](https://github.com/swc-project/swc/issues/12914) | labelled C-bug, has an error log or stack trace, active in the last 2 months, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#12950 es/minifier: moves a call past `delete globalThis.x`, breaking react-native-reanimated 4.8.0 at startup](https://github.com/swc-project/swc/issues/12950) | labelled C-bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (clear steps to reproduce, open for 4 years and 1 closed attempt(s)) | [#6515 `keepClassNames` break class decorators](https://github.com/swc-project/swc/issues/6515) | labelled C-bug, has steps to reproduce, active in the last 6 months, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#9856 [minifier] References created by `with` statements is treated as global references](https://github.com/swc-project/swc/issues/9856) | labelled C-bug, has steps to reproduce, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#9768 Unable to Override .swcrc exclude Array in Jest with @swc/jest transformer](https://github.com/swc-project/swc/issues/9768) | labelled C-bug, has steps to reproduce, 1 comment |
| 48 | normal? (clear steps to reproduce, open for 3 years) | [#7334 runtime-error while using externalHelpers and AMD module](https://github.com/swc-project/swc/issues/7334) | labelled C-bug, has steps to reproduce |
| 47 | normal? (a single bug with no special signs) | [#12344 `compress.inline` changes memory semantics for closures](https://github.com/swc-project/swc/issues/12344) | labelled C-bug, active in the last 6 months, 0 comments |
| 46 | normal? (1 earlier attempt(s) were closed) | [#12625 Wtf8Atom serde: parse() then print() drops a backslash from strings containing \\u followed by a non-hex character](https://github.com/swc-project/swc/issues/12625) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | normal? (a single bug with no special signs) | [#12949 es/minifier: `evaluate: false` still evaluates constant conditions](https://github.com/swc-project/swc/issues/12949) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 15 are not bug reports, 4 are assigned, 2 are claimed, 1 is locked.

## ggml-org/llama.cpp

Found through @ggerganov.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> AI usage disclosure: mention: YES / NO - if yes, describe how AI was used  
> from [.github/pull_request_template.md line 14](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md#L14)

> Fill in the "AI usage disclosure" field of the [PR template](.github/pull_request_template.md) truthfully.  
> from [AGENTS.md line 22](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md#L22)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (performance work, needs profiling, clear steps to reproduce) | [#36467 Eval bug: gemma4 26b + lm dio + mmdev Vulkan0 = OOM](https://github.com/ggml-org/llama.cpp/issues/36467) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 63 | hard? (security sensitive, clear steps to reproduce) | [#36447 Security Report: Unfiltered Client JSON Passthrough in `oaicompat_chat_params_parse` Allows Operator-Default Overrides (`sec-passthrough-llama-params`)](https://github.com/ggml-org/llama.cpp/issues/36447) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 58 | normal? (clear steps to reproduce) | [#36491 Eval bug: [Bug] llama-server (1.3.0): PEG/streaming tool_call parser strips the first character of string arguments on Muse-Glimmer 1.5 at ~100k+ context](https://github.com/ggml-org/llama.cpp/issues/36491) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36486 Misc. bug: Vulkan compute buffer size does not match expectation](https://github.com/ggml-org/llama.cpp/issues/36486) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36453 Misc. bug: `llama-server` router prevents Intel Arc (xe driver) GPU from runtime-suspending to D3cold when idle — card stuck at ~46 W instead of ~0–3 W](https://github.com/ggml-org/llama.cpp/issues/36453) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36434 Misc. bug: [v1.3.0] level_zero backend failed with error: UR_RESULT_ERROR_OUT_OF_DEVICE_MEMORY](https://github.com/ggml-org/llama.cpp/issues/36434) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36313 Misc. bug:](https://github.com/ggml-org/llama.cpp/issues/36313) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#36489 Eval bug: PLM aborts with flash attention: plm.cpp passes a 2D V tensor to build_attn](https://github.com/ggml-org/llama.cpp/issues/36489) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#36482 CUDA scratch allocation failures use a process-wide abort](https://github.com/ggml-org/llama.cpp/issues/36482) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#36480 Unsupported JSON Schema patterns are silently dropped](https://github.com/ggml-org/llama.cpp/issues/36480) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |

Hidden: 13 are closed off by labels, 9 are not bug reports, 6 have an open PR.

## pierrecomputer/pierre

Found through @fat, starred by @dtolnay.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> [!IMPORTANT] Pierre allows AI-assisted _code contributions_, which must be properly disclosed in the pull request.  
> from [.github/CONTRIBUTING.md line 10](https://github.com/pierrecomputer/pierre/blob/main/.github/CONTRIBUTING.md#L10)

> If you are using any kind of AI assistance while contributing to Pierre, **this must be disclosed in the pull request**, along with the extent to which AI assistance was used (e.g. docs only vs. code generation).  
> from [.github/CONTRIBUTING.md line 15](https://github.com/pierrecomputer/pierre/blob/main/.github/CONTRIBUTING.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce) | [#1461 Bug: @pierre/highlights does not highlight commands in "$(...)" in Bash](https://github.com/pierrecomputer/pierre/issues/1461) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [#1460 Bug: @pierre/highlights does not highlight expressions in Python f-strings](https://github.com/pierrecomputer/pierre/issues/1460) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 59 | normal? (clear steps to reproduce) | [#1172 Bug(tree): mobile drag&drop of files doesn't work](https://github.com/pierrecomputer/pierre/issues/1172) | labelled bug, has steps to reproduce, active in the last 2 months, 0 comments |
| 55 | normal? (clear steps to reproduce) | [#1189 Bug: Dragging a selection past the edge of an editable CodeView collapses it, then stops it growing](https://github.com/pierrecomputer/pierre/issues/1189) | labelled bug, has steps to reproduce, active in the last 6 months, 0 comments |
| 54 | normal? (clear steps to reproduce) | [#1251 Bug: useCSSClasses has no effect: token colors are always inline style attributes](https://github.com/pierrecomputer/pierre/issues/1251) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 months |
| 48 | normal? (clear steps to reproduce) | [#1458 Bug: @pierre/highlights hangs on a form feed or vertical tab in RST, AsciiDoc and Marko](https://github.com/pierrecomputer/pierre/issues/1458) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 1 comment |

Hidden: 33 are not bug reports, 1 is claimed.

## earendil-works/pi

Found through @mitsuhiko, starred by @disler.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Submitting AI-generated slop without understanding it is not.  
> from [CONTRIBUTING.md line 17](https://github.com/earendil-works/pi/blob/main/CONTRIBUTING.md#L17)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce) | [#10605 ChatGPT/OpenAI OAuth 403 issue](https://github.com/earendil-works/pi/issues/10605) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (protocol or networking internals, clear steps to reproduce) | [#10287 `getContextUsage()` massively overestimates context after retryable network error](https://github.com/earendil-works/pi/issues/10287) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#9566 context size defaults to 128k despite the real size being available](https://github.com/earendil-works/pi/issues/9566) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, 3 earlier attempt(s) were closed) | [#9129 On Windows, bash timeout kill leaves pipeline processes orphaned](https://github.com/earendil-works/pi/issues/9129) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#10844 streamProxy rewrites an accepted done message to error when the body fails afterward](https://github.com/earendil-works/pi/issues/10844) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#10022 OpenRouter compaction/summary requests drop x-session-id when cacheRetention is none](https://github.com/earendil-works/pi/issues/10022) | old claim, filed with a bug template, has steps to reproduce, other people hit it too, old claim by @holny with no PR since, ask before starting |
| 48 | normal? (clear steps to reproduce) | [#12466 openai: ChatGPT sign-in lists unsupported models and wrong context windows](https://github.com/earendil-works/pi/issues/12466) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |

Hidden: 22 are not bug reports, 6 are claimed, 3 have an open PR, 2 are assigned.

## pingdotgg/t3code

Starred by @Brooooooklyn, @kdy1, @nikomatsakis.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/pingdotgg/t3code/blob/main/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/pingdotgg/t3code/blob/main/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (concurrency or race condition, clear steps to reproduce) | [#70725 [Bug]: Codex /feedback says “this thread” but can include histories from related Codex sessions](https://github.com/pingdotgg/t3code/issues/70725) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | easy? (described as a small change, clear steps to reproduce) | [#70525 [Bug]: navbar not aligned properly from many days](https://github.com/pingdotgg/t3code/issues/70525) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 61 | normal? (clear steps to reproduce) | [#70622 [Bug]: OpenCode: the agent isn't told when its background script dies with the OpenCode server](https://github.com/pingdotgg/t3code/issues/70622) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#70777 [Bug]: T3 Connect sign-in option not shown in Settings → Environments on Linux web UI (t3@0.1.18)](https://github.com/pingdotgg/t3code/issues/70777) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (hard to reproduce, clear steps to reproduce) | [#70771 [Bug]: Desktop intermittently reports its own local environment unreachable after loopback descriptor timeouts](https://github.com/pingdotgg/t3code/issues/70771) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#70759 [Bug]: T3's instructions make Claude block itself on a subagent it plans to work alongside](https://github.com/pingdotgg/t3code/issues/70759) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#70677 [Bug]: Phone: text typed in Worktrees settings is lost when its save fails after typing for another environment](https://github.com/pingdotgg/t3code/issues/70677) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#70645 [Bug]: An approval or command still queued when its session closes is stored as open afterwards](https://github.com/pingdotgg/t3code/issues/70645) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#70640 [Bug]: OpenCode: Stop during a reconnect leaves a background subagent running that started while the stream was down](https://github.com/pingdotgg/t3code/issues/70640) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#70636 [Bug]: OpenCode: after a reconnect, one thread whose history can't be read stops every other OpenCode thread](https://github.com/pingdotgg/t3code/issues/70636) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 20 have an open PR, 2 are not bug reports.

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (a single bug with no special signs) | [#165230 `http.client` accepts control characters in header names](https://github.com/python/cpython/issues/165230) | labelled type-bug, has an error log or stack trace, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#165267 Bug: IDLE's "Recent Files" menu doesn't match the actual situation](https://github.com/python/cpython/issues/165267) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#165223 `http.cookiejar`: `Set-Cookie` with `Version=1; Max-Age=0` no longer deletes the cookie](https://github.com/python/cpython/issues/165223) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 50 | normal? (a single bug with no special signs) | [#165232 `ZipFile.repack(strict_descriptor=False)` decompresses without a memory limit](https://github.com/python/cpython/issues/165232) | labelled type-bug, active in the last 2 weeks |
| 45 | normal? (protocol or networking internals) | [#165231 Windows: socket._fallback_socketpair() hangs forever in lsock.accept() when non-blocking connect() fails asynchronously with WSAEADDRINUSE (10048)](https://github.com/python/cpython/issues/165231) | filed with a bug template, active in the last 2 weeks, 3 comments |
| 45 | normal? (a single bug with no special signs) | [#165140 Use-after-free in `itertools.accumulate()` when the binop re-enters the iterator](https://github.com/python/cpython/issues/165140) | labelled type-crash, not triaged yet (pending), active in the last 2 weeks |

Hidden: 20 have an open PR, 12 are not bug reports, 2 are claimed.

## honojs/hono

Found through @yusukebe.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> You may use AI to contribute, but it must never waste a maintainer's time or make their work unpleasant.  
> from [docs/CONTRIBUTING.md line 23](https://github.com/honojs/hono/blob/main/docs/CONTRIBUTING.md#L23)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 60 | normal? (a single bug with no special signs) | [#5799 LinearRouter accepts `/admin/:id?/*` and never matches it, so hono/quick skips the middleware](https://github.com/honojs/hono/issues/5799) | labelled bug, other people hit it too, active in the last 2 weeks, 2 comments |
| 58 | normal? (a single bug with no special signs) | [#5775 JSX: `renderToReadableStream` leaves a nested callback rejection unhandled while a sibling is pending](https://github.com/honojs/hono/issues/5775) | filed with a bug template, has an error log or stack trace, other people hit it too, active in the last 2 weeks |
| 58 | hard? (concurrency or race condition) | [#5773 JSX: `ErrorBoundary` renders the fallback for an async component from another realm and misses its rejection](https://github.com/honojs/hono/issues/5773) | filed with a bug template, has an error log or stack trace, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#5774 `hono/jsx/dom`: an inner `Suspense` stays on its fallback after an outer `Suspense` takes over](https://github.com/honojs/hono/issues/5774) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5771 `stream` and `streamSSE` leave a rejection unhandled when `onError` fails](https://github.com/honojs/hono/issues/5771) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 50 | normal? (a single bug with no special signs) | [#5682 `c.json()` in an exported generic function fails declaration emit with TS7056 since 4.13.19](https://github.com/honojs/hono/issues/5682) | filed with a bug template, other people hit it too, active in the last 2 weeks, 3 comments |
| 49 | normal? (clear steps to reproduce) | [#5712 `bodyLimit()` makes `@hono/node-server` build a full `Request` on every request, including GET](https://github.com/honojs/hono/issues/5712) | filed with a bug template, has steps to reproduce, active in the last 2 months, 1 comment |
| 46 | normal? (a single bug with no special signs) | [#5576 LinearRouter parameter parsing with colons in parameter names](https://github.com/honojs/hono/issues/5576) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | hard? (concurrency or race condition) | [#5772 `renderToString` leaves a rejecting async component unhandled after throwing](https://github.com/honojs/hono/issues/5772) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 41 | normal? (a single bug with no special signs) | [#5744 `c.get()` rejects middleware variables such as `requestId` with the JSR package `@hono/hono`](https://github.com/honojs/hono/issues/5744) | filed with a bug template, active in the last 2 months, 1 comment |

Hidden: 13 are not bug reports, 9 are claimed, 1 has an open PR.

## oxc-project/oxc

Found through @Brooooooklyn, starred by @dtolnay, @segunadebayo.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Disclose AI usage - Contributors must disclose when AI tools were used and include the model name, version, and reasoning effort level in issues and PRs to reduce maintainer fatigue.  
> from [AGENTS.md line 11](https://github.com/oxc-project/oxc/blob/main/AGENTS.md#L11)

> If the exact model or reasoning effort level is unavailable, state that rather than guessing.  
> from [AGENTS.md line 11](https://github.com/oxc-project/oxc/blob/main/AGENTS.md#L11)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce) | [#32223 `minifier`: propagate multi-use `const` string literals into `obj[K]`, `{ [K]: v }`, and `typeof x === K` to avoid V8 IC/bytecode regressions](https://github.com/oxc-project/oxc/issues/32223) | issue type is Bug, not triaged yet (triage: needs triage), has steps to reproduce, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#32605 oxfmt: Markdown ignores useTabs / .editorconfig indent_style = tab despite schema claiming "Languages: All"](https://github.com/oxc-project/oxc/issues/32605) | issue type is Bug, not triaged yet (triage: needs triage), has steps to reproduce, active in the last 2 weeks |
| 50 | normal? (a single bug with no special signs) | [#32251 react-compiler: component silently skipped when a nested function reassigns a parameter that a closure only reads](https://github.com/oxc-project/oxc/issues/32251) | issue type is Bug, not triaged yet (triage: needs triage), active in the last 2 weeks, 1 comment |

Hidden: 28 are not bug reports, 9 have an open PR.

## ghostty-org/ghostty

Found through @mitchellh, starred by @codediodeio, @davecheney.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> All AI usage in any form must be disclosed.  
> from [AI_POLICY.md line 5](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md#L5)

> I include this section to be transparent about the project's usage about AI for people who may disagree with it, and to address the misconception that this policy is anti-AI in nature.  
> from [AI_POLICY.md line 63](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md#L63)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 54 | normal? (clear steps to reproduce) | [#14837 When a FUSE mount is not responding, Ghostty becomes unusable (Linux)](https://github.com/ghostty-org/ghostty/issues/14837) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 months |
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#14412 macOS: "New Ghostty Window Here" service opens two windows when Ghostty isn't running](https://github.com/ghostty-org/ghostty/issues/14412) | old claim, filed with a bug template, has steps to reproduce, old claim with no PR since, ask before starting, active in the last 2 weeks |
| 51 | easy? (small text, docs or message change) | [#3076 Colorized macOS icon doesn't render certain colors correctly](https://github.com/ghostty-org/ghostty/issues/3076) | issue type is Bug, other people hit it too, active in the last 2 months |
| 44 | normal? (clear steps to reproduce) | [#15110 GTK: Default keybindings (Ctrl+Shift+V/C/W/T/etc.) do not work on non-Latin keyboard layouts (Russian, etc.)](https://github.com/ghostty-org/ghostty/issues/15110) | filed with a bug template, has steps to reproduce, active in the last 2 months |
| 34 | normal? (clear steps to reproduce) | [#15496 Flatpak: terminal fails to start, Flatpak.HostCommand failed: No file descriptor for handle N (flatpak 1.18.6)](https://github.com/ghostty-org/ghostty/issues/15496) | maybe fixed, filed with a bug template, has steps to reproduce, merged PR #15489 mentions it, it may be fixed already, active in the last 2 months |
| 33 | normal? (clear steps to reproduce) | [#15296 macOS: touch swipes on a touchscreen MacBook Pro are reported as clicks, not wheel events, when mouse reporting is on](https://github.com/ghostty-org/ghostty/issues/15296) | maybe fixed, filed with a bug template, has steps to reproduce, commit 40279a4 mentions it, it may be fixed on a branch already, active in the last 2 weeks |
| 33 | normal? (clear steps to reproduce, 37 comments, much history to read) | [#4504 macOS: Font rendering inconsistencies depending on monitor DPI](https://github.com/ghostty-org/ghostty/issues/4504) | maybe fixed, issue type is Bug, has steps to reproduce, merged PR #9432 mentions it, it may be fixed already, active in the last 2 weeks |

Hidden: 19 are not bug reports, 12 have an open PR, 1 is assigned, 1 is claimed.

## nodejs/node

Found through @joyeecheung, @ljharb, @robpalme.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The AI agent is not permitted to create pull requests, open issues, post comments, respond to reviews, or push commits without ongoing human oversight.  
> from [AGENTS.md line 15](https://github.com/nodejs/node/blob/main/AGENTS.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 48 | normal? (clear steps to reproduce, open for 5 years) | [#38439 Pause on uncaught exceptions stops at wrong position with ES modules](https://github.com/nodejs/node/issues/38439) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 48 | normal? (clear steps to reproduce, open for 5 years) | [#38420 worker_threads that use es modules incorrectly pause when loaded](https://github.com/nodejs/node/issues/38420) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 45 | normal? (a single bug with no special signs) | [#68749 diagnostics_channel: `using` adds 80 ns or more to each `runStores()` and `traceSync()` call](https://github.com/nodejs/node/issues/68749) | filed with a bug template, active in the last 2 weeks, 1 comment |

Hidden: 33 are closed off by labels, 2 have an open PR, 2 are not bug reports.

## DefinitelyTyped/DefinitelyTyped

Found through @ljharb.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/DefinitelyTyped/DefinitelyTyped/blob/master/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 45 | normal? (clear steps to reproduce) | [#72679 Build Error: TS6053 '@definitelytyped/dtslint/dt.json' not found (pnpm on macOS)](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/72679) | filed with a bug template, has steps to reproduce, active in the last 6 months, 1 comment |
| 37 | normal? (regression, may need bisecting) | [#73952 [openui5] Type regression: Menu$ItemSelectedEventParameters.item changed from MenuItem to IMenuItem](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/73952) | filed with a bug template, active in the last 6 months, 1 comment |
| 37 | normal? (a single bug with no special signs) | [#72801 @types/office-js: Word API - ListType appears as OneNoteApi, ListItemOrNull missing, and other list operation types incomplete for Word (with TS ^5.4.2, @types/office-js ^1.0.377)](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/72801) | filed with a bug template, active in the last 6 months, 1 comment |
| 35 | normal? (a single bug with no special signs) | [#71302 Bug: caption_entities not working as expected in Telegram Bot API](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/71302) | filed with a bug template, 1 comment |
| 32 | normal? (a single bug with no special signs) | [#75633 build error](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/75633) | title describes a bug, active in the last 6 months, 0 comments |
| 32 | normal? (a single bug with no special signs) | [#72786 An error TS2339: Property 'user' does not exist on type 'Request...'](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/72786) | title describes a bug, active in the last 6 months, 2 comments |
| 25 | normal? (a single bug with no special signs) | [#70083 Incorrect typing of the `Delimiter` interface for MarkdownIt](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/70083) | title describes a bug |
| 15 | normal? (a single bug with no special signs) | [#69139 leaflet.locatecontrol has an incorrect type in interface LocateOptions](https://github.com/DefinitelyTyped/DefinitelyTyped/issues/69139) | maybe fixed, title describes a bug, merged PR #70522 mentions it, it may be fixed already, 1 comment |

Hidden: 32 are not bug reports.

## nodejs/nodejs.org

Found through @joyeecheung, @ljharb.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 45 | easy? (small text, docs or message change) | [#9453 [Beta Docs] New Docs offline](https://github.com/nodejs/nodejs.org/issues/9453) | filed with a bug template, active in the last 2 weeks, 1 comment |

Hidden: 10 are not bug reports, 3 have an open PR, 2 are closed off by labels.

## AtsushiSakai/PythonRobotics

Found through @AtsushiSakai.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 41 | normal? (a single bug with no special signs) | [#1534 bet](https://github.com/AtsushiSakai/PythonRobotics/issues/1534) | filed with a bug template, active in the last 2 months, 0 comments |

Hidden: 14 are not bug reports, 5 have an open PR.

## microsoft/TypeScript

Found through @andrewbranch.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Use of AI tools to assist you in writing a PR doesn't need disclosure, though you may if you feel that's helpful.  
> from [CONTRIBUTING.md line 22](https://github.com/microsoft/TypeScript/blob/main/CONTRIBUTING.md#L22)

No open bug looks ready to pick up.

Hidden: 21 are in a project that takes no outside pull requests, 14 have an open PR, 4 are not bug reports, 1 is claimed.

## curl/curl

Found through @bagder.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> We can accept code written with the help of AI into the project, but the code must still follow coding standards, be written clearly, be documented, feature test cases and adhere to all the normal requirements we have.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

> If you asked an AI tool to find problems in curl, you must make sure to reveal this fact in your report.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

No open bug looks ready to pick up.

Hidden: 16 are not bug reports, 4 have an open PR.

## octanejs/octane

Found through @trueadm, starred by @tannerlinsley.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Agent-written changes are welcome, with one rule: tick the provenance box in the pull request template whenever an agent produced the diff, no matter which account pushes it.  
> from [CONTRIBUTING.md line 308](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L308)

> An agent commits under a human's credentials, so the author field cannot show this and the box is the only signal that separates the two.  
> from [CONTRIBUTING.md line 316](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L316)

No open bug looks ready to pick up.

Hidden: 12 are not bug reports.

## kody-hq/kody

Found through @kentcdodds, @tannerlinsley.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/kody-hq/kody/blob/main/AGENTS.md)

No open bug looks ready to pick up.

Hidden: 15 are not bug reports.

## simonw/files-to-prompt

Found through @simonw, starred by @disler.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 3 have an open PR, 2 are not bug reports.
