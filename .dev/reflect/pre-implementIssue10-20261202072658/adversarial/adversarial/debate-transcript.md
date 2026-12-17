# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Mode: A (--compare of three plan-review cards), focus: correctness, coverage, deviation-classification
- Advocate count: 3 (adv1 sonnet:analyzer, adv2 haiku:qa, adv3 opus:refactorer), spawned as sub-agents with the Agent tool
- Orchestrator notes: SendMessage was blocked by the launch-level guard, so Round 2 rebuttals were run by fresh agents that read this transcript (not by resuming the Round 1 agents). No fallback to in-line role play was needed. fallback_mode is true only in the narrow sense that Round 2 used fresh agents; see return-contract.yaml.
- Facts the orchestrator re-read itself before Round 2: ledger.py:20, 80-90, 99-104, 107-118, 172-202, 375-401, 408-466; stoprule.py:1151-1205, 1233-1279, 1290-1333, 1600-1726; findings_v2.py:12, 35, 51-81, 103-193; test_review_panel.py:360; test_review_panel_live7.py:44; test_review_default_template.py:41, 74; tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl (8 claims, all claimed "major", all prior null).

## Round 1: Advocate Statements (parallel)

### Variant 1 Advocate (adv1, sonnet:analyzer)
**Position.** Variant 1 is the most complete card: it alone is right on the exact ledger keys Task 5 omits, and it is the better-supported of the two cards that found the wonsol conflict. It has two errors. Its F4 claim that the count equality "holds on the fixture" is refuted, and its F2 key list is too long. Variant 2's F1 is the strongest finding in any card. Variant 3 is the most precise on (a), (b), (f) and (h) but overreaches on (g).

**Steelman of Variant 2.**
- F1 finds an arithmetic contradiction inside the plan's own acceptance check, and V1 and V3 both miss it. Task 6 (plan:114) compares `len(brief_ids)` with the verdict's `confirmed` count. `compute_verdict` builds `confirmed` from claim groups plus real audit hunks, and keeps open priors in a separate list (`stoprule.py:1168-1197`). Task 5 maps the unresolved prior to an open blocking row, so `len(brief_ids)` is `confirmed` plus 1.
- The critical-plus-major comparison fails the same way. `label_counts` counts only claims with `prior` null (`stoprule.py:1249-1253`), while Task 5 gives the two scaffolded priors MAJOR rows (plan:97). The row count is `m0_label_cm` plus 2.
- The stop rule (plan:24) sends a failing round-trip back to the owner, so a wrong equality would wrongly escalate a healthy mapping.
- F3 follows RP-4 row 2 literally ("each case stoprule refuses") and cites real refusal lines. I checked `stoprule.py:1608-1616` and `1705-1718`, and both exist.
- F4 is tied to a real Done-when bullet.
- Weaknesses: F2 is labelled MEDIUM but filed as Blocking. Its fix (store citations on rows) conflicts with plan:49, which forbids file-awareness on rows. The card admits it read quotations only (card line 32), and it misses (a) and (b).

**Steelman of Variant 3.**
- It is the only card to separate the two wonsol asserts that the plan's own rule picks. `test_review_panel.py:360` is a lone name pin in a precedence test. In `test_review_panel_live7.py:44` the size checks are on lines 45-47.
- Its F2 lists the right ledger keys, and it is right that `render_merged_report` needs `reviewers` (`ledger.py:417,421`).
- F3 is exactly right on `merge_round` (`ledger.py:114-118`).
- F6 correctly predicts ruff F401. `PurePosixPath` and `PureWindowsPath` are used only inside `_check_citation` (`findings_v2.py:67-69`), and `_is_int` only at line 77.
- Weaknesses: F5 assumes parallel scheduling by Depends-on. F4's stoprule sub-claim is weak. F2 lists `fid` as required, but `capture` never reads it.

