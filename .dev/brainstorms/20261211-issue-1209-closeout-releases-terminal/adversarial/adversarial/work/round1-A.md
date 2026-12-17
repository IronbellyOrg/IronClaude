# Round 1: Advocate statement for Variant A

Persona: architect. Custom focus: maintainability and extension scaffolding (code domain).

## Position summary

Variant A has the best structure to build on: one self-contained `settle.sh terminal` step that reads the same evidence lines the skill already prints, one ordered list of gates, one exact Orca call sequence, and the only defined way (`--keep-terminal`) for the coordinator to pass on a hand-back round that closeout cannot see. Its guard predicate and several test-pin claims are wrong against the code and must be fixed from Variant C (release predicate, mark mapping) and Variant B (pins, id validation). Those fixes fit into A's structure without reshaping it.

## Steelman

### Variant B

At its strongest, B is the safest change to existing code. It changes `cmd_task` only by moving the two shared checks (`mergedAt` at `settle.sh:1192-1194`, the Orca run check at `:1197-1201`) into helpers, so both steps share one copy and every existing task test stays green (U-009). It puts a regex on the Dispatch id at the point where untrusted input enters (`^[A-Za-z0-9_.-]+$`, U-010). It sets an allow-list of exactly five Orca verbs, with `worker-release` once and only inside `cmd_terminal` (U-011). It adds a test that `worktree_cleanup.py` never whitelists the lock file (U-013). It also gives the most accurate account of the coordinator's remaining duty: retries that Orca starts as new Tasks, and kept rows that later become releasable (U-012). `WORKER-CONTRACT.md:461` does say "one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one)". B is also right about the pin that A missed (X-012: `test_worker_contract.py:5477-5481`). Finally, B checks `projection.nextAction.kind`, which the contract requires and A leaves out.

### Variant C

At its strongest, C is the variant most faithful to the contract. Its release predicate (bound Run, `reclaimable`, `nextAction.kind=release`, no shared active or newer handle) is the one `WORKER-CONTRACT.md:461` states word for word: "A row is releasable only when its `runId` is the bound Run ... `terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, no other row on its terminal handle is active or newer" (X-006). Its mark mapping matches the contract's split: `left_open` and hand-back go to `handback-open`, and `unclear` goes to `not-releasable` (X-009). It is the only variant that warns that `issue.handback: none` is also printed on unclear outcomes (`refs/result.md:46`, U-016), and the only one with a three-state hand-back answer where "unknown" keeps the terminal. It treats the order question as a gate before shipping and splits the task step into a preflight and a final write, with an explicit rule that the two writes are not atomic (U-018). Its live check requires showing the lock refusal before the release, not only the pass after it (U-019). For an operation that cannot be undone, that strictness is a real strength.

## Strengths claimed

1. **The script owns every release decision, from evidence it reads itself (C-001, C-002).** A's step reads the `ISSUE`, `TASK` and optional `AUDIT` lines on stdin and decides through one helper, `issue_line_is_done`, which mirrors the `--issue-done` rule at `SKILL.md:65` (A FR-3 gate 3). Stdin is already how `check` takes item lines (`settle.sh:138`), so this adds no new input mechanism. B moves the decision into skill prose: the skill must work out `--issue-done` and `--handback-open` from the same lines (B FR-8), so the rule lives in two places and only the script half can be tested. C passes whole receipt lines as quoted flag values (`--issue-result LINE`), which forces it to add rules for multiline input and quoting (C FR-1). A's approach is the simplest interface that still keeps judgment in tested code.

2. **A's design absorbs the shared defect A-005 with a one-function change.** Checked against `settle.sh:852-858`: an issue that the merge closed prints `ISSUE already_final how=already_closed note=none` and exits (`issue_out` exits at `:264-265`), so the `SKILL.md:65` rule fails. All three variants would then keep the terminal on the most common done path, an issue closed by `Fixes #N`. The evidence that it is done is the audit line `AUDIT clear ... how=done` (`refs/settle.md:27`), and only A already reads `AUDIT` inside the script. The fix is one extra clause in `issue_line_is_done`: `already_closed` plus `AUDIT clear how=done` counts as done. B would need a new flag and new skill prose; C would need a new receipt rule. This is the point of an extension seam.

