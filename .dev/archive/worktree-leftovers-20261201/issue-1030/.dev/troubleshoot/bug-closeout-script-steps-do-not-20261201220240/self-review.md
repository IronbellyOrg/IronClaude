# Self-review of the merged fix proposal for #1030
(Returned by the troubleshoot-analyst worker with lens `self-review`; persisted by the parent on receipt, 2026-12-01.)

**Verdict: PASS.** No blocking finding. Three minor findings. Nothing was run; every claim comes from reading the proposal, `settle.sh` and the tests.

## (1) Tests and the pinned placements
- `:2607` call order: evidence reads the issue at `settle.sh:953`, then `tpr` at `:956-958`; the gate follows the `tpr` object check and adds no gh call, so `EXPECTED_EVIDENCE_CALLS` (`tests/skills/test_closeout_protocol.py:2548-2559`) keeps its order.
- `:3013-3019` task: `not_reached` is raised at `settle.sh:1194-1197`; the task gate goes after it and before `make_work` at `:1198`; a task with no PR and no `--issue-done` still gives `TASK escalated why=not_reached`, zero orca calls.
- `:2905` and `:3134` entry `--match differs`: the differs check is at `settle.sh:1103-1106`; requiring `--pr` only after it keeps both passing.
- `:4097-4136` source scan: the gate sits inside `load_pr`, which the scan reads, so the literal `issue_out escalated why=not_merged` is seen; `not_merged` goes into `AUDIT_WHY_TOKENS`; `cmd_audit` stays free of `gh `, `orca` and `git `, and there is still one `PRJ=$(gh pr view ...` line.

Tracing the five steps on an unmerged PR: issue refuses in `load_pr` (`:801`) before `find_issue`, the markers and every write; audit refuses in `load_pr` (`:875`) before `flagged` or `clear` can print; evidence refuses after the `tpr` read, removes `EV_DIR`, writes nothing (`:956-958`); entry's gate sits before the `--issue-open` early return and before the `report-entry` call (`:1107-1110`); task's gate reads the PR before `make_work` and every orca call, `--dispatch` skips `not_reached` and reaches the gate, `--title` with `--issue-done` also reaches it (`:1194-1200`). Task with `--title` and no `--issue-done` prints `escalated`, not success-like. For issue the `--match differs` check at `:792` runs before the gate.

Minor findings (not blocking):
- No explicit draft-PR case in the test plan; a draft has `mergedAt` null so the predicate refuses it; add one fixture row.
- `:3099` and `:3628` need a PR in the fixture world and a fake-gh answer for `pr view --json mergedAt`; covered by "to be done when implemented".

## (2) Edge cases
Failed or unreadable PR read keeps the existing lookup tokens (`issue_lookup_failed`, `EVIDENCE fail why=gh_failed`, `entry_command_failed`, `task_lookup_failed`) and is not reported as "not merged". `(.mergedAt // "") != ""` treats null, missing and empty alike (as the existing use at `settle.sh:728` and `:745`). `--dispatch` covered. Draft PR refused but untested (above). `--match differs` stays network-free.

## (3) Requirements
Refuse before success-like output or writes: met. Merged behavior and `--match differs` precedence: intact. `branch-landed.sh` unchanged: stated in Out of scope. Closed token and fixed sentence: met. Contracts, callers, plugin: mostly met. Minor, not blocking: the file list misses the entry usage line in `refs/result.md` (the review cited `:60`; the refactoring-expert card cited `:66`; to be confirmed at implementation), the `settle.sh` header usage at `:16` and the write-set comment at `:36`; all must show the new `--pr N`. `docs/designs/sc-closeout.md:180` is already in the list. Whether `plugins/superclaude/commands/closeout.md` mentions the entry call was not checked. "One shared merge decision": the proposal repeats one predicate in five places rather than one shared function. Minor, not blocking: behaviour is identical everywhere, but a repeated jq line can drift. A small `pr_merged <json>` helper that only returns a status, with each step keeping its own literal `escalated why=not_merged` printer, is compatible with every pinned test (the `:4106` scan still sees the literal); use it when implementing.

## (4) Follow-up
1. Live read-only check from A-001: `gh pr view <a merged PR> --repo IronbellyOrg/IronClaude --json mergedAt`; confirm `mergedAt` is non-empty.
2. Add the `refs/result.md` entry usage line and the `settle.sh` header (`:16`, `:36`) to the change list; change the entry usage text everywhere to `--pr N`.
3. Update every entry caller in `SKILL.md` wave 2 to pass `--pr`, and the fixture entry calls `:2886`, `:2894` (now exit 2), `:2901`, `:3099`, `:3118`, `:3173`, `:3628`, `:3784`.
4. Run `make verify-sync` and `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py`; the plugin copy must match byte for byte.

## Parent corrections (Grep of "settle.sh entry", 2026-12-01)
- The entry usage line is at refs/result.md:66 (not :60) and settle.sh:17 (not :16). Other lines naming `settle.sh entry`: SKILL.md:66; docs/designs/sc-closeout.md:180, :232, :359, :497, :629, :690. The usage text at each must show the new `--pr N` where it is a call shape.
