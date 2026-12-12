# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 statements, Round 2 rebuttals) plus Round 2.5 invariant probe
- Convergence achieved: 98.65% (73 of 74 diff points; Round 1 was 86.49%)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (Variant A, Variant B, Variant C; debated blind)
- Taxonomy coverage: L1 9 of 10 points agreed, L2 22 of 22, L3 42 of 42 (all three levels covered)
- Shared-assumption omissions: none (all three advocates answered A-001 to A-006 in Round 1)
- Round 3: not executed (depth standard)

## Round 1: Advocate Statements

### Variant A Advocate

### Round 1: Advocate statement for Variant A

Persona: architect. Custom focus: maintainability and extension scaffolding (code domain).

#### Position summary

Variant A has the best structure to build on: one self-contained `settle.sh terminal` step that reads the same evidence lines the skill already prints, one ordered list of gates, one exact Orca call sequence, and the only defined way (`--keep-terminal`) for the coordinator to pass on a hand-back round that closeout cannot see. Its guard predicate and several test-pin claims are wrong against the code and must be fixed from Variant C (release predicate, mark mapping) and Variant B (pins, id validation). Those fixes fit into A's structure without reshaping it.

#### Steelman

### Variant B

At its strongest, B is the safest change to existing code. It changes `cmd_task` only by moving the two shared checks (`mergedAt` at `settle.sh:1192-1194`, the Orca run check at `:1197-1201`) into helpers, so both steps share one copy and every existing task test stays green (U-009). It puts a regex on the Dispatch id at the point where untrusted input enters (`^[A-Za-z0-9_.-]+$`, U-010). It sets an allow-list of exactly five Orca verbs, with `worker-release` once and only inside `cmd_terminal` (U-011). It adds a test that `worktree_cleanup.py` never whitelists the lock file (U-013). It also gives the most accurate account of the coordinator's remaining duty: retries that Orca starts as new Tasks, and kept rows that later become releasable (U-012). `WORKER-CONTRACT.md:461` does say "one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one)". B is also right about the pin that A missed (X-012: `test_worker_contract.py:5477-5481`). Finally, B checks `projection.nextAction.kind`, which the contract requires and A leaves out.

### Variant C

At its strongest, C is the variant most faithful to the contract. Its release predicate (bound Run, `reclaimable`, `nextAction.kind=release`, no shared active or newer handle) is the one `WORKER-CONTRACT.md:461` states word for word: "A row is releasable only when its `runId` is the bound Run ... `terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, no other row on its terminal handle is active or newer" (X-006). Its mark mapping matches the contract's split: `left_open` and hand-back go to `handback-open`, and `unclear` goes to `not-releasable` (X-009). It is the only variant that warns that `issue.handback: none` is also printed on unclear outcomes (`refs/result.md:46`, U-016), and the only one with a three-state hand-back answer where "unknown" keeps the terminal. It treats the order question as a gate before shipping and splits the task step into a preflight and a final write, with an explicit rule that the two writes are not atomic (U-018). Its live check requires showing the lock refusal before the release, not only the pass after it (U-019). For an operation that cannot be undone, that strictness is a real strength.

#### Strengths claimed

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

#### Weaknesses identified in other variants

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

#### Concessions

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

#### Shared assumptions