| # | Verdict and grade | Evidence read | Fix |
|---|---|---|---|
| a | STANDS. **Blocking (Decision)** | Plan:19 allows only `test_review_default_template.py`. Plan:131 lets the executor relax the other wonsol asserts. Plan:136 requires `git diff --name-only` to list allowed files only. `test_review_panel.py:360` is a name-only pin, so the plan's rule ("pins the default's name and nothing else") selects it. Live7:44 is arguable at test level. RP-4 6.5 says those tests "assert the same default" and RP-5 decides. | Add `tests/review/test_review_panel.py` and `tests/review/test_review_panel_live7.py` to plan:19. |
| b | STANDS. **Blocking (Missing)** | Plan:97 round keys are `n`, `doc_sha256`, `verdict`, `decision` and `brief_ids`. `capture` reads `rnd["reviewers"]` and `e["reviewer_id"]` (`ledger.py:380`). Render reads `e['block_ok']` and `row['confidence']` (`ledger.py:417-435`). `capture` reads `m["round"]` and `m["blocking"]` (`ledger.py:383,390`). Plan:103 requires these functions to work. R1 and R3 are right here. R1 over-lists `anchor2`, `span` and `refs`, which are read with `.get` (`ledger.py:80-82,436,464`). | Add one `reviewers` entry (`reviewer_id` stoprule, `block_ok` true, `report`, `report_sha256`), row `confidence` "single", and members with `round`, `reviewer_id`, `fid` and `blocking`. |
| c | STANDS. **Medium** (R2's Blocking is DOWNGRADED) | Branch `ledger.py:458-462` prints `_quote(row['anchor'])`, which is null for an anchor-less carried row. Rows keep no citation (`ledger.py:184-202`). Plan:49 "never prints a null anchor" is false for this branch. No acceptance check rests on it, and plan:49 forbids storing file info on rows (issue 1040). R3's stoprule sub-claim is weak. `prior_state` always sets `quote` (`stoprule.py:379`), and claims carry quotes. | Narrow plan:49 to "a finding reported in this round". Print `-` in the `ledger.py:458-462` branch. |
| d | STANDS, split. R2 F1 **Blocking (Decision)**. R1 F4 **Medium** | R2: see steelman. R1's wider point is also real: `compute_verdict` can return FAIL for real audit hunks (`stoprule.py:1170-1172`) or reason `incomplete` (`stoprule.py:1183-1189`), and `final_records` emits no row for these. A claim linked to a prior gets two rows (`stoprule.py:1296-1332`). The mapped ledger can then be FAIL with empty `brief_ids`, which `merge_round` never produces (`ledger.py:273-274`). R1's "holds on the fixture" is refuted by R2's count. | Compare `len(brief_ids)` with `label_counts()["m1_open_confirmed"]` (`stoprule.py:1278`). Compare critical-plus-major only over claim-id rows against `m0_label_cm`. Name a refusal or a documented mapping for FAIL with no row. |
| e | STANDS. **Medium** | `check` recomputes grades from `grade-raw` and `build_batches` (`stoprule.py:1608-1639`). The scaffold has `priors: {}` (`test_stoprule_script.py:1927`). Priors come from the prior report's `final` records via `prior_state` (`stoprule.py:371-385`, used at `:456`). A resolved prior also needs a sealed reviewer `prior` line (`REVIEWER_KINDS` at `:29`, `frozen_priors` at `:902-910`). R1's cite `1580-1588` is wrong; it is `check_prior_verdict`, so that is a Note-level citation error. "Not practical" is overstated because `build_batches` and `evaluate_reply` are pure. | In Task 6, give the scaffolded review-2 report `final` records for the two priors. Drive `begin --re-review`, then seal, grade, finalize, and `check`. |
| f | STANDS. **Medium** | `merge_round` accepts only `len(rounds)+1` (`ledger.py:114-118`). A review-1 import accepts round 2, which is the real next round. A review-3 import refuses 4 but accepts 2 and appends a round numbered 2 after 3. Plan:99 and plan:118 state refusal generally, and the test pins only the review-3 case. | Reword the shortcut to "accepts only round 2". Do not claim it refuses the next round. |
| g | DOWNGRADE to **Note** | Plan:59, plan:70 and plan:129 are as the card says. The `sc-implement-protocol` skill has no "Depends on" handling (grep 0). I did not verify its ordering, so "walks in file order" is UNVERIFIED. Task 7 is last in the file. | Add Tasks 3 and 4 to Task 7's Depends on, and Task 3 to Task 4's. |
| h | STANDS. **Note** | `_one_of` stays needed in `findings_v2.py` (lines 103, 109, 144, 150, 157, 185, 193). `_is_int` and the `Pure*Path` import (`findings_v2.py:12,55-56`) become unused. The `make lint` run in Task 7 catches it, and the existing tests catch a missing `_one_of`. | Say that `findings_v2` imports `_one_of` from `findings` and drops `_is_int` and the `Pure*Path` import. |
| i | DOWNGRADE to **Medium** | RP-4 row 2 says "which cases that is, RP-5 reads from stoprule.py", so the choice is delegated. Plan:98 picks six cases and sends the rest to `stoprule.py check`. Unmirrored: chain edits (`stoprule.py:1611-1616`, with `script_hash` at `:210-213`), grade tamper (`:1608-1639`), final/verdict recompute (`:1705-1718`). The seal covers reviewer lines only (`:206-207`), and the sentinel digest covers the whole fence (`:1541`). An edited script record plus a recomputed `ledger=` therefore maps cleanly. It becomes Blocking (Missing) if row 2 is read as "every stoprule refusal". | Add a chain-link refusal and one edit-then-recompute-sentinel negative test. State that grade and final consistency are left to `check`. |
| j | DOWNGRADE to **Medium** (closest call) | `source.md` only points at "the issue's Done when list". The reviewer brief (line 57) quotes the bullet "The pull request goes through /sc:pr-submit --monitor 3". The plan has no `pr-submit` text, though it mentions the PR body at lines 24, 25, 84 and 141. `sc-implement-protocol` has no `pr-submit` (grep 0). The standing owner rule (memory) puts the push through `/sc:pr-submit --monitor 3` on the coordinator after the scope check. | Add one closing line to Task 7 saying the PR goes through `/sc:pr-submit --monitor 3`, never bare `gh pr create`. |
| k | STANDS. **Note** | `claimed` is read with `.lower()` and may be absent (`stoprule.py:1252`). `_SEV_RANK` is uppercase only (`ledger.py:20`). `CAP_SENTENCE` is longer than the plan's quote (`stoprule.py:1153`). Both are caught at once by Task 6's tests. | Name the uppercase mapping and a default. Test the cap sentence with `in`. |
| l | F6 STANDS as a **Note** (it confirms the plan is right). F7 STANDS as a **Note** | `_brief_ids` counts only blocking open or regressed rows (`ledger.py:99-104`). `defer` rewrites the stored verdict (`ledger.py:350-361`). The rule 3 departure is recorded at plan:76 and plan:84. RP-4 C3 says "RP-5 may change one with a recorded reason". The C1 helper-rename deferral is consistent with RP-4, which gives issue 1043 the one findings parser. | None. |

**Deviation classification.** The only plan departure from RP-4 is rule 3, a recorded and authorized deviation, and nothing in the cards disputes it. The rule 1, 2 and 4 directions match C3 as I read it in the RP-4 plan.

**Concessions for Variant 1.**
- F4's claim that the equality holds on the fixture is wrong. R2 shows it fails by 1 for the confirmed count and by 2 for the critical-plus-major count.
- F2's fix over-lists keys that `.get` already tolerates.
- F5 cites `stoprule.py:1580-1588` for the prior path and "not practical" overstates.
- F3 is a Medium. The Blocking grade belongs to V2's F1 (d), not to V1's F4.
- Not raised by any card: C1 and C2 name `lens` and `coverage_rows` as core optional fields, and the plan adds only `citations`. I did not check who owns them. I believe it is issue 1043, but that is UNVERIFIED.

| Status | Result |
|---|---|
| DONE | Rows (a) to (l) checked against the real code and the RP-4 plan, read-only. |
| NEXT | Lead to merge the grades from the debate. |
### Variant 2 Advocate (adv2, haiku:qa)
| Status | Result |
|---|---|
| DONE | Checked all three cards against the plan and source code. |
| NEXT | Correct the blocking plan defects before implementation. |

## Position summary

**FAIL.** Variant 2 correctly identifies the count mismatch and missing refusal coverage; its carried-citation finding also stands. Its claim that monitored submission must appear inside Task 7 is overstated.

## Steelman of Variant 1

Variant 1 identifies two concrete execution failures: allowed-file checks conflict with requested test edits, and the imported ledger lacks fields consumed by its required readers. It also correctly distinguishes non-blocking findings from human-deferred findings. However, its assertion that count equality holds on the chosen fixture is refuted by the required scaffolded priors.

## Steelman of Variant 3

Variant 3 gives the strongest account of the imported ledger’s required shape and exposes the false general claim about refusing continuation. Its dependency and import-cleanup observations are useful, but neither establishes a blocking failure: the final checks already require completed functionality and clean lint.

## Per-finding verdicts

| Finding | Verdict and proposed grade | Verified evidence and concrete fix |
|---|---|---|
| **(a) Allowed-files conflict** | **STANDS: Blocking, Decision.** Following Task 7 can fail its own changed-files acceptance check. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md:19,131,136` excludes two files that Task 7 conditionally directs the executor to change. Both inspected assertions pin the default name independently of size checks. **Fix:** Add those two test files to the allowed list. |
| **(b) Missing ledger keys** | **STANDS: Blocking, Missing.** Required reader compatibility is absent from the specified object shape. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/cli/review/ledger.py:380-390,417-435` requires round `reviewers`, member `round` and `blocking`, reviewer `block_ok`, and row `confidence`; Task 5’s enumeration omits them. **Fix:** Specify complete round, reviewer, row and member records matching these consumers. Optional keys read through `.get` are not themselves blockers. |
| **(c) Carried citation-only rows** | **STANDS: Blocking, Decision.** The promised citation rendering cannot cover carried rows as written. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/cli/review/ledger.py:172-202,445-462` retains no citation in stored rows or member records; the carried-row branch renders the stored anchor. Plan Task 2 explicitly promises no null anchor, but tests only current-round members. **Fix:** Preserve a display-only locator without changing matching semantics, and add a two-round carried-row test. |
| **(d) Verdict and count populations** | **STANDS: Blocking, Decision**, specifically for Task 6’s numerical acceptance checks. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1168-1196,1233-1278,1296-1332` counts confirmed groups separately from unresolved priors, while emitting prior finals separately. With the required unlinked unresolved prior, blocking rows equal confirmed claims **plus one**. Both scaffolded priors default to MAJOR, so all-row critical/major counting includes two rows excluded from the new-claim-only label count. Thus Variant 1’s “holds on the fixture” claim is **refuted**. Audit hunks and incomplete reports create additional mapping cases, but do not by themselves prove a required verdict-equals-brief invariant. **Fix:** Compare equivalent claim-only populations, separately assert prior rows, and explicitly refuse unsupported audit/incomplete mappings. |
| **(e) Fixture construction route** | **STANDS: Medium**, limited to an incomplete construction recipe. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md:110-112` requires priors and a report passing the checker, but does not specify how the priors enter the previous report and subsequent begin record. `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1617-1639` requires grades to follow recorded replies. That does **not** prove pure-function construction impossible or require the command route exclusively. **Fix:** State one construction sequence that seeds previous-report finals, carries them forward, and records canned grader replies. |
| **(f) Continuation refusal** | **STANDS: Medium.** The general explanation is false, although the specified review-3 acceptance case works. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/cli/review/ledger.py:114-118` expects `len(rounds)+1`, not the last recorded review plus one. Every one-round import expects round 2: a review-1 import can continue, while a review-3 import rejects round 4 but can accept round 2. **Fix:** Narrow the shortcut claim to the tested review-3 next-round refusal rather than claiming imported ledgers generally cannot continue. |
| **(g) Dependency chain** | **STANDS: Medium.** This is a scheduling weakness, not proof that the named final checks fail. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md:59,70,129,133-140` leaves Tasks 3 and 4 outside Task 7’s dependency chain, although their work is included in the final test obligations. **Fix:** Make Task 4 depend on Task 3, and Task 7 depend on Tasks 3, 4 and 6. |
| **(h) Helper/import leftovers** | **STANDS: Note.** Routine extraction cleanup is required, but an implementation failure is not established. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/cli/review/findings_v2.py:12,51-81,103-109` shows path imports and `_is_int` serving the citation checker, while `_one_of` also serves the remaining validator. Moving helpers blindly would break it; leaving unused imports would fail the already-required lint gate. **Fix:** Explicitly retain or re-import `_one_of` and remove imports made unused by extraction. |
| **(i) Refusal coverage** | **STANDS: Blocking, Missing.** The plan replaces the source requirement with a narrower one. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/.dev/reflect/pre-implementIssue10-20261202072658/reviewer-briefs/reviewer-2.md:35` requires each stoprule refusal case not covered by the existing merge check. Task 6 instead tests cases the mapper already refuses. `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1608-1616,1705-1718` supplies concrete omitted cases: altered raw-reply hashes, broken script-record chains, and inconsistent final/verdict records. Updating the outer digest does not repair these. **Fix:** Inventory the checker’s refusal classes and give each required class a negative test and an explicit mapping/refusal treatment. |
| **(j) Missing submission instruction** | **DOWNGRADE: Note; blocking claim refuted.** A required delivery outcome is not necessarily a required implementation-task instruction. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/.dev/reflect/pre-implementIssue10-20261202072658/reviewer-briefs/reviewer-2.md:47-57` requires the PR to use monitored submission, but does not require the invocation inside Task 7. Task 7 prepares PR material; absence of the command there does not establish that delivery will bypass it. **Fix:** Add a coverage/handoff row identifying monitored submission as the enclosing delivery workflow’s responsibility. |
| **(k) Label case and cap sentence** | **STANDS: Note** for label clarification; the alleged mandatory `in` operator is **REFUTED**. | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1152-1153,1249-1257` uses lowercase label comparison and a longer cap sentence. The plan asks the cap statements to agree, not for exact string equality; containment is one valid implementation, not the only one. **Fix:** Specify uppercase shared severity normalization and test the cap sentence’s relevant phrase without equating it to the complete constant. |
| **(l) Variant 1’s semantic/departure notes** | **STANDS: Note; no blocking defect.** | `/home/coder/workspaces/worktrees/IronClaude/issue-1002/src/superclaude/cli/review/ledger.py:99-104,350-360` confirms non-blocking open rows do not enter the brief and human deferral changes stored decisions. `/home/coder/workspaces/worktrees/IronClaude/issue-1002/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md:76,79-84` records the empty-block departure and tests both formats. **Fix:** Keep these choices and their recorded rationale; do not replace imported minor statuses with human deferral. |

## Concessions

Variant 2 overstates the submission omission and understates the genuine ledger-shape and allowed-file conflicts. Variant 1 understates the fixture-count defect: it fails on the required fixture, not merely on unusual reports.

No files changed and no tests ran. These are verified plan defects, not observed failures of an implementation.
### Variant 3 Advocate (adv3, opus:refactorer)
## Advocate 3 (refactorer, Variant 3): Round 1 statement

The hook in this session (the launch-level guard) blocked SendMessage, so the statement is in this reply instead.

### Position summary
The code backs Variant 3's F1 and F2 as Blocking. Variant 3 missed the count defect in finding (d), which Variant 2 caught. That defect is the most serious one. Because of how the plan builds its own test fixture, the Task 6 count check cannot pass. Following the plan would therefore trigger the stop rule and send card D1 back to the owner on a failure that is not real.

### Steelman of Variant 1 (analyzer)
- **What it covers.** It finds the same F1 and F2 as my card.
- **What it adds.** It names the merge rule that a FAIL always comes with a non-empty brief (ledger.py:273-274). It also shows that `compute_verdict` can return FAIL with no ledger row behind it, from a real audit hunk (stoprule.py:1170-1172) or from uncovered hunks or a missing valid audit (1183-1189).
- **Its F5 is right.** `check` rebuilds the grade records from the stored grader replies (stoprule.py:1617-1639), so writing those records by hand is not practical. The scaffold helper also sets `priors: {}` (test_stoprule_script.py:1927).
- **Weakness 1.** F4 says an unresolved prior gives FAIL with no row. The code refutes this: frozen priors get final records (stoprule.py:1316-1332), the plan maps them to open blocking rows, and so the brief is not empty.
- **Weakness 2.** F4 grades as Medium a defect that, on this fixture, breaks a named acceptance check.

### Steelman of Variant 2 (qa)
- **It did the arithmetic.** `counts.confirmed` counts only confirmed claim groups plus audit hunks (stoprule.py:1168-1172, 1193); unresolved priors are kept in a separate list (1173). `m0_label_cm` counts only claims with no prior (1249-1253). The plan requires a scaffolded unresolved prior that becomes an open blocking row (plan:115), and gives frozen priors severity MAJOR (plan:97). Those two facts together break the count check.
- **It caught the narrowed refusal list.** Plan:116 shrinks RP-4's "each case stoprule refuses" (reviewer-2 brief:35) to "each case from_stoprule refuses".
- **It caught the missing pr-submit step.** The issue's Done-when list requires `/sc:pr-submit` (brief:57).
- **Weakness 1.** F2 calls a sentence about report text "Blocking (Missing)", but no acceptance check or Done-when line names that behaviour.
- **Weakness 2.** F4 overlooks that `.dev/issues/1002/launch-prompt.md:18` already contains the pr-submit step.

### Verdicts per finding

**(a) wonsol asserts in files the plan does not allow (R1 F1, R3 F1)**
- **Verdict:** STANDS. **Grade:** Blocking (Decision).
- **Evidence:**
  - plan:19 allows only `test_review_default_template.py` among the files with wonsol asserts.
  - plan:131 says to change an assert "when it pins the default's name and nothing else".
  - `test_review_panel_live7.py:44` pins only the name; the size checks are separate, at lines 45-47.
  - `test_review_panel.py:360` also pins only the name, as the first step of a precedence chain (lines 360-364).
  - Relaxing either one fails plan:136 and the Done-when line "Only the allowed files changed".
- **Fix:** Add `test_review_panel.py` and `test_review_panel_live7.py` to the allowed test files. RP-4 section 6.5 already plans for deciding on them (brief:44).

**(b) Ledger keys missing from Task 5's field list (R1 F2, R3 F2)**
- **Verdict:** STANDS. **Grade:** Blocking (Decision).
- **What the plan lists (plan:97):** a round entry with no `reviewers`, rows with no `confidence`, and members described only as "naming reviewer stoprule".
- **Where the code needs those keys (each missing key raises a KeyError):**
  - `capture` reads `rnd["reviewers"]` (ledger.py:380), `m["round"]` (383) and `m["blocking"]` (390).
  - `render_merged_report` reads `rnd['reviewers']` (417, 421), `e['block_ok']` (423) and `row['confidence']` (435).
  - `_confidence` reads `m["round"]` (89).
- **A second gap:** `render_merged_report` also needs a `result` argument carrying `brief_ids` (438) and `_members` (414). `from_stoprule` returns no such object, and the plan never says what Task 6 should pass.
- **Why not downgrade it, even though an executor would read ledger.py anyway:** the synthetic reviewer entry (its id, `block_ok` value and report path) and the `result` object are printed in the merged report. Choosing them is a design decision the plan has to make. The shape the plan specifies is exactly what the plan:103 check rests on, and as written it fails that check.
- **Fix:**
  - The round's reviewers are `[{reviewer_id "stoprule", model null, report <path>, report_sha256, block_ok true}]`.
  - Each row gets `confidence "single"`, `anchor2`, `span` and `span2` set to null, and `refs []`.
  - Each member is `{round, reviewer_id "stoprule", fid, blocking}`.
  - Task 6 passes `verdict(ledger)` plus `_members {}` as the `result` argument.

**(c) Null anchor printed for carried rows (R1 F3, R3 F4, R2 F2)**
- **Verdict:** STANDS. **Grade:** Medium (R2's Blocking is downgraded).
- **Evidence:**
  - The carried-row branch prints `_quote(row['anchor'])` (ledger.py:462).
  - The plan changes that lookup to `.get` and forbids storing citations on rows (plan:49), so an anchor-less row still prints `null`.
  - Final records for frozen priors copy `info.get("quote")` (stoprule.py:1325), so a prior with no quote also maps to a null anchor.
  - The only acceptance test (plan:52) covers the current-round branch (ledger.py:452), and no Done-when line names this output.
- **Fix:** Narrow the plan:49 claim to findings reported in the current round. Print `-` in the carried-row branch, with a shortcut comment pointing to ledger/2 (issue 1040).

**(d) Stoprule counts compared with ledger rows (R2 F1, R1 F4)**
- **Verdict:** STANDS. **Grade:** Blocking (Decision).
- **Why the check fails on this fixture:**
  - All 8 ctl-r1 claims have the label `"major"` (I counted them in `review3-claims.jsonl`), so `m0_label_cm` is 8.
  - The rows would be 8 claim rows plus 2 prior rows at MAJOR, which is 10.
  - `brief_ids` includes the unresolved prior row, but `counts.confirmed` excludes it, so that comparison is off by one.
  - Both equalities at plan:114 therefore fail, and plan:24 stops the work and sends D1 back to the owner.
- **R1's general cases stand at Medium:**
  - An audit hunk, uncovered hunks, or a missing valid audit each give FAIL with an empty brief (stoprule.py:1170-1189).
  - A claim linked to a prior counts once (1156-1159) but produces two rows (1296-1332).
  - R1's unresolved-prior sub-case is refuted (see the steelman above).
- **Fix:**
  - Compare `counts.confirmed` with the open blocking claim rows only, leaving out prior rows.
  - Compare `m0_label_cm` with the critical-plus-major claim rows that have no prior.
  - Make `from_stoprule` refuse, or record, a FAIL whose brief would be empty.

**(e) Task 6 fixture route and priors under-specified (R1 F5)**
- **Verdict:** STANDS. **Grade:** Medium.
- **Evidence:** `check` rebuilds grade records from the stored replies (stoprule.py:1617-1639), and the scaffold has `priors: {}` (test_stoprule_script.py:1927). Plan:110-112 gives no way for the two priors to reach `begin.priors`. It also gives no reviewer `prior` line for the resolved one, which `frozen_priors` needs (stoprule.py:905-909).
- **Why only Medium:** the stop rule limits the damage, but stalling here would send D1 back to the owner on a failure that is not real.
- **Fix:** Make the command route mandatory. The scaffolded review-2 report carries the two priors as final records that `begin --re-review` freezes, plus one reviewer prior line with status resolved, written before the seal.

**(f) merge_round refuses the next round only for some review numbers (R3 F3)**
- **Verdict:** STANDS. **Grade:** Medium.
- **Evidence:** `merge_round` accepts only round `len(rounds)+1` (ledger.py:114-118). An imported ledger has one round, so the next round it accepts is always 2.
  - A review-1 import therefore accepts its real next round.
  - A review-3 import refuses round 4 but accepts round 2, out of order.
  - The plan:118 test checks only the review-3 case.
- **Fix:** Make `merge_round` refuse any ledger that has a `digest` field, and test both `begin.review+1` and round 2.

**(g) Depends on chain: Tasks 3 and 4 against Task 7 (R3 F5)**
- **Verdict:** STANDS. **Grade:** Medium.
- **Evidence:** Task 3 (plan:59) and Task 4 (plan:70) depend only on Task 1, and Task 7 (plan:129) depends only on Task 6. Both Tasks 3 and 4 edit `findings.py`. No acceptance check fails if the tasks run in their written order.
- **Fix:** Task 7 depends on Tasks 3, 4 and 6, and Task 4 depends on Task 3.

**(h) Leftover helpers and imports after Task 1 (R3 F6)**
- **Verdict:** STANDS. **Grade:** Note.
- **Evidence:** `_one_of` is still used in findings_v2.py at lines 103, 109, 144, 150, 157, 185 and 193. `_is_int` (line 55) and the `PurePosixPath`/`PureWindowsPath` import (line 12) are used only by `_check_citation` (59-81). `make lint` would flag the unused import.
- **Fix:** Keep `_one_of` in findings_v2.py, and remove the unused import and `_is_int`.

**(i) Negative tests narrower than stoprule's refusals (R2 F3)**
- **Verdict:** STANDS. **Grade:** Blocking (Missing).
- **Evidence:**
  - RP-4 row 2 (brief:35) asks for a refusal test for each case stoprule refuses that ledger.py:150-157 does not cover.
  - plan:98 and plan:116 leave three of those checks to stoprule's own `check` command: the chain check (stoprule.py:1611-1613), the grade replay (1638-1639) and the final/verdict recompute (1705-1718).
  - The plan does not record this as a departure, unlike rule 3 (plan:76).
  - A report whose script-written records were edited, and whose sentinel was then recomputed, would map without complaint.
- **Fix:** Either add refusals and tests for a broken chain and for final or verdict records that differ from what `final_records` and `compute_verdict` give on the parsed records (both are short, pure recomputations), or record the narrowing as a named departure in the PR body.

**(j) No /sc:pr-submit step in Task 7 (R2 F4)**
- **Verdict:** DOWNGRADE. **Grade:** Medium.
- **Evidence:** Done-when line 57 requires it, and plan:127-141 has no such step. However, `.dev/issues/1002/launch-prompt.md:18` carries the step, so the behaviour is not lost. The real defect is the coverage table's claim that Tasks 1-7 cover everything.
- **Fix:** Add one line to Task 7 saying the PR is opened with `/sc:pr-submit --monitor 3`, as set by the launch prompt.

**(k) Label case and the CAP_SENTENCE check (R1 F8)**
- **Verdict:** STANDS. **Grade:** Medium for the label part, Note for the CAP part.
- **Label evidence:** The fixture labels are lowercase, stoprule lowercases them before comparing (stoprule.py:1252), and the ledger's severity ranking expects uppercase keys (ledger.py:20). A lowercase `severity_max` raises a KeyError in merge_round (ledger.py:219-222) on the round-2 merge that (f) shows is accepted.
- **CAP evidence:** `CAP_SENTENCE` (stoprule.py:1153) is longer than the text plan:117 quotes, so the test must check that the quoted text is contained in it.
- **Fix:** Set `severity_max` to `claimed.upper()` when it is a known label, else MAJOR. The CAP test uses `in`.

**(l) R1 F6 and F7**
- **Verdict:** Both STAND as notes that find no defect.
- **Evidence:** `_brief_ids` counts only blocking rows that are open or regressed (ledger.py:99-104). `defer` is a command a person runs (350-361). The rule-3 departure is recorded (plan:76).

### Concessions
- My card missed (d) and (i). It listed the `label_counts` comparison as "not checked", which is exactly where the worst defect is.
- My F4 says every blocking row in an imported ledger goes through the carried-row branch. That holds only if Task 6 passes `_members {}`, which is likely but not stated in the plan.
- `test_review_panel.py:360` is arguably a precedence test, so an executor could keep it. `test_review_panel_live7.py:44` alone is enough to make (a) hold.
- (b) has a credible Medium reading if the panel decides an executor would repair it while doing the task. I keep it Blocking because the plan's own field list is what fails the acceptance check.

Not checked: the full RP-4 plan on the other branch, beyond the quotes in the reviewer brief; and whether `/sc:implement` schedules tasks in parallel by their Depends on lines, which affects (g).

| Status | Result |
|---|---|
| DONE | Checked all 12 findings against ledger.py, findings_v2.py, stoprule.py, the test files, the plan, and the RP-4 quotes in the reviewer-2 brief. |
| DONE | Result: 4 Blocking (a, b, d, i), 7 Medium (c, e, f, g, j, the label part of k, and R1 F4's general cases), and the rest Notes. |
| NEXT | The team lead reads this statement from my final reply, because SendMessage to `main` was blocked by the launch-level guard. |

## Round 2: Rebuttals (contested points only)

Execution note: the skill asks for sequential rebuttals. SendMessage to the Round 1 agents was blocked by the launch-level guard, so three fresh agents (same model class and persona per variant) were run in parallel; each read the Round 1 transcript above and re-Read the code. Each rebuttal sees Round 1 only, not the other rebuttals. This departs from the skill and is recorded here.

### Variant 1 Rebuttal (sonnet:analyzer)
1. (b) Blocking (Missing): following plan line 97 literally gives KeyError in capture and render (ledger.py:380, 421-423, 435, 390); only `reviewers`, `block_ok`, `confidence`, member `round`/`blocking` are needed (anchor2, span, refs are read with .get).
2. (c) Medium: plan line 49 is false for the carried branch (ledger.py:462) but nothing named rests on it; blocking would require changing the line-49 decision (no file-awareness on rows).
3. (i) Medium: RP-4 row 2 delegates "which cases" to RP-5; plan line 98 picks six; gap is real (edited script records plus recomputed sentinel map cleanly).
4. (j) Note: launch-prompt.md:18 carries the pr-submit step.
5. (g) Note: no check fails in written order; sc-implement-protocol has no Depends-on handling.
6. (k) Medium: lowercase "major" stored as severity_max raises KeyError at ledger.py:189/221 on a later merge_round; no test in Task 6 catches it. Fix: claimed.upper(), default MAJOR.
7. Drop: R2's "(j) is Blocking"; R1's "counts hold on the fixture". (d) stays Blocking (Decision). Unraised: Task 6 never says which `result` argument render_merged_report gets (part of the (b) fix).
Caveat from this advocate: did not re-read stoprule.py or the wonsol tests this round.

### Variant 2 Rebuttal (haiku:qa)
1. (c) concede to Medium: plan line 52 tests only the current-round branch; no Done-when line names carried-row output.
2. (i) hold Blocking (Missing), narrowly. Strongest Medium argument: plan line 98 leaves complex verification to stoprule's checker, line 116 satisfies the Done-when bullet "a report that cannot map is refused with a named error", and RP-4 row 2 says "No port". Strongest Blocking argument: reviewer-2.md:35 says each case stoprule refuses; "which cases" delegates discovery, not subsetting; plan line 116 rewords it to "from_stoprule refuses". Omitted refusals at stoprule.py:1608-1616, 1638-1639, 1705-1718.
3. (j) Note: launch-prompt.md:18 already mandates monitored submission.
4. (d) agree split: fixture arithmetic Blocking (Decision) (+1 open rows vs confirmed; 10 rows vs 8 critical-plus-major; stoprule.py:1168-1173, 1193, 1249-1253, 1316-1332); general audit/incomplete case Medium (stoprule.py:1170-1189).
5. Drop: sub-claim that an unresolved prior yields no row; the "missing submission" blocking claim.

### Variant 3 Rebuttal (opus:refactorer)
1. (a) Blocking (Decision). test_review_panel_live7.py:44 is `assert default["template_id"] == "wonsol"`, size checks on 45-47; test_review_panel.py:360 begins a precedence chain (360-369), so keeping it is defensible. Plan line 131 says "Change one only when", so an executor could mark all "kept" and stay inside the list, but line 131's own reason ("gates check only that the default pointer resolves") is the reason line 41 is relaxed and applies to live7:44. Correcting the plan changes the allowed-files list and the "Only the allowed files changed" check.
2. (b) DOWNGRADED to Medium; the `result` argument gap withdrawn (ledger.verdict at ledger.py:363-372 already returns brief_ids and render reads `_members` with .get at :414). The missing keys are real but the named behaviour (plan:103) is tested in Task 6, which forces the executor to add them; correcting the list changes no named decision or check.
3. (i) DOWNGRADED to Medium. Strongest case against Blocking: RP-4 row 2 opens "No port" and gives the choice of cases to RP-5; the Done-when asks for a paired negative test, the plan has six; the mapper is not a safety gate because stoprule.py check still catches the edit. Still real: plan:116 rewords "stoprule refuses" to "from_stoprule refuses". Fix: record the narrowing in the PR body and add a broken-chain refusal.
4. (g) Note: ~/.claude/skills/sc-implement-protocol/SKILL.md:110 says "Default sequential in source order. Parallel only when the source marks a set independent", and the plan marks none.
5. (f) Medium; smaller fix: narrow plan:99 and plan:118 to "a review-3 import refuses round 4; round 2 is still accepted (known limit)"; withdraw the "merge_round refuses any ledger with a digest" fix (would change behaviour the plan calls additive).
6. Dropped: the `result` gap, R1 F4's unresolved-prior-yields-no-row sub-claim, R1 F4's "holds on the fixture". (j) Note. Tally from this advocate: Blocking (a), (d); Medium (b), (c), (e), (f), (i), label part of (k); Note (g), (h), (j), cap part of (k), (l).

## Per-point position matrix after Round 2

| Point | adv1 | adv2 | adv3 | Agreement |
|---|---|---|---|---|
| a wonsol allowed-files | Blocking Decision | Blocking Decision | Blocking Decision | 3/3 |
| b Task 5 keys | Blocking Missing | Blocking Missing (R1; not re-argued) | Medium | 2/3 Blocking, 1 Medium |
| c carried-row null anchor | Medium | Medium (conceded) | Medium | 3/3 |
| d1 Task 6 count equality fails on fixture | Blocking Decision | Blocking Decision | Blocking Decision | 3/3 |
| d2 FAIL with empty brief_ids (audit hunk, incomplete, prior-linked claim) | Medium | Medium | Medium | 3/3 |
| e Task 6 fixture route and priors | Medium | Medium | Medium | 3/3 |
| f merge_round next-round claim | Medium | Medium | Medium | 3/3 |
| g Depends-on chain | Note | Medium (R1; not re-argued) | Note | 2/3 Note |
| h Task 1 leftovers | Note | Note | Note | 3/3 |
| i refusal coverage | Medium | Blocking Missing | Medium | 2/3 Medium |
| j pr-submit step | Note | Note | Note | 3/3 |
| k label case | Medium | Note (R1) | Medium | 2/3 Medium |
| k CAP_SENTENCE `in` | Note | Note | Note | 3/3 |
| l R1 F6/F7 (not defects) | none | none | none | 3/3 |

Points with agreement on grade: 10 of 14 rows (a, c, d1, d2, e, f, h, j, CAP, l). Points where all three agree on STANDS or not-a-defect: 14 of 14 (no advocate holds a finding that another proves refuted, except the sub-claims dropped below).
Convergence by point (grade agreement across the 3 advocates, counting rows where at least the 2 advocates that re-argued the point agree with the final orchestrator reading of the rule): see the Convergence Assessment below.

## Round 2.5: Invariant probe (summary; full table in invariant-probe.md)
A separate fault-finder agent (sonnet) probed the emerging consensus in six categories and returned INV-001 to INV-009 (none HIGH). The orchestrator re-Read ledger.py:331-339 and findings.py:442-447 (INV-001 confirmed: an anchor-less row has span None, `hunks_touch(None, ...)` is False, so the row can never reach `resolved_check`) and findings_v2.py:122-134 (INV-002 confirmed: `anchor: null` is treated as absent). Shared assumptions A-001 to A-003 were not put to the advocates as ACCEPT/REJECT/QUALIFY prompts (the Round 1 prompts did not list them); this is recorded as an omission. They were settled by the evidence instead: A-001 by ledger.py:380-435 (the plan list is incomplete), A-002 by launch-prompt.md:18 and reviewer-2.md:35-57, A-003 by plan line 136.

## Scoring Matrix

| Diff Point | Winner (final grade) | Confidence | Evidence Summary |
|------------|----------------------|------------|------------------|
| C-001 wonsol allowed files | V1 and V3 (Blocking, Decision) | 95% | plan:19,131,136; test_review_panel.py:360; test_review_panel_live7.py:44 |
| C-002 Task 5 ledger keys | V1 and V3 (Medium, after Round 2; 2 of 3 advocates first said Blocking) | 70% | ledger.py:380,390,417-435; plan:97,103; Task 6 forces the fix |
| C-003 carried-row null anchor | V1 and V3 (Medium) | 90% | ledger.py:458-462; plan:49,52; V2's Blocking conceded |
| C-004 Task 6 count equality | V2 (Blocking, Decision) | 95% | stoprule.py:1168-1173,1193,1249-1253; review3-claims.jsonl (8 claims, all major, prior null) |
| C-004b FAIL with no row | V1 (Medium) | 85% | stoprule.py:1156-1159,1170-1189,1296-1332; ledger.py:273-274 |
| C-005 fixture route and priors | V1 (Medium) | 85% | stoprule.py:371-385,1608-1639; test_stoprule_script.py:1927 |
| C-006 merge_round claim | V3 (Medium) | 95% | ledger.py:114-118 |
| C-007 Depends-on chain | V3 (Note) | 75% | plan:59,70,129; sc-implement-protocol SKILL.md:110 (sequential in source order) |
| C-008 Task 1 leftovers | V3 (Note) | 90% | findings_v2.py:12,51-81,103 |
| C-009 refusal coverage | V2 (Medium) | 60% | plan:98,116; stoprule.py:1608-1616,1638-1639,1705-1718; reviewer-2.md:35 |
| C-010 pr-submit step | V2 (Note) | 85% | launch-prompt.md:18 |
| C-011 label case | V1 (Medium) | 80% | ledger.py:20,189,221; stoprule.py:1252 |
| C-011b CAP_SENTENCE | V1 (Note) | 90% | stoprule.py:1153 |
| C-012 R1 F6, F7 | not defects (dropped) | 95% | ledger.py:99-104,350-361; plan:76 |
| INV-001/003 anchor-less row lifecycle | Fault-finder (Medium) | 85% | ledger.py:331-339; findings.py:371-379,446-447 |

## Convergence Assessment
- Rows compared: 14 (a, b, c, d1, d2, e, f, g, h, i, j, k-label, k-cap, l)
- Rows where all three advocates' final grades agree: 10 (a, c, d1, d2, e, f, h, j, k-cap, l)
- Rows not unanimous: b (2 Blocking, 1 Medium), g (Note, Medium, Note), i (Medium, Blocking, Medium), k-label (Medium, Note, Medium)
- Alignment: 10 / 14 = 0.714
- Threshold: 0.80 (default). Status: NOT_CONVERGED at depth standard (no Round 3). Per the error matrix the orchestrator force-selected the remaining four grades by the grading rule and recorded the dissent in merge-log.md. No blocking verdict depends on a non-unanimous row: (a) and (d1) are unanimous.
- Unresolved points: b, g, i, k-label
