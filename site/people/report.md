# fixhunt report

Generated 2026-12-29 by fixhunt 0.2.0 for the people preset. 111 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [python/cpython](#pythoncpython) | Has agent instructions | 79 | 0 | 6 | 6 |
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 0 | 6 | 1 |
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 81 | 0 | 24 | 0 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 71 | 0 | 6 | 0 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 0 | 11 | 2 |
| [pierrecomputer/pierre](#pierrecomputerpierre) | AI disclosure required | 16 | 0 | 3 | 0 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 88 | 0 | 10 | 0 |
| [pingdotgg/t3code](#pingdotggt3code) | Has agent instructions | 74 | 1 | 10 | 0 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 34 | 1 | 6 | 0 |
| [nodejs/node](#nodejsnode) | Forbids AI | 56 | 0 | 1 | 0 |
| [statelyai/xstate](#statelyaixstate) | Has agent instructions | 28 | 0 | 8 | 0 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 1 | 0 | 1 | 0 |
| [eslint/eslint](#eslinteslint) | AI disclosure required | 67 | 0 | 0 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 0 | 0 |
| [octanejs/octane](#octanejsoctane) | AI allowed with rules | 85 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 27 | 0 | 0 | 0 |
| [simonw/files-to-prompt](#simonwfiles-to-prompt) | No AI policy found | 0 | 0 | 0 | 0 |

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 71 | hard? (concurrency or race condition, clear steps to reproduce) | [#146392 `concurrent.futures.Executor.map` with `buffersize` behaves inconsistently after executor shutdown](https://github.com/python/cpython/issues/146392) | labelled type-bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 68 | hard? (concurrency or race condition, clear steps to reproduce) | [#160699 sqlite3: concurrent execute() on a shared Connection crashes the process with a native access violation (threadsafety == 3)](https://github.com/python/cpython/issues/160699) | labelled type-crash, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#164960 multiprocessing.resource_tracker may drop REGISTER messages when restarting after process death](https://github.com/python/cpython/issues/164960) | labelled type-bug, not triaged yet (pending), has steps to reproduce, other people hit it too |
| 63 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#155633 tarfile: unbounded memory use on large pax and GNU extensions](https://github.com/python/cpython/issues/155633) | labelled type-bug, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 55 | normal? (a single bug with no special signs) | [#164815 Assertion failure in get_ast_state() when compile() is called during interpreter shutdown](https://github.com/python/cpython/issues/164815) | labelled type-crash, active in the last 2 weeks, 2 comments |
| 55 | normal? (a single bug with no special signs) | [#164719 UUID.__hash__ is not randomised on 3.15 and earlier; request to backport the hash from main](https://github.com/python/cpython/issues/164719) | labelled type-bug, active in the last 2 weeks, 2 comments |
| 55 | hard? (concurrency or race condition, open for 4 years and 1 closed attempt(s)) | [#96719 shutil.copy2 race condition leading to local file disclosure](https://github.com/python/cpython/issues/96719) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 50 | normal? (a single bug with no special signs) | [#165012 Python 3.15.3 x64 installer fails in Windows Sandbox: PythonBA.dll, 0xC0E90002](https://github.com/python/cpython/issues/165012) | labelled type-bug, active in the last 2 weeks |
| 50 | hard? (performance work, needs profiling, 1 earlier attempt(s) were closed) | [#156339 Attribute cache silently disabled after 1000 class edit, leading to poor performance](https://github.com/python/cpython/issues/156339) | labelled type-bug, active in the last 2 weeks |
| 50 | hard? (open for 13 years and 3 closed attempt(s)) | [#61449 int and float should detect inconsistent format strings](https://github.com/python/cpython/issues/61449) | labelled type-bug, active in the last 2 weeks |

Hidden: 14 are not bug reports, 14 have an open PR.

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

## llvm/llvm-project

Found through @joyeecheung.

**AI policy: mentions ai.** AI is mentioned, but no clear rule was found. Read the lines below.

> LLVM AI Tool Use Policy  
> from [https://llvm.org/docs/Contributing.html line 173](https://llvm.org/docs/Contributing.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 70 | normal? (a single bug with no special signs) | [#257131 [fuzzer-found][mlir][tosa] The canonicalization of a no-op tosa.clamp returns the input although its type differs from the result type (invalid IR; iree-compile fails on a valid program)](https://github.com/llvm/llvm-project/issues/257131) | labelled crash-on-valid, maintainers marked it crash-on-valid, active in the last 2 weeks, 0 comments |
| 70 | normal? (a single bug with no special signs) | [#254834 [InstCombine] `fabs(fpext x)` -> `fpext(fabs x)` does not preserve NaN sign bit](https://github.com/llvm/llvm-project/issues/254834) | issue type is Bug, maintainers marked it confirmed, active in the last 2 weeks, 1 comment |
| 65 | normal? (a single bug with no special signs) | [#257026 [AArch64] Two inline asm flag outputs hit "Invalid NZCV copy" at -O0](https://github.com/llvm/llvm-project/issues/257026) | labelled crash-on-valid, maintainers marked it crash-on-valid, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#257156 [libc++] Heap-buffer-overflow / bad-free in std::format __output_buffer::push_back and __retarget_buffer::push_back after std::bad_alloc](https://github.com/llvm/llvm-project/issues/257156) | labelled exception-safety, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257155 [libc++] Exception-safety bugs in __hash_table move constructor, __move_assign (UAF), and swap (stack-use-after-scope) when Hasher or KeyEqual throws](https://github.com/llvm/llvm-project/issues/257155) | labelled exception-safety, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#257154 [libc++] Exception-safety bugs in __tree::__move_assign (UAF) and __tree::swap (stack-buffer-overflow) when Compare throws](https://github.com/llvm/llvm-project/issues/257154) | labelled exception-safety, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (performance work, needs profiling, clear steps to reproduce) | [#257153 [libc++] Node and element leak in std::list::__insert_with_sentinel when input iterator increment throws](https://github.com/llvm/llvm-project/issues/257153) | labelled exception-safety, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (performance work, needs profiling, clear steps to reproduce) | [#257152 [libc++] Exception-safety bugs in std::forward_list::merge (UAF) and std::forward_list::sort (memory leak)](https://github.com/llvm/llvm-project/issues/257152) | labelled exception-safety, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [#257134 [fuzzer-found][mlir][vector] isBroadcastLike and foldExtractFromBroadcast ignore scalable dimensions (silent miscompile for vscale > 1 and invalid IR)](https://github.com/llvm/llvm-project/issues/257134) | issue type is Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#257175 [X86][APX][Disassembler] llvm-objdump decodes #UD REX2-prefixed JMP/CALL (0xE9/0xE8) instead of rejecting them](https://github.com/llvm/llvm-project/issues/257175) | issue type is Bug, active in the last 2 weeks, 2 comments |

Hidden: 10 are not bug reports, 4 have an open PR, 1 is assigned, 1 is claimed.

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
| 53 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#10022 OpenRouter compaction/summary requests drop x-session-id when cacheRetention is none](https://github.com/earendil-works/pi/issues/10022) | old claim, filed with a bug template, has steps to reproduce, other people hit it too, old claim by @holny with no PR since, ask before starting |
| 53 | normal? (clear steps to reproduce, 17 comments, long thread) | [#9656 Mouse wheel scrolls prompt history instead of transcript in fullscreen on Windows + Zellij](https://github.com/earendil-works/pi/issues/9656) | old claim, labelled bug, has steps to reproduce, other people hit it too, old claim with no PR since, ask before starting |
| 48 | normal? (clear steps to reproduce) | [#12466 openai: ChatGPT sign-in lists unsupported models and wrong context windows](https://github.com/earendil-works/pi/issues/12466) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |

Hidden: 23 are not bug reports, 7 are claimed, 2 are assigned, 2 have an open PR.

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
| 46 | normal? (a single bug with no special signs) | [#5576 LinearRouter parameter parsing with colons in parameter names](https://github.com/honojs/hono/issues/5576) | filed with a bug template, other people hit it too, active in the last 2 months, 2 comments |
| 45 | normal? (a single bug with no special signs) | [#5848 Cookie is dropped](https://github.com/honojs/hono/issues/5848) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | hard? (concurrency or race condition) | [#5772 `renderToString` leaves a rejecting async component unhandled after throwing](https://github.com/honojs/hono/issues/5772) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 41 | normal? (a single bug with no special signs) | [#5744 `c.get()` rejects middleware variables such as `requestId` with the JSR package `@hono/hono`](https://github.com/honojs/hono/issues/5744) | filed with a bug template, active in the last 2 months, 1 comment |

Hidden: 13 are not bug reports, 10 are claimed, 4 have an open PR.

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

## ggml-org/llama.cpp

Found through @ggerganov.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> AI usage disclosure: mention: YES / NO - if yes, describe how AI was used  
> from [.github/pull_request_template.md line 14](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md#L14)

> Fill in the "AI usage disclosure" field of the [PR template](.github/pull_request_template.md) truthfully.  
> from [AGENTS.md line 22](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md#L22)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce) | [#36204 Misc. bug: llama-server returns logprob 0.0 and empty top_logprobs when another slot uses backend sampling](https://github.com/ggml-org/llama.cpp/issues/36204) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36199 Eval bug: SWA model in unified KV cache drops window cells during multi-ubatch prepare()](https://github.com/ggml-org/llama.cpp/issues/36199) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (regression, may need bisecting, clear steps to reproduce) | [#36151 Eval bug: Gemma 3 4B Q4_K_M accuracy regression on HIP/RDNA2 after #35431](https://github.com/ggml-org/llama.cpp/issues/36151) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36148 Compile bug: HIP Clang 24 rejects ggml_cuda_get_physical_warp_size in mma.cuh](https://github.com/ggml-org/llama.cpp/issues/36148) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#36037 Eval bug: CUDA: Xid 13 / illegal memory access in launch_fattn<128, 1, 8, __half2, __half2> (f16/f16 KV) on sm_89 with nemotron_h_moe](https://github.com/ggml-org/llama.cpp/issues/36037) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 58 | normal? (performance work, needs profiling, clear steps to reproduce) | [#30832 Vulkan] Fix severe RDNA2 Flash Attention bottleneck/slowdown by bypassing strict shmem limits and enabling native Wave32 subgroup execution.](https://github.com/ggml-org/llama.cpp/issues/30832) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 53 | normal? (clear steps to reproduce) | [#35156 Misc. bug: sampling parameters accept out-of-domain values silently (proposal for explicit input-domain guardrails)](https://github.com/ggml-org/llama.cpp/issues/35156) | title describes a bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 48 | normal? (clear steps to reproduce, 28 comments, long thread) | [#30010 Eval bug: decode() failed: vk::Queue::submit: ErrorDeviceLost](https://github.com/ggml-org/llama.cpp/issues/30010) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 45 | normal? (a single bug with no special signs) | [#35543 Misc. bug: [OpenCL] Adreno 750 F16 x F32 MUL_MAT at K=260: expected=267 got=743424](https://github.com/ggml-org/llama.cpp/issues/35543) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), active in the last 2 weeks |
| 30 | normal? (25 comments, long thread) | [#33673 Misc. bug: CUDA illegal memory access with draft-mtp depth >= 2 on Qwen4-35B-A3B (qwen4exp), MTP replay path](https://github.com/ggml-org/llama.cpp/issues/33673) | title describes a bug, other people hit it too, active in the last 2 weeks, 25 comments, long thread |

Hidden: 13 are closed off by labels, 9 have an open PR, 7 are not bug reports, 1 is claimed.

## pingdotgg/t3code

Starred by @Brooooooklyn, @kdy1, @nikomatsakis.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/pingdotgg/t3code/blob/main/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/pingdotgg/t3code/blob/main/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce) | [#68111 OpenCode background jobs remain stuck in Waiting after managed server replacement and external cancellation](https://github.com/pingdotgg/t3code/issues/68111) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#68610 [Bug]: Generated thread title names a different subject than the message (Turkish "ayva"/quince became "Avokado"/avocado)](https://github.com/pingdotgg/t3code/issues/68610) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#68606 sudo -S via request_secret silently blocks 30s on pam_fprintd / Touch ID with no UI prompt](https://github.com/pingdotgg/t3code/issues/68606) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#68572 [Bug]: An answer given after a restart is not asked for the turn's result when the turn that carried it on has already ended](https://github.com/pingdotgg/t3code/issues/68572) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#68569 [Bug]: the "Drag T3 Code into the list above" step does nothing on macOS 27](https://github.com/pingdotgg/t3code/issues/68569) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | easy? (described as a small change, clear steps to reproduce) | [#68516 [Bug]: Nitro iOS: Snoozed and Settled blend into group rows when expanded](https://github.com/pingdotgg/t3code/issues/68516) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#68469 [Bug]: Subagent continuation fails with "Subagent session not found: ses" because sessionID is truncated to "ses" (Windows, OpenCode)](https://github.com/pingdotgg/t3code/issues/68469) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#68452 [Bug]: T3 Code background service misses the standard Windows VS Code install from WSL](https://github.com/pingdotgg/t3code/issues/68452) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#68292 [Bug]: Thread with only side chats shows an empty Lineage section](https://github.com/pingdotgg/t3code/issues/68292) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 38 | normal? (clear steps to reproduce) | [#68477 [Bug]: Antigravity shows as unavailable with no models after successful sign-in](https://github.com/pingdotgg/t3code/issues/68477) | filed with a bug template, waiting on the reporter (needs more info), has steps to reproduce, active in the last 2 weeks |

Hidden: 27 have an open PR, 2 are claimed.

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
| 48 | normal? (clear steps to reproduce) | [#15110 GTK: Default keybindings (Ctrl+Shift+V/C/W/T/etc.) do not work on non-Latin keyboard layouts (Russian, etc.)](https://github.com/ghostty-org/ghostty/issues/15110) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 34 | normal? (clear steps to reproduce) | [#15496 Flatpak: terminal fails to start, Flatpak.HostCommand failed: No file descriptor for handle N (flatpak 1.18.6)](https://github.com/ghostty-org/ghostty/issues/15496) | maybe fixed, filed with a bug template, has steps to reproduce, merged PR #15489 mentions it, it may be fixed already, active in the last 2 months |
| 33 | normal? (clear steps to reproduce) | [#15296 macOS: touch swipes on a touchscreen MacBook Pro are reported as clicks, not wheel events, when mouse reporting is on](https://github.com/ghostty-org/ghostty/issues/15296) | maybe fixed, filed with a bug template, has steps to reproduce, commit 40279a4 mentions it, it may be fixed on a branch already, active in the last 2 weeks |
| 33 | normal? (clear steps to reproduce, 36 comments, much history to read) | [#4504 macOS: Font rendering inconsistencies depending on monitor DPI](https://github.com/ghostty-org/ghostty/issues/4504) | maybe fixed, issue type is Bug, has steps to reproduce, merged PR #9432 mentions it, it may be fixed already, active in the last 2 weeks |

Hidden: 19 are not bug reports, 12 have an open PR, 1 is assigned, 1 is claimed.

## nodejs/node

Found through @joyeecheung, @ljharb, @robpalme.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The AI agent is not permitted to create pull requests, open issues, post comments, respond to reviews, or push commits without ongoing human oversight.  
> from [AGENTS.md line 15](https://github.com/nodejs/node/blob/main/AGENTS.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce, open for 5 years) | [#37588 setcap on Node.js prevents processing of NODE_OPTIONS](https://github.com/nodejs/node/issues/37588) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |

Hidden: 12 are closed off by labels, 6 have an open PR, 1 is claimed.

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

Hidden: 14 are not bug reports, 5 have an open PR.

## eslint/eslint

Found through @nzakas.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> ESLint's [AI Usage Policy](docs/src/contribute/ai-policy.md) requires that AI-assisted contributions be disclosed.  
> from [AGENTS.md line 7](https://github.com/eslint/eslint/blob/main/AGENTS.md#L7)

> Whenever you (an AI) create content on GitHub for this project, you must include a disclosure, using the name of the model actually producing the content (for example, `Claude Opus 5`):  
> from [AGENTS.md line 7](https://github.com/eslint/eslint/blob/main/AGENTS.md#L7)

No open bug looks ready to pick up.

Hidden: 22 are not bug reports, 11 have an open PR, 5 are assigned, 1 is claimed, 1 is closed off by labels.

## microsoft/TypeScript

Found through @andrewbranch.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Use of AI tools to assist you in writing a PR doesn't need disclosure, though you may if you feel that's helpful.  
> from [CONTRIBUTING.md line 22](https://github.com/microsoft/TypeScript/blob/main/CONTRIBUTING.md#L22)

No open bug looks ready to pick up.

Hidden: 29 are in a project that takes no outside pull requests, 7 have an open PR, 4 are not bug reports.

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