3. **A is the only variant with a defined path for the coordinator's hidden hand-back state (C-003, C-004, X-001, X-015).** "No hand-back pending" in the contract means "no hand-back round started by a remaining-sent mark has an unread result and no `HANDBACK STOPPED` line waits" (`WORKER-CONTRACT.md:461`). Only the coordinator's run note holds that. A adds `--keep-terminal`, which the coordinator passes while a round is open (A FR-7), and states the matching contract sentence. B has no channel at all, so it can release during an open round. C requires `--handback clear` from the run note but also forbids new public flags (C FR-3 against C "Out of scope"), so a closeout run by a person has no defined way to produce `clear` (X-015). A's flag is explicit and testable, and the command tests already list option rows (`OPTION_ROWS`, `test_closeout_command.py:14`). `commands/closeout.md` has 98 lines, so the row fits under the 100-line cap.

4. **One ordered gate list and one exact Orca call sequence (S-009, FR-3, FR-4).** A lists eight gates ("first match wins; nothing is read or written past the gate that matched") and four Orca calls ("exact, nothing else"). Reviewers and tests can follow that list one entry at a time: A's test plan asserts the exact call list "run-current, worker-list, worker-release, worker-list". C spreads its order across FR-2 to FR-6 and says "Other negative gates may return before any worker lookup", which leaves the precedence undefined (S-009).

5. **Complete reads of the worker list with a fixed bound (C-007, X-007).** `worker-list --help` says it returns "at most 100 local rows, newest first ... Continue with the opaque page.nextCursor". A pages through every page with a cap of 10 and fails closed (`lookup_failed`) on the cap or on any page failure. B reads one page, which is wrong on a large Run (X-007). C reads every page but sets no limit. Under the repo's own batching policy a step needs a bounded runtime, and A's cap provides it.

6. **The release answer is never parsed; the readback decides (C-030, X-017).** A: "The JSON of the release is not parsed for status, because its field names are not documented in `--help`. The readback decides." That holds up as Orca changes. C plans to "capture real JSON ... before writing the parser", which ties correctness to fields nobody has verified.

7. **The terminal step can never fail or escalate a closeout (D4, C-013).** A exits 0 on every status and 2 only on `SETTLE_FAIL`. If the step itself fails, the result shows `kept`/`not_reached` (U-006), so the block is always complete. The terminal is not an item, so it never takes on an item's escalation exit code.

8. **The order fallback is cheap (C-019, X-008).** The script reads `TASK` only when it is given, so if V-1 shows that a release flips the Task, the fallback moves step (e) before (c) in `SKILL.md` and changes no script (A FR-6). A states the fallback in one place with no code change. That suits a fact still unverified (A-013, which `worker-list --help` suggests is not a flip: "Terminal state is process accounting and is reported separately from Task status").

9. **The contract pins are handled correctly where A is right (C-023, X-013).** A leaves `WORKER-CONTRACT.md:456` and `:471` alone and cites their pins (`test_worker_contract.py:5881-5885`, `:5930-5933`). B's `:471` insertion breaks `_NEVER_SETTLEMENT` (X-013).

10. **A respects the owner's decision while naming the D2 tension (C-026, U-002, A-006).** `WORKER-CONTRACT.md:459` sends the hand-back "through the same send and the same idle-prompt probe" to the idle agent in the worktree, so the agent must still be live. A neither hides this nor rewrites D2: "The pull request must name the tension for the owner and must not resolve it on its own." C prescribes a change to the Not-done result, which reopens a decided item. B does not mention the tension.

