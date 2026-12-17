# Round 2: Advocate rebuttal for Variant A

Persona: architect. Focus: maintainability and extension scaffolding (code domain). Paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1209. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`; "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. Every code fact below was re-read in this round.

## Responses to criticisms

Criticisms raised against Variant A in round1-B.md and round1-C.md, answered one at a time.

1. **The release predicate is `reclaimable` alone (B weakness 1, C weakness 1; X-006, C-008).** Concede, unchanged from Round 1. WC:461 (re-read) requires the bound `runId`, a recorded `dispatchId`, `reclaimable`, `projection.nextAction.kind` = `release`, "no other row on its terminal handle is active or newer", and "no S14 terminal ask is open". A must take C's predicate whole, with the `other_run`, `shared_handle` and `terminal_ask_open` keep tokens. Orca's own guard (`worker-release --help`: "Never closes ... user-taken-over terminals, or unproven identities") lowers the risk but does not replace the guard: Orca knows nothing about hand-back rounds or S14 asks.

2. **Wrong test-pin claims (B weakness 2, C weakness 6; X-011, X-012, X-014).** Concede all three. The real `settlement_scope` pin is at `test_worker_contract.py:5477-5481`. A's O9 drops two pinned limits that its plan does not remove. `commands/closeout.md` has 98 lines (re-checked with `wc -l`). The fix is B's method: keep the pinned phrases word for word, lower case included.

3. **`--match differs` is gate 2, not gate 1 (B weakness 3, C weakness 7; X-016, C-032).** Concede. `refs/settle.md` section 2 says "`--match differs` is checked first in every step, before any read or write". `no_dispatch` reads nothing either, but the token a reader sees must follow the convention.

4. **`--keep-terminal` is a safety control that fails open when the coordinator forgets it (B weakness 4; C concession: "absence of A's keep flag must not itself become proof of clearance").** Partly concede. The criticism is right about polarity: with an opt-out flag, a forgotten flag means a release, and the only backstop (`still_active`) depends on an unverified Orca state. The criticism is wrong about the conclusion. B's answer, no channel at all, fails open on every run-note round, not only on a forgotten one. C's answer, a fail-closed attestation, has no defined supplier (X-015, which C concedes). The fix that keeps both the transport and the safe default is to reverse A's polarity: the public flag becomes an attestation that the run note is clear (for example `--handback-clear`). The skill passes `--handback clear` to the script only when the command got it, and the script keeps the terminal with `handback_unknown` otherwise. The coordinator passes it after reading its run note. A person who runs closeout outside any coordinator round can pass it too. That is C's three-state rule carried by A's transport. The cost B names (one `OPTION_ROWS` row, the argument hint, room under the 100-line cap) is real and small: the file has 98 lines.

5. **Exit 0 and `kept` for `release_unknown` hides a possible half-release (B weakness 5 first half; X-004, C-012, C-013).** Concede. "Kept" says the step chose to keep, while `release_unknown` means Orca could not prove which way it went. A should add B's `failed` status for `release_unknown`, `release_failed` and `readback_failed`, with exit 1, keeping `not_applicable` for the no-target case. Exit 1 matches `task_out` (`settle.sh:1144-1145`: `[ "$status" = escalated ] && exit 1`), and `SKILL.md` wave 2 already says "A step that escalates does not stop the next one", so the flow does not change. The terminal still never changes `closeout.status`.

6. **`unclear` and `no_verdict` are folded into `not_done` and mapped to `handback-open` (B weakness 5 second half, C weakness 7; X-009, C-018).** Concede. A splits gate 3 into `not_done` (only `how=left_open`, mapping to `handback-open`) and `unclear` (`unclear`, `no_verdict`, `reopened`, mapping to `not-releasable`), matching WC:461.

7. **Zero rows give `not_applicable why=not_found` with no mark (B strength 4; X-003, C-010).** Concede. WC:461 says zero rows "release nothing and the owner is told once". Zero rows become `kept why=identity_uncertain`.

8. **The audit gate checks only `flagged`; an escalated audit, a closing-link audit that did not run and an `already_failed` Task all pass (C weakness 4; X-018, X-019, C-005, C-006).** Concede, and this is where A's stdin design pays off (new evidence 5): every one of these is one more rule in the same helper, reading lines A already receives.

9. **The flipped order skips gate 5 and so drops a guard (C weakness 5; X-008, C-019).** Concede the defect. A's "gate 5 is skipped" weakens the flipped path. The repair is C's preflight: in the flipped order the skill runs the task step's reads first, so the `TASK` gate keeps working, and the completion write runs after the release. A should also adopt C's rule that "a failure after release must be reported accurately, not rewritten as a kept terminal". I do not concede that the split must be built before V-1 shows a flip: D5 makes the default "after task", and `worker-list --help` says "Terminal state is process accounting and is reported separately from Task status".

10. **The stdin read breaks the header contract "no stdin read except in check" (B strength 1).** True. `settle.sh:39` reads exactly "Contract: no stdin read except in check, no prompt, never prints an environment value". It costs one line ("except in check and terminal"), which A already lists in FR-1. Stdin is the input path `check` already uses, so no new mechanism is added.

11. **Paging with a cap of 10 pages is not "complete" (C-007 in C's table).** Partly concede. WC:461 (re-read) says "a read is complete only when the rows collected equal the page total and nothing changed while reading". None of the three variants checks the total or detects changes while reading (new evidence 4). A's cap is still the only bound, and C concedes C has none. The fix is to add the total check to A's loop.

12. **A-004: a settled Dispatch does not prove the worker finished its local writes (C, A-004 REJECT).** Qualify. `worker-release --help` says it is "post-completion cleanup for a settled (succeeded or failed) worker" and that "an inspectable output archive is preserved before the terminal closes". Closeout runs after a merge, which follows the worker's completion. The residual case, a worker still writing `.dev/issues/<N>/result.md` after settling, is real but unverified. V-1 should record it rather than add a new gate now.

## Updated assessment of other variants

**Variant B.** Steelman first: B is the most careful about not breaking what passes today. It keeps the pinned phrases (C-022, X-011, X-012), validates the Dispatch id at the point where it enters (C-031), limits the Orca verbs (U-011), separates an unknown release from a chosen keep (X-004), and is the only variant that says who handles retries and kept rows that later become releasable (C-025). Those six points go into the merged spec. After its own concessions, B's core design weakness remains: the decision rule lives in skill prose (`--issue-done`, `--handback-open`). New evidence 1 shows why that matters. The `SKILL.md` rule fails on the most common done path, and the fix needs the `AUDIT` line. Under B that means a third flag and a third prose rule that pytest can only check as text. B's FR-1 extraction is not pure, because `task_out` exits the process (`settle.sh:1144-1145`), which B itself concedes. B's single unpaged read (X-007) and its broken 471 pin (X-013) are local fixes.

**Variant C.** Steelman first: C is right on every question about what the contract requires. That covers the full predicate (X-006), the mark mapping (X-009), the fail-closed three-state hand-back (C-003), the audit and Task gates (X-018, X-019), recording the observed order (A-013) and showing the lock refusal before the release (C-027). I move C-003 to C on polarity (response 4). C's weak points are its interface and layering: five required flags that carry whole receipt lines, the coordinator's six-code `code` computed inside closeout, a STOP shown as `kept` (which C concedes), no single ordered gate table (which C concedes), and a public surface that forbids the only transport for its own clearance (X-015, which C concedes). The merged design should take C's rules and A's structure: stdin receipts, one helper, one ordered gate table and a public attestation flag.

## New evidence

1. **The done rule releases only on `closed_now`, so A-005 hits every merge that closes the issue with `Fixes #N` and every rerun.** At `settle.sh:847-858` (re-read), the find pass checks `state = CLOSED` and calls `issue_out already_final how=already_closed none "$extra"` before `scan_marker` runs. Any issue that is already closed prints `note=none`, whoever closed it and whatever notes it carries. `already_closed` with `note=posted` or `note=already_there` comes only from `do_close` (`:733`, `:742`), when the issue closes between this run's read and its own close (a race). In all three variants, then, a release happens only when closeout itself closed the issue. The issue in this debate is to be closed by `Fixes`-style links, so the main path the seed targets would always keep the terminal. The evidence needed is exactly the audit. `SKILL.md` step (d) runs it "only when the `ISSUE` line shows `links=closing`", and `refs/settle.md` section 2 gives `how=done` when "the verdict says every criterion is delivered". So `already_closed` plus `AUDIT clear how=done` is the done proof on that path. In A this is one clause in `issue_line_is_done`.
2. **When no Run is bound, the list silently widens to every Run.** `worker-list --help`: "Without --run the list is scoped to the Run bound to the calling terminal, and to every Run when there is no binding; the receipt reports which in scope.source (flag, bound, or all)." All three variants check `run-current` and then call `worker-list` without `--run`. If the binding goes away between those two calls, the list covers every Run. The release step should require `scope.source == bound` and compare each row's `runId` with the `run-current` Run. That is the cheap way to build C's `other_run` guard. No variant names `scope.source`.
3. **Orca has its own release guard, and it is narrower than the contract.** `worker-release --help`: "Never closes setup terminals, configured tabs, reused or pre-existing terminals, user-taken-over terminals, or unproven identities." The help states no check for hand-back rounds, S14 asks or shared active handles. Those guards must live in closeout, which supports C on X-006.
4. **No variant meets the contract's rule for a complete read.** WC:461: "a read is complete only when the rows collected equal the page total and nothing changed while reading". `worker-list --help` caps a page at 100 (`--limit <1-100>`). A pages with a bound, C pages with no bound, B does not page, and none compares the rows collected against the total. The merged spec needs a cap, a total check and a "changed while reading" check that keeps the terminal.
5. **The audit cases C names are visible on A's stdin with no new input.** `refs/result.md` says the audit is `not_run` when "the `ISSUE` line has no `links=closing`, `--match differs` was passed, `evidence` printed `EVIDENCE fail why=gh_failed` ... or the run stopped". So "a required closing-link audit that did not run" is the case where the `ISSUE` line has `links=closing` and no `AUDIT` line is present. "Escalated audit" is the case of an `AUDIT escalated` line. A sees both lines on stdin. B needs new flags and new prose. C needs `--audit-result not_run` from the caller.
6. **Explicit Dispatch completion is independent of the verdict, so the TASK line can never authorize a release.** `SKILL.md` (c): "Pass `--dispatch` when it was given to the command: that dispatch's task is completed whatever the verdict." `settle.sh:1186` guards only the path that finds the task by its title. This confirms C's point that terminal eligibility must come from the issue and audit lines. In A the TASK gate can only keep, never release.
7. **B's extraction is not behaviour-neutral as written.** `task_out` prints and exits (`settle.sh:1136-1146`). A shared helper that calls it would exit `cmd_terminal` with a `TASK` line, and one that does not call it needs return-code wrappers inside `cmd_task`. That supports A's FR-5: leave `cmd_task` as it is unless its outputs stay identical.

