# fixhunt report

Generated 2026-12-23 by fixhunt 0.2.0 for the people preset. 115 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 0 | 6 | 1 |
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 86 | 0 | 7 | 0 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 69 | 0 | 10 | 0 |
| [octanejs/octane](#octanejsoctane) | AI allowed with rules | 85 | 0 | 4 | 0 |
| [python/cpython](#pythoncpython) | Has agent instructions | 76 | 0 | 7 | 2 |
| [pingdotgg/t3code](#pingdotggt3code) | Has agent instructions | 30 | 1 | 14 | 0 |
| [pierrecomputer/pierre](#pierrecomputerpierre) | AI disclosure required | 15 | 0 | 3 | 0 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 79 | 0 | 10 | 0 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 1 | 15 | 2 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 34 | 1 | 5 | 1 |
| [nodejs/node](#nodejsnode) | Forbids AI | 54 | 0 | 3 | 3 |
| [simonw/files-to-prompt](#simonwfiles-to-prompt) | No AI policy found | 0 | 0 | 1 | 0 |
| [statelyai/xstate](#statelyaixstate) | Has agent instructions | 29 | 0 | 9 | 0 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 2 | 0 | 1 | 0 |
| [eslint/eslint](#eslinteslint) | AI disclosure required | 64 | 0 | 0 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 22 | 0 | 0 | 0 |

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
| 55 | normal? (a single bug with no special signs) | [#1637 wizard: write_env stores values containing ' in a form node and python-dotenv misread](https://github.com/mattpocock/skills/issues/1637) | labelled bug, active in the last 2 weeks, 0 comments |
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
| 70 | normal? (regression, may need bisecting) | [#255648 [WebAssembly] Cannot select v4f32 CONVERT_LOW_S for per-lane sitofp of <4 x i32> (regression since LLVM 21)](https://github.com/llvm/llvm-project/issues/255648) | labelled crash-on-valid, maintainers marked it crash-on-valid, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#255667 [MLIR] Crash in `Block::getTerminator()` during gpu-to-llvm via `mergeIdenticalBlocks`](https://github.com/llvm/llvm-project/issues/255667) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#255632 [X86] miscompilation of AVX-512 zero-masked scalar FMA with a memory addend](https://github.com/llvm/llvm-project/issues/255632) | issue type is Bug, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#255631 [fuzzer-found] [LLDB] Fails to resolve variables described in DWARF debug information in optimized GCC-built Git](https://github.com/llvm/llvm-project/issues/255631) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#255323 [RISCV] Splat from vfmv.v.f / vmv.v.x intrinsics not folded into .vf/.vx operands of RVV intrinsics](https://github.com/llvm/llvm-project/issues/255323) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 45 | normal? (a single bug with no special signs) | [#255408 [fuzzer-found][mlir][tosa] `--tosa-narrow-i64-to-i32` (default, non-aggressive) wraps `i64` inputs of `tosa.clamp` and `tosa.argmax` to `i32`](https://github.com/llvm/llvm-project/issues/255408) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 40 | normal? (a single bug with no special signs) | [#255403 [llvm-cov][MC/DC] Wrong test vector or "Duplicate CondID" when multiple decisions share the same location](https://github.com/llvm/llvm-project/issues/255403) | title describes a bug, active in the last 2 weeks, 3 comments |

Hidden: 22 are not bug reports, 8 have an open PR, 2 are assigned, 1 is claimed.

## earendil-works/pi

Found through @mitsuhiko, starred by @disler.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Submitting AI-generated slop without understanding it is not.  
> from [CONTRIBUTING.md line 17](https://github.com/earendil-works/pi/blob/main/CONTRIBUTING.md#L17)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 68 | normal? (clear steps to reproduce) | [#13448 pi-roam's install.sh falsely detects glibc Linux as musl when musl-tools is installed](https://github.com/earendil-works/pi/issues/13448) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 68 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#13428 Auto-compaction repeatedly retries failed summaries after each tool call](https://github.com/earendil-works/pi/issues/13428) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#12770 Disposing a session that shares a ModelRuntime breaks virtual models it re-registered ("extension ctx is stale")](https://github.com/earendil-works/pi/issues/12770) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#12483 Failed auto-compaction resumes work and retries indefinitely](https://github.com/earendil-works/pi/issues/12483) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#12242 Compaction summary grows on every update (17k to 164k chars over nine compactions)](https://github.com/earendil-works/pi/issues/12242) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#9566 context size defaults to 128k despite the real size being available](https://github.com/earendil-works/pi/issues/9566) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, 3 earlier attempt(s) were closed) | [#9129 On Windows, bash timeout kill leaves pipeline processes orphaned](https://github.com/earendil-works/pi/issues/9129) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#13467 Pi Roam on macOS: cannot type Vietnamese in the chatbox](https://github.com/earendil-works/pi/issues/13467) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce, 16 comments, long thread) | [#9656 Mouse wheel scrolls prompt history instead of transcript in fullscreen on Windows + Zellij](https://github.com/earendil-works/pi/issues/9656) | old claim, labelled bug, has steps to reproduce, other people hit it too, old claim with no PR since, ask before starting |
| 48 | normal? (clear steps to reproduce) | [#12827 Startup compiles and evaluates the whole 4.9 MB bundle in one 161 ms block before argv is parsed](https://github.com/earendil-works/pi/issues/12827) | filed with a bug template, not triaged yet (untriaged), has steps to reproduce, active in the last 2 weeks |

Hidden: 19 are not bug reports, 8 are claimed, 3 are assigned.

## octanejs/octane

Found through @trueadm, starred by @tannerlinsley.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Agent-written changes are welcome, with one rule: tick the provenance box in the pull request template whenever an agent produced the diff, no matter which account pushes it.  
> from [CONTRIBUTING.md line 308](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L308)

> An agent commits under a human's credentials, so the author field cannot show this and the box is the only signal that separates the two.  
> from [CONTRIBUTING.md line 316](https://github.com/octanejs/octane/blob/main/CONTRIBUTING.md#L316)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce) | [#3910 octane/data: A delayed write can reach the server after rejection when the owner forgets its operation ID](https://github.com/octanejs/octane/issues/3910) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [#3909 octane/data: A disconnected peer can still show a rejected optimistic edit after refresh](https://github.com/octanejs/octane/issues/3909) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#3907 octane/data: The wire test’s feed fixture is missing changes and covers](https://github.com/octanejs/octane/issues/3907) | labelled bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#3906 octane/data: A missing write receipt can cause a replica to roll back an edit that later commits](https://github.com/octanejs/octane/issues/3906) | labelled bug, active in the last 2 weeks, 0 comments |

Hidden: 31 have an open PR, 5 are not bug reports.

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (a single bug with no special signs) | [#164369 `int.from_bytes()` raises `BufferError` for a non-contiguous `memoryview` since 3.15](https://github.com/python/cpython/issues/164369) | labelled type-bug, has an error log or stack trace, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce) | [#164327 FT: Use-after-free, a frame object taking ownership of a returning frame](https://github.com/python/cpython/issues/164327) | labelled type-bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#164378 Basic REPL with libedit wipes the history file written by the new REPL](https://github.com/python/cpython/issues/164378) | labelled type-bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#164375 `urllib` skips the proxy for IPv6 addresses if the Windows bypass list has `<local>`](https://github.com/python/cpython/issues/164375) | labelled type-bug, active in the last 2 weeks, 0 comments |
| 55 | hard? (regression, may need bisecting, 1 earlier attempt(s) were closed) | [#164359 email: address lost when folding a To header with non-ASCII names (3.15 regression)](https://github.com/python/cpython/issues/164359) | labelled type-bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#130272 PyImport_Import does not fall back to default builtins](https://github.com/python/cpython/issues/130272) | labelled type-bug, active in the last 2 weeks, 1 comment |
| 50 | hard? (protocol or networking internals, 1 earlier attempt(s) were closed) | [#164353 http.server: a stalled TLS client blocks the whole HTTPS server](https://github.com/python/cpython/issues/164353) | labelled type-bug, not triaged yet (pending), active in the last 2 weeks, 1 comment |
| 50 | normal? (1 earlier attempt(s) were closed) | [#129711 json.dump(x,f) is much slower than f.write(json.dumps(x))](https://github.com/python/cpython/issues/129711) | labelled type-bug, active in the last 2 weeks |
| 40 | normal? (a single bug with no special signs) | [#164039 array and memoryview lose NaN sign and payload on RISC-V](https://github.com/python/cpython/issues/164039) | maybe fixed, labelled type-bug, merged PR #164040 mentions it, it may be fixed already, active in the last 2 weeks, 3 comments |

Hidden: 21 have an open PR, 10 are not bug reports.

## pingdotgg/t3code

Starred by @Brooooooklyn, @kdy1, @nikomatsakis.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/pingdotgg/t3code/blob/main/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/pingdotgg/t3code/blob/main/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 61 | normal? (concurrency or race condition, clear steps to reproduce) | [#63993 Pi: first get_state of a new thread times out after 15 s, resumed threads get 60 s](https://github.com/pingdotgg/t3code/issues/63993) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 61 | normal? (clear steps to reproduce) | [#63989 [Bug]: Claude side chat can't fork natively after a restart cuts a background command, because the resume leaves an empty turn](https://github.com/pingdotgg/t3code/issues/63989) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 61 | normal? (concurrency or race condition, clear steps to reproduce) | [#63967 [Bug]: Steering a queued message still reads the whole thread history (rest of #47538)](https://github.com/pingdotgg/t3code/issues/63967) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#63987 [Bug]: Copy relative path on a chat file link copies a path that doesn't exist when the file is outside the project](https://github.com/pingdotgg/t3code/issues/63987) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#63983 [Bug]: device_open always fails on Linux when ~/.t3 is group-writable, and the error hides why](https://github.com/pingdotgg/t3code/issues/63983) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#63975 [Bug]: A Claude reset counts as confirmed by a usage read that still shows the old limits](https://github.com/pingdotgg/t3code/issues/63975) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#63974 [Bug]: Claude limits don't say reset credits were skipped when usage access isn't set](https://github.com/pingdotgg/t3code/issues/63974) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#63960 [Bug]: Selection toolbar ("Cite" / "Ask in side chat") overlaps selected text](https://github.com/pingdotgg/t3code/issues/63960) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#63956 [Bug]: Chat file links don't open when the agent reached another folder without `cd /full/path`](https://github.com/pingdotgg/t3code/issues/63956) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#63941 [Bug]: Stopping two starts in a row before the provider begins replaces the native session with a summary](https://github.com/pingdotgg/t3code/issues/63941) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 21 have an open PR, 4 are not bug reports.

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
| 58 | normal? (clear steps to reproduce) | [#35680 Compile bug: vulkan-shaders/flash_attn_cm1.comp fails to build](https://github.com/ggml-org/llama.cpp/issues/35680) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce, a crash in one known place) | [#35599 CUDA crash in fattn-mma-f16.cuh (cudaFuncAttributeMaxDynamicSharedMemorySize) on Blackwell sm_120 with head_dim=256 at ctx=57344](https://github.com/ggml-org/llama.cpp/issues/35599) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35582 Eval bug: Garbled output and infinite slash loop on Qwen4-35B-A3B with Vulkan (on AMD RX 5700 XT / gfx1010)](https://github.com/ggml-org/llama.cpp/issues/35582) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35562 CUDA: flash attention output shrinks with long context and large ubatch (half precision accumulator in fattn-mma-f16)](https://github.com/ggml-org/llama.cpp/issues/35562) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35533 Misc. bug: Qwen4 35B A3B Q6_K_XL --split-mode tensor loads extremely slowly on dual 7900 XTX (ROCm)](https://github.com/ggml-org/llama.cpp/issues/35533) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35402 Eval bug: Muse-Glimmer-1.5-30B + draft-dflash2 on CUDA (Windows): "unparsed peg-native output" server error and unexpected server exits](https://github.com/ggml-org/llama.cpp/issues/35402) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#35661 ggml-vulkan: device lost (address fault) on Qwen3.8/Qwen3.5/Qwen4 hybrid-MoE models — empty output, prefill decode failed](https://github.com/ggml-org/llama.cpp/issues/35661) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#35653 Eval bug: Muse Glimmer 1.5 + draft-dflash2 (Vulkan, Windows) changes greedy output on Japanese prose — target skips <\|eot\|> and generates a fake user turn; no-draft run ends normally](https://github.com/ggml-org/llama.cpp/issues/35653) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 53 | normal? (concurrency or race condition, clear steps to reproduce) | [#33637 Eval bug: HIP tensor split deadlocks in internal AllReduce copy-engine path during long prefill (2x RX 6900 XT, gfx1030)](https://github.com/ggml-org/llama.cpp/issues/33637) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 45 | normal? (a single bug with no special signs) | [#35662 gemma-4-E4B (MatFormer early-exit): greedy output diverges at the first generated token when KV state is saved/restored vs freshly prefilled](https://github.com/ggml-org/llama.cpp/issues/35662) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 12 have an open PR, 7 are not bug reports, 7 are closed off by labels, 3 are claimed, 1 is assigned.

## honojs/hono

Found through @yusukebe.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> You may use AI to contribute, but it must never waste a maintainer's time or make their work unpleasant.  
> from [docs/CONTRIBUTING.md line 23](https://github.com/honojs/hono/blob/main/docs/CONTRIBUTING.md#L23)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (a single bug with no special signs) | [#5775 JSX: `renderToReadableStream` leaves a nested callback rejection unhandled while a sibling is pending](https://github.com/honojs/hono/issues/5775) | filed with a bug template, has an error log or stack trace, other people hit it too, active in the last 2 weeks |
| 55 | normal? (a single bug with no special signs) | [#5799 LinearRouter accepts `/admin/:id?/*` and never matches it, so hono/quick skips the middleware](https://github.com/honojs/hono/issues/5799) | labelled bug, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#5792 toSSG fails with "Path traversal detected" when dir is / (joinPaths drops the root slash)](https://github.com/honojs/hono/issues/5792) | labelled bug, active in the last 2 weeks, 1 comment |
| 55 | normal? (a single bug with no special signs) | [#5763 SSG: routes with a regexp param are skipped even with `ssgParams`](https://github.com/honojs/hono/issues/5763) | labelled bug, active in the last 2 weeks, 3 comments |
| 55 | normal? (a single bug with no special signs) | [#5759 HTTPException created with `res` can only produce a response once (reused instance returns 500)](https://github.com/honojs/hono/issues/5759) | labelled bug, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5774 `hono/jsx/dom`: an inner `Suspense` stays on its fallback after an outer `Suspense` takes over](https://github.com/honojs/hono/issues/5774) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | hard? (concurrency or race condition) | [#5773 JSX: `ErrorBoundary` renders the fallback for an async component from another realm and misses its rejection](https://github.com/honojs/hono/issues/5773) | filed with a bug template, has an error log or stack trace, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#5771 `stream` and `streamSSE` leave a rejection unhandled when `onError` fails](https://github.com/honojs/hono/issues/5771) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5712 `bodyLimit()` makes `@hono/node-server` build a full `Request` on every request, including GET](https://github.com/honojs/hono/issues/5712) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 50 | normal? (a single bug with no special signs) | [#5682 `c.json()` in an exported generic function fails declaration emit with TS7056 since 4.13.19](https://github.com/honojs/hono/issues/5682) | filed with a bug template, other people hit it too, active in the last 2 weeks, 3 comments |

Hidden: 11 are not bug reports, 9 are claimed, 2 have an open PR.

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
| 51 | easy? (small text, docs or message change) | [#3076 Colorized macOS icon doesn't render certain colors correctly](https://github.com/ghostty-org/ghostty/issues/3076) | issue type is Bug, other people hit it too, active in the last 2 months |
| 48 | normal? (clear steps to reproduce) | [#15110 GTK: Default keybindings (Ctrl+Shift+V/C/W/T/etc.) do not work on non-Latin keyboard layouts (Russian, etc.)](https://github.com/ghostty-org/ghostty/issues/15110) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 34 | normal? (clear steps to reproduce) | [#15496 Flatpak: terminal fails to start, Flatpak.HostCommand failed: No file descriptor for handle N (flatpak 1.18.6)](https://github.com/ghostty-org/ghostty/issues/15496) | maybe fixed, filed with a bug template, has steps to reproduce, merged PR #15489 mentions it, it may be fixed already, active in the last 2 months |
| 33 | normal? (clear steps to reproduce) | [#15296 macOS: touch swipes on a touchscreen MacBook Pro are reported as clicks, not wheel events, when mouse reporting is on](https://github.com/ghostty-org/ghostty/issues/15296) | maybe fixed, filed with a bug template, has steps to reproduce, commit 40279a4 mentions it, it may be fixed on a branch already, active in the last 2 weeks |
| 33 | normal? (clear steps to reproduce, 36 comments, much history to read) | [#4504 macOS: Font rendering inconsistencies depending on monitor DPI](https://github.com/ghostty-org/ghostty/issues/4504) | maybe fixed, issue type is Bug, has steps to reproduce, merged PR #9432 mentions it, it may be fixed already, active in the last 2 weeks |

Hidden: 17 are not bug reports, 13 have an open PR, 2 are claimed, 1 is assigned.

## nodejs/node

Found through @joyeecheung, @ljharb, @robpalme.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The AI agent is not permitted to create pull requests, open issues, post comments, respond to reviews, or push commits without ongoing human oversight.  
> from [AGENTS.md line 15](https://github.com/nodejs/node/blob/main/AGENTS.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce) | [#63005 Node.js MSI install fails on Windows 11 due to Smart App Control blocking custom action DLL (Error 1723)](https://github.com/nodejs/node/issues/63005) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 50 | hard? (concurrency or race condition) | [#67467 SIGILL on a valid instruction in Wasm code called from a worker thread (v26.6.0, macOS arm64)](https://github.com/nodejs/node/issues/67467) | filed with a bug template, other people hit it too, active in the last 2 weeks, 1 comment |
| 45 | normal? (1 earlier attempt(s) were closed) | [#68499 fs: glob ClassMatches applies De Morgan's law incorrectly to negated mixed character classes (e.g. [![:graph:] ] matches everything)](https://github.com/nodejs/node/issues/68499) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 45 | hard? (concurrency or race condition) | [#68460 sea: v24.24.0 darwin-x64 binary has too little Mach-O header room for postject, so the SEA fails with "unsupported thread-local, larger than 4GB"](https://github.com/nodejs/node/issues/68460) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (1 earlier attempt(s) were closed) | [#68441 permission: process.permission.drop('env') clears dropped_ and re-grants previously dropped default env vars like TZ](https://github.com/nodejs/node/issues/68441) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | hard? (security sensitive, hard to reproduce) | [#66845 Intermittent crash on out/doc/llms.txt target on RISC-V](https://github.com/nodejs/node/issues/66845) | title describes a bug, other people hit it too, active in the last 2 weeks, 2 comments |

Hidden: 11 are not bug reports, 10 have an open PR, 8 are closed off by labels, 5 are claimed.

## simonw/files-to-prompt

Found through @simonw, starred by @disler.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 50 | normal? (a single bug with no special signs) | [#46 Ignored paths in gitignore are being included in the output](https://github.com/simonw/files-to-prompt/issues/46) | labelled bug, a maintainer confirmed it in a comment |

Hidden: 2 have an open PR, 2 are not bug reports.

## statelyai/xstate

Found through @davidkpiano.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/statelyai/xstate/blob/next/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/statelyai/xstate/blob/next/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 48 | normal? (clear steps to reproduce) | [#6080 Bug: Restored actor loses enq.subscribeTo() and enq.listen() subscriptions (v6)](https://github.com/statelyai/xstate/issues/6080) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 48 | normal? (clear steps to reproduce) | [#5331 Bug: Delays are not properly restored when machine created from snapshot](https://github.com/statelyai/xstate/issues/5331) | maybe fixed, labelled bug, has steps to reproduce, other people hit it too, merged PR #5916 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#5057 Bug: "An inline child actor cannot be persisted." error.](https://github.com/statelyai/xstate/issues/5057) | maybe fixed, old claim, labelled bug, has steps to reproduce, other people hit it too, merged PR #5742 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#4860 Bug: Bug with After event on restoring snapshot](https://github.com/statelyai/xstate/issues/4860) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5916 mentions it, it may be fixed already, active in the last 2 months |
| 44 | normal? (clear steps to reproduce, a crash in one known place) | [#4645 Bug: React fash refresh crashes with element reference in machine context](https://github.com/statelyai/xstate/issues/4645) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5744 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5945 Bug (v6): an `xstate/fsm` `always` transition that changes nothing loops forever](https://github.com/statelyai/xstate/issues/5945) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5947 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#5896 Bug: targeting the machine root runs root entry without root exit (v5 and v6)](https://github.com/statelyai/xstate/issues/5896) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5898 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5892 [v6] Bug: restoring an Effect actor can lose a completed child's reply](https://github.com/statelyai/xstate/issues/5892) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5891 mentions it, it may be fixed already, active in the last 2 months |
| 25 | normal? (clear steps to reproduce) | [#5725 @xstate/effect: alpha.2 publish failed (E404), join on a machine types its error as unknown, typed oxlint plugin port](https://github.com/statelyai/xstate/issues/5725) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5726 mentions it, it may be fixed already, active in the last 6 months |

Hidden: 10 are not bug reports, 7 have an open PR.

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
| 45 | normal? (a single bug with no special signs) | [#1534 bet](https://github.com/AtsushiSakai/PythonRobotics/issues/1534) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 16 are not bug reports, 5 have an open PR.

## eslint/eslint

Found through @nzakas.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> ESLint's [AI Usage Policy](docs/src/contribute/ai-policy.md) requires that AI-assisted contributions be disclosed.  
> from [AGENTS.md line 7](https://github.com/eslint/eslint/blob/main/AGENTS.md#L7)

> Whenever you (an AI) create content on GitHub for this project, you must include a disclosure, using the name of the model actually producing the content (for example, `Claude Opus 5`):  
> from [AGENTS.md line 7](https://github.com/eslint/eslint/blob/main/AGENTS.md#L7)

No open bug looks ready to pick up.

Hidden: 22 are not bug reports, 11 have an open PR, 4 are assigned, 2 are closed off by labels, 1 is claimed.

## microsoft/TypeScript

Found through @andrewbranch.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Use of AI tools to assist you in writing a PR doesn't need disclosure, though you may if you feel that's helpful.  
> from [CONTRIBUTING.md line 22](https://github.com/microsoft/TypeScript/blob/main/CONTRIBUTING.md#L22)

No open bug looks ready to pick up.

Hidden: 15 are not bug reports, 9 have an open PR, 9 are in a project that takes no outside pull requests, 5 are assigned, 1 is closed off by labels, 1 is claimed.

## curl/curl

Found through @bagder.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> We can accept code written with the help of AI into the project, but the code must still follow coding standards, be written clearly, be documented, feature test cases and adhere to all the normal requirements we have.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

> If you asked an AI tool to find problems in curl, you must make sure to reveal this fact in your report.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

No open bug looks ready to pick up.

Hidden: 13 are not bug reports, 4 have an open PR.

## kody-hq/kody

Found through @kentcdodds, @tannerlinsley.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/kody-hq/kody/blob/main/AGENTS.md)

No open bug looks ready to pick up.

Hidden: 12 are not bug reports.

## nodejs/nodejs.org

Found through @joyeecheung, @ljharb.

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

No open bug looks ready to pick up.

Hidden: 13 are not bug reports, 2 are closed off by labels, 2 have an open PR.