- **A-001 (every done closeout passes `--dispatch`): QUALIFY.** It holds for closeouts the coordinator runs, which pass the adoption-record Dispatch. It fails for a closeout a person runs without the flag, which ends `not_applicable` with no owner. The specs must keep the coordinator's release for a done issue whose closeout carried no Dispatch, mirroring B's U-012 wording. That is narrowing within D2's spirit, not a new duty.
- **A-002 (the closeout session is bound to the worker's Run): QUALIFY.** It is true for the coordinator. A person's unbound session gets `kept why=no_orca_run`, which is safe but has no follow-up. The result field must make that keep visible, and the coordinator's "kept terminal" duty must explicitly cover `no_orca` and `no_orca_run`.
- **A-003 (every closeout result reaches the coordinator's run note): REJECT.** Nothing routes a closeout a person runs into the run note; `/sc:closeout` prints a block and stops. The specs should say that a terminal kept by such a closeout stays `reclaimable` in `worker-list`, and that it is released only through the coordinator's existing wake read or the person's own order. They should not claim that the coordinator "records the outcome from the result's terminal field" for every closeout.
- **A-004 (a settled Dispatch plus a merged pull request means nothing is in flight): QUALIFY.** `reclaimable` with `nextAction.kind=release` is Orca's own statement that the process may be reclaimed, and `worker-release` "preserves the output archive". That is strong evidence, but it is Orca's claim, not a check of `.dev/issues/<N>/result.md`. A's `active` gives `kept why=still_active` gate covers a live agent only if Orca reports it as `active`, which is UNVERIFIED. V-1 should record it.
- **A-005 (the `SKILL.md:65` rule catches every done closeout): REJECT.** Checked: `settle.sh:852-858` prints `already_final how=already_closed note=none` and exits for an issue the merge already closed, so the `Fixes #N` path, the most common done path, keeps the terminal in all three variants. The contract counts `already_closed` as done. Fix: count `already_closed` as done when the run's `AUDIT` line is `clear how=done` (`refs/settle.md:27`). Without an audit, a bare `already_closed` (possibly closed as not planned) stays kept as `not-releasable`, which is the safe direction. That keeps C's "bare closed issue is insufficient" while restoring the common path.
- **A-006 (D2 fits the hand-back mechanism): QUALIFY.** D2 is the owner's decision and is not reopened here, but `WORKER-CONTRACT.md:459` sends the hand-back through the idle agent of that terminal. Releasing first would break that send. The spec should implement D2's wording and raise the conflict with the owner in the pull request (A's U-002). It should not rewrite the Not-done result duty on its own authority, as C proposes.

#### Position table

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


### Variant B Advocate

### Round 1 advocate statement: Variant B (refactorer)

Paths below are under /home/coder/workspaces/worktrees/IronClaude/issue-1209. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`; "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`.

#### Position summary

Variant B is the smallest transformation that moves the release into closeout: one new subcommand with flag-only inputs, no new public closeout flag, `check` and `cmd_task` behaviour left as they are, and the smallest closed token set. It has real defects (an unpaged `worker-list`, a missing TASK gate, a case slip in its O9 text, a 471 edit that breaks a pin); each is a local fix inside B's own shape, whereas the alternatives' extra machinery (A's new public flag, C's receipt-as-flag interface and split task write) adds surface that this change does not need.

#### Steelman

### Variant A

The strongest version of A: it puts every decision where the code already is. The script reads the `ISSUE`, `TASK` and `AUDIT` lines on stdin and decides "done" through one helper, so the rule cannot drift from the skill's prose (A FR-1, FR-3). It gives an exact Orca call sequence (run-current, paged worker-list with a 10-page cap, release once, read back) so nothing is left to the implementer (A FR-4). It leaves `cmd_task` untouched, which is the lowest-risk path for a tested function (A FR-5). It has the only closed-token table (A FR-2) and the only YAML snippet for `templates/result.md`. It is the only variant that names the D2 versus Not-done result tension (`WORKER-CONTRACT.md:459` sends the hand-back to the live agent in that terminal) and tells the pull request to hand it to the owner, not settle it silently (A Risks). And `--keep-terminal` is the only mechanism that lets the coordinator tell closeout about an open round that lives only in its run note.

What it gets right that B does not: paging, the TASK gate (seed Success criteria: "an escalated item ... no terminal is released"), the `--keep-terminal` signal, the D2 tension, `cmd_task` untouched, and the 471 / 456 call (X-013).

### Variant C

The strongest version of C: it is the most safety-complete. It treats release as irreversible and attests every precondition: a three-state hand-back flag (`clear`/`pending`/`unknown`, unknown keeps) with the correct warning that `issue.handback: none` is also printed on unclear outcomes (`refs/result.md:46`); a releasable-row predicate that carries the full contract test (bound Run, settled, `reclaimable`, `nextAction.kind=release`, no shared active or newer handle, matching WC:461); complete pagination; a reread before the mutation (WC:461 says "reads the list again, runs the release ... and reads the list again"); the terminal handle in the receipt (WC:461 makes the owner's one-line note name "the terminal handle"); codes taken from the contract's six; token-to-code mapping that matches WC:461 on `left_open` and `unclear`; and a non-atomicity rule (a failure after release is reported as such, not as kept). Its refusal to "ship an unverified default" for the Task order is a principled reading of D5.

What it gets right that B does not: the row predicate, the code mapping (X-009), the handle in the line, the three-state hand-back, the audit-not-run keep (X-018), and the already-failed Task keep.

#### Strengths claimed

1. **Smallest public and test surface.** B adds no `/sc:closeout` argument (B Answers, FR-8), so `OPTION_ROWS`, the argument-hint test and the "at most 100 lines" file test at `tests/commands/test_closeout_command.py` stay as they are. A needs four-argument edits in three places plus a coordinator duty to pass `--keep-terminal` (A FR-7); C also rejects a new public flag ("No new public closeout flags"). B also keeps the header contract line `settle.sh:39` ("no stdin read except in check") true, because B reads no stdin; A must rewrite it.
2. **Flags-only inputs follow the existing precedent.** `cmd_task` already takes `--issue-done` from the skill (`SKILL.md:65`, `settle.sh:1186`); B's `--issue-done` and `--handback-open` use the same shape and the same `once`/`need_value` helpers (`settle.sh:72-82`). C's `--issue-result LINE --task-result LINE --audit-result LINE` puts whole script lines inside shell arguments and then needs "reject multiline receipts" parsing that the stdin idiom of `check` already avoids.
3. **`--match differs` is checked first**, as `refs/settle.md` section 2 and `refs/result.md` say for every step (X-016); A puts `no_dispatch` ahead of it.
4. **Zero rows or several rows keep with `identity_uncertain`** (B FR-4). WC:461 says "zero rows, or more than one for a Dispatch, release nothing and the owner is told once" and maps an uncertain identity to the `identity-uncertain` mark. A's `not_applicable why=not_found` writes no mark (A FR-2, "`not_applicable` writes no mark"), so a possibly live terminal leaves no trace.
5. **A distinct `failed` status with exit 1** (B FR-5, FR-6). `release_unknown` means Orca could not prove the terminal is still open or closed; printing it as `kept` with exit 0 (A) hides a possible half-release. The exit-1 shape is the one `task_out` already uses for an escalated line (`settle.sh:1144`) and the skill already says "A step that escalates does not stop the next one" (`SKILL.md:65`), so no flow changes. B keeps `closeout.status` untouched (B Result block).
6. **Smallest closed token set (11 kept, 2 failed) and no collision with `check`.** B puts its sentence-table rows under a `terminal` first cell, so `cmd_check`'s known-`why` set built from `issue|task|both|any` (`settle.sh:136-137`) and the 16-token pin stay untouched (B Result block). C's 23 detail tokens each need a fixed sentence, a pin and a code mapping.
7. **Fail-closed gate order with no call before the last gate.** Steps 1-4 make no `gh` and no `orca` call (B FR-3); a missing `--issue-done` always keeps. The Dispatch id is checked against `^[A-Za-z0-9_.-]+$` before it reaches `orca` (B FR-2), which stops an id such as `--run` from becoming a flag of `worker-release`; neither A nor C specifies that check.
8. **O9 edited by the "keep the pinned phrases" method** (B Contract wording). The pinned O9 tuple is at `tests/skills/test_worker_contract.py:4585-4596` and matched with `limit in bullet` (`:4619-4620`); keeping its phrases means the test edit is two added phrases, not a rewrite. B is also right on the `_PM_PHRASES` pin: `settlement_scope` pins "without asking, and tells the owner afterwards in one line per pull request" (`:5477-5481`), which B keeps and A's replaced first sentence drops (X-012).
9. **The coordinator keeps a role for the other recorded Dispatches** (B Terminal settlement edits). WC:461 says "one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one)", and closeout takes one `--dispatch`. B is the only variant that says who handles the rest.
10. **Acceptance protections that cost one line each:** a static test that `worktree_cleanup.py` never mentions `scheduled_tasks.lock`, a test that `worker-release` appears once and only inside `cmd_terminal`, and a docs sweep of `docs/designs/sc-closeout.md` and `PROVENANCE.md` (B Test plan, Risks).
11. **The Task-order swap stays a text-only change** (B FR-8): B's gate list does not read the `TASK` line, so moving step (e) before (c) loses no gate. A's gate 5 reads `TASK` and A must say "gate 5 is skipped" in the flipped order; C splits the task write.

#### Weaknesses identified in other variants

1. **A: `worker-list` guards short of the contract.** A releases on `terminalState == reclaimable` alone (A FR-4 step 2). WC:461 requires "`terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, no other row on its terminal handle is active or newer" and a row of the bound Run. B has the `nextAction` check; C has all of them (X-006).
2. **A: wrong claims about the tests.** A says `settlement_scope` "loses 'the coordinator releases the terminal of every worker Dispatch' wording" as a pin (A Test plan); no test pins that text, and the real pin at `test_worker_contract.py:5479` sits in the sentence A replaces and is not mentioned (X-012, confirmed by reading `:5470-5485`). A's O9 text drops two pinned limits ("it never uses the terminal close command", "any other closeout result leaves the terminal as it is") while its plan only adds phrases (X-011). A's "99 lines today" for `closeout.md` is wrong: `wc -l` gives 98 (X-014, harmless).
3. **A: `--match differs` is gate 2, not first** (X-016), against the convention in `refs/settle.md`.
4. **A: `--keep-terminal` is a safety control that depends on the coordinator remembering it.** A admits the backstop (Orca reporting `active`) is UNVERIFIED (A Risks). A new public flag therefore buys a control whose failure mode is a released terminal in use. It also forces the "at most 100 lines" and `OPTION_ROWS` churn.
5. **A: exit 0 for every status including `release_unknown`** (A FR-2), and gate 3 folds `unclear` and `no_verdict` into `not_done`, which A then maps to `handback-open` (A Contract wording). WC:461 maps `unclear` and `no_verdict` to `not-releasable` (X-009).
6. **C: a requirement against its own constraint.** C says "Public closeout arguments remain unchanged" and also that "the caller supplies `--handback clear` only after checking its current run note". A person-run closeout or a skill fed only the public arguments has no way to see the run note (X-015). The three-state flag is good design with no defined supplier.
7. **C: heavy interface and token surface.** Five required flags carrying whole script lines, 23 detail tokens, a six-code `code` field computed inside the script (the contract's coordinator codes, a layering the script does not need), and a reread before release that duplicates the lookup read made a moment before. Most of it is correct; none of it is small, and B's lighter shape reaches the same keep decisions for the cases the seed brief lists.
8. **C: it turns an unverified fact into an implementation blocker.** "Do not ship an unverified default" (C FR-7) plus a split task preflight and final write changes `cmd_task` structurally for a Task flip that Orca's own help argues against ("Terminal state is process accounting and is reported separately from Task status", `worker-list --help`). D5 as given says: default after, move only if the throwaway release shows the flip. C also says to capture the release JSON "before writing the parser" while the spec's other text says exit zero is not success; B and A avoid the parser.
9. **C: no single ordered gate list** (S-009: "Other negative gates may return before any worker lookup"), so two implementers could order `person_kept`, `audit_pending` and `not_merged` differently.
10. **A and C on `cmd_task`.** A leaves it alone (the lowest-risk way; see Concessions). C reuses its lookup in a flipped order.

#### Concessions

These are B's genuine weaknesses; the diff analysis lists the factual ones and I agree with each.

1. **X-007: B reads `worker-list` once with no paging.** `worker-list --help` returns "at most 100 local rows, newest first, by default" and says to continue with `page.nextCursor`; WC:461 says to read "to the last page". On a large Run the target row can be off page 1 and B returns `identity_uncertain`. The change is to loop on `page.nextCursor` with a cap, as A does; it is safe (fails closed) but wrong as written.
2. **X-010: B's O9 text fails its own pin.** The pin is lower case, "it never uses the terminal close command"; B writes "It never uses ..." as a new sentence, and `limit in bullet` is case-sensitive (`test_worker_contract.py:4619-4620`). B claimed to keep every pinned phrase. A one-word fix.
3. **X-013: B's 471 insertion breaks `_NEVER_SETTLEMENT`** (`test_worker_contract.py:5881-5885`: "...sub-bullet, or on the person's own order that the sub-bullet names"). A's choice to leave 456 and 471 alone is right; B should drop that edit.
4. **No TASK gate (C-005, X-019).** The seed brief says an escalated item keeps the terminal; B's D3 says it, but FR-3 has no check on the `TASK` line. A's gate 5 and C's are right. B can take the skill-passed `--task-done` flag or read stdin.
5. **Row predicate (X-006).** B has `nextAction` but not the bound-Run and "no other row on the handle is active or newer" test that WC:461 requires. C's predicate is the right one.
6. **Mapping (X-009).** B's gate 2 (`not_done`) fires before gate 3 (`handback_open`), so a `left_open` result maps to `not-releasable`, where WC:461 says `handback-open`. C's mapping matches the contract.
7. **No run-note path for an open hand-back round (C-003, X-015).** B reads only the `ISSUE` and audit lines, so a round that exists only in the coordinator's run note is invisible. A's `--keep-terminal` addresses it; I weigh the added public surface against it but concede B has a gap, narrowed by D2 (the coordinator passes `--dispatch` only after the person's yes).
8. **FR-1 is not a "pure extraction".** `task_out` exits the process (`settle.sh:1136-1146`), so the merged and Orca-run gates cannot be lifted into helpers that both steps call without return-code wrappers in `cmd_task`. A's choice, leave `cmd_task` alone and keep the gates inline in `cmd_terminal`, has lower risk. B should either do the extraction with return codes and prove the existing task tests unchanged, or drop FR-1.
9. **No terminal handle in the line (C-014).** WC:461 has the coordinator tell the owner the handle; B's line carries only the Dispatch id.
10. **Removing `worker-release` from `NEVER_IN_A_SCRIPT` entirely** (C-029) loosens `branch-landed.sh` too; A's split is right.
11. **A `no_dispatch` outcome as `kept`** is a close call with A and C's `not_applicable`; I treat it as a tie.
12. **The `left_open` plus `already_closed note=none` hole** (A-005) is shared, not B-specific.

#### Shared assumptions

- **A-001: QUALIFY.** The Closeout duty passes the Dispatch id (WC:451, as A cites), so the coordinator-run path always has one. A person-run closeout without `--dispatch` ends `no_dispatch`, and then only the person's own order releases it. The spec should say so and the coordinator should report it once.
- **A-002: QUALIFY.** The gate mirrors `cmd_task` (`run-current`, `settle.sh:1197-1201`), and the worker-list is scoped to the bound Run by default (`worker-list --help`: "scoped to the Run bound to the calling terminal"). A closeout from an unbound terminal ends `kept no_orca_run`, which is fail-closed. Safe, but the spec must name who picks it up.
- **A-003: QUALIFY.** Coordinator-run closeouts reach the run note. Person-run ones reach only the person; the terminal stays kept and the person's order (WC:461, last sentences) is the way out. The coordinator mapping should not depend on seeing every result.
- **A-004: ACCEPT.** `worker-release` acts only on a settled Dispatch and "an inspectable output archive is preserved before the terminal closes, so worker-read still returns output afterwards" (`worker-release --help`); it closes the agent terminal, not the worktree or its files, so `.dev/issues/<N>/result.md` stays on disk.
- **A-005: REJECT.** The rule at `SKILL.md:65` does not catch every done closeout: an issue closed before closeout prints `ISSUE already_final how=already_closed note=none` (`settle.sh:845-856`, `issue_out already_final how=already_closed none "$extra"`), which fails the rule, while WC:461 counts `already_closed` as done. All three variants keep in that case, which is fail-closed and tolerable; whether a person-closed issue is "done" is an owner question, not a script decision. The claim "this rule is complete" is false and should be recorded as a known keep.
- **A-006: REJECT.** D2 (the coordinator releases a kept terminal "before a hand-back round") collides with the Not-done result duty (WC:459), which sends the hand-back instruction through `send` and the idle-prompt probe to the agent in that same terminal. B stated only the keep side (B Risks) and wrote D2 as given; A's choice to name the tension and hand it to the owner is the right handling, and B should adopt it.
- **A-007: ACCEPT.** `commands/closeout.md:19` says it is for a person or the orchestrator, never a worker; WC:456 keeps it on the never-as-worker list; the help says the release closes "only the exact coordinator-owned agent terminal".
- **A-008: QUALIFY.** Only `page.nextCursor` and the filter names appear in the help; `dispatchId`, `terminalState` and `projection.nextAction.kind` come from WC:461. A wrong name fails closed (`identity_uncertain`, `not_releasable`), never to a release, and the live check must confirm them.
- **A-009: ACCEPT.** `worker-release --help`: "Idempotent: repeating the call reports already_released. Only release_unknown exits 1; retained, release_pending, and already_released exit 0."
- **A-010: QUALIFY.** That releasing removes `.claude/scheduled_tasks.lock` is unverified in all three; it stays a live check (REQ-1209005) and a surviving lock is a follow-up, never a whitelist (#881).
- **A-011: ACCEPT.** `settle.sh:138` loops over `ISSUE TASK` only, and the 16-token pin stays untouched if terminal sentences sit under their own first cell.
- **A-012: ACCEPT.** The help says "settled (succeeded or failed) worker"; closeout runs after the worker is done. Note a failed Dispatch is also settled, which is why C's already-failed Task keep is worth adding.
- **A-013: QUALIFY.** The help ("reported separately from Task status; a completed Task can still own a live terminal") points to no flip, but D5 requires the throwaway check, and the default order (after the task step) is correct only until that check runs.

#### Position table

| id | superior | confidence | evidence |
|---|---|---|---|
| S-001 | tie | 55 | A and B both give ids; B adds a design stance |
| S-002 | tie | 55 | granularity differs, none changes behavior |
| S-003 | B | 60 | live check is REQ-1209005, deserves its own FR |
| S-004 | tie | 55 | all cite lines; B warns to re-check |
| S-005 | A | 65 | A's one status-token table is clearest |
| S-006 | tie | 60 | format only |
| S-007 | tie | 60 | A and B both group by file and name edits |
| S-008 | tie | 55 | C shortest but ambiguous (S-009) |
| S-009 | A | 60 | one numbered gate list plus Orca sequence; C has none |
| S-010 | A | 65 | A gives the YAML snippet for the template |
| C-001 | B | 60 | flag-only follows `--issue-done` precedent, keeps `settle.sh:39` true |
| C-002 | tie | 55 | script-held (A, C) versus flag precedent (B), both fail closed |
| C-003 | C | 60 | three-state attestation; `refs/result.md:46` warns none is ambiguous |
| C-004 | B | 55 | no new flag; A's `--keep-terminal` adds tests and a coordinator duty |
| C-005 | A | 60 | seed brief: escalated item keeps; B has no gate |
| C-006 | C | 55 | audit escalated or not run keeps; fail closed |
| C-007 | A | 65 | `worker-list --help` caps 100 rows; A pages with 10-page cap |
| C-008 | C | 70 | WC:461 lists all row conditions; C carries them |
| C-009 | C | 55 | WC:461 reads, reads again, releases, reads again |
| C-010 | B | 65 | WC:461 zero rows release nothing and mark; A writes no mark |
| C-011 | tie | 55 | not_applicable versus kept; both leave it to the person |
| C-012 | B | 55 | `failed` separates unknown release from kept |
| C-013 | B | 60 | exit 1 mirrors `task_out` escalated at `settle.sh:1144` |
| C-014 | C | 60 | WC:461 owner note names terminal handle |
| C-015 | B | 60 | 13 tokens versus 17 or 23; fewer sentences and pins |
| C-016 | tie | 50 | key sets differ; no behavior change |
| C-017 | A | 60 | handles `SETTLE_FAIL` as `not_reached`, like items |
| C-018 | C | 65 | WC:461 maps `left_open` to `handback-open`, rest `not-releasable` |
| C-019 | B | 60 | D5: default after, swap only on observed flip; text-only |
| C-020 | A | 55 | `cmd_task` untouched; `task_out` exits so B's extraction is not pure |
| C-021 | tie | 55 | wording differs, same rule |
| C-022 | B | 60 | keeping pinned phrases shrinks test edits (case slip aside) |
| C-023 | A | 70 | `_NEVER_SETTLEMENT` pin at test_worker_contract.py:5881 breaks under B |
| C-024 | A | 55 | A's narrowed first sentence and mapping is cleaner than insert |
| C-025 | B | 55 | WC:461: several Dispatches per issue; edge of D1 wording |
| C-026 | A | 65 | surfaces D2 versus WC:459 tension to the owner |
| C-027 | C | 55 | lock refusal shown before; separates other archive guards |
| C-028 | tie | 55 | each adds tests the others lack |
| C-029 | A | 60 | split keeps `worker-release` forbidden in `branch-landed.sh` |
| C-030 | tie | 65 | A and B skip parsing; help lacks field names |
| C-031 | B | 65 | id regex stops flag-like ids reaching `orca` |
| C-032 | tie | 65 | B and C check it first; A breaks the convention |
| X-001 | B | 55 | no new public flag; accepts run-note gap |
| X-002 | tie | 55 | not_applicable versus kept; both no release |
| X-003 | B | 65 | WC:461 zero rows release nothing and owner told |
| X-004 | B | 55 | unknown release must not read as kept |
| X-005 | B | 60 | stopped means no step ran; null matches item fields |
| X-006 | C | 70 | WC:461 row conditions; A lacks nextAction and handle test |
| X-007 | A | 65 | help: 100 rows per page; B's single read is wrong |
| X-008 | B | 55 | D5 default after; swap needs no script change |
| X-009 | C | 65 | WC:461 mapping; B and A each misroute a case |
| X-010 | B | 55 | one-case slip; A's O9 drops two pins |
| X-011 | B | 60 | A's O9 loses pinned limits, plan adds only phrases |
| X-012 | B | 80 | test_worker_contract.py:5477-5481 pins "without asking" phrase |
| X-013 | A | 80 | test_worker_contract.py:5881-5885 pin; A leaves 471 alone |
| X-014 | tie | 80 | `wc -l` closeout.md is 98; no effect |
| X-015 | A | 55 | `--keep-terminal` gives a supplier; C has none |
| X-016 | B | 70 | `refs/settle.md`: match differs first; A breaks it |
| X-017 | tie | 65 | A and B skip parsing the release answer |
| X-018 | C | 60 | audit escalated or not run keeps; fail closed |
| X-019 | C | 55 | help: failed is settled; failed Task is no done proof |
| A-001 | none | 60 | closeout duty passes dispatch; person-run has no owner |
| A-002 | none | 60 | unbound terminal ends kept; fail closed |
| A-003 | none | 55 | person-run results do not reach the run note |
| A-004 | none | 70 | help: archive preserved, files stay on disk |
| A-005 | none | 75 | settle.sh:845-856 prints `already_closed note=none` |
| A-006 | none | 75 | WC:459 sends hand-back to the live agent |
| A-007 | none | 80 | closeout.md:19 and WC:456 say never a worker |
| A-008 | none | 65 | field names from WC:461; fail closed |
| A-009 | none | 85 | help states idempotent, only release_unknown exits 1 |
| A-010 | none | 55 | lock removal unverified; live check only |
| A-011 | none | 80 | settle.sh:138 loops ISSUE TASK only |
| A-012 | none | 70 | help: settled succeeded or failed worker |
| A-013 | none | 60 | help says separate from Task; D5 check required |


### Variant C Advocate

#### Position summary

Variant C is the strongest safety and acceptance-test foundation: it preserves the existing release safeguards, treats missing hand-back evidence as unknown rather than clear, and requires observed proof of Task integrity and lock removal. It is not implementation-ready unchanged: its clearance transport conflict, ambiguous gate precedence and under-specified hand-back transition must be repaired, borrowing A's explicit caller transport and B's small, precisely bounded changes where appropriate.

Evidence labels below name the following fully read inputs; section references use these labels to keep the position table readable.

- A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-A.md
- B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-B.md
- C: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-C.md
- D: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/diff-analysis.md
- Seed: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/seed-brief.md

#### Steelman

### Variant A

A's best argument is that safe automation needs an explicit way for the coordinator to convey information closeout cannot infer. Its FR-7 supplies that path with `--keep-terminal`; FR-3 validates actual ISSUE/TASK receipts rather than trusting an isolated success flag. Its paged lookup, exact Dispatch matching, one-release limit, result template example and explicit changes to existing static tests make implementation and review concrete. A also correctly refuses to hide the contradiction between releasing before hand-back and sending the next instruction to the old agent: its Risks section says the PR must surface that tension instead of silently settling it.

That is a strong implementation-oriented proposal. I would retain A's caller-information transport and its precise test-edit inventory, not reject them because they come from another variant.

### Variant B

B's strongest argument is regression containment. The Design stance and FR-1 constrain changes to the already-tested task behavior, while the new terminal step has its own output and exits. B also requires both `reclaimable` and `nextAction.kind=release`, validates Dispatch syntax, distinguishes unsuccessful release from ordinary retention, and preserves the two-item checker. Its source-scan test requiring one release site is a useful protection against accidentally widening authority.

Those are real advantages. Releasing a terminal should not become an excuse to redesign task settlement, introduce new public arguments unnecessarily, or loosen forbidden operations throughout unrelated scripts. B's caution about changing existing behavior is worth adopting even where its safety inputs are incomplete.

#### Strengths claimed

1. **C preserves the complete release predicate, not just one convenient state.** C FR-5 requires the bound Run, unique Dispatch, settled state, reclaimable state, release action and absence of active/newer users of the same handle. These are not speculative defenses: /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 expressly requires `runId`, the reclaimable/release pair, no active/newer shared-handle row and no open S14 ask. C FR-3 also preserves the person's keep order. Acceptance should include one negative test per predicate and a target appearing only on a later page. A omits several predicates; B preserves only part of them.

2. **C tests hand-back evidence at the right level.** C FR-3 says `pending` and `unknown` keep; `issue.handback: none` alone does not establish clearance. The latter is verified in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:46: unclear escalations also print `none`. The actual run-note definition is in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461: no unread remaining-sent round and no waiting HANDBACK STOPPED line. C's tests cover both, unknown clearance, flagged audit and required audit not run. This is substantially stronger than testing only a freshly printed ISSUE line.

3. **C makes the Task-order unknown a release gate for the implementation.** C FR-7 says “do not ship an unverified default,” records Task and Dispatch state before/after, and pins the observed behavior in a regression test. Its alternate sequence validates task eligibility before release, then performs final task settlement afterwards. A's FR-6 instead skips its TASK gate if release must move earlier, weakening protection exactly when ordering becomes difficult. B has no TASK gate to preserve. C also explicitly prohibits rewriting a successful release as “kept” merely because the later Task write failed. That separates two independent side effects honestly.

4. **C prevents explicit Dispatch task completion from becoming terminal-release authority.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1183-1188 gates title-based completion on the issue verdict, but explicit Dispatch completion bypasses that gate. C's opening and FR-2 keep terminal eligibility independent. The script also accepts `failed` as already-final at :1241-1242; C explicitly keeps that case rather than treating finality as success. Its negative test therefore must assert zero release calls even when task settlement itself returns a non-escalated line.

5. **C's release tests verify truth, not a successful command invocation.** C FR-6 requires a fresh read before mutation and a released readback afterwards. Its test plan covers incomplete lists, duplicate rows, absent rows, shared handles, wrong Run, pending release and failed readback. “Exit zero alone is not success” is an appropriate acceptance rule. Pending/unknown results must remain visible even when item settlement is complete; C's result contract states that distinction explicitly.

6. **C gives the lock requirement an observable before/after criterion.** C's Live acceptance paragraph requires the original lock refusal, release, then normal archive/retire checks, retaining Task/Dispatch evidence. Seed Success Criteria requires the absence of the lock refusal, not merely a release call. C also separates unrelated cleanup guards from this criterion. That avoids both false acceptance caused by deleting the lock and false failure caused by some other cleanup restriction. No live acceptance has occurred in this debate.

#### Weaknesses identified in other variants

1. **A's release predicate loses existing protections; B's loses fewer but still loses some.** A FR-4 proceeds from `reclaimable` directly to release. B FR-5 checks the release action but does not specify the bound-row Run identity, shared active/newer handle, person's latest keep order or open S14 ask. The stronger predicate is already required by /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461. A happy-path fake with one reclaimable row would miss these regressions. C's identity matrix is the better minimum acceptance surface.

2. **B's one-page lookup cannot prove unique identity or inspect all shared-handle rows.** B FR-4 explicitly uses one unpaged list. D X-007 reports the installed help's 100-row default and cursor continuation; independently, the current contract at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 requires reading to the last page, matching totals and detecting changes while reading. Keeping when a target is off page one is a missed release; releasing without seeing a conflicting later-page handle is the more serious risk. A and C at least require pagination; all need the completeness checks discussed in Concessions.

3. **B's hand-back flags ignore durable round state.** B FR-8 derives `--handback-open` only from `left_open` or a flagged audit. A done rerun can have neither while the run note still contains an unread round or a waiting stop line. A's FR-7 supplies a caller flag for those facts; C FR-3 models unknown evidence safely. B needs that information path before its short interface is acceptable.

4. **A and B do not close the full negative test surface for items and audit.** B has no TASK gate despite Seed Constraints requiring escalated items to keep. A FR-3 rejects missing/escalated/none_found TASK but allows already_failed. Both focus on flagged audit and omit escalated or required-but-not-run audit. /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:26 documents audit escalation and several not_run cases; not all imply safe release. C's more explicit gates should become parameterized negative tests, not merely descriptive prose.

5. **A's alternate order drops a safety gate rather than preserving it.** A FR-6 says gate 5 is skipped when terminal moves before task. That is not equivalent to the default path. B FR-8's text-only reordering similarly does not demonstrate final Task integrity. C's preflight/final-write alternative costs more only if the live observation requires it, and retains the same release eligibility. The acceptance test should fail if any branch releases after failed preflight or leaves the Task reset.

6. **Several apparent precision advantages are not reliable as written.** D X-010 reports B's case-sensitive O9 pin mismatch; X-012 and X-014 report A's incorrect pin inventory and line count; X-013 reports B's unlisted Never-pin break. These are the diff analyst's findings, not tests I ran. A's selective prohibition split is better than B's removal from both shared lists: unrelated scripts should still forbid release. Passing old pins alone is not proof of correct behavior, but a spec that promises unchanged tests must name every intentional change.

7. **A's token precedence and B's retained-code mapping are inconsistent with the intended contracts.** A checks no Dispatch before match differs, whereas /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:40 gives match differs precedence. B maps `not_done` into not-releasable, even when `left_open` is the cause; A folds unclear into handback-open. The terminal-settlement paragraph at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 distinguishes those reasons. C's separate unclear case is better, but still needs a fully ordered decision table.

#### Concessions

- **X-015 is C's own unresolved interface conflict.** Requiring the caller to check its run note while forbidding new public arguments does not define how a person-run invocation acquires that note. Defaulting to unknown is safe but may prevent the required release indefinitely. C needs a defined source and transport, an unbound/person-run case and an integration test. A's public keep transport solves more of this problem than C's present prose, although absence of A's keep flag must not itself become proof of clearance. I favor accepting a narrowly specified transport over defending C's no-new-flags constraint.

- **C lacks one ordered gate table.** Its required receipt flags and early no-Dispatch outcome also need reconciliation: a caller without Dispatch should not need fabricated receipts. Argument errors, match mismatch, no Dispatch, missing evidence and operation failure need deterministic precedence and exact-output tests. A/B's structured gate lists are superior presentation for this purpose.

- **C is too compressed about existing test edits and wording.** A's per-file inventory and B's bounded extraction tests are better implementation aids. C's “reconcile” instruction for Post-merge/Never does not establish which pins change; preserving already-compatible sentences is safer than rewriting them. The factual errors D attributes to A/B are not C's errors, but they are a warning against accepting any of our unexecuted test-edit claims.

- **C's release-answer parser is unnecessary unless observation proves it necessary.** A/B correctly use readback as the status authority. A prior released row can mean already gone; a reclaimable row followed by a confirmed released row can mean released even if the release answer is opaque. If an already_released response needs distinguishing after a race, C must first capture the actual schema. No field names should be invented to satisfy the output design.

- **C's kept status can misdescribe an unknown operation.** Its own FR-7 says a completed release must not be rewritten as kept, yet FR-8 puts unknown/failure into kept details. B's explicit failed outcome communicates operation uncertainty more cleanly. C needs either a documented “not confirmed released” meaning or a distinct failure status; the caller must still produce the final result after exit 1.

- **C's STOP-as-kept choice overstates observation.** A/B's null fields better distinguish a terminal step that never ran from one that inspected and retained a terminal. The known Dispatch may be reported separately, but a STOP should not imply a checked terminal state.

- **C does not fully specify consistent pagination.** “Complete list” needs the contract's total-count and unchanged-during-read checks, a bounded failure policy and cursor-cycle handling. A supplies a concrete bound; C supplies no bound. Neither should release on a merely syntactically complete but inconsistent snapshot.

- **C's hand-back alignment is a requirement, not an executable transition.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:459 currently sends to the existing idle agent. C correctly identifies that a released terminal cannot receive it, but must not invent an unapproved worker-launch mechanism. A is better at exposing the conflict for a precise ruling; keep-before-ambiguity is the interim safe outcome.

- **The shared already-closed gap is real.** The issue early return at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:852-858 prints already_closed with no done note. C's done-note gate therefore excludes an ordinary already-closed receipt. Safety does not justify silently calling that full coverage: specify independent done evidence or explicitly report that it is unavailable. Do not turn every manually closed issue into a done verdict.

#### Shared assumptions

- **A-001 — QUALIFY.** The coordinator's adoption path is defined to pass Dispatch in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:451, but that does not establish every person-run invocation does. Require a tested missing-Dispatch result and a named reporting/recovery owner; never infer identity by title to fill the gap.
- **A-002 — QUALIFY.** Bound-Run identity is a mutation safeguard, not a universal property of callers. A person-run unbound session must keep without binding another Run, and the result must name the blocked release so the authorized coordinator can handle it deliberately.
- **A-003 — REJECT.** No specified delivery path proves every person-run result enters a coordinator run note. Result printing and result consumption are separate acceptance cases; automated marks need a defined ingestion path, not assumed ambient visibility.
- **A-004 — REJECT.** Merged PR plus settled Dispatch alone does not prove the worker has finished all local writes. The existing Completion/Post-merge duties sequence reading the result before finish, but direct closeout can bypass that context. Preserve final-worker/idle evidence and test a session still writing its result; do not use task-update completed as a substitute.
- **A-005 — REJECT.** The claimed completeness of the done-note rule is false: the already-closed early return lacks a note. Keep the distinction between actual done evidence and mere closure, but explicitly cover already-closed-with-established-done, already-closed-without-evidence and flagged-audit cases. Broadening eligibility silently would be unsafe.
- **A-006 — QUALIFY.** The owner-decided coordinator role remains binding; compatibility with the current same-agent hand-back mechanism is not established. The next-round transition must be reconciled explicitly, with a test proving no send targets a released terminal, before that branch is accepted. This qualification does not reopen who owns done-path release.
- **A-007 — ACCEPT.** The existing never-as-worker boundary makes no self-release guard necessary within the supported caller contract; pin that boundary.
- **A-008 — QUALIFY.** Contract/help names are adequate for a proposed design, not an observed wire schema. Capture a real paged list and release response before implementing shape-dependent parsing.
- **A-009 — ACCEPT.** Idempotent release is part of the supplied documented contract, but tests still require read-first behavior and confirmed released readback; idempotency does not authorize automatic retries.
- **A-010 — QUALIFY.** Lock disappearance is a live acceptance hypothesis, not an established effect. If it survives release, the requirement remains unmet; neither removing nor whitelisting it is an acceptable substitute.
- **A-011 — ACCEPT.** Terminal is a reported side effect, not a settled item. Keep the two-item checker and test that release uncertainty remains visible without changing item completion.
- **A-012 — QUALIFY.** Release requires a settled supervised Dispatch; closeout must verify that eligibility rather than assume invocation implies settlement. Task completion and Dispatch settlement are distinct evidence.
- **A-013 — QUALIFY.** The after-task default is provisional. Record the one throwaway state comparison and pin the observed order before implementation acceptance.

#### Position table

The evidence column refers to the full-path labels above and their named sections. Confidence measures this comparative judgment, not whether implementation or live checks have passed. `tie` includes genuine equivalent approaches; `none` identifies a gap none resolves adequately.

| id | superior (A, B, C, none or tie) | confidence 50-100 | evidence in at most 15 words |
|---|---|---|---|
| S-001 | B | 91 | B Decisions: numbered choices plus explicit regression-containment stance. |
| S-002 | C | 92 | C FR-2/3/5/7 separate eligibility, clearance, identity and Task integrity. |
| S-003 | C | 95 | C FR-7: observation is mandatory before shipping; regression pins observed order. |
| S-004 | C | 96 | C uses full absolute paths and ranges for evidence. |
| S-005 | A | 92 | A FR-2 table makes closed status/token combinations easier to audit. |
| S-006 | tie | 86 | All Risks sections enumerate relevant hazards; formatting alone changes no guarantee. |
| S-007 | A | 94 | A Test plan inventories existing test edits and fixture changes concretely. |
| S-008 | tie | 90 | C is shorter; A/B expose implementation detail; length alone proves neither quality. |
| S-009 | B | 94 | B FR-3 explicitly orders gates and makes match mismatch first. |
| S-010 | A | 92 | A Result block provides directly inspectable YAML schema. |
| C-001 | A | 85 | A FR-1 receipts on stdin avoid C's many required receipt arguments. |
| C-002 | tie | 94 | A FR-3 and C FR-2 validate issue receipts independently. |
| C-003 | C | 97 | C FR-3 checks durable run-note state and preserves unknown clearance. |
| C-004 | A | 87 | A FR-7 defines caller transport; C forbids flags without replacing transport. |
| C-005 | C | 97 | C FR-2 also rejects already-failed Tasks; B has no TASK gate. |
| C-006 | C | 97 | C FR-2 rejects escalated audit and required audit not run. |
| C-007 | C | 92 | C FR-5 requires complete pagination; A caps; B reads one page. |
| C-008 | C | 99 | C FR-5 preserves Run, settled state, release action and shared-handle guards. |
| C-009 | C | 97 | C FR-6 rereads immediately before mutation, matching existing safeguards. |
| C-010 | tie | 96 | B FR-4 and C FR-5 keep missing identities, never infer gone. |
| C-011 | tie | 93 | A/C distinguish no target from inspecting and retaining a target. |
| C-012 | B | 85 | B FR-6 distinguishes operation failure from ordinary known retention. |
| C-013 | tie | 91 | B/C signal failed operations while requiring final result production. |
| C-014 | C | 92 | C FR-8 names terminal handle and contract code, meeting identity reporting. |
| C-015 | C | 87 | C details cover real safeguards, though precedence and maintenance need tightening. |
| C-016 | C | 90 | C Result block carries released identity and contract accounting code. |
| C-017 | tie | 93 | A/B null STOP fields avoid implying that the terminal step ran. |
| C-018 | C | 96 | C separates unclear from not-done hand-back retention. |
| C-019 | C | 99 | C FR-7 preserves preflight eligibility and verifies final Task completion. |
| C-020 | A | 90 | A FR-5 leaves cmd_task unchanged unless equivalence tests justify reuse. |
| C-021 | C | 91 | C boundary clearly separates forbidden stop/message from narrowly authorized release. |
| C-022 | none | 88 | A/B pin mistakes; C wholesale rewrite lacks exact changed-pin inventory. |
| C-023 | A | 92 | A preserves already-compatible Post-merge/Never wording and existing pins. |
| C-024 | C | 92 | C consumes receipts while preserving identity, keep-order and readback safeguards. |
| C-025 | C | 92 | C confines coordinator role to kept final workers before hand-back. |
| C-026 | A | 95 | A Risks surfaces conflicting same-agent hand-back instead of inventing a transition. |
| C-027 | C | 96 | C Live acceptance requires lock refusal before and successful checks afterwards. |
| C-028 | C | 96 | C tests identity conflicts, readback uncertainty and final Task integrity. |
| C-029 | A | 97 | A splits prohibition sets, retaining release ban for unrelated scripts. |
| C-030 | tie | 94 | A/B rely on readback without inventing release-answer fields. |
| C-031 | B | 92 | B FR-2 gives a concrete Dispatch syntax and rejection result. |
| C-032 | tie | 98 | B/C make match mismatch first after argument validation. |
| X-001 | A | 87 | A defines transport; C's unchanged-public-interface restriction creates X-015. |
| X-002 | tie | 93 | A/C no_dispatch is not applicable, not proof of retained state. |
| X-003 | tie | 96 | B/C treat zero rows as uncertain identity, not harmless absence. |
| X-004 | B | 88 | B failed outcome avoids labeling an uncertain completed release kept. |
| X-005 | tie | 94 | A/B null STOP fields distinguish no observation from known retention. |
| X-006 | C | 99 | C preserves complete existing release predicate; A/B omit safeguards. |
| X-007 | tie | 97 | A/C paginate; B's one-page identity proof is incomplete. |
| X-008 | C | 99 | C preflight/final-write order preserves gates and verifies Task integrity. |
| X-009 | C | 96 | C distinguishes unclear from hand-back reasons; A/B misclassify cases. |
| X-010 | none | 94 | D reports B's case-sensitive O9 pin failure; no unchanged-pin promise survives. |
| X-011 | none | 93 | D reports A's replacement removes limits its test-edit inventory retains. |
| X-012 | B | 94 | D confirms B identifies the real settlement_scope pinned phrase. |
| X-013 | A | 95 | A leaves compatible Never wording; B insertion breaks an unlisted pin. |
| X-014 | none | 96 | D reports A's line-count error; no rival approach settles this fact. |
| X-015 | A | 97 | A supplies public transport; C lacks a defined person-run clearance path. |
| X-016 | tie | 98 | B/C honor first-match-mismatch convention; A no_dispatch masks it. |
| X-017 | tie | 93 | A/B avoid undocumented release JSON parsing; confirmed readback remains authority. |
| X-018 | C | 97 | C keeps escalated or missing-required audit evidence. |
| X-019 | C | 97 | C rejects failed Task as evidence of successful closeout. |
| A-001 | none | 96 | Adoption path passes Dispatch; none guarantees all person-run calls do. |
| A-002 | none | 94 | All keep unbound callers; none defines complete recovery ownership. |
| A-003 | none | 96 | None defines guaranteed ingestion of person-run results into coordinator notes. |
| A-004 | C | 86 | C final-worker safeguards help; result-write completion still needs explicit evidence. |
| A-005 | none | 98 | All done-note gates exclude ordinary already_closed note=none receipts. |
| A-006 | A | 97 | A explicitly surfaces release versus same-agent hand-back contradiction. |
| A-007 | tie | 97 | All preserve coordinator/person-only closeout and never-as-worker boundary. |
| A-008 | C | 90 | C FR-6 explicitly requires captured JSON before parser implementation. |
| A-009 | tie | 95 | All rely on documented idempotency and read before repeated mutation. |
| A-010 | C | 97 | C tests lock refusal before release and treats survival as acceptance failure. |
| A-011 | tie | 99 | All keep terminal outside ISSUE/TASK checker and item escalation counts. |
| A-012 | C | 94 | C FR-5 explicitly requires settled Dispatch before releasing. |
| A-013 | C | 99 | C requires observed state comparison and regression-pinned production order. |

No code changed and no tests or live release ran. The remaining risks are undefined clearance transport, unresolved next-round delivery and unobserved release/lock behavior.


## Round 2: Rebuttals

### Variant A Advocate (rebuttal)

### Round 2: Advocate rebuttal for Variant A

Persona: architect. Focus: maintainability and extension scaffolding (code domain). Paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1209. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`; "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. Every code fact below was re-read in this round.

#### Responses to criticisms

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

#### Updated assessment of other variants

**Variant B.** Steelman first: B is the most careful about not breaking what passes today. It keeps the pinned phrases (C-022, X-011, X-012), validates the Dispatch id at the point where it enters (C-031), limits the Orca verbs (U-011), separates an unknown release from a chosen keep (X-004), and is the only variant that says who handles retries and kept rows that later become releasable (C-025). Those six points go into the merged spec. After its own concessions, B's core design weakness remains: the decision rule lives in skill prose (`--issue-done`, `--handback-open`). New evidence 1 shows why that matters. The `SKILL.md` rule fails on the most common done path, and the fix needs the `AUDIT` line. Under B that means a third flag and a third prose rule that pytest can only check as text. B's FR-1 extraction is not pure, because `task_out` exits the process (`settle.sh:1144-1145`), which B itself concedes. B's single unpaged read (X-007) and its broken 471 pin (X-013) are local fixes.

**Variant C.** Steelman first: C is right on every question about what the contract requires. That covers the full predicate (X-006), the mark mapping (X-009), the fail-closed three-state hand-back (C-003), the audit and Task gates (X-018, X-019), recording the observed order (A-013) and showing the lock refusal before the release (C-027). I move C-003 to C on polarity (response 4). C's weak points are its interface and layering: five required flags that carry whole receipt lines, the coordinator's six-code `code` computed inside closeout, a STOP shown as `kept` (which C concedes), no single ordered gate table (which C concedes), and a public surface that forbids the only transport for its own clearance (X-015, which C concedes). The merged design should take C's rules and A's structure: stdin receipts, one helper, one ordered gate table and a public attestation flag.

#### New evidence

1. **The done rule releases only on `closed_now`, so A-005 hits every merge that closes the issue with `Fixes #N` and every rerun.** At `settle.sh:847-858` (re-read), the find pass checks `state = CLOSED` and calls `issue_out already_final how=already_closed none "$extra"` before `scan_marker` runs. Any issue that is already closed prints `note=none`, whoever closed it and whatever notes it carries. `already_closed` with `note=posted` or `note=already_there` comes only from `do_close` (`:733`, `:742`), when the issue closes between this run's read and its own close (a race). In all three variants, then, a release happens only when closeout itself closed the issue. The issue in this debate is to be closed by `Fixes`-style links, so the main path the seed targets would always keep the terminal. The evidence needed is exactly the audit. `SKILL.md` step (d) runs it "only when the `ISSUE` line shows `links=closing`", and `refs/settle.md` section 2 gives `how=done` when "the verdict says every criterion is delivered". So `already_closed` plus `AUDIT clear how=done` is the done proof on that path. In A this is one clause in `issue_line_is_done`.
2. **When no Run is bound, the list silently widens to every Run.** `worker-list --help`: "Without --run the list is scoped to the Run bound to the calling terminal, and to every Run when there is no binding; the receipt reports which in scope.source (flag, bound, or all)." All three variants check `run-current` and then call `worker-list` without `--run`. If the binding goes away between those two calls, the list covers every Run. The release step should require `scope.source == bound` and compare each row's `runId` with the `run-current` Run. That is the cheap way to build C's `other_run` guard. No variant names `scope.source`.
3. **Orca has its own release guard, and it is narrower than the contract.** `worker-release --help`: "Never closes setup terminals, configured tabs, reused or pre-existing terminals, user-taken-over terminals, or unproven identities." The help states no check for hand-back rounds, S14 asks or shared active handles. Those guards must live in closeout, which supports C on X-006.
4. **No variant meets the contract's rule for a complete read.** WC:461: "a read is complete only when the rows collected equal the page total and nothing changed while reading". `worker-list --help` caps a page at 100 (`--limit <1-100>`). A pages with a bound, C pages with no bound, B does not page, and none compares the rows collected against the total. The merged spec needs a cap, a total check and a "changed while reading" check that keeps the terminal.
5. **The audit cases C names are visible on A's stdin with no new input.** `refs/result.md` says the audit is `not_run` when "the `ISSUE` line has no `links=closing`, `--match differs` was passed, `evidence` printed `EVIDENCE fail why=gh_failed` ... or the run stopped". So "a required closing-link audit that did not run" is the case where the `ISSUE` line has `links=closing` and no `AUDIT` line is present. "Escalated audit" is the case of an `AUDIT escalated` line. A sees both lines on stdin. B needs new flags and new prose. C needs `--audit-result not_run` from the caller.
6. **Explicit Dispatch completion is independent of the verdict, so the TASK line can never authorize a release.** `SKILL.md` (c): "Pass `--dispatch` when it was given to the command: that dispatch's task is completed whatever the verdict." `settle.sh:1186` guards only the path that finds the task by its title. This confirms C's point that terminal eligibility must come from the issue and audit lines. In A the TASK gate can only keep, never release.
7. **B's extraction is not behaviour-neutral as written.** `task_out` prints and exits (`settle.sh:1136-1146`). A shared helper that calls it would exit `cmd_terminal` with a `TASK` line, and one that does not call it needs return-code wrappers inside `cmd_task`. That supports A's FR-5: leave `cmd_task` as it is unless its outputs stay identical.

#### Shared assumptions (A-001..A-006)

- **A-001: unchanged (QUALIFY).** Coordinator-run closeouts pass the Dispatch (WC:451). Person-run closeouts without it keep the terminal, and the coordinator's remaining duty must cover them (B's U-012 wording).
- **A-002: QUALIFY, sharpened.** Add new evidence 2: without a binding, `worker-list` widens to every Run, so the step must check `scope.source == bound` and each row's `runId`, and must not rely only on the earlier `run-current`. An unbound person-run closeout keeps with `no_orca_run` and is reported.
- **A-003: unchanged (REJECT).** Nothing routes a person-run result into the run note.
- **A-004: unchanged (QUALIFY).** Orca's settled state, the archive kept before close and Orca's own guard (new evidence 3) are strong evidence, not proof that the worker's writes are finished. V-1 records it.
- **A-005: REJECT, strengthened.** New evidence 1 shows the rule releases only on `closed_now`. A bare `already_closed` always has `note=none` (`settle.sh:858`). The fix is mandatory: `already_closed` plus `AUDIT clear how=done` counts as done, and a bare `already_closed` with no audit keeps the terminal as `not-releasable`.
- **A-006: unchanged (QUALIFY).** D2 stands. WC:459 sends the hand-back to the live agent, and the pull request names that conflict for the owner.

#### Position table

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


### Variant B Advocate (rebuttal)

### Round 2 rebuttal: Variant B (refactorer)

Persona: refactorer (technical debt, simplification, minimal-risk transformation paths). Paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1209. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`; "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. In this round I re-read `settle.sh:840-870` and `:1136-1266`, `SKILL.md:55-67`, `refs/result.md:40-52`, `refs/settle.md:22`, WC `:451`, `:456`, `:459`, `:461`, `tests/skills/test_worker_contract.py:5876-5940`, `tests/commands/test_closeout_command.py:8-30,100-108`, `commands/closeout.md` (98 lines), and the installed `worker-list --help`, `worker-release --help` and `run-current --help`.

#### Responses to criticisms

Criticisms of Variant B from round1-A.md, round1-C.md and round2-A.md, answered one at a time. I concede most of them. B's shape (a separate `terminal` subcommand, no change to `check`, closed token set kept apart from item tokens) survives; B's gates and inputs do not.

1. **Unpaged `worker-list` (A weakness 1, C weakness 2; X-007, C-007).** Concede. `worker-list --help`: "Returns at most 100 local rows, newest first, by default ... Continue with the opaque page.nextCursor". WC:461 says to read "to the last page". Fix: follow `page.nextCursor` with a cap (A's 10 pages) and keep with `lookup_failed` on the cap or a failed page. One caution on A's round-2 proposal to add the contract's "rows collected equal the page total" check: the help documents no page-total field (only `page.nextCursor` and `scope.source`), so that check cannot be written until a real list is captured. It belongs in the live check, not in the spec text as a requirement.
2. **O9 text fails its own pin (A weakness 2, C weakness 6; X-010).** Concede. The pin at `test_worker_contract.py:4585-4596` is lower case and matched with `limit in bullet`. Fix: write "it never uses the terminal close command" inside the sentence.
3. **The 471 edit breaks `_NEVER_SETTLEMENT` (X-013).** Concede, and widen it. `test_worker_contract.py:5881-5885` pins "...sub-bullet, or on the person's own order that the sub-bullet names". Line 456 is also pinned: `_L446_EXCEPTION` (`:5930-5933`) requires "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04" to sit before the colon, and WC:456 already says exactly that. B's insertion into 456's opening sentence risks that position test and buys nothing, because 456 already names the exception. Drop both the 456 and the 471 edits. A was right to leave them alone.
4. **`not_done` fires before `handback_open`, so `left_open` maps to `not-releasable` (A weakness 3, C weakness 7; X-009, C-018).** Concede. WC:461: `handback-open` is "a hand-back instruction, a stop line or `left_open`"; `not-releasable` is "the rest". Fix inside B: swap B's gates 2 and 3 so `--handback-open` is tested before `not_done`, and have the skill pass it for `left_open`. `unclear`, `no_verdict` and `reopened` then fall to `not_done`, which maps to `not-releasable`. That matches the contract.
5. **No `not_applicable` status (A weakness 4; C-011, X-002).** Concede as a labelling slip. The seed brief lists "released, kept with reason, already gone, not applicable" (`seed-brief.md:51`). B prints `kept why=no_dispatch`. B's version does write a `not-releasable` mark, so a person-run closeout without `--dispatch` leaves a trace, which `not_applicable` does not (A: "writes no mark"). I still accept the seed's word: add `not_applicable` as a status for `no_dispatch`, keep B's `failed`.
6. **No channel for run-note hand-back state (A weakness 5, C weakness 3; C-003, C-004, X-001, X-015).** Concede the gap; in R1 I called it narrow, which was too kind. B's `--handback-open` has the wrong polarity: it is an opt-in to keep, so everything B cannot see (an unread round, a waiting `HANDBACK STOPPED` line, an escalated or not-run audit, an unknown) ends in a release. For the one irreversible step the default must be keep. The repair stays small: B's flag becomes an attestation, `--handback-clear`, which the skill passes only when (a) the `ISSUE` line is not `left_open`, (b) the audit is not `flagged` or `escalated`, and not missing when the `ISSUE` line shows `links=closing`, and (c) the command carries the public attestation described under "Updated assessment". Without the flag the step keeps with `handback_unknown`. This is C's three-state rule carried by the existing flag shape.
7. **No TASK gate (C weakness 4; C-005, X-019).** Concede. The seed says an escalated item keeps the terminal and B's D3 says so, while FR-3 has no check. The fix is one more attestation flag, `--task-done`, passed when the `TASK` line is `settled` or `already_final how=already_completed`. C's already-failed Task keep is right: `settle.sh:1241-1242` returns `already_final how=already_failed`, and a failed Task is not proof of a good closeout.
8. **Row predicate incomplete (A weakness 1, C weakness 1; X-006, C-008).** Concede. WC:461 requires the bound `runId`, a recorded `dispatchId`, `reclaimable`, `nextAction.kind` = `release`, no other row on the handle that is active or newer, and no open S14 ask. B has only two of these. Adopt C's predicate whole and its `other_run` and `shared_handle` tokens.
9. **FR-1 is not a pure extraction (A new evidence 7, C-020).** Concede. `task_out` prints and exits the process (`settle.sh:1136-1146`), so the merged check (`:1190-1194`) and the Orca-run check (`:1197-1201`) cannot move into helpers that both steps share without return-code wrappers inside `cmd_task`, which is a change to the most heavily tested function. As the refactorer I should have seen this. Drop FR-1: copy the two gates into `cmd_terminal` (about 10 lines), add a comment that they mirror `cmd_task`, and consolidate later once both steps exist and their tests have pinned both outputs. A's FR-5 position (leave `cmd_task` alone) is the lower-risk path.
10. **Decision lives in skill prose (A round 2, C-001, C-002).** Concede in part. The `--issue-done` precedent (`SKILL.md:65`, `settle.sh:1186`) is real, but that flag only widens a title search, whereas this flag gates an irreversible action. A script that reads the `ISSUE`, `AUDIT` and `TASK` lines can be tested against real lines; a prose rule can only be pinned as text. I now prefer A's stdin shape (reading lines like `check` does at `settle.sh:138`) over C's whole-line flag values (quoting and multiline rules for an LLM to get right) and over B's booleans. This is a retreat from B's "flags only" stance; I give up the claim that it keeps `settle.sh:39` true, because one header line ("except in check and terminal") is a small price.
11. **Release answer `failed` status (A round 2 concession, C concession).** Not a criticism; it is agreed. Keep `failed` with exit 1 for `release_unknown`, `release_failed` and a failed readback.
12. **A-005: the done rule fails on a pre-closed issue (A new evidence 1, C-002).** Concede that B's rule inherits the defect. `settle.sh:852-858` prints `ISSUE already_final ... how=already_closed note=none` (plus an optional `reason=<state reason>`, `refs/settle.md:22`) before any marker is scanned, so the common `Fixes #N` path, where the merge closes the issue, ends `note=none` and fails `SKILL.md:65`. The fix inside B costs one sentence because B already orders the audit (d) before the terminal step (e): the skill passes the done attestation when the `ISSUE` line is `closed_now`, or `already_closed` together with `AUDIT clear how=done`. A's note that WC:461 counts "`closed_now` or `already_closed`" without any note means the contract text is looser than every variant. See "New evidence" 2 for how to settle that.
13. **`--match differs` first (not a criticism of B).** Unchanged: B and C follow `refs/settle.md` ("checked first in every step, before any read or write", repeated at `refs/result.md:40`).

Points I do not concede:

- **Public flag as the only transport (A strength 3).** A's flag is needed (see response 6), but A's first form, an opt-out `--keep-terminal`, fails open when the coordinator forgets it. A's round-2 reversal to an attestation flag fixes that, and I accept the reversal, not A's round-1 text. Its backstop, `still_active`, depends on Orca reporting a live agent as `active`, which A itself marks UNVERIFIED.
- **C-031 Dispatch-id validation.** None of the three critics disputes that only B validates the id against `^[A-Za-z0-9_.-]+$` before it reaches `orca`; A did not add it in round 2.
- **C-025 coordinator's remaining role.** Still B alone: WC:461 says "one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one)" and closeout takes one `--dispatch`.
- **C-027, U-013 lock checks.** B's static test that `scripts/worktree_cleanup.py` never mentions `scheduled_tasks.lock` stays as a cheap guard; C's before-and-after lock refusal is the better live check (I take it, see below).

#### Updated assessment of other variants

**Variant A.** Steelman: A is the best skeleton. It has one ordered gate list, an exact four-call Orca sequence, one decision helper that reads the `ISSUE`, `TASK` and `AUDIT` lines, `cmd_task` untouched, a split of the forbidden-verb list (`worker-release` stays banned in `branch-landed.sh`), the only test that pins the never-a-worker sentence, the only owner-facing statement of the D2 versus WC:459 conflict, and the only YAML snippet for the template. Its round-2 rebuttal conceded every real defect (predicate, pins, `--match` order, `failed`, mark mapping, zero rows, audit gaps) and then improved the design: attestation polarity, the `already_closed` plus `AUDIT clear how=done` rule, `scope.source`. Critique: three open points remain. First, the paging proposal needs a total check whose field name is undocumented (response 1). Second, a public flag uses the last two lines of a 98-line file under a 100-line cap (New evidence 1). Third, the stdin read changes the header contract; that cost is small and I accept it.

**Variant C.** Steelman: C is the most faithful to the contract and the most complete on safety. It has the full predicate, the three-state hand-back flag with the correct warning that `issue.handback: none` also prints on unclear outcomes (`refs/result.md:46`), the audit and already-failed Task keeps, the handle in the receipt, a mapping that matches WC:461, the non-atomicity rule, and the lock refusal shown before the release. Critique, after seeing its defense: C's concessions (X-015 transport, no ordered gate table, STOP shown as `kept`, a parser it does not need) are all fair, and C's round-1 text accepted A's transport. One further weakness I have not seen anyone name: C's tokens `person_kept`, `person_declined` and `terminal_ask_open`, and its `--retain-code` flag, depend on facts only the coordinator knows (the person's latest own message, an open S14 ask), and C forbids the only way to pass them. They have the same missing supplier as the hand-back flag. One attestation flag from the coordinator ("run note is clear: no open round, no keep order, no open ask") can carry all three, so C's token list can shrink from 23 without losing a contract guard.

**The merged shape I now support.** A's structure (`terminal` subcommand reading `ISSUE`, `TASK` and `AUDIT` lines, ordered gate table, four-call Orca sequence, `cmd_task` untouched) plus C's predicate and mark mapping plus B's id regex, kept-pin method for O9, `failed` status and coordinator role for other Dispatches. One public attestation flag, off by default (keep), carries the run-note facts. Orca's own guard ("Never closes ... user-taken-over terminals, or unproven identities", `worker-release --help`) lowers the risk but does not replace these checks, as A noted.

#### New evidence

1. **The command file has two lines of room.** `commands/closeout.md` has 98 lines (`wc -l`), and `test_command_is_at_most_100_lines` (`tests/commands/test_closeout_command.py:106-107`) enforces 100. Every variant adds a Will Do bullet (one line, and `test_closeout_command.py:131-140` forces the Will lists to be equal). A public attestation flag adds an option row (one line). That reaches exactly 100 with no slack, and the unchanged opening paragraph ("settles two items", line 14) cannot also be edited unless something is cut. The flag therefore must be defined in `SKILL.md` and the Usage block, with one line in the command file; B's earlier plan to edit the opening paragraph must be dropped or traded for the option row. This favors a single flag, not several, and no flag that needs explanation in the command file.
2. **The contract is looser than all three variants on `already_closed`.** WC:461 says the release is eligible when "the closeout issue item is `closed_now` or `already_closed`", with no note condition. `SKILL.md:65`'s `--issue-done` rule was written for title-matched tasks, where a pull request can name any issue number; it was never meant to be the release rule. So the three variants (all keep on a bare `already_closed`) are stricter than the owner's text on the most common path. Two defensible rules exist: the contract's literal text, or A's `already_closed` plus `AUDIT clear how=done`. Because the audit step (d) runs for a `links=closing` issue whether it is open, closed by the merge or closed by a person (`SKILL.md:66`), A's rule is the safe default; the choice between them is an owner question and the pull request should state which it took. `reason=` on the line (`refs/settle.md:22`) is not enough alone: a merge that closes the issue shows `COMPLETED` even when the audit later flags remaining criteria.
3. **A page-total check cannot be specified from the help.** `worker-list --help` names `page.nextCursor` and `scope.source` but no total or change counter. The contract's "rows collected equal the page total and nothing changed while reading" (WC:461) is a coordinator-level rule whose field names are unverified. The spec should fix a cap plus a cursor chain, record the real field names from the live capture (as C requires before writing any parser), and fail closed if a field the check needs is missing.
4. **"Settled" may be produced by closeout's own task write.** `worker-release` needs a settled Dispatch (`worker-release --help`: "post-completion cleanup for a settled (succeeded or failed) worker"). If Orca settles a Dispatch only when its Task is completed, then in the default order a settled row proves only that closeout's own `task-update completed` ran (`settle.sh:1244`), not that the worker finished its own writes. That is why A-004 is not a plain ACCEPT. It also means the order swap of D5 (release before the Task write) could find an unsettled Dispatch and keep, a failure mode the live check must record.
5. **Redundant read in C's sequence.** C's "reread immediately before the mutation" follows a lookup read made in the same script run a moment before. Unlike the coordinator's wake-to-wake rule that WC:461 describes, nothing happens between the two reads except in-process steps, so the second read adds an Orca call without new information. The read that matters is the readback after the release. This is a small point; it does not change my vote on C's predicate.
6. **`worker-list` without `--run` is not bound to the Run from `run-current`.** `worker-list --help`: "Without --run the list is scoped to the Run bound to the calling terminal, and to every Run when there is no binding; the receipt reports which in scope.source (flag, bound, or all)". A's `scope.source == bound` check is the cheap guard, and it is better than passing `--run <id>`: `run-current --help` documents no field name for the Run id, while the fake at `tests/skills/test_closeout_protocol.py:364-365` only shows `.result.run`.

#### Shared assumptions (A-001..A-006)

- **A-001: QUALIFY (unchanged).** The coordinator's adoption path passes the Dispatch (WC:451). A person-run closeout without it ends `not_applicable no_dispatch`, and nobody owns that terminal; the coordinator duty must say so, using the mark path B described for terminals closeout kept.
- **A-002: QUALIFY (sharpened).** A closeout from an unbound terminal keeps with `no_orca_run`, which is safe. Add A's `scope.source == bound` check (New evidence 6) so the later list call cannot widen to every Run.
- **A-003: REJECT (changed from QUALIFY).** As worded ("every closeout result, person-run ones included") the assumption is false: nothing routes a person-run closeout into the run note. A and C are right; coordinator-run closeouts reach it, person-run ones reach only the person.
- **A-004: QUALIFY (changed from ACCEPT).** The archive stays and files stay on disk (`worker-release --help`), but "settled" can be caused by closeout's own Task write (New evidence 4), so it is not proof that the worker is idle. The residual risk is accepted and recorded in the live check, not gated in code.
- **A-005: REJECT (unchanged, strengthened).** `settle.sh:858` prints `note=none` for an already closed issue; WC:461 counts `already_closed` as done without a note condition. All three variants keep on the most common done path until one of the two rules in New evidence 2 is chosen.
- **A-006: REJECT (unchanged).** D2 (a coordinator release "before a hand-back round") collides with WC:459, which sends the hand-back instruction through `send` and the idle-prompt probe to the agent in that same terminal. The pull request must name the conflict for the owner and not rewrite either side, as A does.

#### Position table

Confidence is my confidence in the comparative judgment. Where two variants match and the third is worse, the evidence column names the pair.

| id | superior | confidence | evidence |
|---|---|---|---|
| S-001 | tie | 60 | A and B number D1-D7; C has no ids |
| S-002 | tie | 55 | granularity differs; behavior unchanged |
| S-003 | tie | 55 | B FR-9 and C gate both make the live check mandatory |
| S-004 | tie | 60 | A and B repo-relative; absolute paths break on move |
| S-005 | A | 60 | one status-to-token table easiest to pin |
| S-006 | tie | 60 | formatting only |
| S-007 | tie | 55 | A and B name edits; both miss a pin |
| S-008 | tie | 55 | length proves nothing |
| S-009 | tie | 65 | A and B ordered gate lists; C has none |
| S-010 | A | 65 | only variant with the YAML template snippet |
| C-001 | A | 58 | stdin lines reuse check's path; B booleans hide judgment |
| C-002 | A | 58 | script-side done rule testable; B prose rule misses already_closed |
| C-003 | C | 72 | three-state attestation fails closed; `refs/result.md:46` warning |
| C-004 | A | 58 | only transport for run-note facts; invert polarity; 98/100 lines |
| C-005 | C | 62 | C also keeps on already_failed (`settle.sh:1241-1242`); B has no gate |
| C-006 | C | 70 | escalated or required-but-not-run audit keeps; A/B check flagged only |
| C-007 | A | 62 | `worker-list --help` 100-row pages; A capped; total field undocumented |
| C-008 | C | 85 | WC:461 predicate: bound Run, release action, shared handle, S14 |
| C-009 | tie | 55 | extra pre-release read adds no information in one script run |
| C-010 | tie | 65 | B and C keep zero rows; WC:461 releases nothing |
| C-011 | A | 55 | A and C match seed value `not applicable`; B kept |
| C-012 | B | 55 | `failed` separates unknown release from kept; B lacks not_applicable |
| C-013 | tie | 60 | B and C exit 1 on failed release, like `task_out` |
| C-014 | C | 60 | WC:461 owner note names the terminal handle |
| C-015 | tie | 55 | token count follows required gates; B's set omits contract gates |
| C-016 | tie | 50 | key sets differ; no behavior change |
| C-017 | A | 60 | null on STOP; `not_reached` covers a failed step |
| C-018 | C | 80 | WC:461: left_open to handback-open, unclear to not-releasable |
| C-019 | C | 55 | preflight keeps TASK gate if release flips Task; cost only on flip |
| C-020 | A | 65 | `task_out` exits (`settle.sh:1144`); extraction not pure |
| C-021 | tie | 50 | all narrow the rule to one named exception |
| C-022 | B | 60 | keeping pinned O9 phrases shrinks test edits (case slip fixable) |
| C-023 | A | 85 | `test_worker_contract.py:5881-5885`, `:5930-5933` pins break under B |
| C-024 | B | 55 | keeps pinned "without asking" phrase; less rewrite |
| C-025 | B | 65 | WC:461: several recorded Dispatches per issue |
| C-026 | A | 75 | WC:459 hand-back goes to live agent; A names it for owner |
| C-027 | C | 65 | lock refusal before and pass after isolates the criterion |
| C-028 | tie | 55 | each adds tests the others lack |
| C-029 | A | 65 | split keeps `worker-release` banned in `branch-landed.sh` |
| C-030 | tie | 65 | A and B use readback; C concedes parser unneeded |
| C-031 | B | 70 | only B checks Dispatch id regex before any orca call |
| C-032 | tie | 80 | B and C put match differs first; `refs/settle.md` |
| X-001 | A | 58 | only defined transport; C forbids its own supplier |
| X-002 | A | 55 | A and C not_applicable match seed; B kept |
| X-003 | tie | 65 | B and C keep zero rows; WC:461 owner told |
| X-004 | B | 60 | unknown release must not read as kept |
| X-005 | tie | 60 | A and B null on STOP; C implies a check ran |
| X-006 | C | 85 | WC:461 row conditions; A and B incomplete |
| X-007 | A | 65 | help: 100-row pages; B reads one page |
| X-008 | C | 55 | task preflight keeps gate if release flips Task |
| X-009 | C | 75 | WC:461 mark split; B and A each misroute a case |
| X-010 | B | 55 | one-case slip, fixed by one character; A drops two pins |
| X-011 | B | 60 | A's O9 drops pinned limits its plan does not remove |
| X-012 | B | 80 | `test_worker_contract.py:5477-5481` pins the replaced sentence |
| X-013 | A | 85 | B's 471 insertion breaks `_NEVER_SETTLEMENT` at `:5881-5885` |
| X-014 | tie | 80 | `wc -l` gives 98; harmless to the conclusion |
| X-015 | A | 60 | C requires run-note clearance yet forbids the carrying flag |
| X-016 | tie | 80 | B and C follow `refs/settle.md`; A breaks the order |
| X-017 | tie | 65 | A and B skip parsing; field names undocumented |
| X-018 | C | 70 | escalated or not-run closing audit keeps; A and B check flagged |
| X-019 | C | 65 | already_failed Task keeps (`settle.sh:1241-1242`) |
| A-001 | B | 55 | B names coordinator duty for other and uncovered Dispatches |
| A-002 | none | 55 | no variant checks `scope.source`; unbound caller keeps |
| A-003 | none | 60 | no variant routes person-run results to the run note |
| A-004 | none | 55 | settled may come from closeout's own task write |
| A-005 | none | 80 | `settle.sh:858` note=none; WC:461 looser than all three |
| A-006 | A | 75 | A names the WC:459 conflict for the owner |
| A-007 | tie | 80 | `closeout.md:19` and WC:456 say never a worker |
| A-008 | tie | 65 | all fail closed on unknown field names |
| A-009 | tie | 80 | help: idempotent; only release_unknown exits 1 |
| A-010 | C | 65 | lock refusal shown before release; pass after |
| A-011 | tie | 85 | `settle.sh:138` loops over ISSUE and TASK only |
| A-012 | C | 60 | C requires a settled Dispatch before release |
| A-013 | C | 55 | C makes the observed flip check a ship gate |


### Variant C Advocate (rebuttal)

#### Responses to criticisms

Persona: qa. Final position: C supplies the strongest release safeguards and acceptance criteria, but A supplies the better implementation structure. I support merging A's receipt-reading structure with C's fail-closed rules, B's distinct failure reporting and a corrected input-validation rule. C must not ship unchanged. The comparisons below judge the submitted variants, while identifying improvements proposed during rebuttal separately.

Evidence labels identify these fully read files; citations using a label refer to its numbered lines or named section.

- A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-A.md
- B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-B.md
- C: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-C.md
- D: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/diff-analysis.md
- R1A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round1-A.md
- R1B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round1-B.md
- R1C: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round1-C.md
- R2A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round2-A.md
- R2B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round2-B.md

1. **X-015: clearance has no defined supplier while new public flags are forbidden. Concede fully.** R1A weaknesses 6, R1B weakness 6, R2A assessment and R2B assessment all identify the same contradiction. C:19 says “Public closeout arguments remain unchanged”; C:23 requires the caller to check its current run note. These cannot establish clearance for an ordinary person-run invocation. R1C already conceded this. I accept R2A response 4's positive, default-off public attestation rather than A's original opt-out keep flag. Missing attestation means unknown and keeps. A coordinator supplies it only after checking current state; a person-run caller without that evidence keeps. An assertion that a person is “outside any coordinator round” is not by itself evidence that no recorded round exists. Acceptance needs command-to-skill-to-script transport tests and an absent-attestation test, not just a script unit test.

2. **The same missing supplier affects keep orders, declined release and S14 asks. Concede the new R2B criticism.** C:23 introduces `--retain-code`; C:43 lists `person_kept`, `person_declined` and `terminal_ask_open`, but C defines no public transport for these facts either. R2B:34 correctly extends X-015 beyond hand-back. One attestation may cover no pending round, no current keep order and no open ask; it must not erase their distinct reporting or invent a person's order. If a caller cannot inspect those facts, it supplies no clearance. The contract requires the latest person's order to win, not the absence of a freshly supplied keep flag. See /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461, “the latest of the person's own orders about that terminal decides.”

3. **Whole receipts in flag values add quoting and validation surface. Concede the interface comparison, not script-side validation.** R1A strength 1, R1B strength 2 and weakness 7, and both Round 2 assessments are right. C:16/19 requires receipt-valued flags and multiline checks. A:22 uses standard input, which the existing checker already uses. Script-owned judgment is still preferable to prose-produced booleans for an irreversible operation; R2B response 10 now agrees. Adopt A's input shape, but explicitly reject duplicate or contradictory final ISSUE/TASK/AUDIT receipts rather than copying the checker's first-line shortcut. A complete initial find-pass line and a later final issue line must not accidentally compete as two final receipts.

4. **Twenty-three details and six codes are too much surface. Partly concede.** R1A weakness 7 and R1B weakness 7 correctly identify maintenance cost. C:43/45 makes the script compute coordinator accounting codes, coupling two layers. The handle is justified because the owner-facing notice must name it; the six-code calculation need not live in the script. Keep observable reasons in the terminal receipt, then map them in coordinator instructions with one tested decision table. Do not shrink the set by dropping audit, failed-Task, wrong-Run or shared-handle gates: R2A:37 and R2B:34 both accept those guards. New evidence below shows that C's code mapping is not merely costly; it also collapses existing waiting states incorrectly.

5. **Gate precedence is undefined; required flags also conflict with early no-Dispatch handling. Concede.** R1A weakness 8, R1B weakness 9 and R2A:37 are correct. C:25 says “Other negative gates may return before any worker lookup,” which is not a complete decision order. Adopt one ordered table: argument validation; match mismatch; no Dispatch; final receipt validation; person/round/ask clearance; item/audit eligibility; merged-PR check; Run/list identity; releasability; mutation/readback. The table must explicitly choose the reported reason when multiple keep gates apply. No-Dispatch must not require invented receipts; a syntactically supplied bad argument remains a usage error. Test paired conflicts, particularly match mismatch plus no Dispatch, and left_open plus failed Task, so reason-to-mark behavior is deterministic.

6. **STOP shown as kept invents an observation. Concede.** R1A weakness 9, R1B's position table and R2A/R2B assessments are right. C:58 deliberately distinguishes result-only `stopped`, but that does not justify a status implying the terminal step inspected or retained anything. Use null terminal fields on a skill STOP, as A/B do; retain the existing top-level stop code. Distinguish failure before the step ran from uncertain outcome after a release attempt. A's `not_reached` idea is useful for the former, but must never mask the latter.

7. **Kept misdescribes a potentially successful but unconfirmed release. Concede.** R1B strength 5, R2A response 5 and R2B response 11 establish the better reporting. C:43 exits 1 for operation uncertainty while calling it kept. Adopt B's `failed` status alongside `not_applicable`; that produces five outcome classes rather than defending either incomplete four-word set. Failed means “release outcome not confirmed,” not proof that the terminal stayed open. Require final result production after exit 1; terminal failure remains separate from the two item outcomes.

8. **The release-answer parser is unnecessary and binds to unverified fields. Concede.** R1A strength 6, R1B weakness 8, R2A and R2B rightly prefer readback. C:31's distinction based on an `already_released` answer is not essential to safe cleanup. A prior released row gives already gone; an attempted release followed by a confirmed released row gives released, without interpreting an undocumented response body. Capture real worker-list receipts for shape-dependent identity/completeness checks; do not require a parser of the release answer merely to justify a more precise race label.

9. **C has unbounded pagination and no consistent-snapshot rule. Concede.** R1A strength 5, R2A response 11 and R2B response 1 are correct about the bound. C:27's “complete list” is insufficient as an executable specification. Adopt a bounded pager, reject cursor cycles, missing required metadata and inconsistent totals/scope, and keep on incomplete evidence. R2B says the total check “belongs in the live check, not in the spec text as a requirement.” I reject that conclusion: /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 already requires “rows collected equal the page total and nothing changed while reading.” Unknown field names prevent an implementation claim, not a safety requirement. Capture the actual schema; if the existing API cannot establish the requirement, report that limitation and keep, rather than silently weakening it.

10. **The second pre-release read is redundant because only local work occurs between reads. Reject the blanket claim; qualify the implementation.** R1B weakness 7 and R2B new evidence 5 overlook external changes. Other sessions and Orca can change rows while this script runs, including while it scans pages. The current contract explicitly says “reads the list again, runs the release operation once per Dispatch and reads the list again” at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461. C:31 carries that safeguard. A fresh validation can detect a newly active shared handle or changed Run scope; it does not make the mutation atomic. Test a changed second snapshot and assert zero releases. If a future verified atomic API eliminates the need, simplify then; none of the submitted variants demonstrates that guarantee.

11. **C restructures task settlement before the need exists. Partly concede; correct the characterization.** R1A weakness 10 and R1B weakness 8 criticize speculative work, while C:35 actually makes the preflight/final-write sequence conditional: “If it changes Task state.” Leave the current task function unchanged if the probe shows no flip. R2A response 9 and R2B's final table now accept the preflight approach if a flip is observed. The acceptance criterion remains: never skip task eligibility simply to reorder release, and never relabel an already released terminal as kept after a later Task failure. A failed attempt to release an unsettled Dispatch in the alternate order also needs a recorded outcome, as R2B new evidence 4 notes.

12. **Making the observation a shipping gate blocks implementation unnecessarily. Reject for acceptance, concede that it need not block preparatory coding.** R1B weakness 8 cites D5's default-after rule; C:35 says “Before implementation is accepted,” not that no code may be written. The seed explicitly calls the throwaway comparison unverified until run and ties production order to its result. Keeping that live check as an acceptance gate is not new scope. It may establish that the simpler default is correct. No one may mark Task integrity or lock removal proven from fake tests alone.

13. **Aligning Not-done result invents a transition or reopens D2. Concede the scope defect.** R1A strength 10, R1B A-006, R2A and R2B are right that C:76 instructs a change without an executable, approved replacement. The real contract at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:459 sends to the existing idle agent and explicitly “creates no Task and starts no worker.” Keep D2's ownership decision, surface the same-agent conflict for a ruling, and do not add a worker launch or silently change hand-back. Acceptance for that branch must eventually demonstrate that no send targets a released terminal. C's “never sends into the released old terminal” remains a valid safety requirement, not authority to invent the mechanism.

14. **C lacks exact existing-test edits and proposes broad contract rewrites. Concede.** R1A's test inventory and R1B's keep-pinned-phrases strategy are better than C:95's generic “revise wording pins.” A/B made factual mistakes, which both now concede, but that does not make C's unspecified reconciliation adequate. Keep already-compatible Post-merge/Never sentences, retain unrelated consent and never-as-worker limits, and inventory every intentional phrase-pin change. Use A's split prohibition lists so unrelated scripts remain unable to release. Prefer B's limited O9 amendment method, correcting the lowercase mismatch, over C's wholesale replacement.

15. **C's narrowing can strand other recorded Dispatches and later-releasable rows. Concede incomplete coverage; do not treat expansion as authorized.** R1A concession 10, R1B strength 9, R2A assessment and R2B:27 correctly identify a case C:76 does not fully assign. The contract at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 records multiple Dispatches per issue. B is superior at naming this coverage gap. However, B's proposed independent coordinator release on later reads is not automatically compatible with D2's “only a kept terminal before a hand-back round.” Explicitly account for uncovered/retried Dispatches and name the unresolved ownership boundary; do not silently reinstate the entire old coordinator habit. Person-run results also have no guaranteed delivery to the coordinator.

16. **All variants miss already-closed done cases. Concede, and accept the narrowed repair.** R2A new evidence 1 and R2B response 12 are confirmed by /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:852-858: already closed returns before marker scanning and prints note none. Accept already_closed plus a valid matching `AUDIT clear how=done` as independent done evidence; keep bare closure without such evidence. This changes terminal eligibility, not the existing title-matched task rule. Test automatic merge closure, manual closure without proof, flagged audit, missing required audit and rerun. The original C rule is not complete merely because it fails closed.

#### Updated assessment of other variants

### Variant A

Steelman: A has the best implementation skeleton: receipt input in tested code, an ordered gate table, a bounded pager, a concrete result template, a selective prohibition-list change and no mandatory change to the existing task function. Its Round 2 response is materially stronger than its original proposal: it accepts C's full row predicate, audit/failed-Task gates, reason mapping and conditional task preflight; it also reverses its public flag to default-off clearance and adopts distinct operation failure. These are substantive corrections, not cosmetic concessions.

Critique: those repairs must become one coherent specification; they cannot be inferred from mutually incompatible original and rebuttal paragraphs. The “exact four-call sequence” is not exact once pagination and C's fresh pre-release validation are accepted. Its original opt-out transport is unsafe; the positive attestation must include keep orders and open asks as well as rounds, with current evidence and a defined person-run unknown case. A's suggested already-closed audit repair must validate receipt identity, not just search for two words. Its helper seam is useful only if the new release path does not inherit the old first-object task lookup. I now prefer A's structure, but not A's original release predicate or original status policy.

### Variant B

Steelman: B's Round 2 is the strongest simplification argument: abandon the supposedly pure task extraction after recognizing that the output helper exits; accept stdin instead of prose booleans; keep a separate terminal step and untouched checker; preserve unrelated pins and bans; distinguish unknown release; name other Dispatches. Its concessions remove most differences of principle. B also correctly insists that undocumented page-total fields must not be invented.

Critique: unknown field names do not justify dropping an already binding completeness rule. The read-before-release is not made redundant by the absence of intervening local writes, because other actors remain independent. Its remaining-role extension still needs reconciliation with D2. Most importantly, its claimed Dispatch regex does not actually exclude option-shaped values; see New evidence. Thus even B's strongest input-validation claim needs a correction and negative tests. Minimal test surface is valuable only after all required safeguards are represented.

### Final synthesis for this round

Use A's structure, C's safety predicates and live acceptance, and B's distinct failure status and minimal contract-edit method. Leave task settlement unchanged unless the observed flip requires a conditional preflight/final-write split. Keep unknown caller state closed by default. Carry terminal identity, but do not embed an inaccurate coordinator state machine in the script. Resolve the hand-back transition explicitly rather than adding launches. No submitted variant is ready to implement verbatim.

#### New evidence

1. **B's regex accepts the very flag-like value its defense says it stops.** B:25 specifies `^[A-Za-z0-9_.-]+$`; R1B:31 says this stops an id such as `--run`. Every character in `--run` belongs to that class, so the claim is false. This finding follows directly from the quoted pattern, not a claim about undocumented Orca parsing. Require either a verified Dispatch-ID grammar that excludes a leading option marker or an explicit rejection of option-shaped values. Add cases for `--run`, `--json`, empty IDs, whitespace and a valid recorded ID. C's vague refusal of unsafe identities is also inadequate, so C-031 now has no fully correct winner as written.

2. **C's coordinator-code output loses the existing waiting lifecycle.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 says waiting-on-person carries `other-run` or `shared-handle`, which “are reasons and never codes of a retained mark,” and an open S14 ask keeps the mark waiting. C:43/45 exposes other_run/shared_handle/terminal_ask_open but funnels keep outcomes into six retained codes. A/B also lack a complete mapping here. A wrong-Run or shared-handle gate must not become permanent identity-uncertain/not-releasable retention merely because the script has no waiting outcome. Keep the script's reason separate from the coordinator's mark and test transition back to waiting when the condition clears. My earlier claim that C's entire mark mapping matched the contract was too broad: its left_open-versus-unclear split is right; the complete lifecycle is not.

3. **The existing checker is intentionally too weak to validate mutation authority.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:139 takes the first matching item line; :144-157 checks the status and, only for escalation, the why token. It does not establish unique final receipts, an issue number matching the audited issue, or a Task ID matching the selected Dispatch. Therefore “check still passes” is not a release safety test. Add terminal tests for two contradictory ISSUE lines, a done audit for another issue and a successful TASK receipt naming another Task. Fail closed without changing the existing two-item checker. This also constrains A's otherwise preferable stdin approach.

4. **There is a supported direct-script route that can bypass the new step unless explicitly updated.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:55-69 defines the fallback sequence for an orchestrator unable to nest skills. It lists issue/evidence/audit/issue/task/check, with no terminal step or clearance transport. The variants focus on the main skill wave and field table, but none explicitly inventories this invocation-list change. Acceptance must cover equivalent eligibility, one release maximum and final terminal reporting through both supported entry routes. Do not claim command integration complete from script-only tests.

5. **The current fake cannot demonstrate the race protections under debate.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/tests/skills/test_closeout_protocol.py:355-360 returns immediately on a matching static rule; :368-369 returns one stored workers array. Pagination alone does not add a sequence of changing successful snapshots. Extend the fake with deterministic per-read snapshots or equivalent state transitions to test a shared handle becoming active, scope changing and a conflicting row appearing on a later page. Assert no release on the changed pre-mutation snapshot. This is new fixture work beyond adding a worker-release handler and a page cursor.

No source code was changed and no tests or live releases ran. The new evidence is from file inspection and the literal regex, not a runtime claim. Task-state effects, actual response schemas and lock disappearance remain unobserved.

#### Shared assumptions (A-001..A-006)

- **A-001 — unchanged: QUALIFY.** The coordinator adoption path passes Dispatch; person-run calls need not. Test no-Dispatch reporting, never fill identity by title, and explicitly account for uncovered Dispatches without expanding D2 silently.
- **A-002 — unchanged: QUALIFY, with stronger acceptance.** An unbound caller must keep. Accept R2A/R2B's additional list-scope validation and comparison with the bound Run; an earlier successful run-current does not establish that a later list stayed scoped. Do not bind a different Run to force success.
- **A-003 — unchanged: REJECT.** Nothing guarantees ingestion of a person-run result into a coordinator run note. Test caller reporting separately from coordinator consumption; do not promise automatic marks for an unseen result.
- **A-004 — unchanged: REJECT as a sufficiency claim.** Settled Dispatch plus merged PR alone does not prove all local writes are finished. R2B's observation that closeout itself may complete the Task strengthens this rejection, but remains an unverified Orca relationship. The normal Completion/result-read sequence helps; archive preservation does not prove an interrupted result write completed. Record the residual risk and verify the finished-worker scenario rather than inventing an unverified API gate.
- **A-005 — unchanged: REJECT, with a concrete repair.** The already-closed early return has note none. Accept matching clear/done audit evidence for terminal eligibility without loosening the title-search Task rule. Bare closure remains insufficient. Test all three: established done, missing proof and contradictory/flagged audit.
- **A-006 — unchanged: QUALIFY.** D2 ownership stands; compatibility with same-agent hand-back is unresolved. A is right to surface the conflict rather than silently implement C's alignment instruction. Before accepting that branch, obtain a precise transition and prove no send targets a released terminal. This is not a request to reopen done-path ownership.

#### Position table

Confidence describes the comparative judgment, not implementation readiness. `tie` includes equally good alternatives; `none` identifies an unresolved or defective point in all submitted texts. Evidence labels refer to the absolute paths above. Rebuttal repairs inform the assessment but do not retroactively make an original requirement correct.

| id | superior (A, B, C, none or tie) | confidence 50-100 | evidence in at most 15 words |
|---|---|---|---|
| S-001 | B | 90 | Numbered decisions plus explicit regression-containment stance make tradeoffs traceable. |
| S-002 | tie | 90 | FR granularity alone establishes no behavioral advantage. |
| S-003 | C | 95 | C FR-7 makes observed Task behavior a condition of implementation acceptance. |
| S-004 | C | 95 | Absolute evidence paths satisfy this review's explicit citation convention. |
| S-005 | A | 94 | A FR-2 presents the closed outcome combinations in one table. |
| S-006 | tie | 90 | Risk formatting changes neither safeguards nor acceptance. |
| S-007 | A | 91 | Most concrete existing-test inventory, despite acknowledged pin errors. |
| S-008 | tie | 94 | Length does not measure completeness or regression risk. |
| S-009 | B | 94 | Ordered gates correctly put match mismatch first; C remains ambiguous. |
| S-010 | A | 95 | Exact YAML example reduces template interpretation. |
| C-001 | A | 94 | Stdin receipts avoid boolean judgment drift and receipt-valued argument complexity. |
| C-002 | tie | 92 | A/C put receipt validation in tested code; both need already-closed repair. |
| C-003 | C | 98 | Clear/pending/unknown rejects absent evidence instead of assuming clearance. |
| C-004 | A | 94 | Defines public transport; Round 2 correctly reverses unsafe opt-out polarity. |
| C-005 | C | 98 | Explicitly rejects already-failed Task as well as escalated or missing settlement. |
| C-006 | C | 98 | Escalated and missing-required audits prohibit release. |
| C-007 | A | 92 | Bounded pagination is concrete; all lack fully specified consistent-snapshot verification. |
| C-008 | C | 99 | Preserves bound Run, settled Dispatch, release action and shared-handle safeguards. |
| C-009 | C | 96 | Fresh pre-release read matches contract and can detect externally changed rows. |
| C-010 | tie | 97 | B/C keep uncertain zero-row identity rather than infer harmless absence. |
| C-011 | tie | 95 | A/C correctly call missing target input not applicable. |
| C-012 | none | 94 | Need B's failed plus A/C's not_applicable; no original enum covers both. |
| C-013 | tie | 96 | B/C signal operation uncertainty while preserving final result production. |
| C-014 | C | 95 | Terminal handle meets existing owner-notice identity requirement. |
| C-015 | none | 92 | Tokens need complete guards, deterministic precedence and correct waiting-state separation. |
| C-016 | C | 85 | Handle is valuable; coordinator code should move out of script output. |
| C-017 | A | 96 | Null STOP plus explicit unreached-step handling distinguishes absence of execution. |
| C-018 | C | 92 | Correct left_open/unclear split; waiting lifecycle still needs separate repair. |
| C-019 | C | 98 | Conditional preflight preserves eligibility and reports non-atomic failures honestly. |
| C-020 | A | 97 | Existing task output helper exits; unchanged function avoids premature shared-gate refactoring. |
| C-021 | tie | 92 | All narrow release authority while preserving stop/message prohibitions. |
| C-022 | B | 90 | Preserve-pinned-phrases method minimizes churn; literal lowercase error must be fixed. |
| C-023 | A | 98 | Existing Post-merge/Never exceptions already fit and retain consent pins. |
| C-024 | none | 91 | None correctly reconciles all retained, waiting and receipt-consumption transitions. |
| C-025 | B | 90 | Explicitly accounts for other Dispatches; proposed authority still needs D2 reconciliation. |
| C-026 | A | 98 | Names same-agent hand-back conflict without inventing a replacement transition. |
| C-027 | C | 98 | Requires original lock refusal, release, then normal authorized cleanup checks. |
| C-028 | C | 94 | Strong identity, uncertainty and Task-integrity matrix; needs changing-snapshot fixture support. |
| C-029 | A | 98 | Selective split keeps worker-release forbidden in unrelated branch-check script. |
| C-030 | tie | 96 | A/B rely on readback, avoiding unnecessary undocumented release-answer parsing. |
| C-031 | none | 98 | B's regex accepts --run; C's unsafe-identity rule lacks concrete validation. |
| C-032 | tie | 99 | B/C correctly place match mismatch before other runtime gates. |
| X-001 | A | 94 | Explicit public transport exists; clearance must default to unknown. |
| X-002 | tie | 96 | A/C no_dispatch means not applicable, not observed terminal retention. |
| X-003 | tie | 98 | B/C treat absent rows as identity uncertainty. |
| X-004 | B | 98 | Failed status does not falsely assert terminal was kept. |
| X-005 | tie | 98 | A/B null STOP fields avoid pretending terminal inspection occurred. |
| X-006 | C | 99 | Full row predicate preserves existing contract safeguards. |
| X-007 | A | 94 | Bounded multi-page lookup beats one page or unbounded pagination. |
| X-008 | C | 98 | Conditional preflight keeps eligibility when release must precede final Task write. |
| X-009 | C | 95 | Separates left_open hand-back from unclear retention; full lifecycle remains incomplete. |
| X-010 | none | 97 | B's lowercase pin claim is factually false as submitted. |
| X-011 | B | 90 | Keeps intended O9 limits; A drops pins without matching test edits. |
| X-012 | B | 98 | Correctly identifies real settlement_scope phrase, unlike A's nonexistent pin. |
| X-013 | A | 99 | Leaves compatible Never sentence intact; B insertion breaks literal pin. |
| X-014 | none | 98 | A's line count is wrong; rival silence is not a superior solution. |
| X-015 | A | 99 | C requires inaccessible caller facts while prohibiting their public transport. |
| X-016 | tie | 99 | B/C honor existing match-mismatch-first convention. |
| X-017 | tie | 97 | A/B need no release-answer parser; C's extra distinction is unnecessary. |
| X-018 | C | 99 | Missing-required and escalated audits leave done eligibility unproven. |
| X-019 | C | 99 | Already-failed Task must not authorize automatic terminal release. |
| A-001 | none | 96 | None fully assigns uncovered Dispatch ownership while reconciling D2's narrowed role. |
| A-002 | none | 98 | Submitted variants lack later list-scope validation; Round 2 identifies the repair. |
| A-003 | none | 99 | No defined ingestion routes every person-run result into coordinator notes. |
| A-004 | none | 95 | Settled state and preserved archive do not prove worker writes finished. |
| A-005 | none | 99 | Every original done-note rule excludes ordinary already_closed note=none. |
| A-006 | A | 99 | Explicitly surfaces same-agent hand-back contradiction without unauthorized transition changes. |
| A-007 | tie | 98 | Supported closeout caller boundary excludes workers and self-release. |
| A-008 | C | 94 | Requires captured evidence before shape-dependent parsing; release-answer parser can be dropped. |
| A-009 | tie | 97 | Documented idempotency helps reruns but never substitutes for readback. |
| A-010 | C | 99 | Before/after lock check isolates actual acceptance from unrelated cleanup guards. |
| A-011 | tie | 99 | All preserve ISSUE/TASK checker and separate terminal side-effect reporting. |
| A-012 | C | 97 | Explicit settled-Dispatch requirement avoids assuming Task completion proves release eligibility. |
| A-013 | C | 99 | Observed state comparison and regression pin determine accepted production ordering. |


## Round 3: Final Arguments

Not executed: --depth standard.

## Scoring Matrix

Agreement rule: unanimous (3 of 3) or majority (2 of 3) on the same variant makes the point agreed with that winner; agreement on "no preference" is agreed with no winner; a 1-1-1 split is unresolved. Votes are the Round 2 position tables of advocates A, B and C.

| Diff Point | Level | Votes (A,B,C) | Result | Mean confidence |
|---|---|---|---|---|
| A-001 | L3 | B,B,TIE | Variant B | 57.5% |
| A-002 | L3 | TIE,TIE,TIE | no preference | 69.3% |
| A-003 | L3 | TIE,TIE,TIE | no preference | 73.0% |
| A-004 | L3 | TIE,TIE,TIE | no preference | 68.3% |
| A-005 | L3 | A,TIE,TIE | no preference | 89.5% |
| A-006 | L3 | A,A,A | Variant A | 83.0% |
| A-007 | L3 | TIE,TIE,TIE | no preference | 86.0% |
| A-008 | L2 | TIE,TIE,C | no preference | 65.0% |
| A-009 | L3 | TIE,TIE,TIE | no preference | 85.7% |
| A-010 | L3 | C,C,C | Variant C | 76.3% |
| A-011 | L2 | TIE,TIE,TIE | no preference | 89.7% |
| A-012 | L3 | C,C,C | Variant C | 72.3% |
| A-013 | L3 | C,C,C | Variant C | 69.7% |
| C-001 | L2 | A,A,A | Variant A | 72.3% |
| C-002 | L3 | A,A,TIE | Variant A | 61.5% |
| C-003 | L3 | C,C,C | Variant C | 78.3% |
| C-004 | L2 | A,A,A | Variant A | 70.7% |
| C-005 | L3 | C,C,C | Variant C | 76.7% |
| C-006 | L3 | C,C,C | Variant C | 79.3% |
| C-007 | L3 | A,A,A | Variant A | 69.7% |
| C-008 | L3 | C,C,C | Variant C | 89.7% |
| C-009 | L3 | C,TIE,C | Variant C | 75.5% |
| C-010 | L3 | TIE,TIE,TIE | no preference | 75.7% |
| C-011 | L3 | TIE,A,TIE | no preference | 77.5% |
| C-012 | L2 | TIE,B,TIE | no preference | 74.5% |
| C-013 | L3 | TIE,TIE,TIE | no preference | 72.0% |
| C-014 | L2 | C,C,C | Variant C | 70.0% |
| C-015 | L2 | TIE,TIE,TIE | no preference | 65.7% |
| C-016 | L2 | TIE,TIE,C | no preference | 50.0% |
| C-017 | L3 | A,A,A | Variant A | 73.7% |
| C-018 | L3 | C,C,C | Variant C | 84.0% |
| C-019 | L3 | C,C,C | Variant C | 71.0% |
| C-020 | L2 | A,A,A | Variant A | 75.7% |
| C-021 | L1 | TIE,TIE,TIE | no preference | 64.0% |
| C-022 | L1 | B,B,B | Variant B | 71.7% |
| C-023 | L2 | A,A,A | Variant A | 87.7% |
| C-024 | L2 | B,B,TIE | Variant B | 57.5% |
| C-025 | L3 | B,B,B | Variant B | 75.0% |
| C-026 | L3 | A,A,A | Variant A | 82.7% |
| C-027 | L2 | C,C,C | Variant C | 77.7% |
| C-028 | L2 | TIE,TIE,C | no preference | 55.0% |
| C-029 | L2 | A,A,A | Variant A | 77.7% |
| C-030 | L3 | TIE,TIE,TIE | no preference | 75.3% |
| C-031 | L3 | B,B,TIE | Variant B | 72.5% |
| C-032 | L3 | TIE,TIE,TIE | no preference | 86.3% |
| S-001 | L2 | TIE,TIE,B | no preference | 60.0% |
| S-002 | L2 | TIE,TIE,TIE | no preference | 66.7% |
| S-003 | L2 | C,TIE,C | Variant C | 77.5% |
| S-004 | L1 | A,TIE,C | unresolved | 55.0% |
| S-005 | L1 | A,A,A | Variant A | 73.0% |
| S-006 | L1 | TIE,TIE,TIE | no preference | 68.3% |
| S-007 | L2 | A,TIE,A | Variant A | 75.5% |
| S-008 | L1 | TIE,TIE,TIE | no preference | 66.3% |
| S-009 | L2 | TIE,TIE,B | no preference | 62.5% |
| S-010 | L1 | A,A,A | Variant A | 76.7% |
| X-001 | L2 | A,A,A | Variant A | 70.7% |
| X-002 | L3 | TIE,A,TIE | no preference | 78.0% |
| X-003 | L3 | TIE,TIE,TIE | no preference | 76.0% |
| X-004 | L3 | B,B,B | Variant B | 74.3% |
| X-005 | L3 | TIE,TIE,TIE | no preference | 74.3% |
| X-006 | L3 | C,C,C | Variant C | 89.7% |
| X-007 | L3 | A,A,A | Variant A | 73.0% |
| X-008 | L3 | C,C,C | Variant C | 71.0% |
| X-009 | L3 | C,C,C | Variant C | 83.3% |
| X-010 | L1 | TIE,B,TIE | no preference | 76.0% |
| X-011 | L2 | B,B,B | Variant B | 71.7% |
| X-012 | L1 | B,B,B | Variant B | 87.7% |
| X-013 | L2 | A,A,A | Variant A | 89.7% |
| X-014 | L1 | TIE,TIE,TIE | no preference | 79.3% |
| X-015 | L3 | A,A,A | Variant A | 74.7% |
| X-016 | L3 | TIE,TIE,TIE | no preference | 86.3% |
| X-017 | L3 | TIE,TIE,TIE | no preference | 75.7% |
| X-018 | L3 | C,C,C | Variant C | 79.7% |
| X-019 | L3 | C,C,C | Variant C | 76.3% |

## Convergence Assessment

- Points resolved: 73 of 74
- Alignment: 98.65% (threshold 75%)
- Wins by variant (points with a winner): Variant A 17, Variant B 8, Variant C 18; the other agreed points are "no preference"
- Unresolved points: S-004 (citation style, severity Low)
- Invariant probe (Round 2.5, `invariant-probe.md`): 32 findings, 26 UNADDRESSED (HIGH 5, MEDIUM 15, LOW 6)
- Blocking HIGH items: INV-001, INV-003, INV-010, INV-012, INV-032
- Status: BLOCKED_BY_INVARIANTS (score above threshold and all taxonomy levels covered, but HIGH-severity UNADDRESSED invariants exist). At depth standard there is no Round 3, so the run force-selects by score, records non-convergence for user review and returns partial status.