## Shared assumptions (A-001..A-006)

- **A-001: unchanged (QUALIFY).** Coordinator-run closeouts pass the Dispatch (WC:451). Person-run closeouts without it keep the terminal, and the coordinator's remaining duty must cover them (B's U-012 wording).
- **A-002: QUALIFY, sharpened.** Add new evidence 2: without a binding, `worker-list` widens to every Run, so the step must check `scope.source == bound` and each row's `runId`, and must not rely only on the earlier `run-current`. An unbound person-run closeout keeps with `no_orca_run` and is reported.
- **A-003: unchanged (REJECT).** Nothing routes a person-run result into the run note.
- **A-004: unchanged (QUALIFY).** Orca's settled state, the archive kept before close and Orca's own guard (new evidence 3) are strong evidence, not proof that the worker's writes are finished. V-1 records it.
- **A-005: REJECT, strengthened.** New evidence 1 shows the rule releases only on `closed_now`. A bare `already_closed` always has `note=none` (`settle.sh:858`). The fix is mandatory: `already_closed` plus `AUDIT clear how=done` counts as done, and a bare `already_closed` with no audit keeps the terminal as `not-releasable`.
- **A-006: unchanged (QUALIFY).** D2 stands. WC:459 sends the hand-back to the live agent, and the pull request names that conflict for the owner.