11. **Tests guard against drift (U-007, C-028, C-029).** `test_terminal_tokens_match_settle_md` and `test_result_template_has_the_terminal_keys` keep the script, the reference and the template in step. That matters because `cmd_check` already depends on the reference tables (`settle.sh:136`). A also splits `NEVER_IN_A_SCRIPT` so that `worker-release` stays forbidden in `branch-landed.sh` instead of being removed everywhere, as B does.

12. **An extension seam for terminal accounting (FR-5, U-008).** `worker_rows_for_dispatch <id>` is one paged lookup function for `cmd_terminal`, which later accounting steps (`WORKER-CONTRACT.md:462`) can reuse. `cmd_task` moves to it only if its output stays identical, so existing behaviour is protected.

13. **The template is given exactly (S-010).** A supplies the YAML group for `templates/result.md`, so the shape of the result field is not left to whoever builds it.

## Weaknesses identified in other variants

1. **B reads one unpaged page (X-007).** "One `orca orchestration worker-list --json`, no `--run`". Against the help's 100-row default, a target that is not on the first page gives `identity_uncertain` on a busy Run, and the contract requires a read "once to the last page" (`WORKER-CONTRACT.md:461`).
2. **B breaks two pins it claims to keep (X-010, X-013).** Its O9 says "It never uses the terminal close command", but the pin is lowercase "it never uses ..." and the test compares case-sensitively (`test_worker_contract.py:4619-4620`). Its `:471` edit breaks `_NEVER_SETTLEMENT` at `:5881-5885`, and its plan does not list that edit.
3. **B maps `left_open` to the wrong mark (X-009).** B's gate 2 (`not_done`) fires before gate 3 (`handback_open`), and `not_done` maps to `not-releasable`. The contract gives `handback-open` for "a hand-back instruction, a stop line or `left_open`".
4. **B adds a status the seed never listed (C-012).** The seed's values are "released, kept with reason, already gone, not applicable". B replaces `not_applicable` with `failed`, and with no `--dispatch` it prints `kept`. The task step is not "kept" from anything in that case; it is simply not applicable.
5. **B has no channel for coordinator-only hand-back knowledge (C-003).** `--handback-open` comes only from the `ISSUE` and `audit` lines, so an open round known only to the run note is invisible to closeout.
6. **C contradicts itself on its public surface (X-015).** It requires run-note clearance from "the caller" and also says "Public closeout arguments remain unchanged". The skill receives only the public arguments, so either `clear` is never produced and the terminal is always kept (the feature never works), or the skill asserts clearance it cannot see.
7. **C mixes the coordinator's vocabulary into closeout (C-014, C-015, U-022).** The script prints the coordinator's six run-note codes (`code=`) next to 23 detail tokens. That creates two vocabularies to keep in sync across `settle.sh`, `refs/settle.md` and `WORKER-CONTRACT.md`. The codes belong to the coordinator's run note (`WORKER-CONTRACT.md:461`), and mapping detail to code is a coordinator duty, as A and B place it.
8. **C's gate precedence is undefined (S-009).** There is no single ordered list, so two builders could order `not_merged` and `no_dispatch` differently, and the tests could not pin the order.
9. **C's STOP value invents a terminal outcome (X-005, C-017).** On a STOP, wave 2 never ran, yet C prints `kept` / `stopped` / `not-releasable`, so a reader cannot tell "kept by a gate" from "never reached". A and B print `null`.
10. **C restructures tested code before the need is shown (C-019, C-020).** Splitting `cmd_task` into preflight reads and a deferred final write changes the most heavily tested step for an outcome that is still unverified (A-013).

## Concessions

