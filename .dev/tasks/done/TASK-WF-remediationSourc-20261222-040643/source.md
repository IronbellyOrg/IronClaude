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

## Revision 1 (findings of the plan review of the first package; these lines replace any earlier line they contradict)

Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/reflect/pre-remediationSourc-20261222020833/REPORT.md. The first plan from the text above was reviewed with 5 blocking, 4 medium and 0 note findings. The new plan must fix the blocking findings below and must not repeat the defects of the medium ones.

Blocking findings to fix (each is a change to the requirements above):

- Command-list pins (D-001). Adding the tenth command `create-ledger` breaks two existing tests in `tests/asks/test_asks.py`: `test_the_asks_group_has_the_relay_retire_status_check_repair_retire_copy_outstanding_answer_and_decided_commands_only` (lines 1563-1574, an exact set of nine names) and `test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names` (lines 1577-1597, the sorted `asks --help` list). The file `tests/asks/test_asks.py` is added to the Files list; both pins gain `create-ledger`, which sorts between `check` and `decided` in the help list. The acceptance line "The change is limited to the files listed under Files" includes this file.
- Hardening proof (D-002). The old reader fails on every absent file, so a deleted-after-creation test passes under the old unconditional check. The proof is replaced by this: the never-created tests are observed failing with the old unconditional reader; the deleted-after-creation tests are observed failing with a reader that treats every absent Coordinator ledger as empty (the override removed); each test has its own recorded failing result and its own recorded passing result with the fix, never one combined exit code. The evidence is a task-owned log under the package `artifacts/` folder.
- Fixture assertion (D-003). Marking the ledger in the `Cmd.coordinator` fixture creates the state folder `tmp_path/"xdg"` through `write_atomic`, which breaks the last assertion `assert not cmd.xdg.exists()` (line 1268) of `test_the_request_path_prints_the_list_or_the_empty_line_and_touches_no_state` (lines 1250-1268) in `tests/asks/test_decision_view.py`. That assertion is narrowed to the folder the request path must not make, `cmd.xdg / "superclaude" / "decisions-view"`. The autouse state-home fixture must not create `tmp_path/"xdg"`.
- Final checks (D-004). The line "No new lint or type errors are introduced, and `uv run pytest tests/asks -q` passes" gets its own final task after every code and test change. It runs `uv run ruff check src/ tests/` and `uv run ruff format --check src/ tests/` (the CI gates in `.github/workflows/test.yml` lines 100-106), runs `uv run mypy` on the three changed source files `src/superclaude/cli/asks/decision_store.py`, `src/superclaude/cli/asks/decision_commands.py` and `src/superclaude/cli/asks/commands.py` before and after the change and compares the error counts (mypy is configured in `pyproject.toml` but no CI step or Makefile target runs it), and runs `uv run pytest tests/asks tests/worktree_cleanup tests/observe -q`. The task changes no file; it records its output in the package `artifacts/` folder.
- Reference doc note (D-005). The `missing_source` row at line 124 of `docs/reference/decision-ledger.md` belongs to the token table of `asks answer`, which `asks decided` shares, and both keep recreating a deleted ledger (`_damage` in `decision_commands.py` lines 551-572), so that row is not edited. The `outstanding` distinction between a never-created and a deleted ledger goes in `docs/user-guide/cli-groups.md` line 145, and `docs/reference/decision-ledger.md` gets one sentence after its token tables saying that `asks outstanding` reads a never-created Coordinator ledger as empty and fails with `missing_source` only for one that was deleted (its tokens are listed in the user guide). The docs acceptance checks are about `docs/user-guide/cli-groups.md` and that sentence, not about a token list in the reference document.

Medium findings, to be built into the new plan as stated:

- Test state isolation (D-006). The autouse fixture that sets `XDG_STATE_HOME` to a temporary folder lives in `tests/asks/conftest.py`, `tests/worktree_cleanup/conftest.py` and `tests/observe/conftest.py` (the last two exist and are extended), because `tests/worktree_cleanup/test_retire_copy.py` (lines 75 and 608, a subprocess that inherits the real environment) and `tests/observe/test_decision_adapter.py` (lines 73-91) also write `Coordinator.jsonl` through the real writer. All three files are added to the Files list.
- Pipeline hardening (D-007). The plan's Constraints state: the pipeline hardening verdict of this work is advisory (waiver status none) and a downstream stage must not turn an advisory or blocked closure into a pass.
- Stale marker after recreation (D-008). A Coordinator checkout removed and recreated at the same path keeps the old marker. The plan states this limit, `create-ledger` prints the marker path in its JSON line, and `docs/user-guide/cli-groups.md` says to delete that marker file when the Coordinator checkout was recreated and the command reports `missing_source`.
- Upgrade window (D-009). A ledger written before this change has no marker until its next write or its next `create-ledger`. `docs/user-guide/cli-groups.md` says to run `asks create-ledger` once in each existing Coordinator checkout (the status is `marked`), and the plan states the limit.

Further requirements taken from the probe findings of the review:

- `asks create-ledger` runs from the Coordinator checkout as `asks answer` does: `coordinator_checkout` finds it, and from any other folder the command exits 2 with `not_coordinator_checkout` (the pattern at `decision_commands.py` lines 594-599).
- `asks create-ledger` decides the refusal and no-op outcomes from `os.path.lexists` of the file and `was_created` before it takes the lock, and takes `locked(...)` only when it is about to write, re-checking under the lock, so a refusal never makes the `.dev/decisions/` folder or `decisions.lock`.
- `asks outstanding --json` also exits 0 for a never-created ledger; a test covers it, and the docstring of `_read_world` (lines 160-166 of `decision_commands.py`) is updated to say that only a deleted Coordinator ledger carries `missing_source`.
- The never-created tests delete the ledger, the marker file and the `decisions-created` folder, so that "no marker file" is what they assert.

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261222-025711 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-025711/)
- Review report: .dev/reflect/pre-remediationSourc-20261222030046/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-remediationSourc-20261222-035403 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-035403/)
- Review report: .dev/reflect/pre-remediationSourc-20261222030046/medium-pass/medium-findings.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-remediationSourc-20261222-040214 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-040214/)
- Review report: .dev/reflect/pre-remediationSourc-20261222030046/final-review/review-final.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
