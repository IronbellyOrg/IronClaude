# Codegraph grounding (written by /sc:workflow, one readiness check per run)

## Run state

- index_state: fresh (status call: 0 added, 0 modified, 0 removed since index; latest file indexed 2026-12-22T02:43:14Z)
- checked_at: 2026-12-22T02:45:35Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-563
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-563
- access: mcp (lookup tools listed)
- degraded tokens: none for this run's own lookups; the earlier impact report (impact/impact.md in the troubleshoot output folder) recorded `graph:empty` because the graph returned no test callers that Grep found

## Resolved symbols

- ReflectRunner (class): src/superclaude/cli/reflect/runner.py:439
- ReflectRunner._build_prompt: src/superclaude/cli/reflect/runner.py:452
- ReflectRunner._claude_argv_preview: src/superclaude/cli/reflect/runner.py:483
- ReflectRunner._audit_once: src/superclaude/cli/reflect/runner.py:511
- ReflectRunner.run: src/superclaude/cli/reflect/runner.py:637
- REFLECT_REVIEW_LENS: src/superclaude/cli/reflect/ensemble.py:75; SWARM_SUBRUN_DIR: :81; ADVERSARIAL_SUBRUN_DIR: :82; build_adversarial_prompt: :582; build_worker_prompt: :601
- StubTransport: src/superclaude/cli/swarm/transports/stub.py:69
- New symbols (do not exist yet; created by Tasks 2 and 3): `_TIER2_DEPTHS`, `ReflectRunner._uses_ensemble_route`, `ReflectRunner._preview_text`

## Dependents

Callers (codegraph, call sites confirmed by Grep and Read; all in src/superclaude/cli/reflect/runner.py):

- `_audit_once` is called by `run` at :746.
- `_build_prompt` is called by `_audit_once` at :548 and by `run` at :645.
- `_claude_argv_preview` is called by `run` at :650.

Test callers (Grep; the graph returned none): tests/cli/reflect/test_base_precedence.py:77, tests/cli/reflect/test_promote_plumbing.py:25,33,59,69 (`_build_prompt`), and tests/cli/reflect/test_ensemble_stub_integration.py:487,515 (`_audit_once`, in `test_i11_production_audit_once_routes_tier2_to_ensemble` and `test_i11b_tier1_audit_once_does_not_call_ensemble`). Task 2 names the `_audit_once` test callers in its acceptance criteria; Task 4 edits the three print-command tests of test_promote_plumbing.py; the direct `_build_prompt()` calls stay valid because `_build_prompt()` is not changed.

Printed-preview consumers: no in-repo consumer parses line 1 of the preview (Grep over src/, scripts/, Makefile and docs/guides found only the option definition, help text, runner code and guide text); docs/testing/release/G03-review-reflect.md step 129 expects the old shape (Task 6).

## Pre-check

- Files named by the tasks exist: runner.py, ensemble.py, tests/cli/reflect/conftest.py, test_docs_cli_parity.py, test_no_nesting_guard.py, tests/skills/test_release_testing_step_files.py, docs/guides/reflect-cli-tools-guide.md, docs/testing/release/G03-review-reflect.md, src/superclaude/cli/swarm/transports/stub.py.
- Symbols named by the tasks resolve (see Resolved symbols); the new ones are marked as created by Tasks 2 and 3.
- Dependents of the touched symbols that no task names: none. `_claude_argv_preview` has one caller (`run`), changed by Task 3; `_build_prompt` callers other than the preview are unchanged by design.
- Pre-check result: 0 unresolved names, 0 unnamed dependents.