1. **X-006: A's release predicate is short of the contract.** A releases on `reclaimable` alone. `WORKER-CONTRACT.md:461` also requires `runId` to be the bound Run, `projection.nextAction.kind` to be `release`, no other active or newer row on the same handle, and no open S14 ask. A must adopt C's predicate in full, adding the `other_run` and `shared_handle` keep tokens. This is A's most serious defect, because the operation cannot be undone.
2. **X-012: A cites a pin that does not exist.** No test pins "the coordinator releases the terminal of every worker Dispatch". The real `settlement_scope` pin is "without asking, and tells the owner afterwards in one line per pull request" (`test_worker_contract.py:5477-5481`), and it sits in the first sentence that A replaces. A must either keep that phrase (as B does) or change the pin.
3. **X-011: A's O9 test plan is incomplete.** The new O9 drops the pinned limits "it never uses the terminal close command" and "any other closeout result leaves the terminal as it is". Either keep them (better) or name their removal from the tuple.
4. **X-014: A miscounted the command file.** `commands/closeout.md` has 98 lines, not 99, so there is a little more room. The conclusion stands.
5. **X-016: `--match differs` must be gate 1.** `refs/settle.md:35` says it "is checked first in every step, before any read or write". A's gate 1 (`no_dispatch`) reads nothing, but the convention, and the token a reader sees, require `merge_differs` first.
6. **X-009: A's mark mapping folds `unclear` and `no_verdict` into `not_done` and then into `handback-open`.** Following C, A should split the `kept` tokens so that only `left_open` or a flagged audit gives `handback-open`, and `unclear`, `no_verdict` and `reopened` give `not-releasable`.
7. **X-018, X-019: gaps in the audit and task gates.** An escalated audit, and a closing-link audit that should have run but did not (`EVIDENCE fail`), should keep the terminal. An `already_failed` Task should also keep it. A's stdin design takes both as one-line gate additions.
8. **C-031: the Dispatch id is not validated.** Adopt B's regex at argument parsing, before any `orca` call.
9. **C-010, X-003: zero rows.** The contract says zero rows "release nothing and the owner is told once" and leans toward a keep with `identity-uncertain`. A's `not_applicable why=not_found` writes no mark. Switch to `kept why=identity_uncertain`.
10. **C-025, U-012: the coordinator's remaining role.** B is right that the coordinator keeps the release for other recorded Dispatches of the issue (retries) and for kept rows that later become releasable. A's O9 and Terminal settlement text should say so.
11. **C-019, X-008: the non-atomic case.** In A's flipped order, a task write that fails after the release leaves the Task in a state nobody reports. A should adopt C's rule that a failure after the release is reported as such, though not necessarily C's split of the task step.

## Shared assumptions

