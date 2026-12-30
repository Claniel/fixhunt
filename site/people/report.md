# fixhunt report

Generated 2026-12-30 by fixhunt 0.2.0 for the people preset. 123 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 80 | 0 | 7 | 0 |
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 1 | 5 | 1 |
| [swc-project/swc](#swc-projectswc) | Has agent instructions | 5 | 0 | 16 | 1 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 90 | 0 | 12 | 1 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 71 | 0 | 7 | 0 |
| [python/cpython](#pythoncpython) | Has agent instructions | 83 | 0 | 7 | 4 |
| [pingdotgg/t3code](#pingdotggt3code) | Has agent instructions | 54 | 0 | 13 | 0 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 1 | 14 | 2 |
| [pierrecomputer/pierre](#pierrecomputerpierre) | AI disclosure required | 16 | 0 | 3 | 0 |
| [nodejs/node](#nodejsnode) | Forbids AI | 53 | 0 | 2 | 3 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 34 | 1 | 6 | 0 |
| [statelyai/xstate](#statelyaixstate) | Has agent instructions | 30 | 0 | 7 | 0 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 1 | 0 | 1 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 0 | 0 |
| [octanejs/octane](#octanejsoctane) | AI allowed with rules | 86 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 27 | 0 | 0 | 0 |
| [simonw/files-to-prompt](#simonwfiles-to-prompt) | No AI policy found | 0 | 0 | 0 | 0 |

## llvm/llvm-project

Found through @joyeecheung.

**AI policy: mentions ai.** AI is mentioned, but no clear rule was found. Read the lines below.

> LLVM AI Tool Use Policy  
> from [https://llvm.org/docs/Contributing.html line 173](https://llvm.org/docs/Contributing.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 78 | normal? (clear steps to reproduce) | [#257474 [fuzzer-found][mlir] Buffer deallocation fails when function and block memref arguments share region](https://github.com/llvm/llvm-project/issues/257474) | labelled crash-on-valid, maintainers marked it crash-on-valid, has steps to reproduce, active in the last 2 weeks |
| 78 | normal? (clear steps to reproduce) | [#257470 [fuzzer-found][mlir] Ownership-based buffer deallocation asserts for conditional branch with same target and distinct operands](https://github.com/llvm/llvm-project/issues/257470) | labelled crash-on-valid, maintainers marked it crash-on-valid, has steps to reproduce, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257518 [FunctionAttrs] Crash when analyzing a GEP with a 128-bit offset](https://github.com/llvm/llvm-project/issues/257518) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 55 | normal? (regression, may need bisecting) | [#257517 [clang] Wrong code at -O1 and above: an `unsigned _BitInt(1)` read from memory with set padding bits converts to 254 and `x == 0` gives 255 (loaded as `bool` with `!range [0, 2)`); regression in clang 21](https://github.com/llvm/llvm-project/issues/257517) | issue type is Bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#257476 [LoopVectorize] Invalid IR and wrong results in LLVM 22: `vec.ind` phi placed after non-phi instructions](https://github.com/llvm/llvm-project/issues/257476) | issue type is Bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#257466 [X86][APX][Disassembler] llvm-objdump ignores EVEX.pp=11 (0xF2) on opcode 0x40..0x4F and decodes #UD SETcc+NF as CFCMOVcc](https://github.com/llvm/llvm-project/issues/257466) | issue type is Bug, active in the last 2 weeks, 2 comments |
| 45 | normal? (a single bug with no special signs) | [#257523 [clang] Wrong code at every optimization level: `#embed` data that continues from a struct member into a flexible array member restarts at the first embedded byte (static initializer)](https://github.com/llvm/llvm-project/issues/257523) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 19 are not bug reports, 6 are claimed, 5 have an open PR, 2 are closed off by labels, 1 is assigned.

## mattpocock/skills

Found through @mattpocock.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Run `claude plugin validate . --strict` after touching either manifest.  
> from [AGENTS.md line 11](https://github.com/mattpocock/skills/blob/main/AGENTS.md#L11)

> Every `SKILL.md` is either user-invoked (`disable-model-invocation: true` plus `policy.allow_implicit_invocation: false` in `agents/openai.yaml`, reachable only by the human) or model-invoked (model- or user-reachable).  
> from [AGENTS.md line 19](https://github.com/mattpocock/skills/blob/main/AGENTS.md#L19)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 66 | hard? (needs design or discussion first) | [#1394 improve-codebase-architecture: Mermaid node labels with \| or () fail to parse](https://github.com/mattpocock/skills/issues/1394) | labelled bug, maintainers marked it ready-for-agent, active in the last 2 months, 3 comments |
| 65 | normal? (a single bug with no special signs) | [#966 Conflicting statements in `/to-spec`](https://github.com/mattpocock/skills/issues/966) | labelled bug, maintainers marked it ready-for-human, active in the last 2 weeks |
| 63 | easy? (described as a small change, clear steps to reproduce) | [#1662 wayfinder: charting ends at "Stop" with nothing telling the human how to continue](https://github.com/mattpocock/skills/issues/1662) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [#1644 grilling leaves subagent sources unspecified, triggering Snyk W011 for grill-me users](https://github.com/mattpocock/skills/issues/1644) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1618 triage: "Verify the claim" runs outsider PR code and reporter repro steps in the maintainer's own shell](https://github.com/mattpocock/skills/issues/1618) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 48 | normal? (clear steps to reproduce) | [#1592 diagnosing-bugs: a green local loop on a bug reported from a deployed copy is read as 'no bug' instead of an environment difference](https://github.com/mattpocock/skills/issues/1592) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 40 | normal? (a single bug with no special signs) | [#589 Update "tdd" skill description to match documented workflow](https://github.com/mattpocock/skills/issues/589) | maybe fixed, labelled bug, merged PR #761 mentions it, it may be fixed already, active in the last 2 weeks, 3 comments |

Hidden: 33 are not bug reports.

## swc-project/swc

Found through @kdy1.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/swc-project/swc/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 65 | normal? (clear steps to reproduce) | [#12454 Source maps do not account for U+2028 and U+2029 line terminators](https://github.com/swc-project/swc/issues/12454) | labelled C-bug, has steps to reproduce, a maintainer confirmed it in a comment, active in the last 6 months |
| 59 | normal? (1 earlier attempt(s) were closed) | [#12914 es/preset-env: `for ([a, b] of x)` is lowered to `for (ref of x)` with `ref` never declared (Safari/iOS <= 14 targets)](https://github.com/swc-project/swc/issues/12914) | labelled C-bug, has an error log or stack trace, active in the last 2 months, 0 comments |
| 55 | normal? (clear steps to reproduce, open for 4 years and 1 closed attempt(s)) | [#6515 `keepClassNames` break class decorators](https://github.com/swc-project/swc/issues/6515) | labelled C-bug, has steps to reproduce, active in the last 6 months, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#9856 [minifier] References created by `with` statements is treated as global references](https://github.com/swc-project/swc/issues/9856) | labelled C-bug, has steps to reproduce, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#9768 Unable to Override .swcrc exclude Array in Jest with @swc/jest transformer](https://github.com/swc-project/swc/issues/9768) | labelled C-bug, has steps to reproduce, 1 comment |
| 48 | normal? (clear steps to reproduce, open for 3 years) | [#7334 runtime-error while using externalHelpers and AMD module](https://github.com/swc-project/swc/issues/7334) | labelled C-bug, has steps to reproduce |
| 47 | normal? (a single bug with no special signs) | [#12344 `compress.inline` changes memory semantics for closures](https://github.com/swc-project/swc/issues/12344) | labelled C-bug, active in the last 6 months, 0 comments |
| 46 | normal? (1 earlier attempt(s) were closed) | [#12625 Wtf8Atom serde: parse() then print() drops a backslash from strings containing \\u followed by a non-hex character](https://github.com/swc-project/swc/issues/12625) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | normal? (a single bug with no special signs) | [#12949 es/minifier: `evaluate: false` still evaluates constant conditions](https://github.com/swc-project/swc/issues/12949) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (1 earlier attempt(s) were closed) | [#12555 Default config parses .mts/.cts as ES, not TypeScript](https://github.com/swc-project/swc/issues/12555) | filed with a bug template, has an error log or stack trace, active in the last 6 months, 0 comments |

Hidden: 16 are not bug reports, 4 are assigned, 2 are claimed, 1 is locked.

## ggml-org/llama.cpp

Found through @ggerganov.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> AI usage disclosure: mention: YES / NO - if yes, describe how AI was used  
> from [.github/pull_request_template.md line 14](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md#L14)

> Fill in the "AI usage disclosure" field of the [PR template](.github/pull_request_template.md) truthfully.  
> from [AGENTS.md line 22](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md#L22)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce) | [#36250 Eval bug: Vulkan GGML_ASSERT(src0->ne[3] == p.channels) on Qwen4-35B-A3B](https://github.com/ggml-org/llama.cpp/issues/36250) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 61 | normal? (clear steps to reproduce) | [#36271 CI : server-metal fails test_systemone_audio_then_text_no_realloc[lfm2-d1-omni] with an unexpected graph reallocation since #35273](https://github.com/ggml-org/llama.cpp/issues/36271) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36295 Misc. bug: Server doesn't detect manually downloaded dspark draft model](https://github.com/ggml-org/llama.cpp/issues/36295) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36266 Misc. bug: Did my antivirus flag this by mistake?](https://github.com/ggml-org/llama.cpp/issues/36266) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36246 Misc. bug: Vulkan GPU hang on Intel Arrow Lake-P (i915) during 16k prompt processing with llama-bench](https://github.com/ggml-org/llama.cpp/issues/36246) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | hard? (security sensitive, clear steps to reproduce) | [#36145 Misc. bug: Kaspersky flags llama-server.exe as PDM:Exploit.Win32.Generic.nblk (False Positive)](https://github.com/ggml-org/llama.cpp/issues/36145) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (performance work, needs profiling, clear steps to reproduce) | [#35311 Eval bug: MUSA: host warp_size 128 vs device 32 — garbage output, 3.3x slow decode and MMVQ launch failures on MTT S4000 / mp_22](https://github.com/ggml-org/llama.cpp/issues/35311) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#34687 Misc. bug: CUDA PAD_REFLECT_1D aborts when ne[2] or ne[3] exceeds 65535](https://github.com/ggml-org/llama.cpp/issues/34687) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#33751 Misc. bug: Qwen4-35B-A3B: greedy output depends on prompt batch split (-ub / chat checkpoint split), so /v1/chat/completions differs from /completion; identical with --skip-chat-parsing [update: not the chat parser]](https://github.com/ggml-org/llama.cpp/issues/33751) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#32475 Eval bug: --spec-type draft-mtp + --split-mode tensor still freezes generation on b12441 (Qwen3.8-27B, 2x RTX 5060 Ti, Windows); LLAMA_GRAPH_REUSE_DISABLE=1 does not prevent it](https://github.com/ggml-org/llama.cpp/issues/32475) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |

Hidden: 12 are closed off by labels, 7 have an open PR, 5 are not bug reports, 3 are claimed.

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

Hidden: 21 are not bug reports, 7 are claimed, 3 have an open PR, 2 are assigned.

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#165089 Possible out-of-range line lookup during faulthandler traceback dump on 3.14.10](https://github.com/python/cpython/issues/165089) | labelled type-crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (open for 4 years) | [#93542 Can't use XMLRPC errors with multiprocessing and pickle](https://github.com/python/cpython/issues/93542) | labelled type-bug, has an error log or stack trace, active in the last 2 weeks, 2 comments |
| 60 | hard? (concurrency or race condition, regression, may need bisecting) | [#165043 (Possible regression) signal handlers using Popen.poll(), terminate() or send_signal() can deadlock](https://github.com/python/cpython/issues/165043) | labelled type-bug, other people hit it too, active in the last 2 weeks, 2 comments |
| 55 | normal? (a single bug with no special signs) | [#165097 Wrong hashes from the HACL* implementations of MD5, SHA-3 and BLAKE2 on AIX](https://github.com/python/cpython/issues/165097) | labelled type-bug, active in the last 2 weeks, 0 comments |
| 55 | hard? (concurrency or race condition) | [#164806 Store the dispatching flag in thread-local storage instead of on Tkapp](https://github.com/python/cpython/issues/164806) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#164740 Use after free and seg fault in functools.lru_cache from plain Python code](https://github.com/python/cpython/issues/164740) | labelled type-crash, active in the last 2 weeks, 1 comment |
| 55 | hard? (security sensitive, 1 earlier attempt(s) were closed) | [#148493 PyMemoryView_FromBuffer discards owner reference from Py_buffer](https://github.com/python/cpython/issues/148493) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 50 | normal? (a single bug with no special signs) | [#165012 Python 3.15.3 x64 installer fails in Windows Sandbox: PythonBA.dll, 0xC0E90002](https://github.com/python/cpython/issues/165012) | labelled type-bug, not triaged yet (pending), other people hit it too, active in the last 2 weeks |
| 50 | normal? (open for 14 years) | [#58992 pkgutil.walk_packages returns extra modules](https://github.com/python/cpython/issues/58992) | labelled type-bug, active in the last 2 weeks |
| 35 | hard? (protocol or networking internals, open for 7 years and 1 closed attempt(s)) | [#80192 ssl - tls verify on Windows fails](https://github.com/python/cpython/issues/80192) | title describes a bug, active in the last 2 weeks |

Hidden: 15 are not bug reports, 13 have an open PR, 1 is assigned.

## pingdotgg/t3code

Starred by @Brooooooklyn, @kdy1, @nikomatsakis.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/pingdotgg/t3code/blob/main/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/pingdotgg/t3code/blob/main/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 61 | normal? (clear steps to reproduce) | [#69199 [Bug]: Windows desktop keeps updates off if it starts before the installer finishes extracting the registry reader](https://github.com/pingdotgg/t3code/issues/69199) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#69300 [Bug]: A variable in a pasted code block becomes a skill chip and loads that skill](https://github.com/pingdotgg/t3code/issues/69300) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#69294 [Bug]: A scheduled check with no reply hides an unseen failure of the check before it](https://github.com/pingdotgg/t3code/issues/69294) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#69293 [Bug]: Settings search finds "Delete old tool calls", but Labs doesn't show it when one machine is on an older version](https://github.com/pingdotgg/t3code/issues/69293) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce, a crash in one known place) | [#69290 macOS desktop window repeatedly crashes and reloads in Chromium accessibility code (MayHaveHTMLLabel, "Unclean document" check)](https://github.com/pingdotgg/t3code/issues/69290) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#69289 [Bug]: macOS SSH remote: Go, Node.js and C get EHOSTUNREACH in T3’s terminal while curl and nc work](https://github.com/pingdotgg/t3code/issues/69289) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#69283 [Bug]: A thread that moved twice is listed twice once the machine in between is switched off](https://github.com/pingdotgg/t3code/issues/69283) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#69280 [Bug]: Stop right after sending to OpenCode can leave the thread unable to take another message](https://github.com/pingdotgg/t3code/issues/69280) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#69258 [Bug]: Dropping a large thread from an unlinked environment fails with no guidance on referencing the same thread](https://github.com/pingdotgg/t3code/issues/69258) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#69208 [Bug]: iOS: VoiceOver gets stuck on the answer options in the question card and doesn't scroll to the next question](https://github.com/pingdotgg/t3code/issues/69208) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 25 have an open PR, 1 is closed off by labels, 1 is claimed.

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

Hidden: 12 are not bug reports, 10 are claimed, 1 has an open PR.

## pierrecomputer/pierre

Found through @fat, starred by @dtolnay.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> [!IMPORTANT] Pierre allows AI-assisted _code contributions_, which must be properly disclosed in the pull request.  
> from [.github/CONTRIBUTING.md line 10](https://github.com/pierrecomputer/pierre/blob/main/.github/CONTRIBUTING.md#L10)

> If you are using any kind of AI assistance while contributing to Pierre, **this must be disclosed in the pull request**, along with the extent to which AI assistance was used (e.g. docs only vs. code generation).  
> from [.github/CONTRIBUTING.md line 15](https://github.com/pierrecomputer/pierre/blob/main/.github/CONTRIBUTING.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 59 | normal? (clear steps to reproduce) | [#1172 Bug(tree): mobile drag&drop of files doesn't work](https://github.com/pierrecomputer/pierre/issues/1172) | labelled bug, has steps to reproduce, active in the last 2 months, 0 comments |
| 55 | normal? (clear steps to reproduce) | [#1189 Bug: Dragging a selection past the edge of an editable CodeView collapses it, then stops it growing](https://github.com/pierrecomputer/pierre/issues/1189) | labelled bug, has steps to reproduce, active in the last 6 months, 0 comments |
| 54 | normal? (clear steps to reproduce) | [#1251 Bug: useCSSClasses has no effect: token colors are always inline style attributes](https://github.com/pierrecomputer/pierre/issues/1251) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 months |

Hidden: 35 are not bug reports, 1 is claimed.

## nodejs/node

Found through @joyeecheung, @ljharb, @robpalme.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The AI agent is not permitted to create pull requests, open issues, post comments, respond to reviews, or push commits without ongoing human oversight.  
> from [AGENTS.md line 15](https://github.com/nodejs/node/blob/main/AGENTS.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce) | [#67259 Error thrown when loading .js files from a UNC path when no package.json can be found](https://github.com/nodejs/node/issues/67259) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 50 | hard? (concurrency or race condition) | [#67467 SIGILL on a valid instruction in Wasm code called from a worker thread (v26.6.0, macOS arm64)](https://github.com/nodejs/node/issues/67467) | filed with a bug template, other people hit it too, active in the last 2 weeks, 2 comments |
| 40 | normal? (a single bug with no special signs) | [#68716 Maglev: loop returns a wrong result in Node 26.11.1](https://github.com/nodejs/node/issues/68716) | title describes a bug, active in the last 2 weeks, 0 comments |
| 40 | hard? (security sensitive, hard to reproduce) | [#66845 Intermittent crash on out/doc/llms.txt target on RISC-V](https://github.com/nodejs/node/issues/66845) | title describes a bug, other people hit it too, active in the last 2 weeks |
| 5 | hard? (open for 7 years and 2 closed attempt(s)) | [#30985 `in` operator not working correctly when using Proxy as VM context](https://github.com/nodejs/node/issues/30985) | maybe fixed, title describes a bug, a maintainer comment says it may be fixed or a duplicate, active in the last 2 weeks |

Hidden: 9 are closed off by labels, 3 have an open PR, 2 are not bug reports, 1 is claimed.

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

Hidden: 20 are not bug reports, 11 have an open PR, 1 is assigned, 1 is claimed.

## statelyai/xstate

Found through @davidkpiano.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/statelyai/xstate/blob/next/AGENTS.md)

> docs/agents.md gives instructions to coding agents  
> from [docs/agents.md](https://github.com/statelyai/xstate/blob/next/docs/agents.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 48 | normal? (clear steps to reproduce) | [#5331 Bug: Delays are not properly restored when machine created from snapshot](https://github.com/statelyai/xstate/issues/5331) | maybe fixed, labelled bug, has steps to reproduce, other people hit it too, merged PR #5916 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#5057 Bug: "An inline child actor cannot be persisted." error.](https://github.com/statelyai/xstate/issues/5057) | maybe fixed, old claim, labelled bug, has steps to reproduce, other people hit it too, merged PR #5742 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#4860 Bug: Bug with After event on restoring snapshot](https://github.com/statelyai/xstate/issues/4860) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5916 mentions it, it may be fixed already, active in the last 2 months |
| 44 | normal? (clear steps to reproduce, open for 3 years) | [#4645 Bug: React fash refresh crashes with element reference in machine context](https://github.com/statelyai/xstate/issues/4645) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5744 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5945 Bug (v6): an `xstate/fsm` `always` transition that changes nothing loops forever](https://github.com/statelyai/xstate/issues/5945) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5947 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#5896 Bug: targeting the machine root runs root entry without root exit (v5 and v6)](https://github.com/statelyai/xstate/issues/5896) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5898 mentions it, it may be fixed already, active in the last 2 months |
| 25 | normal? (clear steps to reproduce) | [#5725 @xstate/effect: alpha.2 publish failed (E404), join on a machine types its error as unknown, typed oxlint plugin port](https://github.com/statelyai/xstate/issues/5725) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5726 mentions it, it may be fixed already, active in the last 6 months |

Hidden: 15 have an open PR, 11 are not bug reports, 1 is claimed.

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

Hidden: 14 are not bug reports, 6 have an open PR.

## octanejs/octane

Found through @trueadm, starred by @tannerlinsley.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Agent-written changes are welcome, with one rule: tick the provenance box in the pull request template whenever an agent produced the diff, no matter which account pushes it.  
> from [CONTRIBUTING.md line 308](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L308)

> An agent commits under a human's credentials, so the author field cannot show this and the box is the only signal that separates the two.  
> from [CONTRIBUTING.md line 316](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L316)

No open bug looks ready to pick up.

Hidden: 10 are not bug reports, 1 has an open PR.

## kody-hq/kody

Found through @kentcdodds, @tannerlinsley.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/kody-hq/kody/blob/main/AGENTS.md)

No open bug looks ready to pick up.

Hidden: 14 are not bug reports.

## nodejs/nodejs.org

Found through @joyeecheung, @ljharb.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 11 are not bug reports, 3 have an open PR, 2 are closed off by labels.

## simonw/files-to-prompt

Found through @simonw, starred by @disler.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 3 have an open PR, 2 are not bug reports.
