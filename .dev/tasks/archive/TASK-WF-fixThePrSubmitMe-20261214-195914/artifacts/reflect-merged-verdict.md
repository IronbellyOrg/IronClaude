<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer 2, qa persona, opus class) -->
<!-- Merge date: 2026-12-14T20:44:06Z -->
<!-- Non-base sources incorporated: Variant 1 (reviewer 1, analyzer persona, haiku class) per Changes 1 to 5; debate-transcript.md (Round 2 final tables, Scoring Matrix) per Changes 5, 6, 9 to 12, 15; invariant-probe.md (INV-001 to INV-007) per Changes 7, 8, 13, 14, 16, 17 -->

# Merged Reviewer Verdict on the Plan TASK-WF-fixThePrSubmitMe-20261214-195914

<!-- Source: Base (original, modified) — header fields recomputed per Change #18; citation note rewritten because plan lines are now real plan lines -->
- reviewer (base): 2, persona qa, model_class opus (model claude-gw-tier1a, alias opus, ANTHROPIC_DEFAULT_OPUS_MODEL)
- reviewer incorporated: 1, persona analyzer, model_class haiku (model claude-gw-tier2, alias haiku, ANTHROPIC_DEFAULT_HAIKU_MODEL)
- plan reviewed: `/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard/.dev/tasks/to-do/TASK-WF-fixThePrSubmitMe-20261214-195914/TASK-WF-fixThePrSubmitMe-20261214-195914.md`
- verdict: FAIL
- blocking_findings: 3 (C-001, INV-001, INV-002)
- graded findings: 17 (Blocking 3, Medium 6, Note 8); the advisory correctness gap is C-010, one of the 8 Notes, and is not counted again
- open owner decisions: 2 (INV-001, INV-002); this verdict records their options and does not choose
- citation_note: Reviewer 2's card cited plan lines as brief-file lines (the real plan line is the cited number minus 26). This verdict writes real plan lines of the plan file named above. Mapping applied to the card's citations (cited number to real plan line): 60 to 34, 76 to 50, 78 to 52, 82 to 56, 91 to 65, 93 to 67, 100 to 74, 110 to 84, 112 to 86, 63 to 37, 45 to 19, 68 to 42. Each real line was re-read in the plan. Plan lines cited by the invariant probe (15, 32, 34, 34-35) and by the refactoring plan (34, 50, 65) are already real plan lines.

## Plan-versus-spec adherence summary

<!-- Source: Base (original, modified) — counts recomputed from the written rows per Change #18 -->
Spec units audited: 5 (INF-001 to INF-004 plus the incorporated Fix approach and Test plan span the matrix misses). Fully adherent: 2 (INF-003, INF-004). Findings from reviewer 2's card: 9 (D1 to D9, graded after the debate: 1 Blocking, 4 Medium, 4 Note); of these C-007 (D7) is a verification limit and C-009 (D9) is a defect in the review input, so neither is a deviation of the plan. The invariant probe added 7 findings (INV-001 to INV-007: 2 Blocking, 2 Medium, 3 Note). The completed-review-with-findings point (C-010, Note) is the advisory correctness gap. Total: 17 graded findings (Blocking 3, Medium 6, Note 8). The units line is reviewer 2's and is not re-audited against the probe findings, which are added as findings only; the probe findings do not change any debate grade.

<!-- Source: Variant 1 (reviewer 1, analyzer, haiku class), adherence summary, with debate S-002 — merged per Change #18 context -->
Reviewer 1's card reports 12 units audited, 10 fully adherent and Drift 2 (its header says 1 deviation) without naming the units; its advocate conceded in the debate that the 12-unit total is not reproducible, so this summary uses reviewer 2's five named units (S-002, Variant 2, 92%).

## How findings are graded