## Position table

| id | superior | confidence | evidence |
|---|---|---|---|
| S-001 | tie | 60 | A and B number D1-D7; C's prose decisions have no ids |
| S-002 | tie | 55 | Each FR split covers scope; granularity changes no behaviour |
| S-003 | C | 60 | C makes the observed order an acceptance gate, per D5 |
| S-004 | A | 55 | Repo-relative paths survive worktree moves; absolute paths do not |
| S-005 | A | 65 | One status-to-token table is easiest to test and audit |
| S-006 | tie | 55 | Risk formatting changes no guarantee |
| S-007 | A | 60 | Fullest per-file test inventory, though X-011/X-012 errors need fixing |
| S-008 | tie | 50 | Length alone proves nothing |
| S-009 | tie | 60 | A and B both give one ordered gate list; C none |
| S-010 | A | 70 | Only A gives the exact YAML group for templates/result.md |
| C-001 | A | 65 | Stdin reuses check's input path; sees ISSUE, TASK, AUDIT lines |
| C-002 | A | 65 | One helper absorbs already_closed+AUDIT done fix; B needs more prose |
| C-003 | C | 65 | Fail-closed three-state clearance; A's opt-out flag fails open |
| C-004 | A | 60 | A public flag is the only defined transport; invert its polarity |
| C-005 | C | 70 | C also keeps on already_failed Task; escalated item keeps |
| C-006 | C | 70 | Escalated or required-but-not-run audit must keep (refs/result.md) |
| C-007 | A | 55 | Only bounded pager; none checks WC:461 page total |
| C-008 | C | 85 | WC:461 predicate: bound Run, release action, shared handle, S14 |
| C-009 | C | 55 | WC:461 reads, reads again, releases, reads again |
| C-010 | tie | 65 | B and C keep zero rows; WC:461 says owner told |
| C-011 | tie | 60 | A and C: no target is not_applicable, not a keep |
| C-012 | none | 55 | Best set is five: add B's failed to A/C's four |
| C-013 | tie | 60 | B and C exit 1 on uncertain release, like task_out |
| C-014 | C | 55 | WC:461 owner note names terminal handle; C's line carries it |
| C-015 | tie | 50 | Token count follows gates; merged set grows anyway |
| C-016 | tie | 50 | Key sets differ; handle (C) and state (A) both useful |
| C-017 | A | 65 | Null on STOP honest; not_reached covers step SETTLE_FAIL |
| C-018 | C | 80 | WC:461 sends left_open to handback-open, unclear to not-releasable |
| C-019 | C | 60 | Preflight keeps TASK gate in flipped order; A skips it |
| C-020 | A | 65 | task_out exits (settle.sh:1144); B's extraction not pure |
| C-021 | tie | 50 | All narrow the Will Not rule to one exception |
| C-022 | B | 65 | Keeping pinned O9 phrases minimizes test churn |
| C-023 | A | 80 | 456/471 pins at test_worker_contract.py:5881-5885 still hold |
| C-024 | B | 60 | B keeps the pinned settlement_scope phrase at :5479 |
| C-025 | B | 70 | WC:461: several recorded Dispatches per issue; B assigns them |
| C-026 | A | 75 | A surfaces D2 versus WC:459 conflict without rewriting it |
| C-027 | C | 70 | Lock refusal before plus pass after isolates the criterion |
| C-028 | tie | 55 | Each adds drift or identity tests the others lack |
| C-029 | A | 70 | Split list keeps worker-release banned in branch-landed.sh |
| C-030 | tie | 65 | A and B: readback decides; release JSON fields undocumented |
| C-031 | B | 75 | Regex on Dispatch id before any orca call |
| C-032 | tie | 80 | B and C put match differs first per refs/settle.md |
| X-001 | A | 60 | Only defined public transport; C forbids its own supplier |
| X-002 | tie | 60 | A and C not_applicable fits seed's value list |
| X-003 | tie | 65 | B and C keep zero rows as identity_uncertain |
| X-004 | B | 65 | Distinct failed status; unknown release must not read as kept |
| X-005 | tie | 65 | A and B print null on STOP; nothing ran |
| X-006 | C | 85 | C matches WC:461 predicate; Orca help lacks hand-back guard |
| X-007 | A | 60 | 100-row pages; A pages with bound, B reads one page |
| X-008 | C | 60 | Task preflight keeps gate if release flips Task |
| X-009 | C | 80 | C mapping matches WC:461 handback-open versus not-releasable |
| X-010 | none | 55 | B breaks case-sensitive pin; A drops pinned limits |
| X-011 | B | 65 | B keeps pinned O9 limits; A drops them unlisted |
| X-012 | B | 85 | Real pin test_worker_contract.py:5477-5481; A's cited pin absent |
| X-013 | A | 85 | B's 471 insertion breaks _NEVER_SETTLEMENT at 5881-5885 |
| X-014 | none | 60 | closeout.md is 98 lines; A said 99; harmless |
| X-015 | A | 65 | C requires run-note clearance yet forbids the flag carrying it |
| X-016 | tie | 80 | B and C honour match-differs-first convention |
| X-017 | tie | 65 | A and B avoid parsing undocumented release JSON |
| X-018 | C | 70 | Escalated or skipped closing audit leaves done unproven |
| X-019 | C | 65 | already_failed Task is no proof of successful closeout |
| A-001 | B | 60 | B assigns coordinator release for uncovered or retried Dispatches |
| A-002 | none | 55 | No variant checks worker-list scope.source is bound |
| A-003 | none | 60 | No variant routes person-run results to run note |
| A-004 | none | 55 | Settled plus archive is Orca's claim; writes unverified |
| A-005 | A | 55 | All fail at settle.sh:858; A's stdin AUDIT fixes in one clause |
| A-006 | A | 75 | A raises WC:459 hand-back conflict for the owner |
| A-007 | tie | 80 | All cite closeout.md:19 never-a-worker; no guard needed |
| A-008 | tie | 65 | All fail closed on unknown field names |
| A-009 | tie | 80 | worker-release help: idempotent, only release_unknown exits 1 |
| A-010 | C | 65 | C shows lock refusal before release and pass after |
| A-011 | tie | 85 | All keep check at ISSUE and TASK (settle.sh:138) |
| A-012 | C | 60 | C explicitly requires a settled Dispatch before release |
| A-013 | C | 55 | C makes the observed flip check a ship gate |
