# Remediation: Troubleshoot Report (issue 1558, `asks outstanding` and a never-created Coordinator ledger)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/REPORT.md

## Summary

The reader `_read_world` in `src/superclaude/cli/asks/decision_commands.py` (lines 224-227) marks the Coordinator's own ledger `.dev/decisions/Coordinator.jsonl` as `missing_source` whenever the file is absent, so a workspace whose ledger was never created fails with exit 3 the same way as one whose ledger was deleted, and the failure hides the open worker questions that the view does fold in. Nothing creates the file when a workspace is made; the first write creates it. The fix keeps a creation marker outside the checkout, sets it wherever the Coordinator ledger is written, makes the reader fail only when the marker exists and the file is gone, and adds a repeat-safe `asks create-ledger` command that workspace setup can call once. This follows the owner's direction of 2026-12-22 (empty ledger at workspace creation plus a creation marker). The Coder-side call to the new command is a separate change in the repository IronbellyOrg/Coder and is not edited here. Writers that recreate a deleted file (`asks answer`) keep that behaviour, and `asks answer` and `asks decided` also call `_read_world`, but they strip the own-source `missing_source` problem in `_damage`, so they stay unchanged.

## Files

- `src/superclaude/cli/asks/decision_store.py` — add `created_marker(ledger, state_home=None)` returning `state_base(state_home)/superclaude/decisions-created/<root_key(ledger)>.json`, `mark_created(ledger)` (nothing when the marker exists, else `write_atomic` of a small JSON record inside `private_umask`) and `was_created(ledger)` (`os.path.lexists` of the marker; a present but unreadable marker still counts as created); call `mark_created(source)` in `_append_locked` right after the successful `os.open`, only when `source.name == "Coordinator.jsonl"`, on every call, swallowing `OSError` because the line is durable
- `src/superclaude/cli/asks/decision_commands.py` — in `_read_world` make the file-absent override fire only when `was_created(own)` is true, otherwise keep the empty result of `read_source`; add the `asks create-ledger` command (find the Coordinator checkout with `coordinator_checkout`, take `private_umask()` and `locked(...)` with the symlink and network-disk guards of `append`, open the file without truncating with mode 0o600, fsync the file and its folder, then `mark_created`; a file with a marker does nothing and exits 0, a file without a marker only gains the marker, a missing file with a marker exits 3 `missing_source` and is not recreated; print one JSON line with the outcome and exit 3 with a reason token on any failure)
- `src/superclaude/cli/asks/commands.py` — register the new command beside lines 299-303
- `tests/asks/test_decision_view.py` — make the `Cmd.coordinator` fixture (lines 1042-1045) also mark the ledger it creates; add never-created cases (plain and `--if-changed` exit 0 with the worker question listed), a marker-survives-deletion-of-the-folder case, an unmarked existing file case
- `tests/asks/test_decision_store.py` — marker set by `append`, `_append_batch` and `_put` for `Coordinator.jsonl` and not for a worker ledger; `create-ledger` run twice, with an unmarked file, with a marker and no file, with the marker write failing and then a rerun
- `tests/asks/conftest.py` — an autouse fixture pointing `XDG_STATE_HOME` at a temporary folder so no test writes a marker into the real home
- `docs/user-guide/cli-groups.md` — narrow line 145 from "absent" to "deleted after creation" and add a row for `create-ledger`
- `docs/reference/decision-ledger.md` — add a clarification to the `missing_source` row at line 124
- `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` — narrow the wording at lines 175, 516 and 685 and state that a never-created ledger reads as empty

## Acceptance

- `superclaude asks outstanding` and `superclaude asks outstanding --if-changed` exit 0 on a Coordinator checkout whose ledger was never created, list the open worker questions, and print the empty-list forms when there are none.
- After the ledger was created through `create-ledger` or any write, deleting it (or the whole `.dev/decisions/` folder) makes both forms exit 3 with `outstanding: failed missing_source`.
- `asks create-ledger` run twice exits 0 both times and changes nothing the second time; it never recreates a deleted marked ledger and exits 3 in that case.
- A crash or failure between creating the file and writing the marker leaves a state that reads normally, and a rerun of `create-ledger` or the next append writes the marker.
- `tests/asks/test_decision_view.py::test_a_deleted_coordinator_source_exits_3_with_missing_source` and `tests/asks/test_decision_authority.py::test_the_first_answer_creates_a_missing_coordinator_source` keep passing.
- Hardening proof for the persisted-state boundary: the new never-created and deleted cases run the real `asks outstanding` through `asks_group`, and each is observed to fail with the reader line reverted and to pass with the fix.
- The change is limited to the files listed under Files.
- No new lint or type errors are introduced, and `uv run pytest tests/asks -q` passes.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/tier1-hypothesis.md
- Impact (graph:stale, advisory false): /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/impact/impact.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/issues/1558/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: advisory
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