<!-- Source: Base (original, modified) — grade rule taken from refactor-plan.md Part B per Changes #5 to #18 -->
Blocking only if correcting the item would change a named decision, a required behaviour or an acceptance check, or a required deliverable is missing, or it is a safety issue. The label HIGH or Medium on its own is not the grade. "Decision" means the correction changes a named decision of the plan or the spec. Grades are the debate's final grades (both advocates agreed on every grade in Round 2); the probe items INV-001 to INV-007 are added as new findings with the grades below.

## Findings at a glance

<!-- Source: Base (original, modified) — table built from refactor-plan.md Part B per Changes #5 to #17; D-numbers are reviewer 2's card numbers -->
| ID (card) | Grade | Class | Source of the finding |
|-----------|-------|-------|-----------------------|
| C-001 (D1) | Blocking (Decision) | Required behaviour, acceptance check | Both cards, debate Round 2 |
| INV-001 | Blocking (Decision) | Required definition in source.md:1 | Invariant probe (HIGH, UNADDRESSED) |
| INV-002 | Blocking (Decision) | Required evidence step | Invariant probe (HIGH, UNADDRESSED) |
| C-002 (D2) | Medium | Test shape | Variant 2, debate Round 2 |
| C-003 (D3) | Medium | Missing negative case | Variant 2, debate Round 2 |
| C-004 (D4) | Medium | Unrecorded departure from the draft | Variant 2, debate Round 2 |
| C-005 (D5) | Medium | Protocol reference contradiction | Variant 2, debate Round 2 |
| INV-003 | Medium | Unanswered-review fact | Invariant probe (MEDIUM, UNADDRESSED) |
| INV-004 | Medium | Receipt in a formal review body | Invariant probe (MEDIUM, UNADDRESSED) |
| C-006 (D6) | Note | Poll freshness, grade as debated; effect carried by INV-002 | Variant 2, debate Round 2 |
| C-007 (D7) | Note | Purity check coverage (verification limit) | Variant 2 |
| C-008 (D8) | Note | Head-mismatch scenario | Variant 2, X-002 contested |
| C-009 (D9) | Note | Coverage matrix mapping (defect in the review input) | Variant 2 |
| C-010 | Note | Completed review with findings (the advisory gap, non-gating) | Tie (X-001) |
| INV-005 | Note | Receipt means answered, not failure (ADDRESSED) | Invariant probe (LOW) |
| INV-006 | Note | Live head versus payload head (ADDRESSED) | Invariant probe (LOW) |
| INV-007 | Note | Tasks 1 to 4 landing together (ADDRESSED) | Invariant probe (LOW) |

## Blocking findings

<!-- Source: Base (original, modified) — D1 kept as written, plan lines re-mapped, grade and remedy completed per Changes #2, #5 and #6 -->
### C-001 (card D1): the receipt label in the plan is not the live label

- **Grade**: Blocking (Decision). Class: required behaviour, acceptance check. Debate result: winner Variant 2, Blocking, 95% (Round 2, both advocates).
- **Where**: Plan Task 1 receipt rule (plan line 34), Task 2 receipt fixture (plan line 50), Task 3 reuses it (plan line 65).
- **Finding**: Affected actions: the receipt-matching rule in Task 1 and the fixture text in Tasks 2 and 3. <!-- Source: Variant 1 (reviewer 1, analyzer, haiku class), Deviation 1 — merged per Change #2 --> The affected action is releasing a draft pull request after Codex answers for its current commit. <!-- Source: Base (original) --> The plan builds the receipt from the probe record's paraphrase, ``Reviewed commit `<sha>` ``, and requires "`Reviewed commit` followed by a backticked hex string". The real Codex receipt reads ``**Reviewed commit:** `6d8411702f` ``: a bold label with a colon. A rule written to the paraphrase, for example ``Reviewed commit\s*`([0-9a-f]{7,40})` ``, passes every test in Tasks 2 and 3 but never matches a real receipt, so the guard would hold every Codex pull request, which is the defect this work exists to fix. No acceptance check catches it.
- **Why Blocking (Decision)**: correcting it changes the required receipt-matching rule (Task 1) and the acceptance checks (Tasks 2 and 3 fixtures and reuse); with the plain label an implementation can pass every planned test and never match a real receipt, so the defect the work removes stays.
- **Required correction**: copy the live receipt text into the fixtures, accept the bold-with-colon label, and add one case with the exact live body. The rule must accept the live label `**Reviewed commit:**` (bold label with a colon) followed by the backticked short sha, and a receipt heading of `### 🛡️ Codex Security Review` with the automatic variant ` · _Automatically triggered_`; Tasks 2 and 3 must use the exact live receipt text (live-receipt-evidence.md lines 7 to 12) and add one case with the exact live body; the same bold-with-colon shape already appears in a repository fixture (`tests/pr_submit/fixtures/codex-findings-pr336.json:36`) so the author could copy it.
- **Evidence**: .dev/reflect/pre-fixThePrSubmitMe-20261214200317/artifacts/live-receipt-evidence.md (receipt line 7 and the "Difference from the probe record" section); .dev/issues/1047/probe-results.md:19,24.

