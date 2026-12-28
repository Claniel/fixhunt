# fixhunt report

Generated 2026-12-28 by fixhunt 0.2.0 for the people preset. 137 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 0 | 6 | 1 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 71 | 0 | 7 | 0 |
| [pingdotgg/t3code](#pingdotggt3code) | Has agent instructions | 50 | 1 | 19 | 0 |
| [swc-project/swc](#swc-projectswc) | Has agent instructions | 5 | 0 | 17 | 1 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 86 | 0 | 12 | 0 |
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 67 | 0 | 13 | 1 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 1 | 13 | 2 |
| [pierrecomputer/pierre](#pierrecomputerpierre) | AI disclosure required | 16 | 0 | 3 | 0 |
| [python/cpython](#pythoncpython) | Has agent instructions | 79 | 0 | 3 | 1 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 33 | 1 | 6 | 1 |
| [nodejs/node](#nodejsnode) | Forbids AI | 52 | 0 | 8 | 3 |
| [statelyai/xstate](#statelyaixstate) | Has agent instructions | 29 | 0 | 8 | 0 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 1 | 0 | 1 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 0 | 0 |
| [octanejs/octane](#octanejsoctane) | AI allowed with rules | 85 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 26 | 0 | 0 | 0 |
| [simonw/files-to-prompt](#simonwfiles-to-prompt) | No AI policy found | 0 | 0 | 0 | 0 |

## mattpocock/skills

Found through @mattpocock.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Run `claude plugin validate . --strict` after touching either manifest.  
> from [AGENTS.md line 11](https://github.com/mattpocock/skills/blob/main/AGENTS.md#L11)

> Every `SKILL.md` is either user-invoked (`disable-model-invocation: true` plus `policy.allow_implicit_invocation: false` in `agents/openai.yaml`, reachable only by the human) or model-invoked (model- or user-reachable).  
> from [AGENTS.md line 19](https://github.com/mattpocock/skills/blob/main/AGENTS.md#L19)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 70 | hard? (needs design or discussion first) | [#1394 improve-codebase-architecture: Mermaid node labels with \| or () fail to parse](https://github.com/mattpocock/skills/issues/1394) | labelled bug, maintainers marked it ready-for-agent, active in the last 2 weeks, 3 comments |
| 65 | normal? (a single bug with no special signs) | [#966 Conflicting statements in `/to-spec`](https://github.com/mattpocock/skills/issues/966) | labelled bug, maintainers marked it ready-for-human, active in the last 2 weeks |
| 64 | normal? (clear steps to reproduce) | [#1399 implement-spec: resolved tickets keep ready-for-agent labels and ticket debris after the run](https://github.com/mattpocock/skills/issues/1399) | filed with a bug template, maintainers marked it ready-for-human, has steps to reproduce, active in the last 2 months |
| 63 | normal? (clear steps to reproduce) | [#1644 grilling leaves subagent sources unspecified, triggering Snyk W011 for grill-me users](https://github.com/mattpocock/skills/issues/1644) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1618 triage: "Verify the claim" runs outsider PR code and reporter repro steps in the maintainer's own shell](https://github.com/mattpocock/skills/issues/1618) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 48 | normal? (clear steps to reproduce) | [#1592 diagnosing-bugs: a green local loop on a bug reported from a deployed copy is read as 'no bug' instead of an environment difference](https://github.com/mattpocock/skills/issues/1592) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 40 | normal? (a single bug with no special signs) | [#589 Update "tdd" skill description to match documented workflow](https://github.com/mattpocock/skills/issues/589) | maybe fixed, labelled bug, merged PR #761 mentions it, it may be fixed already, active in the last 2 weeks, 3 comments |

Hidden: 33 are not bug reports.

## earendil-works/pi

Found through @mitsuhiko, starred by @disler.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Submitting AI-generated slop without understanding it is not.  
> from [CONTRIBUTING.md line 17](https://github.com/earendil-works/pi/blob/main/CONTRIBUTING.md#L17)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 68 | normal? (clear steps to reproduce) | [#13448 pi-roam's install.sh falsely detects glibc Linux as musl when musl-tools is installed](https://github.com/earendil-works/pi/issues/13448) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#10605 ChatGPT/OpenAI OAuth 403 issue](https://github.com/earendil-works/pi/issues/10605) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#9566 context size defaults to 128k despite the real size being available](https://github.com/earendil-works/pi/issues/9566) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#10022 OpenRouter compaction/summary requests drop x-session-id when cacheRetention is none](https://github.com/earendil-works/pi/issues/10022) | old claim, filed with a bug template, has steps to reproduce, other people hit it too, old claim by @holny with no PR since, ask before starting |
| 53 | normal? (clear steps to reproduce, 17 comments, long thread) | [#9656 Mouse wheel scrolls prompt history instead of transcript in fullscreen on Windows + Zellij](https://github.com/earendil-works/pi/issues/9656) | old claim, labelled bug, has steps to reproduce, other people hit it too, old claim with no PR since, ask before starting |
| 48 | normal? (clear steps to reproduce) | [#13467 Pi Roam on macOS: cannot type Vietnamese in the chatbox](https://github.com/earendil-works/pi/issues/13467) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 48 | normal? (clear steps to reproduce) | [#12466 openai: ChatGPT sign-in lists unsupported models and wrong context windows](https://github.com/earendil-works/pi/issues/12466) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |

Hidden: 21 are not bug reports, 6 are claimed, 4 are assigned, 2 have an open PR.

## pingdotgg/t3code

Starred by @Brooooooklyn, @kdy1, @nikomatsakis.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/pingdotgg/t3code/blob/main/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/pingdotgg/t3code/blob/main/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 66 | normal? (clear steps to reproduce) | [#67723 UI git push ignores GitHub account and owner overrides configured in Source control providers](https://github.com/pingdotgg/t3code/issues/67723) | filed with a bug template, has steps to reproduce, has an error log or stack trace, other people hit it too |
| 61 | normal? (protocol or networking internals, clear steps to reproduce) | [#67695 Device panel suggests a network failure above a working local preview when an SSH host lacks Android Emulator](https://github.com/pingdotgg/t3code/issues/67695) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#66041 [Bug]: device_close fails for an iOS simulator that is already shut down, and the simulator is running again afterwards](https://github.com/pingdotgg/t3code/issues/66041) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#67780 A delegated Claude thread loses its wake when a background command finishes as the turn ends](https://github.com/pingdotgg/t3code/issues/67780) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#67748 [Bug]: mobile-nitro Android terminal is rebuilt at the wrong time and answers old queries again](https://github.com/pingdotgg/t3code/issues/67748) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#67746 [Bug]: five small behaviors of apps/mobile were lost in the mobile-nitro port](https://github.com/pingdotgg/t3code/issues/67746) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#67745 [Bug]: diff counts stop loading in the mobile-nitro pull request list](https://github.com/pingdotgg/t3code/issues/67745) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#67743 [Bug]: a rewind that cannot restore files still shortens the provider conversation](https://github.com/pingdotgg/t3code/issues/67743) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#67742 [Bug]: an open scheduled task form overwrites newer changes from another client](https://github.com/pingdotgg/t3code/issues/67742) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#67737 [Bug]: Windows: deleting a worktree fails with EPERM when another program has a hard-linked library loaded (uv, pnpm)](https://github.com/pingdotgg/t3code/issues/67737) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |

Hidden: 17 have an open PR, 3 are not bug reports.

## swc-project/swc

Found through @kdy1.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/swc-project/swc/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 65 | normal? (clear steps to reproduce) | [#12454 Source maps do not account for U+2028 and U+2029 line terminators](https://github.com/swc-project/swc/issues/12454) | labelled C-bug, has steps to reproduce, a maintainer confirmed it in a comment, active in the last 6 months |
| 63 | normal? (1 earlier attempt(s) were closed) | [#12914 es/preset-env: `for ([a, b] of x)` is lowered to `for (ref of x)` with `ref` never declared (Safari/iOS <= 14 targets)](https://github.com/swc-project/swc/issues/12914) | labelled C-bug, has an error log or stack trace, active in the last 2 weeks, 0 comments |
| 55 | normal? (clear steps to reproduce, open for 4 years and 1 closed attempt(s)) | [#6515 `keepClassNames` break class decorators](https://github.com/swc-project/swc/issues/6515) | labelled C-bug, has steps to reproduce, active in the last 6 months, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#9856 [minifier] References created by `with` statements is treated as global references](https://github.com/swc-project/swc/issues/9856) | labelled C-bug, has steps to reproduce, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#9768 Unable to Override .swcrc exclude Array in Jest with @swc/jest transformer](https://github.com/swc-project/swc/issues/9768) | labelled C-bug, has steps to reproduce, 1 comment |
| 48 | normal? (clear steps to reproduce, open for 3 years) | [#7334 runtime-error while using externalHelpers and AMD module](https://github.com/swc-project/swc/issues/7334) | labelled C-bug, has steps to reproduce |
| 47 | normal? (a single bug with no special signs) | [#12344 `compress.inline` changes memory semantics for closures](https://github.com/swc-project/swc/issues/12344) | labelled C-bug, active in the last 6 months, 0 comments |
| 46 | normal? (1 earlier attempt(s) were closed) | [#12625 Wtf8Atom serde: parse() then print() drops a backslash from strings containing \\u followed by a non-hex character](https://github.com/swc-project/swc/issues/12625) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | normal? (1 earlier attempt(s) were closed) | [#12555 Default config parses .mts/.cts as ES, not TypeScript](https://github.com/swc-project/swc/issues/12555) | filed with a bug template, has an error log or stack trace, active in the last 6 months, 0 comments |
| 41 | normal? (a single bug with no special signs) | [#12902 React Compiler: some rewritten source nodes reach plugins without a span](https://github.com/swc-project/swc/issues/12902) | filed with a bug template, active in the last 2 months, 0 comments |

Hidden: 16 are not bug reports, 4 are assigned, 1 is claimed, 1 is locked.

## ggml-org/llama.cpp

Found through @ggerganov.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> AI usage disclosure: mention: YES / NO - if yes, describe how AI was used  
> from [.github/pull_request_template.md line 14](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md#L14)

> Fill in the "AI usage disclosure" field of the [PR template](.github/pull_request_template.md) truthfully.  
> from [AGENTS.md line 22](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md#L22)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce) | [#36037 Eval bug: CUDA: Xid 13 / illegal memory access in launch_fattn<128, 1, 8, __half2, __half2> (f16/f16 KV) on sm_89 with nemotron_h_moe](https://github.com/ggml-org/llama.cpp/issues/36037) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 58 | normal? (clear steps to reproduce) | [#36101 Misc. bug: qwen4exp SYCL - PLE/engram n-gram tables CPU-resident, decode streams them from host RAM (BF16 4.6 tok/s, single 128 GB Max 1550)](https://github.com/ggml-org/llama.cpp/issues/36101) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36077 Vulkan backend: device lost wedges the server permanently — /health stays 200, every completion returns 500; needs graceful invalidation or backend re-init](https://github.com/ggml-org/llama.cpp/issues/36077) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36076 Eval bug: --swa-full with RAM prompt cache silently changes output](https://github.com/ggml-org/llama.cpp/issues/36076) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35217 Misc. bug: [WEB UI Bug]: Inability to discover models via HF (v1.2.0)](https://github.com/ggml-org/llama.cpp/issues/35217) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#34687 Misc. bug: CUDA PAD_REFLECT_1D aborts when ne[2] or ne[3] exceeds 65535](https://github.com/ggml-org/llama.cpp/issues/34687) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (hard to reproduce, clear steps to reproduce) | [#31509 Eval bug: vulkan: random all-NaN logits on Radeon 680M, gone with integer dot product disabled](https://github.com/ggml-org/llama.cpp/issues/31509) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 58 | normal? (clear steps to reproduce) | [#30144 Eval bug: Fail to run StartLux-Decision model, llama-server reports 501.](https://github.com/ggml-org/llama.cpp/issues/30144) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 53 | normal? (regression, may need bisecting, clear steps to reproduce) | [#36109 Eval bug: Hexagon HMX gives wrong output for Qwen2.5-Coder-3B Q4_0 (regression since d5bbcd1f3)](https://github.com/ggml-org/llama.cpp/issues/36109) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#36108 Misc. bug: llama-server: two requests that share a prompt prefix can wait for each other forever](https://github.com/ggml-org/llama.cpp/issues/36108) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 10 have an open PR, 10 are not bug reports, 6 are closed off by labels, 1 is claimed, 1 is assigned.

## llvm/llvm-project

Found through @joyeecheung.

**AI policy: mentions ai.** AI is mentioned, but no clear rule was found. Read the lines below.

> LLVM AI Tool Use Policy  
> from [https://llvm.org/docs/Contributing.html line 173](https://llvm.org/docs/Contributing.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#256827 [MLIR] ArmSVE `arm_sve.intr.sdot` accepts unequal multiplicand lengths and crashes LLVM IR export](https://github.com/llvm/llvm-project/issues/256827) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#256825 [MLIR] ArmSVE `arm_sve.intr.smmla` accepts a short accumulator and crashes LLVM IR export](https://github.com/llvm/llvm-project/issues/256825) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#256727 [AArch64] 0 - 0 gives -0 instead of 0 in a loop](https://github.com/llvm/llvm-project/issues/256727) | issue type is Bug, active in the last 2 weeks, 2 comments |
| 55 | normal? (a single bug with no special signs) | [#256723 [clang-cl] [Windows x64] Local variable loses its value after rethrow with /O2](https://github.com/llvm/llvm-project/issues/256723) | issue type is Bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#256448 [fuzzer-found][Float2Int] wrong result for a double product of 2^65, miscompile with -O1+](https://github.com/llvm/llvm-project/issues/256448) | issue type is Bug, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#256839 [fuzzer-found][RISCV][GlobalISel] f16 call arguments and return values are not NaN-boxed when Zfh is absent](https://github.com/llvm/llvm-project/issues/256839) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#256819 [fuzzer-found][mlir][tosa] tosa-to-linalg-named takes a dynamic number of output channels from the input of the convolution (invalid IR for tosa.depthwise_conv2d, wrong values for tosa.conv2d; iree-compile fails on a valid program)](https://github.com/llvm/llvm-project/issues/256819) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#256800 [fuzzer-found] [X86] Tail call through a function pointer passed on the stack jumps to the wrong address (tailcc, swifttailcc)](https://github.com/llvm/llvm-project/issues/256800) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | hard? (concurrency or race condition) | [#256797 [fuzzer-found] [Coroutines][InstCombine] `pthread_self()` is sunk past a suspend point, so a coroutine sees the wrong thread](https://github.com/llvm/llvm-project/issues/256797) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#256796 [fuzzer-found] [AArch64] Windows: "Cannot select" when `_Float16` or `__bf16` is passed to a variadic function](https://github.com/llvm/llvm-project/issues/256796) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 17 are not bug reports, 4 have an open PR, 3 are claimed, 1 is assigned, 1 is closed off by labels.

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
| 55 | normal? (1 earlier attempt(s) were closed) | [#5759 HTTPException created with `res` can only produce a response once (reused instance returns 500)](https://github.com/honojs/hono/issues/5759) | labelled bug, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5774 `hono/jsx/dom`: an inner `Suspense` stays on its fallback after an outer `Suspense` takes over](https://github.com/honojs/hono/issues/5774) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5771 `stream` and `streamSSE` leave a rejection unhandled when `onError` fails](https://github.com/honojs/hono/issues/5771) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 50 | normal? (a single bug with no special signs) | [#5682 `c.json()` in an exported generic function fails declaration emit with TS7056 since 4.13.19](https://github.com/honojs/hono/issues/5682) | filed with a bug template, other people hit it too, active in the last 2 weeks, 3 comments |
| 49 | normal? (clear steps to reproduce) | [#5712 `bodyLimit()` makes `@hono/node-server` build a full `Request` on every request, including GET](https://github.com/honojs/hono/issues/5712) | filed with a bug template, has steps to reproduce, active in the last 2 months, 1 comment |
| 46 | normal? (a single bug with no special signs) | [#5576 LinearRouter parameter parsing with colons in parameter names](https://github.com/honojs/hono/issues/5576) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | hard? (concurrency or race condition) | [#5772 `renderToString` leaves a rejecting async component unhandled after throwing](https://github.com/honojs/hono/issues/5772) | filed with a bug template, active in the last 2 weeks, 1 comment |

Hidden: 13 are not bug reports, 9 are claimed, 2 have an open PR.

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

Hidden: 34 are not bug reports, 1 is claimed.

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 55 | normal? (a single bug with no special signs) | [#164815 Assertion failure in get_ast_state() when compile() is called during interpreter shutdown](https://github.com/python/cpython/issues/164815) | labelled type-crash, active in the last 2 weeks, 1 comment |
| 55 | hard? (concurrency or race condition) | [#164806 Store the dispatching flag in thread-local storage instead of on Tkapp](https://github.com/python/cpython/issues/164806) | labelled type-bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#164739 Use after free and seg fault in dict from plain Python code](https://github.com/python/cpython/issues/164739) | labelled type-crash, active in the last 2 weeks, 0 comments |
| 50 | normal? (a single bug with no special signs) | [#164735 test_ssl times out (45m) with forced FIPS on i686 (on 3.16 only)](https://github.com/python/cpython/issues/164735) | labelled type-bug, active in the last 2 weeks |

Hidden: 19 have an open PR, 16 are not bug reports, 1 is assigned.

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
| 53 | hard? (security sensitive, clear steps to reproduce) | [#15603 kitty graphics (t=t): file-existence oracle, blocking openFile without O_NONBLOCK, and premature delete_path before regular-file check](https://github.com/ghostty-org/ghostty/issues/15603) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#14412 macOS: "New Ghostty Window Here" service opens two windows when Ghostty isn't running](https://github.com/ghostty-org/ghostty/issues/14412) | old claim, filed with a bug template, has steps to reproduce, old claim with no PR since, ask before starting, active in the last 2 weeks |
| 51 | easy? (small text, docs or message change) | [#3076 Colorized macOS icon doesn't render certain colors correctly](https://github.com/ghostty-org/ghostty/issues/3076) | issue type is Bug, other people hit it too, active in the last 2 months |
| 48 | normal? (clear steps to reproduce) | [#15110 GTK: Default keybindings (Ctrl+Shift+V/C/W/T/etc.) do not work on non-Latin keyboard layouts (Russian, etc.)](https://github.com/ghostty-org/ghostty/issues/15110) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 34 | normal? (clear steps to reproduce) | [#15496 Flatpak: terminal fails to start, Flatpak.HostCommand failed: No file descriptor for handle N (flatpak 1.18.6)](https://github.com/ghostty-org/ghostty/issues/15496) | maybe fixed, filed with a bug template, has steps to reproduce, merged PR #15489 mentions it, it may be fixed already, active in the last 2 months |
| 33 | normal? (clear steps to reproduce) | [#15296 macOS: touch swipes on a touchscreen MacBook Pro are reported as clicks, not wheel events, when mouse reporting is on](https://github.com/ghostty-org/ghostty/issues/15296) | maybe fixed, filed with a bug template, has steps to reproduce, commit 40279a4 mentions it, it may be fixed on a branch already, active in the last 2 weeks |
| 33 | normal? (clear steps to reproduce, 36 comments, much history to read) | [#4504 macOS: Font rendering inconsistencies depending on monitor DPI](https://github.com/ghostty-org/ghostty/issues/4504) | maybe fixed, issue type is Bug, has steps to reproduce, merged PR #9432 mentions it, it may be fixed already, active in the last 2 weeks |

Hidden: 19 are not bug reports, 11 have an open PR, 1 is assigned, 1 is claimed.

## nodejs/node

Found through @joyeecheung, @ljharb, @robpalme.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The AI agent is not permitted to create pull requests, open issues, post comments, respond to reviews, or push commits without ongoing human oversight.  
> from [AGENTS.md line 15](https://github.com/nodejs/node/blob/main/AGENTS.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce) | [#68640 worker_threads: failed ArrayBuffer allocation terminates Worker with ERR_WORKER_OUT_OF_MEMORY instead of throwing catchable RangeError on Node 26](https://github.com/nodejs/node/issues/68640) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 50 | normal? (1 earlier attempt(s) were closed) | [#67964 async_hooks: a promiseResolve hook that calls a native binding turns a caught ESM evaluation error into a fatal exit](https://github.com/nodejs/node/issues/67964) | filed with a bug template, other people hit it too, active in the last 2 weeks, 2 comments |
| 48 | normal? (clear steps to reproduce) | [#68647 test: flaw in internal `test-error-reporter.js` and its tests?](https://github.com/nodejs/node/issues/68647) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 48 | normal? (clear steps to reproduce, 3 earlier attempt(s) were closed) | [#65646 child_process: parent disconnect() suppresses 'close' after exit on v22, v24, and v26](https://github.com/nodejs/node/issues/65646) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 45 | normal? (protocol or networking internals) | [#68610 TLS-PSK client not connecting](https://github.com/nodejs/node/issues/68610) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#68592 build: V8's x64 SIMD code is not compiled in because `-msse3` is missing](https://github.com/nodejs/node/issues/68592) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 45 | normal? (a single bug with no special signs) | [#66251 `Intl.DateTimeFormat().resolvedOptions().timeZone` is `undefined` when `TZ` is a POSIX offset such as `UTC+3`](https://github.com/nodejs/node/issues/66251) | filed with a bug template, active in the last 2 weeks, 3 comments |
| 45 | hard? (performance work, needs profiling, 3 earlier attempt(s) were closed) | [#61998 os.cpus().length performance on modern AMD CPUs inside containers](https://github.com/nodejs/node/issues/61998) | filed with a bug template, other people hit it too, active in the last 2 weeks |
| 30 | hard? (23 comments, long thread, open for 5 years) | [#41285 async_hooks: AsyncLocalStorage losing context](https://github.com/nodejs/node/issues/41285) | filed with a bug template, active in the last 2 weeks, 23 comments, long thread |
| 30 | hard? (18 comments, long thread, open for 5 years and 11 closed attempt(s)) | [#41103 Stop throwing for unsupported options in `Worker`'s `execArgv` and `env.NODE_OPTIONS`.](https://github.com/nodejs/node/issues/41103) | filed with a bug template, active in the last 2 weeks, 18 comments, long thread |

Hidden: 11 are closed off by labels, 11 are not bug reports, 6 have an open PR, 1 is claimed.

## statelyai/xstate

Found through @davidkpiano.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/statelyai/xstate/blob/next/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/statelyai/xstate/blob/next/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 48 | normal? (clear steps to reproduce) | [#5331 Bug: Delays are not properly restored when machine created from snapshot](https://github.com/statelyai/xstate/issues/5331) | maybe fixed, labelled bug, has steps to reproduce, other people hit it too, merged PR #5916 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#5057 Bug: "An inline child actor cannot be persisted." error.](https://github.com/statelyai/xstate/issues/5057) | maybe fixed, old claim, labelled bug, has steps to reproduce, other people hit it too, merged PR #5742 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#4860 Bug: Bug with After event on restoring snapshot](https://github.com/statelyai/xstate/issues/4860) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5916 mentions it, it may be fixed already, active in the last 2 months |
| 44 | normal? (clear steps to reproduce, a crash in one known place) | [#4645 Bug: React fash refresh crashes with element reference in machine context](https://github.com/statelyai/xstate/issues/4645) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5744 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5945 Bug (v6): an `xstate/fsm` `always` transition that changes nothing loops forever](https://github.com/statelyai/xstate/issues/5945) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5947 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#5896 Bug: targeting the machine root runs root entry without root exit (v5 and v6)](https://github.com/statelyai/xstate/issues/5896) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5898 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5892 [v6] Bug: restoring an Effect actor can lose a completed child's reply](https://github.com/statelyai/xstate/issues/5892) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5891 mentions it, it may be fixed already, active in the last 2 months |
| 25 | normal? (clear steps to reproduce) | [#5725 @xstate/effect: alpha.2 publish failed (E404), join on a machine types its error as unknown, typed oxlint plugin port](https://github.com/statelyai/xstate/issues/5725) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5726 mentions it, it may be fixed already, active in the last 6 months |

Hidden: 13 have an open PR, 11 are not bug reports.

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

Hidden: 16 are not bug reports, 5 have an open PR.

## microsoft/TypeScript

Found through @andrewbranch.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Use of AI tools to assist you in writing a PR doesn't need disclosure, though you may if you feel that's helpful.  
> from [CONTRIBUTING.md line 22](https://github.com/microsoft/TypeScript/blob/main/CONTRIBUTING.md#L22)

No open bug looks ready to pick up.

Hidden: 24 are in a project that takes no outside pull requests, 11 have an open PR, 4 are not bug reports, 1 is claimed.

## curl/curl

Found through @bagder.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> We can accept code written with the help of AI into the project, but the code must still follow coding standards, be written clearly, be documented, feature test cases and adhere to all the normal requirements we have.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

> If you asked an AI tool to find problems in curl, you must make sure to reveal this fact in your report.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

No open bug looks ready to pick up.

Hidden: 15 are not bug reports, 6 have an open PR.

## octanejs/octane

Found through @trueadm, starred by @tannerlinsley.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Agent-written changes are welcome, with one rule: tick the provenance box in the pull request template whenever an agent produced the diff, no matter which account pushes it.  
> from [CONTRIBUTING.md line 308](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L308)

> An agent commits under a human's credentials, so the author field cannot show this and the box is the only signal that separates the two.  
> from [CONTRIBUTING.md line 316](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L316)

No open bug looks ready to pick up.

Hidden: 17 have an open PR, 10 are not bug reports.

## kody-hq/kody

Found through @kentcdodds, @tannerlinsley.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/kody-hq/kody/blob/main/AGENTS.md)

No open bug looks ready to pick up.

Hidden: 13 are not bug reports.

## nodejs/nodejs.org

Found through @joyeecheung, @ljharb.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 12 are not bug reports, 3 have an open PR, 2 are closed off by labels.

## simonw/files-to-prompt

Found through @simonw, starred by @disler.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 3 have an open PR, 2 are not bug reports.
