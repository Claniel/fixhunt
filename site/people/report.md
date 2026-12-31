# fixhunt report

Generated 2026-12-31 by fixhunt 0.2.0 for the people preset. 125 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 83 | 0 | 22 | 0 |
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 3 | 7 | 0 |
| [swc-project/swc](#swc-projectswc) | Has agent instructions | 5 | 0 | 17 | 1 |
| [pierrecomputer/pierre](#pierrecomputerpierre) | AI disclosure required | 16 | 0 | 6 | 0 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 71 | 0 | 7 | 0 |
| [pingdotgg/t3code](#pingdotggt3code) | Has agent instructions | 32 | 1 | 6 | 1 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 1 | 13 | 2 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 91 | 0 | 4 | 0 |
| [oxc-project/oxc](#oxc-projectoxc) | AI disclosure required | 85 | 0 | 3 | 0 |
| [python/cpython](#pythoncpython) | Has agent instructions | 80 | 0 | 4 | 3 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 34 | 1 | 6 | 0 |
| [nodejs/node](#nodejsnode) | Forbids AI | 54 | 0 | 6 | 2 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 1 | 0 | 1 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 0 | 0 |
| [octanejs/octane](#octanejsoctane) | AI allowed with rules | 89 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 29 | 0 | 0 | 0 |
| [simonw/files-to-prompt](#simonwfiles-to-prompt) | No AI policy found | 0 | 0 | 0 | 0 |

## llvm/llvm-project

Found through @joyeecheung.

**AI policy: mentions ai.** AI is mentioned, but no clear rule was found. Read the lines below.

> LLVM AI Tool Use Policy  
> from [https://llvm.org/docs/Contributing.html line 173](https://llvm.org/docs/Contributing.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 78 | normal? (concurrency or race condition, clear steps to reproduce) | [#257810 [X86] "Cannot emit physreg copy instruction" for volatile or atomic accesses through __ptr32](https://github.com/llvm/llvm-project/issues/257810) | labelled crash-on-valid, maintainers marked it crash-on-valid, has steps to reproduce, active in the last 2 weeks |
| 78 | normal? (clear steps to reproduce, a crash in one known place) | [#257785 Crash at -O2 and above: "Cannot select: v4i32 = X86ISD::CVTP2SI" for `(int)__builtin_rintf16(x)` in a loop with avx512fp16 but without avx512vl](https://github.com/llvm/llvm-project/issues/257785) | labelled crash-on-valid, maintainers marked it crash-on-valid, has steps to reproduce, active in the last 2 weeks |
| 78 | normal? (clear steps to reproduce, a crash in one known place) | [#248285 [LV] Crash at -Os: Assertion `LastActiveLane->getParent() == Plan.getMiddleBlock() && match(LoopRegion->getExitingBasicBlock()->getTerminator(), m_BranchOnCount()) && "expected LastActiveLane only after the last vector iteration"' failed](https://github.com/llvm/llvm-project/issues/248285) | labelled crash-on-valid, maintainers marked it confirmed, has steps to reproduce, active in the last 2 weeks |
| 70 | normal? (a single bug with no special signs) | [#257388 [clang] Rejects valid C at every optimization level since #219045: `musttail` return whose call has a compound literal argument ("tail call requires that ... any temporaries created by the expression are trivially destructible")](https://github.com/llvm/llvm-project/issues/257388) | labelled regression:24, maintainers marked it rejects-valid, active in the last 2 weeks, 3 comments |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257811 [clang] Crash: "Unexpected TreeTransform for BTFTagAttributedType" for `sizeof` or `typeof` of a dereferenced cast to a pointer to VLA with `btf_type_tag`](https://github.com/llvm/llvm-project/issues/257811) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257800 [X86] Crash with "Cannot BITCAST between types of different sizes!" for a `_Bool` in-out operand with the AVX-512 mask constraint `"+Yk"`](https://github.com/llvm/llvm-project/issues/257800) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257792 [mlir] Crash in SpMMBufferSizeOp lowering with "unsupported type" when running `--gpu-lower-to-xevm-pipeline`](https://github.com/llvm/llvm-project/issues/257792) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257791 [mlir] Crash in AxisInfoAnalysis::join with assertion failure when running `--linalg-specialize-generic-ops --test-xegpu-coalesce-gather-scatter`](https://github.com/llvm/llvm-project/issues/257791) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257790 [mlir] Crash in xegpu contiguity analysis on INT64_MIN in arith.constant when running `--test-xegpu-coalesce-gather-scatter`](https://github.com/llvm/llvm-project/issues/257790) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257771 [mlir] Crash in getMmaSyncVectorOperandType (VectorType::get) when running --convert-vector-to-nvgpu](https://github.com/llvm/llvm-project/issues/257771) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |

Hidden: 9 are not bug reports, 8 have an open PR, 1 is closed off by labels.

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
| 55 | normal? (a single bug with no special signs) | [#1678 Naruto vs Sun jinwoo](https://github.com/mattpocock/skills/issues/1678) | labelled bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#1666 check-frontmatter accepts ---- and ---junk as the closing delimiter](https://github.com/mattpocock/skills/issues/1666) | labelled bug, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1679 pr: frontmatter doesn't follow the Agent Skills spec (`metadata.credits` is a nested map), so Copilot CLI won't load it](https://github.com/mattpocock/skills/issues/1679) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1618 triage: "Verify the claim" runs outsider PR code and reporter repro steps in the maintainer's own shell](https://github.com/mattpocock/skills/issues/1618) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 40 | easy? (small text, docs or message change, described as a small change) | [#1676 code-review docs call sub-agent recursion a 'known open bug'; #573 was closed as not planned and is out of scope](https://github.com/mattpocock/skills/issues/1676) | title describes a bug, active in the last 2 weeks, 0 comments |
| 40 | easy? (small text, docs or message change, described as a small change) | [#1673 ask-matt docs say the router answers from its own summaries and the bug is not fixed; SKILL.md now requires reading the skill (v1.3.2)](https://github.com/mattpocock/skills/issues/1673) | title describes a bug, active in the last 2 weeks, 0 comments |
| 40 | normal? (a single bug with no special signs) | [#589 Update "tdd" skill description to match documented workflow](https://github.com/mattpocock/skills/issues/589) | maybe fixed, labelled bug, merged PR #761 mentions it, it may be fixed already, active in the last 2 weeks, 3 comments |

Hidden: 30 are not bug reports.

## swc-project/swc

Found through @kdy1.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/swc-project/swc/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 65 | normal? (clear steps to reproduce) | [#12454 Source maps do not account for U+2028 and U+2029 line terminators](https://github.com/swc-project/swc/issues/12454) | labelled C-bug, has steps to reproduce, a maintainer confirmed it in a comment, active in the last 6 months |
| 59 | normal? (1 earlier attempt(s) were closed) | [#12914 es/preset-env: `for ([a, b] of x)` is lowered to `for (ref of x)` with `ref` never declared (Safari/iOS <= 14 targets)](https://github.com/swc-project/swc/issues/12914) | labelled C-bug, has an error log or stack trace, active in the last 2 months, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#12950 es/minifier: moves a call past `delete globalThis.x`, breaking react-native-reanimated 4.8.0 at startup](https://github.com/swc-project/swc/issues/12950) | labelled C-bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (clear steps to reproduce, open for 4 years and 1 closed attempt(s)) | [#6515 `keepClassNames` break class decorators](https://github.com/swc-project/swc/issues/6515) | labelled C-bug, has steps to reproduce, active in the last 6 months, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#9856 [minifier] References created by `with` statements is treated as global references](https://github.com/swc-project/swc/issues/9856) | labelled C-bug, has steps to reproduce, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#9768 Unable to Override .swcrc exclude Array in Jest with @swc/jest transformer](https://github.com/swc-project/swc/issues/9768) | labelled C-bug, has steps to reproduce, 1 comment |
| 48 | normal? (clear steps to reproduce, open for 3 years) | [#7334 runtime-error while using externalHelpers and AMD module](https://github.com/swc-project/swc/issues/7334) | labelled C-bug, has steps to reproduce |
| 47 | normal? (a single bug with no special signs) | [#12344 `compress.inline` changes memory semantics for closures](https://github.com/swc-project/swc/issues/12344) | labelled C-bug, active in the last 6 months, 0 comments |
| 46 | normal? (1 earlier attempt(s) were closed) | [#12625 Wtf8Atom serde: parse() then print() drops a backslash from strings containing \\u followed by a non-hex character](https://github.com/swc-project/swc/issues/12625) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | normal? (a single bug with no special signs) | [#12949 es/minifier: `evaluate: false` still evaluates constant conditions](https://github.com/swc-project/swc/issues/12949) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 15 are not bug reports, 4 are assigned, 2 are claimed, 1 is locked.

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
| 63 | easy? (described as a small change, clear steps to reproduce) | [#70036 [Bug]: Android UI subagent overlap](https://github.com/pingdotgg/t3code/issues/70036) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#70037 [Bug]: Archived projects still trigger repository reads and errors in the all-projects PR inbox](https://github.com/pingdotgg/t3code/issues/70037) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#69997 [Bug]: iOS thread rows hard-clip earlier provider icons vertically in the provider stack](https://github.com/pingdotgg/t3code/issues/69997) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#69980 OpenCode provider shows ready and authenticated when its API key is rejected](https://github.com/pingdotgg/t3code/issues/69980) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#69979 MCP apps in popped-out thread windows never connect and show "needs a newer T3 Code server"](https://github.com/pingdotgg/t3code/issues/69979) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#69912 [Bug]: Dragging a thread around groups springs back: can't leave the last group, can't go above or between groups](https://github.com/pingdotgg/t3code/issues/69912) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | hard? (concurrency or race condition, clear steps to reproduce) | [#66345 [Bug]: Clearing the sidebar search no longer brings the thread list back](https://github.com/pingdotgg/t3code/issues/66345) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 45 | normal? (a single bug with no special signs) | [#70006 [Bug]: Windows: Codex update keeps selecting an outdated executable after npm upgrade](https://github.com/pingdotgg/t3code/issues/70006) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 30 have an open PR, 2 are claimed.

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

Hidden: 13 are not bug reports, 9 are claimed, 2 have an open PR.

## ggml-org/llama.cpp

Found through @ggerganov.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> AI usage disclosure: mention: YES / NO - if yes, describe how AI was used  
> from [.github/pull_request_template.md line 14](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md#L14)

> Fill in the "AI usage disclosure" field of the [PR template](.github/pull_request_template.md) truthfully.  
> from [AGENTS.md line 22](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md#L22)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce) | [#36390 ggml : unclamped lower bound and missing quant_weights guard in make_qp_quants](https://github.com/ggml-org/llama.cpp/issues/36390) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36376 GPT-OSS midnight prompt-cache problem](https://github.com/ggml-org/llama.cpp/issues/36376) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#34796 Eval bug: HIP Flash Attention output changes when a fully masked V row is negative on gfx1103](https://github.com/ggml-org/llama.cpp/issues/34796) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 48 | normal? (clear steps to reproduce) | [#36374 Eval bug: ggml-openvino: Qwen4-35B-A3B (qwen4exp) fails on Intel Arc 140T (Windows) — 20.48 GB allocation error; with HOST_GET_ROWS hits -inf f16 constant](https://github.com/ggml-org/llama.cpp/issues/36374) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 15 have an open PR, 12 are closed off by labels, 7 are not bug reports, 1 is assigned, 1 is claimed.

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

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 55 | hard? (protocol or networking internals, 1 earlier attempt(s) were closed) | [#165139 Use-after-free in `IncrementalNewlineDecoder.getstate()` when a decoder callback calls `TextIOWrapper.reconfigure()`](https://github.com/python/cpython/issues/165139) | labelled type-crash, active in the last 2 weeks, 1 comment |
| 55 | normal? (1 earlier attempt(s) were closed) | [#163183 `itertools.groupby`: NULL-pointer dereference (`Py_INCREF(NULL)`) in `groupby_next()` when `__eq__` re-entrantly advances `_grouper`](https://github.com/python/cpython/issues/163183) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 55 | hard? (open for 3 years and 1 closed attempt(s)) | [#106144 Defects when parsing email headers aren't raised or propagated to the email object](https://github.com/python/cpython/issues/106144) | labelled type-bug, active in the last 2 weeks, 2 comments |
| 55 | normal? (open for 16 years) | [#54317 ExpatError not property wrapped](https://github.com/python/cpython/issues/54317) | labelled type-bug, other people hit it too, active in the last 2 weeks |
| 50 | hard? (open for 16 years and 1 closed attempt(s)) | [#52203 TextIOWrapper keeps bytes buffered separately from BufferedIO which can result in unexpected ordering](https://github.com/python/cpython/issues/52203) | labelled type-bug, active in the last 2 weeks |
| 48 | normal? (1 earlier attempt(s) were closed) | [#124496 Alias that is generic over a ParamSpec is not hashable when using a list as parameters_expression](https://github.com/python/cpython/issues/124496) | maybe fixed, labelled type-bug, has an error log or stack trace, merged PR #124512 mentions it, it may be fixed already, active in the last 2 weeks |
| 20 | normal? (a single bug with no special signs) | [#165141 Use-after-free in `BaseException.__str__`/`__repr__` (and `KeyError`/`SyntaxError`) when `args[0]` is reassigned during formatting](https://github.com/python/cpython/issues/165141) | maybe fixed, labelled type-crash, not triaged yet (pending), a maintainer comment says it may be fixed or a duplicate, active in the last 2 weeks |

Hidden: 19 have an open PR, 13 are not bug reports, 1 is claimed.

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
| 53 | normal? (a single bug with no special signs) | [#68738 Windows: deeply nested code overflows the stack since v26.13.0 (PGO)](https://github.com/nodejs/node/issues/68738) | filed with a bug template, has an error log or stack trace, active in the last 2 weeks, 0 comments |
| 53 | normal? (regression, may need bisecting, clear steps to reproduce) | [#67163 child_process: spawns take ~60 ms longer when the Node process was started via a shebang (macOS, v26.13.0 regression)](https://github.com/nodejs/node/issues/67163) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 50 | hard? (concurrency or race condition) | [#67467 SIGILL on a valid instruction in Wasm code called from a worker thread (v26.6.0, macOS arm64)](https://github.com/nodejs/node/issues/67467) | filed with a bug template, other people hit it too, active in the last 2 weeks, 2 comments |
| 48 | normal? (clear steps to reproduce, 3 earlier attempt(s) were closed) | [#65646 child_process: parent disconnect() suppresses 'close' after exit on v22, v24, and v26](https://github.com/nodejs/node/issues/65646) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 45 | normal? (a crash in one known place) | [#68733 Backport V8 cb6f369b: second ESM import of a throwing CJS module succeeds with undefined and crashes the process](https://github.com/nodejs/node/issues/68733) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#68732 FinalizationRegistry callbacks stop for the whole process on 22 and 24 (fixed in V8, needs a backport)](https://github.com/nodejs/node/issues/68732) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 40 | hard? (security sensitive, hard to reproduce) | [#66845 Intermittent crash on out/doc/llms.txt target on RISC-V](https://github.com/nodejs/node/issues/66845) | title describes a bug, other people hit it too, active in the last 2 weeks |
| 40 | normal? (1 earlier attempt(s) were closed) | [#66366 v24.x: wasm `jit_page_->allocations_.erase(addr) == 1` CHECK, fixed upstream in V8 9b8ca54d5a](https://github.com/nodejs/node/issues/66366) | old claim, filed with a bug template, old claim by @ThatKJ with no PR since, ask before starting, active in the last 2 weeks |

Hidden: 5 are closed off by labels, 3 are not bug reports, 2 are claimed, 2 have an open PR.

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

Hidden: 32 are in a project that takes no outside pull requests, 4 have an open PR, 3 are not bug reports, 1 is claimed.

## curl/curl

Found through @bagder.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> We can accept code written with the help of AI into the project, but the code must still follow coding standards, be written clearly, be documented, feature test cases and adhere to all the normal requirements we have.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

> If you asked an AI tool to find problems in curl, you must make sure to reveal this fact in your report.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

No open bug looks ready to pick up.

Hidden: 17 are not bug reports, 6 have an open PR.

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

## nodejs/nodejs.org

Found through @joyeecheung, @ljharb.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 11 are not bug reports, 3 have an open PR, 2 are closed off by labels, 1 is claimed.

## simonw/files-to-prompt

Found through @simonw, starred by @disler.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 3 have an open PR, 2 are not bug reports.