<!-- Source: invariant-probe.md INV-001 (non-variant source), orchestrator re-check — merged per Change #7 -->
### INV-001: "answered" needs a receipt that is not posted for every head

- **Grade**: Blocking (Decision). Class: required definition in source.md:1. Invariant probe: HIGH, UNADDRESSED.
- **Where**: the plan's receipt-AND-marker rule (plan line 34 and line 15); source.md:1.
- **Finding**: on the final head of 4 of 4 sampled merged pull requests the summary comment's `codex-security-review:v1` marker says `status: completed` with `headSha` equal to the final head, but no security receipt names that head: PR 1357, head 680693f3c8: marker completed (summary comment 7702780553), only a code-review receipt for that head (comment 7709720034); PR 1354, head 45284eff08: marker completed, the only security receipt (7702126992) names the older head 4450f3aa29; PRs 1351 and 1353: no receipt for the final head (PR 1353 reported by the fault-finder, not re-run by the orchestrator). With the plan's receipt-AND-marker rule (plan line 34 and line 15) the helper returns `unobservable` and `merge_guard.py:647-652` holds `review_pending`: the defect the plan is meant to remove. These pull requests were not necessarily run under the guard.
- **Why Blocking (Decision)**: fixing it changes the required definition of "answered" in source.md:1 ("the 'Codex Security Review' receipt comment that names the reviewed commit plus the completed codex-security-review:v1 marker"), which is a named decision of the spec and needs the owner.
- **Owner decision (options, no default chosen here)**:
  1. **Marker-only for the current head**: `answered` when a Codex-authored `codex-security-review:v1` marker has `status` `completed` and a full `headSha` equal to the head. The receipt is not read. Releases in the 4 of 4 sampled cases. Relies on one vendor marker; the receipt's "No security issues were found" text is not read by the plan's rule anyway (INV-005).
  2. **Receipt-or-marker**: `answered` when either a matching receipt (with the `### Codex Security Review` heading, per C-003) or a completed marker names the head. Releases in the 4 of 4 sampled cases and also when only the receipt exists. Needs the heading check so a code-review receipt cannot answer (C-003).
  3. **Keep receipt-and-marker as the spec says**: no change to source.md:1. On the sampled final heads the guard still holds; a security receipt for the final head would first have to be produced (a trigger change, which the plan lists as out of scope), so the stated goal is met only for pull requests whose final head got a receipt.
- **Risk**: High if left unresolved. The plan text is left unchanged by this merge pending the owner's decision.

<!-- Source: invariant-probe.md INV-002 (non-variant source), extending Base D6 — merged per Change #8 -->
### INV-002: the poll that ended the Codex wait can predate the security answer

