# [FEATURE] Sweep Engine follow-ups from issue 1210: seven small fixes and two rules to confirm

## Issue body

**TL;DR.** The Sweep Engine build of issue #1210 left seven small follow-ups and two rules that still wait for the owner's confirmation; this issue collects them so they are not lost in the developer guide. The reader fixes the checklist items one by one (each is small) and asks the owner for D1 and D2.

**Priority.** Medium: degraded edge-case behaviour with workarounds (manual runs from one checkout, operator care); nothing here blocks the engine or the sweep today.

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: Keep the retry rule of at most two attempts per cycle for an engine module? | `D1-a` keep it; `D1-b` change the bound; `D1-c` leave it | `D1-a` (implemented as the #1210 plan recommends; no owner answer yet) |
| D2: Keep counting a `latest.json` that was not written as `degraded`? | `D2-a` keep it; `D2-b` count it as a failure; `D2-c` leave it | `D2-a` (implemented as the #1210 plan recommends; no owner answer yet) |

## What was tried
- VERIFIED: the #1210 build (plan `TASK-WF-designSpec-20261211-122459`, 19 tasks, final review pass) recorded these items in `docs/developer-guide/sweep-engine.md`, section "Open items for the owner", item 2 (a to e), and in its task notes (the two Medium items). None was fixed in #1210; the owner chose on 2026-12-12 to file them ("file the follow-ups").
- Items, each UNVERIFIED as a live failure (found by reading code and tests, not by a live run):
  - [ ] (a) A manual `superclaude asks relay` run from another checkout can close a different root's transcript asks.
  - [ ] (b) Wrap the `ValueError` raised by `probes._orca` so the probe fails open instead of crashing.
  - [ ] (c) A payload without `scope.root` should count as coverage unknown.
  - [ ] (d) `asks ... check` stamps `last_scan_at` before any send happens.
  - [ ] (e) The precheck's 120-second budget starts only after the interpreter has started.
  - [ ] (f) Medium, from Task 16: the paid-harness argv enumerator skips one `automations create` call that is built from a spread list, so the engine allowlist check cannot see it.
  - [ ] (g) Medium, from Task 15: `RUN_LEDGER_ORCA` enforces a cursor shape that the run-ledger code never checks; settle it before any runtime check of those calls.

## Relevant files and links
- Issue #1210 and its pull request (branch `ironbelly/issue-1210`). Re-check: `gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-1210 --state all`.
- Guide: `docs/developer-guide/sweep-engine.md` ("Open items for the owner", "Follow-ups FU-1 to FU-9").
- Code: `src/superclaude/cli/engine/` (allowlist, worker, state), `src/superclaude/cli/asks/` (relay, store, policy, module), `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/ledger.py`.
- Task notes of the build: `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/` (Task 15 and Task 16 notes).

## Done when
- [ ] Each of items (a) to (g) is fixed with a test that fails before the fix, or closed with a written reason; proof: `uv run pytest tests/engine tests/asks tests/sweep -q` passes.
- [ ] The owner has answered D1 and D2, and the guide's open-items section says so.

## Pick-up note
- Items are independent; a worker may fix them in one pull request or several.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation back on as part of this; both are owner decisions listed in the guide.
- Never pass Orca link flags; open pull requests only against IronbellyOrg/IronClaude.

<!-- issue-template: lite -->

## Comments

(none)

## Merged pull requests

- #1325 | feat(engine): Sweep Engine stage 1, one engine for run frequency and shared functions (issue 1210) | 2026-12-12T19:46:15Z | docs/developer-guide/sweep-engine.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/cli/asks/{commands,module,policy,relay,store}.py, src/superclaude/cli/engine/{__init__,allowlist,cli,clock,contract,orca}.py
- #1318 | fix(contract): count a coordinator's relay of the owner's own words as a Ruling (#1078) | 2026-12-12T12:35:48Z | none
- #1320 | fix(pr-submit): hold the merge guard for the whole run, not only while a fix cycle runs (issue 1047) | 2026-12-12T06:04:51Z | none
- #1317 | docs(contract): WC-18 states no unverified peer discovery route or reply wait (issue 1302) | 2026-12-12T03:45:05Z | plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/core/HOW-WE-WORK.md, src/superclaude/core/WORKER-CONTRACT.md, tests/core/test_how_we_work_routing_table.py, tests/skills/test_worker_contract.py
- #1313 | fix(hooks): send helpers a helper-sized Pragmatic style that keeps them saving required files (issue 1273) | 2026-12-12T01:18:43Z | Makefile, docs/developer-guide/{review-severity-rule,technical-architecture}.md, docs/memory/reflect/deviation-patterns-issue-1273.md, docs/testing/master-51f0c9a1/user/{D05-plan-implement-troubleshoot,D08-hooks-freshness-pragmatic}.md, src/superclaude/cli/{install_hooks,pragmatic_helper}.py, src/superclaude/hooks/scripts/pragmatic-subagent.js, src/superclaude/output-styles/{pragmatic-helper,pragmatic}.md, tests/cli/{test_install_keep,test_install_user_setup,test_pragmatic_helper}.py, tests/hooks/test_pragmatic_subagent.py, tests/unit/test_cli_install.py

## Commits

- 258b94143431ae099a97ab6131aa32bd3b0b9f8f | git log --name-only
- 8504c4e0940cb2be1c525739255aa6ee14c5ad93 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- ccf0bcb7822ba73605535c4d5489a4fa366b02f5 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 08ff6e08ded413c3948a62febb12f339353ae1b6 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 4aeeda133dd5bf6f4cd7072a97ab2c498e68f02e | src/superclaude/cli/engine/worker.py, tests/engine/fake_modules.py, tests/engine/test_worker.py
- 047ecc0d3d3b004648215ab9f929f94daccb9ccc | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 14fa99cf729feddea5aee574fa3ebb3de22f866e | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- f29ba4fe2ce2ca1e1799993d9c903f87fa92d9de | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- d56b1a9c986436badf97c0806e02fc8301ed2b74 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 172055cc00c0eb0a11dc131f33b9618fc8cd6b2f | src/superclaude/cli/engine/worker.py, tests/engine/fake_modules.py, tests/engine/test_worker.py
- 70fcd3bc17cc563ce839dae0cd5e8fdb29fafaa9 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 66c6385d3e9f71ad7adfa61ff9c6c8cb504dc67a | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 1969fe6010375d099d232ccac134f0476902174f | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 3e0ddb52cf17d3524be155db363cfdb970c1c3d2 | src/superclaude/cli/engine/schedule.py, src/superclaude/cli/engine/worker.py, tests/engine/fake_modules.py, tests/engine/test_cli.py, tests/engine/test_schedule.py, tests/engine/test_worker.py
- 5d639ea686b84dd3f30f9653e8fc3109cb336b62 | git log --name-only
