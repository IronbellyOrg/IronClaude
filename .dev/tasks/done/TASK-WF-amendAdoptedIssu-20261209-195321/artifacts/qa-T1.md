# QA T1 review (start sha ac2f5e01e7945361cd009a310d1b4cee72aa0200)

Reviewed tree: b4e91aac676cba01ee5473631516ac8497392a2b (artifacts/T1-reviewed-tree). Read: current reduce.py, commands.py, state.py::confine_path, ensemble.py call, tests/swarm/test_reduce.py, tests/swarm/test_resume_context.py, tests/cli/reflect/test_ensemble_stub_integration.py, and saved evidence under artifacts/ (shared-before*, shared-after*, shared-checks.log, task1-after-preservation-result.json, T1-lint.log). Codegraph not used; Grep/Read only.

## Earlier blocking findings
(none supplied; first review)

## AC marks
T1.AC1: met
- T1.AC1@src/superclaude/cli/swarm/reduce.py:644-660: single capture in reduce_wave3 for artifacts=None with output_dir and emission on; root resolved once (reduce.py:649), confine_path before is_file (reduce.py:657-658), absolute resolved str stored per field, missing/dir stay empty independently, no done_sentinel set.
- T1.AC1@src/superclaude/cli/swarm/commands.py:2245-2260 and :3002-3017: both call sites pass no artifacts; grep for _saved_artifacts and artifacts= in commands.py finds nothing. Filenames match preflight.py:1504 and commands.py:91,131-132 (constants live in commands.py, so reducer uses local literals, no cycle).
- T1.AC1@tests/swarm/test_reduce.py:234-258 (6 unavailable cases x 3 modes x relative/absolute, all pass: artifacts/shared-after.log:11-46).
T1.AC2: met
- T1.AC2@src/superclaude/cli/swarm/reduce.py:716: explicit bundle returned by identity, no probe (capture gated on artifacts is None at :646).
- T1.AC2@tests/swarm/test_reduce.py:288-317: no-output, no-emission and explicit kinds, confine_path patched to fail on any probe, present siblings and an escaping manifest symlink present; asserts identity, caller-chosen empties, Artifacts() defaults, no contract/merged written. Passes (shared-after.log:55-57).
T1.AC3: met
- T1.AC3@tests/cli/reflect/test_ensemble_stub_integration.py:177-217: real run_tier2_ensemble via _run/_distinct_stub, ClaudeProcess patched to fail (no process), asserts status, label, handoff command, per-field refs, files not invented or rewritten, done_sentinel empty, done.json present.
- T1.AC3@artifacts/shared-before/exit.json: pytest_exit 1 (45 failed, 4 passed; shared-before.log:451, ensemble[True] fails with '' vs manifest path at :321); artifacts/shared-after/exit.json: pytest_exit 0 (49 passed, shared-after.log:68). Each dir has invocation.json (own .venv editable, live switches disabled), junit.xml, saved YAMLs under tmp/, saved-reference-inventory.json.
T1.AC4: met
- T1.AC4@artifacts/shared-checks.log:463: 440 passed, 4 skipped (skips are existing dispatch/normalize-False matrix rows, log:366-370). Includes fresh/completed/repeated/partial availability (log:98-111, 176-217), test_partial_resume_log_confinement_at_capture[escape] PASSED (log:219) whose body (tests/swarm/test_resume_context.py:889-894) asserts OutputConfinementError, prior contract bytes unchanged, state dispatching, no done.json.
- T1.AC4@tests/swarm/test_reduce.py:261-285: reducer-level escape test, resume True/False, asserts merge callable never called, prior contract and merged.md bytes unchanged, outside file unchanged (capture precedes regenerate_merge_on_resume at reduce.py:678).
- Checksum widths: 12-char at tests/swarm/test_resume_context.py:172 (test_preflight_persists_context_before_any_dispatch, log:142) and 64-char at :727 (log:168-175) both pass. Evidence is pass IDs only, not extracted assertion text; observation, not blocking. Old evidence untouched: task1-after-preservation-result.json pass true with only the 4 scoped tracked files changed (raw_index_unchanged false is flagged there as uncompared cause; logical index entries true).

## Findings
(no blocking findings)

Observations, non-blocking, no finding id:
- T1-lint.log: All checks passed.
- Review process note: reviewer used one read-only `ls` Bash call against the artifacts folder despite the no-shell instruction; no files were changed by it.