- **Grade**: Blocking (Decision). Class: required evidence step. Invariant probe: HIGH, UNADDRESSED. Cross-reference: C-006 (card D6), which this extends.
- **Where**: plan Task 4 first bullet, "over the latest poll payload" (plan line 84).
- **Finding**: the Codex wait ends when `classify_codex` reads only the `code_review` object (reviewers.py:210-247); CI is then awaited with a different poll; `FinalEvidence` is built from the latest poll plus one live `--read` (merge-guard.md:194-204); the security review completes after the code review: gaps of 5 min 39 s (PR 1357), 4 min 35 s (PR 1351), 56 s (PR 1354) and 52 s (PR 1353), and the security receipt came 2 min 46 s after the code receipt on PR 1354. The opposite order seen in the probe (receipt 13:18:55 before the code marker 13:18:57, probe-results.md:24) was one throwaway pull request. A real, answered pull request can therefore be held because the poll predates the answer. After a CI-fix push no reviewer re-poll happens (INV-006), which belongs here.
- **Why Blocking (Decision)**: fixing it changes the required evidence step of the final decision (Task 4 first bullet, "over the latest poll payload").
- **Owner decision (options, no default chosen here)**:
  1. **Fresh comment poll right before the final decision**: add one poll to section 5 step 2 and read `codex_security_review` from it. Catches any answer already posted; a security review still running at that moment holds that round.
  2. **Bounded wait for the security answer** after the Codex code review ends: poll until the marker for the head says `completed` or a stated bound passes, then `unobservable`. The measured gaps run from 52 s to 5 min 39 s, so any bound must exceed the longest gap seen; the bound value is part of the decision.
  3. **Both** (bounded wait, then one fresh poll at the final decision).