- **A-001 (every done closeout passes `--dispatch`): QUALIFY.** It holds for closeouts the coordinator runs, which pass the adoption-record Dispatch. It fails for a closeout a person runs without the flag, which ends `not_applicable` with no owner. The specs must keep the coordinator's release for a done issue whose closeout carried no Dispatch, mirroring B's U-012 wording. That is narrowing within D2's spirit, not a new duty.
- **A-002 (the closeout session is bound to the worker's Run): QUALIFY.** It is true for the coordinator. A person's unbound session gets `kept why=no_orca_run`, which is safe but has no follow-up. The result field must make that keep visible, and the coordinator's "kept terminal" duty must explicitly cover `no_orca` and `no_orca_run`.
- **A-003 (every closeout result reaches the coordinator's run note): REJECT.** Nothing routes a closeout a person runs into the run note; `/sc:closeout` prints a block and stops. The specs should say that a terminal kept by such a closeout stays `reclaimable` in `worker-list`, and that it is released only through the coordinator's existing wake read or the person's own order. They should not claim that the coordinator "records the outcome from the result's terminal field" for every closeout.
- **A-004 (a settled Dispatch plus a merged pull request means nothing is in flight): QUALIFY.** `reclaimable` with `nextAction.kind=release` is Orca's own statement that the process may be reclaimed, and `worker-release` "preserves the output archive". That is strong evidence, but it is Orca's claim, not a check of `.dev/issues/<N>/result.md`. A's `active` gives `kept why=still_active` gate covers a live agent only if Orca reports it as `active`, which is UNVERIFIED. V-1 should record it.
- **A-005 (the `SKILL.md:65` rule catches every done closeout): REJECT.** Checked: `settle.sh:852-858` prints `already_final how=already_closed note=none` and exits for an issue the merge already closed, so the `Fixes #N` path, the most common done path, keeps the terminal in all three variants. The contract counts `already_closed` as done. Fix: count `already_closed` as done when the run's `AUDIT` line is `clear how=done` (`refs/settle.md:27`). Without an audit, a bare `already_closed` (possibly closed as not planned) stays kept as `not-releasable`, which is the safe direction. That keeps C's "bare closed issue is insufficient" while restoring the common path.
- **A-006 (D2 fits the hand-back mechanism): QUALIFY.** D2 is the owner's decision and is not reopened here, but `WORKER-CONTRACT.md:459` sends the hand-back through the idle agent of that terminal. Releasing first would break that send. The spec should implement D2's wording and raise the conflict with the owner in the pull request (A's U-002). It should not rewrite the Not-done result duty on its own authority, as C proposes.

## Position table

| id | superior | confidence | evidence |
|---|---|---|---|
| S-001 | tie | 60 | A and B number D1-D7 for reference; C's prose has no ids |
| S-002 | tie | 50 | All three FR splits cover the scope; granularity is a matter of taste |
| S-003 | C | 60 | Seed says order is UNVERIFIED until run; C makes it an acceptance gate |
| S-004 | A | 55 | Repo-relative paths survive worktree moves; C's absolute paths do not |
| S-005 | A | 60 | One status-to-token table is easier to test than inline lists |
| S-006 | tie | 55 | A and B bullets scan better than C's prose |
| S-007 | A | 65 | Names fake-Orca changes, new tests and edited tests with line numbers |
| S-008 | tie | 50 | Length alone settles nothing; completeness matters more |
| S-009 | A | 75 | One numbered gate list plus exact four-call Orca sequence |
| S-010 | A | 65 | Exact YAML group for templates/result.md removes shape guesswork |
| C-001 | A | 65 | Stdin lines reuse check's input pattern; no quoted receipt flags |
| C-002 | A | 60 | One script helper mirrors SKILL.md:65; B splits rule into prose |
| C-003 | A | 60 | In-script lines plus --keep-terminal cover coordinator-only rounds |
| C-004 | A | 60 | A flag is the only defined channel for run-note hand-back state |
| C-005 | C | 65 | C also keeps on already_failed Task; A omits it |
| C-006 | C | 70 | Escalated or required-but-not-run audit should keep the terminal |
| C-007 | A | 60 | Full paging with fail-closed 10-page cap; B reads one page |
| C-008 | C | 85 | WORKER-CONTRACT.md:461 requires Run, nextAction release, no shared active handle |
| C-009 | C | 55 | Contract reads list again right before release; C mirrors it |
| C-010 | C | 60 | Contract: zero rows release nothing, owner told; keep not not_applicable |
| C-011 | tie | 60 | A and C give not_applicable, matching seed's value list |
| C-012 | tie | 65 | A and C match seed's four values; B adds failed |
| C-013 | C | 55 | Other steps exit 1 on escalation (settle.sh:264); C keeps that |
| C-014 | A | 55 | state= aids diagnosis without importing coordinator codes |
| C-015 | A | 55 | Closed set is complete without C's 23 tokens plus code |
| C-016 | A | 55 | state key is diagnostic; C's code couples closeout to run note |
| C-017 | A | 65 | null on STOP is honest; nothing ran; not_reached covers SETTLE_FAIL |
| C-018 | C | 75 | Contract 461 sends left_open to handback-open and unclear to not-releasable |
| C-019 | C | 55 | Preflight plus non-atomic reporting is safer if release flips Task |
| C-020 | B | 60 | Pure gate extraction removes duplicate merged and run checks |
| C-021 | tie | 50 | All three narrow the rule clearly and name the exception |
| C-022 | B | 65 | Keeping pinned phrases minimizes test churn (fix lowercase pin) |
| C-023 | A | 80 | 456 and 471 pins at 5881-5885, 5930-5933 still hold |
| C-024 | B | 60 | B keeps pinned phrase at test_worker_contract.py:5479 |
| C-025 | B | 70 | Contract 461: several recorded Dispatches per issue, retries included |
| C-026 | A | 75 | D2 is owner-decided; surface the 459 conflict, do not rewrite |
| C-027 | C | 70 | Lock refusal before plus pass after isolates the lock criterion |
| C-028 | A | 55 | Token-reference and template-key tests catch drift across three files |
| C-029 | A | 65 | Split list keeps worker-release banned in branch-landed.sh |
| C-030 | tie | 65 | A and B: readback decides; no undocumented JSON fields parsed |
| C-031 | B | 75 | Regex on Dispatch id at trust boundary before orca call |
| C-032 | tie | 80 | refs/settle.md:35 says match differs first; B and C comply |
| X-001 | A | 60 | Only defined path for run-note hand-back state; C conflicts itself |
| X-002 | tie | 60 | A and C not_applicable fits seed; B mislabels as kept |
| X-003 | C | 60 | Absent row proves nothing; keep and tell owner per contract 461 |
| X-004 | C | 55 | kept with exit 1 keeps seed values and existing exit convention |
| X-005 | A | 65 | STOP never reaches wave 2; null avoids a fake keep |
| X-006 | C | 85 | C matches WORKER-CONTRACT.md:461 releasable predicate exactly |
| X-007 | A | 60 | Help: 100-row pages; A pages fully with a bound |
| X-008 | C | 55 | Task preflight avoids a release followed by a failed task write |
| X-009 | C | 80 | C's split matches contract 461 handback-open versus not-releasable |
| X-010 | none | 55 | B breaks case-sensitive pin; A drops pinned limits (X-011) |
| X-011 | B | 65 | B keeps pinned O9 limits; A drops them without a test edit |
| X-012 | B | 85 | Real pin is 5477-5481; A's cited pin does not exist |
| X-013 | A | 85 | B's 471 insertion breaks _NEVER_SETTLEMENT at 5881-5885 |
| X-014 | none | 60 | A says 99 lines; file has 98; others silent |
| X-015 | A | 65 | C requires run-note clearance yet forbids the flag carrying it |
| X-016 | tie | 80 | B and C put match differs first per refs/settle.md:35 |
| X-017 | tie | 65 | A and B rely on readback; release JSON fields undocumented |
| X-018 | C | 70 | Escalated or skipped closing audit leaves done unproven |
| X-019 | C | 65 | already_failed Task does not show a successful closeout |
| A-001 | B | 60 | B keeps coordinator release for other or uncovered Dispatches |
| A-002 | none | 55 | No variant routes an unbound person-run keep to anyone |
| A-003 | none | 55 | No variant routes person-run results to the run note |
| A-004 | A | 55 | still_active gate guards a live agent, UNVERIFIED |
| A-005 | A | 55 | Stdin AUDIT line lets one helper accept already_closed plus audit done |
| A-006 | A | 70 | A raises the 459 conflict for the owner, not resolving it |
| A-007 | tie | 80 | All cite closeout.md:19 never-a-worker; no guard needed |
| A-008 | tie | 70 | All fail closed on unknown fields |
| A-009 | tie | 65 | All rely on documented already_released idempotency |
| A-010 | C | 65 | C shows lock refusal before release, pass after |
| A-011 | tie | 85 | All keep check at two items (settle.sh:138) |
| A-012 | tie | 70 | All release after task on a settled Dispatch |
| A-013 | C | 55 | C makes the flip check a ship gate, not a default |
