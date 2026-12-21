# fixhunt report

Generated 2026-12-21 by fixhunt 0.2.0 for the people preset. 132 issues worth a look in 20 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [llvm/llvm-project](#llvmllvm-project) | Mentions AI | 72 | 1 | 10 | 0 |
| [python/cpython](#pythoncpython) | Has agent instructions | 77 | 0 | 10 | 0 |
| [mattpocock/skills](#mattpocockskills) | AI allowed with rules | 0 | 0 | 7 | 1 |
| [oxc-project/oxc](#oxc-projectoxc) | AI disclosure required | 80 | 0 | 2 | 0 |
| [earendil-works/pi](#earendil-workspi) | AI allowed with rules | 71 | 0 | 10 | 0 |
| [ggml-org/llama.cpp](#ggml-orgllamacpp) | AI disclosure required | 65 | 1 | 12 | 1 |
| [honojs/hono](#honojshono) | AI allowed with rules | 0 | 1 | 16 | 2 |
| [TanStack/query](#tanstackquery) | AI allowed with rules | 9 | 0 | 3 | 0 |
| [ghostty-org/ghostty](#ghostty-orgghostty) | AI disclosure required | 36 | 1 | 6 | 1 |
| [nodejs/node](#nodejsnode) | Forbids AI | 53 | 0 | 6 | 5 |
| [TecharoHQ/anubis](#techarohqanubis) | Forbids AI | 54 | 0 | 9 | 0 |
| [curl/curl](#curlcurl) | AI allowed with rules | 3 | 0 | 1 | 0 |
| [TanStack/table](#tanstacktable) | AI allowed with rules | 5 | 0 | 9 | 1 |
| [DefinitelyTyped/DefinitelyTyped](#definitelytypeddefinitelytyped) | Has agent instructions | 87 | 0 | 8 | 0 |
| [AtsushiSakai/PythonRobotics](#atsushisakaipythonrobotics) | No AI policy found | 2 | 0 | 1 | 0 |
| [statelyai/xstate](#statelyaixstate) | Has agent instructions | 22 | 0 | 7 | 0 |
| [eslint/eslint](#eslinteslint) | AI disclosure required | 63 | 0 | 0 | 0 |
| [microsoft/TypeScript](#microsofttypescript) | AI disclosure required | 18 | 0 | 0 | 0 |
| [kody-hq/kody](#kody-hqkody) | Has agent instructions | 0 | 0 | 0 | 0 |
| [nodejs/nodejs.org](#nodejsnodejsorg) | No AI policy found | 19 | 0 | 0 | 0 |

## llvm/llvm-project

Found through @joyeecheung.

**AI policy: mentions ai.** AI is mentioned, but no clear rule was found. Read the lines below.

> LLVM AI Tool Use Policy  
> from [https://llvm.org/docs/Contributing.html line 173](https://llvm.org/docs/Contributing.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 78 | normal? (clear steps to reproduce) | [#173814 [clang] Assertion `E->isPRValue() && E->getType()->isIntegralOrEnumerationType()' failed.](https://github.com/llvm/llvm-project/issues/173814) | labelled crash, maintainers marked it confirmed, has steps to reproduce, active in the last 2 weeks |
| 78 | normal? (clear steps to reproduce) | [#111462 [clang++] Assertion `Type <= 3 && "unexpected type"' failed.](https://github.com/llvm/llvm-project/issues/111462) | labelled crash, maintainers marked it confirmed, has steps to reproduce, active in the last 2 weeks |
| 73 | normal? (clear steps to reproduce) | [#154917 [clang] Assertion `(S.getLangOpts().CPlusPlus11 \|\| isCCEAllowedPreCXX11) && "converted constant expression outside C++11 or TTP matching"' failed.](https://github.com/llvm/llvm-project/issues/154917) | labelled crash, maintainers marked it confirmed, has steps to reproduce, active in the last 2 weeks |
| 63 | easy? (small text, docs or message change, clear steps to reproduce) | [#254906 [MLIR] `nvvm.tcgen05.st` with an offset crashes LLVM IR translation for single-block shapes](https://github.com/llvm/llvm-project/issues/254906) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (clear steps to reproduce, open for 5 years) | [#51223 Crash on invalid use of `_Nonnull` attribute through an alias template](https://github.com/llvm/llvm-project/issues/51223) | title describes a bug, maintainers marked it confirmed, has steps to reproduce, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#254600 [clang][analyzer] False negative in cplusplus.NewDelete after std::variant::emplace destroys a std::unique_ptr](https://github.com/llvm/llvm-project/issues/254600) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 50 | normal? (small text, docs or message change, open for 4 years) | [#53414 Clang arrays of overaligned types with size not a multiple of alignment: sizeof mismatches LLVM IR size/GCC size](https://github.com/llvm/llvm-project/issues/53414) | issue type is Bug, active in the last 2 weeks |
| 45 | normal? (a single bug with no special signs) | [#254928 [fuzzer-found] [BasicAA] dereferenceable_or_null is taken as non-null in address spaces where null is valid](https://github.com/llvm/llvm-project/issues/254928) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#254918 [Clang][C++11] Out-of-line conversion operator template definition rejected when dependent enable_if expression is parenthesized](https://github.com/llvm/llvm-project/issues/254918) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#254897 [fuzzer-found][PowerPC] Wrong code at -O2 -mcpu=power9: a reversed vector load is emitted after a store to the memory it reads](https://github.com/llvm/llvm-project/issues/254897) | filed with a bug template, active in the last 2 weeks, 0 comments |

Hidden: 24 are not bug reports, 3 have an open PR, 2 are closed off by labels.

## python/cpython

Found through @sobolevn.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/python/cpython/blob/main/AGENTS.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 71 | normal? (concurrency or race condition, clear steps to reproduce) | [#164174 [free-threading] Shared dict subscript (_PyDict_Subscript / BINARY_OP_SUBSCR_DICT) serializes on PyDictObject.ob_mutex in _PyMutex_LockTimed](https://github.com/python/cpython/issues/164174) | labelled type-bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 63 | normal? (concurrency or race condition, clear steps to reproduce) | [#164139 [free-threading] Per-interpreter GC serializes subinterpreters on global HEAD_LOCK (&_PyRuntime.interpreters.mutex)](https://github.com/python/cpython/issues/164139) | labelled type-bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (a single bug with no special signs) | [#164135 Cross builds for musl miss the configure stack size fixes](https://github.com/python/cpython/issues/164135) | labelled type-bug, has an error log or stack trace, active in the last 2 weeks, 0 comments |
| 60 | normal? (protocol or networking internals) | [#164144 asyncio selector transport can miss a queued TCP reply after a write error](https://github.com/python/cpython/issues/164144) | labelled type-bug, other people hit it too, active in the last 2 weeks, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#164178 IDLE becomes unresponsive when running some existing .py files on Windows (3.15.3 and 3.14.11; 3.15.2 works)](https://github.com/python/cpython/issues/164178) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (1 earlier attempt(s) were closed) | [#118416 etree: Defining the default namespace prefix (`""`) with register_namespace has issues](https://github.com/python/cpython/issues/118416) | maybe fixed, labelled type-bug, has an error log or stack trace, a maintainer confirmed it in a comment, merged PR #163847 mentions it, it may be fixed already |
| 50 | normal? (a single bug with no special signs) | [#163208 Free-threaded `OrderedDict` iterator: `odictiter_nextkey()` frees `di->di_odict` inside its own critical section -> UAF write in `Py_END_CRITICAL_SECTION()`](https://github.com/python/cpython/issues/163208) | labelled type-bug, not triaged yet (pending), other people hit it too, active in the last 2 weeks |
| 50 | normal? (a single bug with no special signs) | [#149697 JIT shim object drops GNU property notes (CET/BTI/PAC) from output binaries](https://github.com/python/cpython/issues/149697) | labelled type-bug, active in the last 2 weeks |
| 50 | normal? (1 earlier attempt(s) were closed) | [#129711 json.dump(x,f) is much slower than f.write(json.dumps(x))](https://github.com/python/cpython/issues/129711) | labelled type-bug, active in the last 2 weeks |
| 48 | normal? (crash with a stack trace to start from) | [#164175 zipfile: corrupt compressed member data raises the decompressor's exception instead of BadZipFile](https://github.com/python/cpython/issues/164175) | title describes a bug, has an error log or stack trace, active in the last 2 weeks, 0 comments |

Hidden: 17 have an open PR, 10 are not bug reports, 3 are assigned.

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
| 66 | normal? (a single bug with no special signs) | [#1405 /implement gets lazy and each [x] AC turns into many continue prompts](https://github.com/mattpocock/skills/issues/1405) | labelled bug, maintainers marked it ready-for-human, active in the last 2 months, 2 comments |
| 65 | normal? (a single bug with no special signs) | [#966 Conflicting statements in `/to-spec`](https://github.com/mattpocock/skills/issues/966) | labelled bug, maintainers marked it ready-for-human, active in the last 2 weeks |
| 64 | normal? (clear steps to reproduce) | [#1399 implement-spec: resolved tickets keep ready-for-agent labels and ticket debris after the run](https://github.com/mattpocock/skills/issues/1399) | filed with a bug template, maintainers marked it ready-for-human, has steps to reproduce, active in the last 2 months |
| 55 | normal? (a single bug with no special signs) | [#1637 wizard: write_env stores values containing ' in a form node and python-dotenv misread](https://github.com/mattpocock/skills/issues/1637) | labelled bug, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#1618 triage: "Verify the claim" runs outsider PR code and reporter repro steps in the maintainer's own shell](https://github.com/mattpocock/skills/issues/1618) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 48 | normal? (clear steps to reproduce) | [#1592 diagnosing-bugs: a green local loop on a bug reported from a deployed copy is read as 'no bug' instead of an environment difference](https://github.com/mattpocock/skills/issues/1592) | title describes a bug, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 40 | normal? (a single bug with no special signs) | [#589 Update "tdd" skill description to match documented workflow](https://github.com/mattpocock/skills/issues/589) | maybe fixed, labelled bug, merged PR #761 mentions it, it may be fixed already, active in the last 2 weeks, 3 comments |

Hidden: 32 are not bug reports.

## oxc-project/oxc

Found through @Brooooooklyn.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Disclose AI usage - Contributors must disclose when AI tools were used and include the model name, version, and reasoning effort level in issues and PRs to reduce maintainer fatigue.  
> from [AGENTS.md line 11](https://github.com/oxc-project/oxc/blob/main/AGENTS.md#L11)

> If the exact model or reasoning effort level is unavailable, state that rather than guessing.  
> from [AGENTS.md line 11](https://github.com/oxc-project/oxc/blob/main/AGENTS.md#L11)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (a single bug with no special signs) | [#31847 react-compiler: A method called on an optional chain in a function passed to a hook is read during render as a cache key](https://github.com/oxc-project/oxc/issues/31847) | issue type is Bug, has an error log or stack trace, active in the last 2 weeks, 0 comments |
| 60 | normal? (a single bug with no special signs) | [#25543 linter: `no-unnecessary-type-assertion` flags inline cast for generic function parameter](https://github.com/oxc-project/oxc/issues/25543) | issue type is Bug, other people hit it too, active in the last 2 weeks, 2 comments |

Hidden: 28 are not bug reports, 10 have an open PR.

## earendil-works/pi

Found through @mitsuhiko.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Submitting AI-generated slop without understanding it is not.  
> from [CONTRIBUTING.md line 17](https://github.com/earendil-works/pi/blob/main/CONTRIBUTING.md#L17)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce) | [#13428 Auto-compaction repeatedly retries failed summaries after each tool call](https://github.com/earendil-works/pi/issues/13428) | labelled bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [#12770 Disposing a session that shares a ModelRuntime breaks virtual models it re-registered ("extension ctx is stale")](https://github.com/earendil-works/pi/issues/12770) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#12483 Failed auto-compaction resumes work and retries indefinitely](https://github.com/earendil-works/pi/issues/12483) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#12242 Compaction summary grows on every update (17k to 164k chars over nine compactions)](https://github.com/earendil-works/pi/issues/12242) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#12150 Invalid codemode call poisons session](https://github.com/earendil-works/pi/issues/12150) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [#10162 Too many input images stop the agent task](https://github.com/earendil-works/pi/issues/10162) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce, 3 earlier attempt(s) were closed) | [#9129 On Windows, bash timeout kill leaves pipeline processes orphaned](https://github.com/earendil-works/pi/issues/9129) | labelled bug, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce) | [#10781 Compaction summaries ignore the transport setting (always WebSocket-first on openai-codex)](https://github.com/earendil-works/pi/issues/10781) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 53 | normal? (clear steps to reproduce, 16 comments, long thread) | [#9656 Mouse wheel scrolls prompt history instead of transcript in fullscreen on Windows + Zellij](https://github.com/earendil-works/pi/issues/9656) | old claim, labelled bug, has steps to reproduce, other people hit it too, old claim with no PR since, ask before starting |
| 48 | normal? (clear steps to reproduce) | [#12827 Startup compiles and evaluates the whole 4.9 MB bundle in one 161 ms block before argv is parsed](https://github.com/earendil-works/pi/issues/12827) | filed with a bug template, not triaged yet (untriaged), has steps to reproduce, active in the last 2 weeks |

Hidden: 16 are not bug reports, 10 are claimed, 2 are assigned, 2 have an open PR.

## ggml-org/llama.cpp

Found through @ggerganov.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> AI usage disclosure: mention: YES / NO - if yes, describe how AI was used  
> from [.github/pull_request_template.md line 14](https://github.com/ggml-org/llama.cpp/blob/master/.github/pull_request_template.md#L14)

> Fill in the "AI usage disclosure" field of the [PR template](.github/pull_request_template.md) truthfully.  
> from [AGENTS.md line 22](https://github.com/ggml-org/llama.cpp/blob/master/AGENTS.md#L22)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce) | [#35402 Eval bug: Muse-Glimmer-1.5-30B + draft-dflash2 on CUDA (Windows): "unparsed peg-native output" server error and unexpected server exits](https://github.com/ggml-org/llama.cpp/issues/35402) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35391 Eval bug: GGUF conversion ignores sentence-transformers `max_seq_length`; all-MiniLM-L6-v2 embeds 512 tokens instead of 256](https://github.com/ggml-org/llama.cpp/issues/35391) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce, a crash in one known place) | [#35366 Misc. bug: llama-server crashes when generating image embeddings with N-gram speculation](https://github.com/ggml-org/llama.cpp/issues/35366) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35359 Misc. bug: cann: HBM pool buffer under-allocation in ggml_cann_group_norm and ggml_cann_max_pool2d](https://github.com/ggml-org/llama.cpp/issues/35359) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35341 Eval bug: RISC-V SpacemiT K3: stack smashing in llama_context::decode on the A100/IME2 path (X100/IME1 fine)](https://github.com/ggml-org/llama.cpp/issues/35341) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#35284 Misc. bug: invalid device: SYCL2](https://github.com/ggml-org/llama.cpp/issues/35284) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (regression, may need bisecting, clear steps to reproduce) | [#34755 [Bug] llama-server crashes with stack overflow (0xc00000fd) on first request when model layers are offloaded to system RAM (regression between b13043 and b13265)](https://github.com/ggml-org/llama.cpp/issues/34755) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (clear steps to reproduce) | [#33871 Eval bug: CUDA illegal memory access on ~20K token prefill with Qwen4-35B-A3B (qwen4exp) when -fa on, OK with -fa off](https://github.com/ggml-org/llama.cpp/issues/33871) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |
| 58 | hard? (performance work, needs profiling, regression, may need bisecting) | [#33251 Misc. bug: Performance regression: Vulkan benchmark slowdown between b12359 and b12774](https://github.com/ggml-org/llama.cpp/issues/33251) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, active in the last 2 weeks |
| 58 | normal? (hard to reproduce, clear steps to reproduce) | [#31509 Eval bug: vulkan: random all-NaN logits on Radeon 680M, gone with integer dot product disabled](https://github.com/ggml-org/llama.cpp/issues/31509) | labelled bug-unconfirmed, not triaged yet (bug-unconfirmed), has steps to reproduce, other people hit it too |

Hidden: 10 have an open PR, 9 are not bug reports, 5 are closed off by labels, 1 is assigned, 1 is claimed.

## honojs/hono

Found through @yusukebe.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> You may use AI to contribute, but it must never waste a maintainer's time or make their work unpleasant.  
> from [docs/CONTRIBUTING.md line 23](https://github.com/honojs/hono/blob/main/docs/CONTRIBUTING.md#L23)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (a single bug with no special signs) | [#5775 JSX: `renderToReadableStream` leaves a nested callback rejection unhandled while a sibling is pending](https://github.com/honojs/hono/issues/5775) | filed with a bug template, has an error log or stack trace, other people hit it too, active in the last 2 weeks |
| 55 | normal? (a single bug with no special signs) | [#5787 Import order in dist varies between builds](https://github.com/honojs/hono/issues/5787) | labelled bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [#5763 SSG: routes with a regexp param are skipped even with `ssgParams`](https://github.com/honojs/hono/issues/5763) | labelled bug, active in the last 2 weeks, 3 comments |
| 55 | normal? (a single bug with no special signs) | [#5759 HTTPException created with `res` can only produce a response once (reused instance returns 500)](https://github.com/honojs/hono/issues/5759) | labelled bug, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5774 `hono/jsx/dom`: an inner `Suspense` stays on its fallback after an outer `Suspense` takes over](https://github.com/honojs/hono/issues/5774) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 53 | hard? (concurrency or race condition) | [#5773 JSX: `ErrorBoundary` renders the fallback for an async component from another realm and misses its rejection](https://github.com/honojs/hono/issues/5773) | filed with a bug template, has an error log or stack trace, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#5771 `stream` and `streamSSE` leave a rejection unhandled when `onError` fails](https://github.com/honojs/hono/issues/5771) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#5712 `bodyLimit()` makes `@hono/node-server` build a full `Request` on every request, including GET](https://github.com/honojs/hono/issues/5712) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 50 | normal? (a single bug with no special signs) | [#5682 `c.json()` in an exported generic function fails declaration emit with TS7056 since 4.13.19](https://github.com/honojs/hono/issues/5682) | filed with a bug template, other people hit it too, active in the last 2 weeks, 3 comments |
| 50 | normal? (a single bug with no special signs) | [#5576 LinearRouter parameter parsing with colons in parameter names](https://github.com/honojs/hono/issues/5576) | filed with a bug template, other people hit it too, active in the last 2 weeks, 2 comments |

Hidden: 11 are not bug reports, 9 are claimed, 1 has an open PR.

## TanStack/query

Found through @tannerlinsley.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> I have followed the [AI contribution policy](https://github.com/TanStack/query/blob/main/AI_POLICY.md) and fully understand the code in this pull request, including any code generated with AI assistance.  
> from [.github/pull_request_template.md line 9](https://github.com/TanStack/query/blob/main/.github/pull_request_template.md#L9)

> Their requirements apply to AI-assisted contributions.  
> from [AGENTS.md line 5](https://github.com/TanStack/query/blob/main/AGENTS.md#L5)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | normal? (clear steps to reproduce, 2 earlier attempt(s) were closed) | [#10751 `queryOptions` built via currying breaks SolidJS' Reactivity](https://github.com/TanStack/query/issues/10751) | filed with a bug template, has steps to reproduce, has an error log or stack trace, other people hit it too |
| 45 | normal? (clear steps to reproduce, 2 earlier attempt(s) were closed) | [#11358 solid-query: STRICT_READ_UNTRACKED on Solid 2 — client()/options() read in component body (useMutation, useBaseQuery)](https://github.com/TanStack/query/issues/11358) | old claim, filed with a bug template, has steps to reproduce, old claim by @LeonxLJX with no PR since, ask before starting, active in the last 6 months |
| 37 | normal? (a single bug with no special signs) | [#9824 [svelte] Why can't I bind to a `createQuery` result?](https://github.com/TanStack/query/issues/9824) | old claim, filed with a bug template, old claim by @ArjunCodess with no PR since, ask before starting, active in the last 6 months, 2 comments |

Hidden: 29 have an open PR, 5 are not bug reports.

## ghostty-org/ghostty

Found through @mitchellh.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> All AI usage in any form must be disclosed.  
> from [AI_POLICY.md line 5](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md#L5)

> I include this section to be transparent about the project's usage about AI for people who may disagree with it, and to address the misconception that this policy is anti-AI in nature.  
> from [AI_POLICY.md line 63](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md#L63)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 54 | normal? (clear steps to reproduce) | [#14837 When a FUSE mount is not responding, Ghostty becomes unusable (Linux)](https://github.com/ghostty-org/ghostty/issues/14837) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 months |
| 53 | normal? (clear steps to reproduce) | [#15662 Abusing right click, makes the right click state stuck](https://github.com/ghostty-org/ghostty/issues/15662) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | hard? (security sensitive, clear steps to reproduce) | [#15603 kitty graphics (t=t): file-existence oracle, blocking openFile without O_NONBLOCK, and premature delete_path before regular-file check](https://github.com/ghostty-org/ghostty/issues/15603) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 51 | easy? (small text, docs or message change) | [#3076 Colorized macOS icon doesn't render certain colors correctly](https://github.com/ghostty-org/ghostty/issues/3076) | issue type is Bug, other people hit it too, active in the last 2 months |
| 48 | normal? (clear steps to reproduce) | [#15110 GTK: Default keybindings (Ctrl+Shift+V/C/W/T/etc.) do not work on non-Latin keyboard layouts (Russian, etc.)](https://github.com/ghostty-org/ghostty/issues/15110) | filed with a bug template, has steps to reproduce, active in the last 2 weeks |
| 34 | normal? (clear steps to reproduce) | [#15496 Flatpak: terminal fails to start, Flatpak.HostCommand failed: No file descriptor for handle N (flatpak 1.18.6)](https://github.com/ghostty-org/ghostty/issues/15496) | maybe fixed, filed with a bug template, has steps to reproduce, merged PR #15489 mentions it, it may be fixed already, active in the last 2 months |
| 33 | normal? (clear steps to reproduce) | [#15296 macOS: touch swipes on a touchscreen MacBook Pro are reported as clicks, not wheel events, when mouse reporting is on](https://github.com/ghostty-org/ghostty/issues/15296) | maybe fixed, filed with a bug template, has steps to reproduce, commit 40279a4 mentions it, it may be fixed on a branch already, active in the last 2 weeks |
| 33 | normal? (clear steps to reproduce, 36 comments, much history to read) | [#4504 macOS: Font rendering inconsistencies depending on monitor DPI](https://github.com/ghostty-org/ghostty/issues/4504) | maybe fixed, issue type is Bug, has steps to reproduce, merged PR #9432 mentions it, it may be fixed already, active in the last 2 weeks |

Hidden: 17 are not bug reports, 12 have an open PR, 2 are claimed, 1 is assigned.

## nodejs/node

Found through @joyeecheung, @ljharb, @robpalme.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The AI agent is not permitted to create pull requests, open issues, post comments, respond to reviews, or push commits without ongoing human oversight.  
> from [AGENTS.md line 15](https://github.com/nodejs/node/blob/main/AGENTS.md#L15)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce) | [#68442 cli: --config-file does not escape spaces or quotes in ConfigReader::GetNodeOptions(), breaking values with spaces and mis-tokenizing quotes](https://github.com/nodejs/node/issues/68442) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 50 | normal? (1 earlier attempt(s) were closed) | [#67964 async_hooks: a promiseResolve hook that calls a native binding turns a caught ESM evaluation error into a fatal exit](https://github.com/nodejs/node/issues/67964) | filed with a bug template, other people hit it too, active in the last 2 weeks, 1 comment |
| 46 | hard? (clear steps to reproduce, 19 comments, long thread) | [#50871 Subdomains on localhost return ENOTFOUND on some OS.](https://github.com/nodejs/node/issues/50871) | filed with a bug template, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 45 | hard? (concurrency or race condition) | [#68460 sea: v24.24.0 darwin-x64 binary has too little Mach-O header room for postject, so the SEA fails with "unsupported thread-local, larger than 4GB"](https://github.com/nodejs/node/issues/68460) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#68441 permission: process.permission.drop('env') clears dropped_ and re-grants previously dropped default env vars like TZ](https://github.com/nodejs/node/issues/68441) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#68437 fs: glob POSIX character class [:print:] has inverted polarity (matches control characters instead of printable characters)](https://github.com/nodejs/node/issues/68437) | filed with a bug template, active in the last 2 weeks, 1 comment |
| 45 | normal? (a single bug with no special signs) | [#68434 assert: deepEqual() treats right-side null as equal to any left-side array element in loose mode](https://github.com/nodejs/node/issues/68434) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | normal? (a single bug with no special signs) | [#68388 Line coverage goes negative if a line is hit 2^31 times or more](https://github.com/nodejs/node/issues/68388) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | hard? (security sensitive, needs design or discussion first) | [#68376 http: server accepts requests with an invalid or repeated Host header (RFC 9112 requires a 400)](https://github.com/nodejs/node/issues/68376) | filed with a bug template, active in the last 2 weeks, 0 comments |
| 45 | hard? (security sensitive, hard to reproduce) | [#66845 Intermittent crash on out/doc/llms.txt target on RISC-V](https://github.com/nodejs/node/issues/66845) | title describes a bug, other people hit it too, active in the last 2 weeks, 2 comments |

Hidden: 11 have an open PR, 9 are not bug reports, 8 are closed off by labels, 1 is claimed.

## TecharoHQ/anubis

Found through @Xe.

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> The Anubis project does not accept documentation changes authored by AI agents.  
> from [AGENTS.md line 27](https://github.com/TecharoHQ/anubis/blob/main/AGENTS.md#L27)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce) | [#2181 Add "Y'mhitra" to CI spellcheck list](https://github.com/TecharoHQ/anubis/issues/2181) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#2087 Difficulty 5 takes 5 minutes](https://github.com/TecharoHQ/anubis/issues/2087) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#1714 Can't read timestamp with fail2ban](https://github.com/TecharoHQ/anubis/issues/1714) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 49 | normal? (clear steps to reproduce, a crash in one known place) | [#2161 Panic on challenge page when Accept-Language resolves to Thai (simplified_explanation not found in language "th")](https://github.com/TecharoHQ/anubis/issues/2161) | filed with a bug template, has steps to reproduce, active in the last 2 months, 2 comments |
| 49 | normal? (clear steps to reproduce) | [#2133 Anubis + PHP ends up in double_spend error](https://github.com/TecharoHQ/anubis/issues/2133) | filed with a bug template, has steps to reproduce, active in the last 2 months, 1 comment |
| 49 | normal? (clear steps to reproduce) | [#2100 BotStopper cookie verification failure on iPhone 17 – iOS 26.6](https://github.com/TecharoHQ/anubis/issues/2100) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 months |
| 49 | normal? (clear steps to reproduce) | [#1749 Anubis only serves difficulty 6 challenges after a few hours of uptime](https://github.com/TecharoHQ/anubis/issues/1749) | filed with a bug template, has steps to reproduce, active in the last 2 months, 1 comment |
| 49 | normal? (clear steps to reproduce) | [#1247 Browser verification triggers for specific type of media](https://github.com/TecharoHQ/anubis/issues/1247) | filed with a bug template, has steps to reproduce, other people hit it too, active in the last 2 months |
| 44 | normal? (clear steps to reproduce) | [#2045 Debian package overwrites /etc/anubis/default.env on upgrade](https://github.com/TecharoHQ/anubis/issues/2045) | filed with a bug template, has steps to reproduce, active in the last 2 months |

Hidden: 26 are not bug reports, 2 have an open PR, 2 are claimed, 1 is assigned.

## curl/curl

Found through @bagder.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> We can accept code written with the help of AI into the project, but the code must still follow coding standards, be written clearly, be documented, feature test cases and adhere to all the normal requirements we have.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

> If you asked an AI tool to find problems in curl, you must make sure to reveal this fact in your report.  
> from [curl policy (curated)](https://curl.se/dev/contribute.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce) | [#24598 CONNECT tunnel reused across different custom `Proxy-Authorization` headers](https://github.com/curl/curl/issues/24598) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 17 are not bug reports, 3 have an open PR.

## TanStack/table

Found through @tannerlinsley.

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> I fully understand the code in this pull request, including any code generated with AI assistance.  
> from [.github/pull_request_template.md line 9](https://github.com/TanStack/table/blob/main/.github/pull_request_template.md#L9)

> Its contribution, development, testing, pull request, and changeset requirements apply to AI-assisted work as well as human-authored work.  
> from [AGENTS.md line 4](https://github.com/TanStack/table/blob/main/AGENTS.md#L4)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 45 | normal? (clear steps to reproduce) | [#6524 Column visiblity feature broken in combination with React compiler](https://github.com/TanStack/table/issues/6524) | filed with a bug template, has steps to reproduce, active in the last 6 months, 1 comment |
| 44 | normal? (clear steps to reproduce, open for 3 years) | [#4797 Manual Pagination doesnt reset PageIndex when Manual Column Filtering. (server-side, v8)](https://github.com/TanStack/table/issues/4797) | filed with a bug template, has steps to reproduce, active in the last 2 months |
| 43 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#6243 Chrome renderer freeze when TanStack row model gates a Suspense child](https://github.com/TanStack/table/issues/6243) | filed with a bug template, has steps to reproduce, 0 comments |
| 43 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#6061 sortUndefined and Excel like sorting](https://github.com/TanStack/table/issues/6061) | filed with a bug template, has steps to reproduce, 2 comments |
| 43 | normal? (clear steps to reproduce) | [#5594 Grouping by not using subRows](https://github.com/TanStack/table/issues/5594) | filed with a bug template, has steps to reproduce, 3 comments |
| 43 | normal? (clear steps to reproduce, open for 3 years) | [#5162 custom Data within expanding example Crashing browser](https://github.com/TanStack/table/issues/5162) | filed with a bug template, has steps to reproduce, other people hit it too |
| 43 | normal? (clear steps to reproduce, open for 3 years) | [#4929 Infinite loop caused by combining virtual scroll and grouping](https://github.com/TanStack/table/issues/4929) | filed with a bug template, has steps to reproduce, other people hit it too |
| 40 | normal? (clear steps to reproduce) | [#6577 Tanstack v9 still doesn't really support react compiler](https://github.com/TanStack/table/issues/6577) | filed with a bug template, has steps to reproduce, active in the last 6 months |
| 33 | hard? (clear steps to reproduce, 20 comments, long thread) | [#4794 unnecessary rerenders of every row and cell in examples/react/editable-data](https://github.com/TanStack/table/issues/4794) | filed with a bug template, has steps to reproduce, other people hit it too, 20 comments, long thread |
| 30 | normal? (clear steps to reproduce) | [#6601 [v9] Data update from external source doesn't trigger rerenders in components with table object references](https://github.com/TanStack/table/issues/6601) | maybe fixed, filed with a bug template, has steps to reproduce, other people hit it too, merged PR #6631 mentions it, it may be fixed already |

Hidden: 15 have an open PR.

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

Hidden: 16 are not bug reports, 3 have an open PR.

## statelyai/xstate

Found through @davidkpiano.

**AI policy: has agent instructions.** The project ships instructions for coding agents, so AI help is expected there.

> AGENTS.md gives instructions to coding agents  
> from [AGENTS.md](https://github.com/statelyai/xstate/blob/next/AGENTS.md)

> CLAUDE.md gives instructions to coding agents  
> from [CLAUDE.md](https://github.com/statelyai/xstate/blob/next/CLAUDE.md)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 44 | normal? (clear steps to reproduce) | [#5057 Bug: "An inline child actor cannot be persisted." error.](https://github.com/statelyai/xstate/issues/5057) | maybe fixed, old claim, labelled bug, has steps to reproduce, other people hit it too, merged PR #5742 mentions it, it may be fixed already |
| 44 | normal? (clear steps to reproduce) | [#4860 Bug: Bug with After event on restoring snapshot](https://github.com/statelyai/xstate/issues/4860) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5916 mentions it, it may be fixed already, active in the last 2 months |
| 44 | normal? (clear steps to reproduce, a crash in one known place) | [#4645 Bug: React fash refresh crashes with element reference in machine context](https://github.com/statelyai/xstate/issues/4645) | maybe fixed, labelled bug, has steps to reproduce, merged PR #5744 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5945 Bug (v6): an `xstate/fsm` `always` transition that changes nothing loops forever](https://github.com/statelyai/xstate/issues/5945) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5947 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce, 1 earlier attempt(s) were closed) | [#5896 Bug: targeting the machine root runs root entry without root exit (v5 and v6)](https://github.com/statelyai/xstate/issues/5896) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5898 mentions it, it may be fixed already, active in the last 2 months |
| 29 | normal? (clear steps to reproduce) | [#5892 [v6] Bug: restoring an Effect actor can lose a completed child's reply](https://github.com/statelyai/xstate/issues/5892) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5891 mentions it, it may be fixed already, active in the last 2 months |
| 25 | normal? (clear steps to reproduce) | [#5725 @xstate/effect: alpha.2 publish failed (E404), join on a machine types its error as unknown, typed oxlint plugin port](https://github.com/statelyai/xstate/issues/5725) | maybe fixed, title describes a bug, has steps to reproduce, merged PR #5726 mentions it, it may be fixed already, active in the last 6 months |

Hidden: 10 are not bug reports, 5 have an open PR.

## eslint/eslint

Found through @nzakas.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> ESLint's [AI Usage Policy](docs/src/contribute/ai-policy.md) requires that AI-assisted contributions be disclosed.  
> from [AGENTS.md line 7](https://github.com/eslint/eslint/blob/main/AGENTS.md#L7)

> Whenever you (an AI) create content on GitHub for this project, you must include a disclosure, using the name of the model actually producing the content (for example, `Claude Opus 5`):  
> from [AGENTS.md line 7](https://github.com/eslint/eslint/blob/main/AGENTS.md#L7)

No open bug looks ready to pick up.

Hidden: 25 are not bug reports, 8 have an open PR, 4 are assigned, 2 are closed off by labels, 1 is claimed.

## microsoft/TypeScript

Found through @andrewbranch.

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Use of AI tools to assist you in writing a PR doesn't need disclosure, though you may if you feel that's helpful.  
> from [CONTRIBUTING.md line 22](https://github.com/microsoft/TypeScript/blob/main/CONTRIBUTING.md#L22)

No open bug looks ready to pick up.

Hidden: 18 are not bug reports, 10 are in a project that takes no outside pull requests, 7 have an open PR, 5 are assigned.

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

Hidden: 13 are not bug reports, 2 have an open PR, 2 are closed off by labels.