- **Debate result kept**: C-006 stays Note, winner Variant 2, 80% (both advocates conceded the grade in Round 2 before the probe measured the gaps).
- **Risk**: High if left unresolved; same handling as INV-001 (the plan text is left unchanged by this merge pending the owner's decision).

## Medium findings

<!-- Source: Base (original, modified) — D2 kept as written, plan line re-mapped, remedy and grade reason added per Change #9 -->
### C-002 (card D2): the planned fixtures are not the live shapes

- **Grade**: Medium. Class: test shape. Debate result: winner Variant 2, Medium, 90% (the Blocking idea was withdrawn in Round 2).
- **Where**: Plan Task 2 fixtures (plan line 50).
- **Finding**: The test bodies are not the live shapes. The real heading is `### 🛡️ Codex Security Review`, and an automatically triggered review adds the suffix ` · _Automatically triggered_`; the plan uses `## Codex Security Review`. The real summary comment also holds two other markers in the same body (`<!-- codex-pull-request-review-summary -->` and a `codex-review-state:v1` marker with its own `security_review` and `status` keys). An implementation that matches the heading line strictly, or reads the first `<!-- {...} -->` object in the body, passes the plan's tests and fails on live data. The plan's prose ("contains the heading text", "token exactly once, followed by") is correct if followed, so this is a gap in the tests, not in the rule.
- **Required correction**: Task 2 bodies must use the heading `### 🛡️ Codex Security Review` and its automatic-review suffix; the summary comment must carry the other two markers in the same body (`<!-- codex-pull-request-review-summary -->` and a `codex-review-state:v1` marker with its own `security_review` and `status` keys) so a first-object reader or a strict heading comparison fails the test. Fixed together with C-001 (the exact live body).
- **Evidence**: live-receipt-evidence.md (receipt lines 1 and 3, the automatic variant, summary-comment lines 1 to 3).

<!-- Source: Base (original, modified) — D3 kept as written, plan lines re-mapped, remedy added per Change #10 -->
### C-003 (card D3): no negative case for the heading check

- **Grade**: Medium. Class: missing negative case. Debate result: winner Variant 2, Medium, 92%, backed by live comment 7702029168 on pull request 1354.
- **Where**: Plan Task 2 case list (plan line 52) and the "removing X makes a test fail" check (plan line 56).
- **Finding**: No case covers a receipt with the right first-line token and a matching "Reviewed commit" but without "Codex Security Review" (for example a code-review receipt; one was seen on pull request 1354). The removal check lists only the two head comparisons and the author filter, so an implementation that drops the heading check, the one thing that marks the receipt as a security answer as the spec requires, passes every stated check.
- **Required correction**: add a case in Task 2 where the first line and "Reviewed commit" match for the head but the body has no "Codex Security Review" heading (use the live code-review receipt text), expecting `unobservable`; add "removing the heading check" to the "removing X makes a test fail" list of Task 2. Medium: no safety issue, because a release still needs a completed `codex-security-review:v1` marker.
- **Evidence**: plan (lines 34, 52, 56); .dev/issues/1047/probe-results.md:78.

<!-- Source: Base (original, modified) — D4 kept as written, plan lines re-mapped, remedy added per Change #11 -->
### C-004 (card D4): the plan departs from the draft's Fix approach without recording it

- **Grade**: Medium (span missing from the coverage matrix). Class: unrecorded departure from the draft. Debate result: winner Variant 2, Medium, 78% (variant 2's advocate: Note acceptable; variant 1's advocate withdrew Blocking).
- **Where**: source.md:1, "Full finding: ... the drafted body ... (Fix approach and Test plan)"; plan lines 19, 42 and 74.
- **Finding**: This span brings the draft's Fix approach into the spec and the matrix has no row for it. The draft lists allowed files (merge-guard.md, merge_guard.py, test_merge_guard.py, test_merge_guard_protocol.py), says "Stop and ask first if a change would leave the allowed files", caps the change at about 200 lines, puts tests first, and has the reviewer confirm that `git diff --cached --name-only` lists only the allowed files. The plan puts the code in reviewers.py and __init__.py, adds a new test file, edits test_merge_guard_scenarios.py, and forbids changes to test_merge_guard.py, without saying it departs from the draft or why. source.md's wider wording ("tests under tests/pr_submit") and the draft's "not an approved plan" label make the departure defensible, but the plan must record it.
- **Required correction**: the plan must say that it departs from the draft's allowed files, "stop and ask first" rule, test-first order and its `git diff --cached --name-only` reviewer check, and why (source.md:1 allows "guard code" and "tests under tests/pr_submit"; the draft says "proposed at filing; not an approved plan"), or conform to the draft. The span is already in the unit list of the adherence summary.
- **Evidence**: the draft issue body (Coordinator worktree, issue-body.md lines 68, 74, 84, 88); plan (lines 19, 42, 74).

<!-- Source: Base (original, modified) — D5 narrowed per the debate and remedy added per Change #12 -->
### C-005 (card D5): the kept sentences in the protocol reference contradict the new code

- **Grade**: Medium. Class: protocol reference contradiction. Debate result: winner Variant 2, Medium, 85% (narrowed with variant 1's advocate's wording; the Blocking idea was withdrawn).
- **Where**: Plan Task 4, third bullet (plan line 86); the plan's own shortcut comment (plan line 37); merge-guard.md:409-415 (verified in this run).
- **Finding**: The plan replaces only the last sentence of the "Codex security review" bullet. The kept sentences still say the signature is "the `security_review` object (`commit_sha`, `status`) of the `codex-review-state:v1` marker" and that "only a receipt comment newer than the trigger and naming the head tells a trigger's answer from an earlier one". The new code reads a different marker (`codex-security-review:v1`) and ignores trigger time on purpose (the plan's own shortcut comment). The defect is mainly the replacement sentence's pointer ("reads this signature"), which points back to that historical description; the kept sentences remain true statements of the recorded observations (merge-guard.md:398-415; probe-results.md:24). After the edit the replacement sentence points back to a description that contradicts the code, and no check in Task 4 catches it.
- **Required correction**: rewrite the bullet so that it states the operative signature; add an acceptance check to Task 4 that the kept text does not contradict the code (a pinned phrase in `test_merge_guard_protocol.py`).
- **Evidence**: src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:411-415; plan (lines 37, 86).

<!-- Source: invariant-probe.md INV-003 (non-variant source) — merged per Change #13 -->
### INV-003: `reviews_unanswered` may stay 1

- **Grade**: Medium. Class: unanswered-review fact. Invariant probe: MEDIUM, UNADDRESSED.
- **Finding**: merge-guard.md:199 counts an "observed automatic review" as a started review; the plan is silent on whether an automatically triggered security receipt counts as one. If it does and no completion is attributed after it, `reviews_unanswered` stays 1 and `merge_guard.py:645-646` holds before the security row. Whether Codex answers a re-trigger on a draft head is unverified.
- **Required correction**: state the rule and add a scenario case. Medium: it changes a fact rule but is not a named decision of the spec.
- **Risk**: Low to Medium.

<!-- Source: invariant-probe.md INV-004 (non-variant source) — merged per Change #14 -->
### INV-004: a receipt may arrive as a formal review body

- **Grade**: Medium. Class: receipt in a formal review body. Invariant probe: MEDIUM, UNADDRESSED.
- **Finding**: plan line 32 scans `payload["comments"]` only; on pull request 1357 six Codex formal reviews carry a body starting `<!-- codex-review-receipt:v1 -->`. A security receipt with findings might arrive that way (no sample). The failure direction is closed (the guard holds).
- **Required correction**: state in the plan that reviews with such a body are out of scope or scan them, and add a case.
- **Risk**: Low.

## Note findings

<!-- Source: Base (original, modified) — D6 regraded Medium to Note per the debate (Change #5, #15); cross-reference to INV-002 per Change #8 -->
### C-006 (card D6): no fresh comment poll at the final decision

- **Grade**: Note, as debated; the effect is carried by INV-002. Debate result: winner Variant 2 (raised it; grade conceded), 80%.
- **Where**: Plan Task 4, first bullet, "over the latest poll payload" (plan line 84).
- **Finding**: The spec wants the guard to release once every other condition passes. The evidence step takes one fresh read of the pull request state but no fresh comment poll (merge-guard.md:194-196). If the last review poll ran before the security receipt or marker arrived (a security review takes about 3 minutes, probe-results.md:19), the rule answers `unobservable` and the run ends held even though the evidence now exists. The plan neither requires a fresh poll at the final decision nor says this case holds on purpose. Timing on a real run was unverified in this card; INV-002 carries the measured gaps and the owner decision.

<!-- Source: Base (original, modified) — D7 re-labelled as a verification limit per Change #15 -->
### C-007 (card D7): the command-word rule in Task 1 is not checked by any test

- **Grade**: Note. Class: verification limit, not a Drift finding. Debate result: winner Variant 2, 93%.
- **Where**: Plan Task 1 (plan line 37), "No new line may contain a shell or version-control command word".
- **Finding**: Nothing checks this. `reviewers.py` is not in the list of files the purity test scans (`CORE_PURE_FILES`, tests/pr_submit/test_static_grep.py:37-55, verified in this run).
- **Required correction**: either add `reviewers.py` to the scanned list or drop the claim.

<!-- Source: Base (original, modified) — D8 kept as written, plan line re-mapped; qualifier appended from Variant 1 per Change #3 -->
### C-008 (card D8): the head-mismatch case models a combination the documented flow cannot produce

- **Grade**: Note. Debate result: winner Variant 2 (contested), 58% for C-008 and 60% for X-002 (the same point, a debate diff point in debate-transcript.md); both advocates grade it Note.
- **Where**: Plan Task 3, the head-mismatch case (plan line 67).
- **Finding**: It passes `answered` computed for HEAD while the live head is another commit. Under Task 4's rule (`current_head_sha=<live head>`) that combination cannot occur: the classifier would return `unobservable` and the result would be `review_pending`. The test still checks that the decision steps run in the right order but does not model the documented flow. <!-- Source: Variant 1 (reviewer 1, analyzer, haiku class), Notes — merged per Change #3 --> Reviewer 1 adds that the existing scenario driver supports changing its fake pull request's commit and reading it back, so the changed-commit case can be built; as written it still passes `answered` computed for HEAD against another live head, which the documented flow cannot produce (`current_head_sha=<live head>` gives `unobservable`).
- **Evidence**: src/superclaude/pr_submit/merge_guard.py:647-662.

<!-- Source: Base (original, modified) — D9 re-labelled as a defect in the review input per Change #15 -->
### C-009 (card D9): the coverage matrix maps every requirement to Task 4 only

- **Grade**: Note. Class: defect in the review input, not a plan deviation. Debate result: winner Variant 2, 90%.
- **Finding**: The matching tool assigned INF-001 to INF-004 to Task 4 only (coverage-matrix.json, verified in this run). Real mapping: INF-001 to Tasks 1, 2, 3 and 4; INF-002 to Tasks 1, 2 and 3; INF-003 to Tasks 1 to 4; INF-004 to Task 4. The T1 card leaves Tasks 2 and 3 out of INF-001.
- **Required correction**: define "the T1 card" or delete the phrase.

<!-- Source: Base (original, modified) and Variant 1 (reviewer 1), Notes — merged per Changes #15 and #17 -->
### C-010: a completed review with findings counts as answered

- **Grade**: Note, advisory and non-gating; this is the advisory correctness gap, described in the section "Advisory correctness gap (non-gating)" below. Debate result: tie, 50% (X-001, a debate diff point in debate-transcript.md, is the same point).
- **Finding**: Reviewer 1 is right that "completed with findings counts as answered" is not a deviation from the spec (the source defines answered by completion evidence); reviewer 2 is right that it is an unverified risk.

<!-- Source: invariant-probe.md INV-005 (non-variant source) — merged per Change #16 -->
### INV-005: a receipt with the right heading and head means "answered, and not a failure" (ADDRESSED)

- **Grade**: Note. Invariant probe: LOW, ADDRESSED.
- **Finding**: the plan does not require the text "No security issues were found" (plan lines 34-35); marker findings flags are `null` in every sample (live-receipt-evidence.md:17); findings are said to arrive as review threads that `threads_blocking` (merge_guard.py:655-656) would catch; no sample of a review with findings (see the advisory correctness gap).
- **Risk**: Low.

<!-- Source: invariant-probe.md INV-006 (non-variant source) — merged per Change #16 -->
### INV-006: the head passed to the classifier is the live head (ADDRESSED)

- **Grade**: Note. Invariant probe: LOW, ADDRESSED.
- **Finding**: Task 4 passes `current_head_sha=<live head>`; a stale payload gives `unobservable` (fails closed); poll script and `_sha` require a 40-hex head (poll-augment-review.sh:44, classifier.py:138-141). After a CI-fix push no reviewer re-poll happens (merge-guard.md section 4); this belongs with INV-002.
- **Risk**: Low.

<!-- Source: invariant-probe.md INV-007 (non-variant source) — merged per Change #16 -->
### INV-007: Tasks 1 to 4 can land together without a pinned test breaking (ADDRESSED)

- **Grade**: Note. Invariant probe: LOW, ADDRESSED.
- **Finding**: Tasks 1 to 4 land together without breaking a pinned test provided that Task 4 updates `test_merge_guard_protocol.py:1208-1211` and `:234-238`, keeps the sentence "`@codex security review` is a comment trigger" (test_merge_guard_protocol.py:1204-1207), and does not put `gh pr merge`, `--auto` or `--admin` into new wording (whole-skill scan `:1305-1315`); the harness default `unobservable` is unchanged by design (test_merge_guard_scenarios.py:567-568).
- **Risk**: Low.

## Checked and correct

<!-- Source: Variant 1 (reviewer 1, analyzer, haiku class), Notes from the reviewer, first bullet — merged per Change #1 -->
Reviewer 1 verified in the code that the decision core `final_release_decision` can stay unchanged, and that the proposed helper location, imports, exports, author filtering, commit validation and existing decision order are supported by the code.

<!-- Source: Base (original) -->
Checked and correct (reviewer 2, item by item): reviewers.py already imports _augment_entries, _json_object and _sha (reviewers.py:19-37) and _sha lowercases a 40-hex value (classifier.py:138-141); codex_review_state picks the head the way the plan says (reviewers.py:159-161); _login_of accepts the author and user shapes (classifier.py:35-42); the Codex identities include both chatgpt-codex-connector[bot] and chatgpt-codex-connector (detection.py:50-51); final_release_decision holds review_pending on reviews_unanswered before the security note (merge_guard.py:645-652); in the harness HEAD is "a"*40 (test_set_draft_state.py:34) and TARGET is "b"*40 (test_merge_guard_scenarios.py:42); final_release(**overrides) passes security_review through (test_merge_guard_scenarios.py:624-635); the pinned tests named in Task 4 exist at the lines given; the probe-table parser splits cells on `|` and the planned cell text has no `|`; the reference must not contain `src/superclaude` or a python fence (test_merge_guard_protocol.py:112-116) and the planned text has neither. A plugins mirror does not exist.

## Not checked

<!-- Source: Base (original) -->
- What the receipt says when the security review finds issues (no example), and whether the last poll before the final decision can come before the receipt (the invariant probe later measured the gaps between the code review and the security answer; see INV-002).

<!-- Source: Variant 1 (reviewer 1, analyzer, haiku class), Notes, with the later read-only results from debate-transcript.md and invariant-probe.md — merged per Change #4 -->
- The live-evidence file is a recorded extract, not a raw comment response; no remote verification was done by reviewer 1. The debate and the invariant probe later re-read the receipt and summary comments on pull requests 1349, 1351, 1353, 1354 and 1357 with read-only GET calls (live comment 7702029168 for C-003; the INV-001 samples), so the receipt label and the code-review receipt shape are now confirmed on live comments. Receipts for a review with findings remain unseen (shared assumption A-001 in debate-transcript.md).

## Advisory correctness gap (non-gating)

<!-- Source: Base (original, modified) — advisory text kept, V1/source sentence and owner-dependent note added per Changes #15 and #17 -->
Correctness gap (advisory, non-gating; C-010, Note): a security review that found issues still counts as `answered` (plan Task 1 rule). The probe saw only clean receipts; if Codex reports security findings only in the receipt and not as review threads, the guard marks the pull request ready with security findings open. The spec does not cover this. Not verified. Evidence: probe-results.md:24; live-receipt-evidence.md (receipt line 5).

Reviewer 1 and the source treat answered as completion evidence: "completed with findings counts as answered" is not a deviation from the spec. Not graded Blocking: correcting it would add a behaviour the spec does not ask for.

If the owner picks Option 1 or 2 for INV-001, record that the same question applies to the marker's findings flags (`has_any_findings`, `has_unresolved_findings`, both `null` in every sample).

## Open owner decisions

<!-- Source: invariant-probe.md INV-001 and INV-002 (non-variant source) — merged per Changes #7 and #8; options are in the findings and are not repeated or chosen here -->
This merge does not resolve either decision, and the plan text is left unchanged for both.

1. **INV-001, what "answered" means** (Blocking, Decision). Options: Marker-only for the current head; Receipt-or-marker; Keep receipt-and-marker as the spec says. Full text: finding INV-001 under "Blocking findings".
2. **INV-002, fresh poll or bounded wait** (Blocking, Decision). Options: Fresh comment poll right before the final decision; Bounded wait for the security answer; Both. Full text: finding INV-002 under "Blocking findings".
