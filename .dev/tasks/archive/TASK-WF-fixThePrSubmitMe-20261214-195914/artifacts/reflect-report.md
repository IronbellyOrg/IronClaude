```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.71   # Tier 1 card, blind calibration; reviewer cards 0.76 and 0.85
citations_total: 103
citations_revalidated: 103
citations_dropped: 11
citations_inferred: 0
citation_budget_policy: full_reread   # more than 20 citations, so the policy would sample; the validator re-read all of them, which is stricter
coverage_degraded: parsed-sparse
```

# Reflection report (UC-1, pre-execution): plan TASK-WF-fixThePrSubmitMe-20261214-195914

- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1047-guard/.dev/tasks/to-do/TASK-WF-fixThePrSubmitMe-20261214-195914/TASK-WF-fixThePrSubmitMe-20261214-195914.md
- Spec: source.md in the same folder (an inline prompt, one line)
- Verdict: **FAIL**. Three Blocking findings (C-001, INV-001, INV-002), six Medium, eight Note. `status: partial` because the evidence validator dropped 11 citations (all are form defects, listed under Grounding Gaps).
- Open owner decisions: **INV-001** (what "answered" means) and **INV-002** (fresh poll or bounded wait). The plan cannot be repaired surgically for these two without choosing; the reviewers and this run did not choose.
- Full merged verdict (all 17 findings with their evidence and required corrections): /home/coder/workspaces/worktrees/IronClaude/issue-1047-guard/.dev/reflect/pre-fixThePrSubmitMe-20261214200317/adversarial/merged-verdict.md

## How this run went (what ran, what did not)

- Tier 1 card plus blind calibration (C = 0.71) forced Tier 2; the parse-density guard also forced it (`coverage_degraded: parsed-sparse`: 0 parsed ids, 4 inferred rows).
- Panel engine (default `panel`, template `@wonsol`): resolution failed with `ExclusionExhausted: no model available for tier5a after exclusion` (executor class sonnet excluded, environment anthropic-only), so the legacy reviewer rotation ran (rule D4): `t2_engine_requested: panel`, `t2_engine_effective: legacy`. Reviewers: analyzer on the haiku class, qa on the opus class (the executor class sonnet removed; N = 2, the floor). Calibrator class sonnet, disjoint from the reviewers.
- Adversarial merge (`sc-adversarial-protocol`, standard depth): diff analysis, Round 1 and Round 2 with two advocates, Round 2.5 invariant probe, hybrid scoring (Variant 2 base, combined 0.9286 against 0.7670), refactoring plan, merge by the merge-executor agent. Convergence 58.8% (10 of 17 diff points with the same winner); every grade of the S, C and X points agreed. The invariant gate is blocked by INV-001 and INV-002 (HIGH, unaddressed).
- Not done: Tier 3 remediation (no `--remediate`); promotion (UC-1); the tracked memory file `docs/memory/reflect/deviation-patterns-issue-1047-guard.md` was not written (it would add a file to the pull request that the brief did not ask for; the per-machine `last-pass` file was written).
- Independence limits: the executor class (sonnet) equals the calibrator and the judge class; the two scoring passes of the judge were run by the same agent one after the other.

## Blocking findings (summary; full text in the merged verdict)

### C-001: the plan describes the receipt line in a form the real receipt does not have (Blocking, Decision)

- Plan lines 34, 50 and 65 describe the receipt line as plain "Reviewed commit" plus a backticked sha; the live receipt reads `**Reviewed commit:** ` plus the backticked short sha (live-receipt-evidence.md:10), the heading is `### 🛡️ Codex Security Review` with an automatic variant (live-receipt-evidence.md:8, :12).
- Consequence: a rule or test written to the plan text passes every planned check and never matches a real receipt, so the guard keeps holding every Codex pull request, which is the defect the plan exists to remove.
- Correction: use the exact live receipt text in the rule and in the Task 2 and Task 3 literals, accept the bold-with-colon label, add a case with the exact live body.

### INV-001: "answered" needs a receipt that Codex does not post for every head (Blocking, Decision, owner decision)

- Source: source.md:1 defines answered as the "Codex Security Review" receipt that names the reviewed commit plus the completed `codex-security-review:v1` marker for the current head; plan lines 34 and 15 follow it.
- Read-only GitHub reads on merged pull requests (run by the fault-finder and re-run by the orchestrator on 1357, 1354 and 1351): on the final head of PR 1357 (680693f3c8) the summary comment 7702780553 says the security marker is `completed` with `headSha` 680693f3c8, but the only receipt for that head (comment 7709720034) is a code-review receipt; the security receipts name older heads (6a83ae5e41, c2af89d06d). On PR 1354 (final head 45284eff08) the marker is `completed` for the final head and the only security receipt (comment 7702126992) names 4450f3aa29. These pull requests were not necessarily run under the guard.
- Consequence: with receipt-and-marker the helper returns `unobservable` for those final heads and `merge_guard.py:647-652` holds `review_pending`. The rule works only for heads that got a receipt (observed after the initial trigger, not after a later fix push).
- Options (no default chosen by the reviewers): (1) marker-only for the current head; (2) receipt-or-marker (with the heading check); (3) keep receipt-and-marker as the spec says.

### INV-002: the poll that ends the Codex wait can predate the security answer (Blocking, Decision, owner decision)

- The Codex wait ends on the `code_review` object of the marker (reviewers.py:125-133, :250-258); CI is waited on with a different poll; `FinalEvidence` is built from the latest poll plus one live `--read` (merge-guard.md:194-204). The security answer came later than the code-review answer on every sampled pull request: 5 min 39 s (PR 1357), 4 min 35 s (1351), 56 s (1354), 52 s (1353). The probe's opposite order (receipt 13:18:55, code-review marker 13:18:57; probe-results.md:18 and :24) was one throwaway pull request.
- Consequence: a real, answered pull request can still end held because the evidence was read too early; no reviewer poll happens after a CI-fix push (merge-guard.md section 4).
- Options: (1) one fresh comment poll right before the final decision; (2) a bounded wait for the marker of the head to say `completed` (any bound must exceed 5 min 39 s); (3) both.

## Medium findings

- C-002: the planned fixtures are not the live shapes (heading level and emoji, the automatic suffix, the two other markers in the same summary comment); a strict heading match or a "first JSON comment" reader passes the plan's tests and fails live data (plan line 50; live-receipt-evidence.md:8, :12, :16-18).
- C-003: no negative case for a code-review receipt; on a clean pull request that receipt is an issue comment with the same first line and the same `**Reviewed commit:**` label and no security heading (live comment 7702029168 on PR 1354), so the heading check is the only thing that tells it apart, and no test or removal check covers it (plan lines 52 and 56).
- C-004: the plan departs from the draft's Fix approach (allowed files, "stop and ask first", test-first, the `git diff --cached --name-only` check) without recording why; source.md:1 permits "guard code" and "tests under tests/pr_submit" and the draft says "not an approved plan" (issue-body.md:68, :74, :84, :88; plan lines 19, 42, 74).
- C-005: Task 4 replaces only the last sentence of the probe-observation bullet, so the replacement points back to a description that names another marker and the trigger-time rule (merge-guard.md:409-415; plan lines 37 and 86). The kept sentences are true records of the probe; the defect is the pointer.
- INV-003: the rule does not say whether an automatically triggered security receipt is a "started review" for `reviews_unanswered` (merge-guard.md:199; merge_guard.py:645-646).
- INV-004: the plan scans `payload["comments"]` only; Codex formal review bodies can carry receipts (plan line 32).

## Note findings

C-006 (no fresh poll; its effect is INV-002), C-007 (reviewers.py is not in `CORE_PURE_FILES`, test_static_grep.py:37-55), C-008 (the head-mismatch scenario models a combination the documented flow cannot produce, merge_guard.py:647-662), C-009 (the coverage matrix maps every requirement to Task 4 only: a defect of the review input), C-010 (a completed review with findings counts as answered; advisory, non-gating, unverified), INV-005 to INV-007 (addressed).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote (source.md:1) | Citation | Match result |
|---|---|---|---|
| INF-001 | "define security_review 'answered' from Codex's 'Codex Security Review' receipt comment that names the reviewed commit plus the completed codex-security-review:v1 marker (status completed, headSha) for the pull request's current head, so the guard releases when every other condition passes" | source.md:1 | containment, Task 4 (ratio 0.75); real mapping Tasks 1 to 4 |
| INF-002 | "keep holding when the receipt is missing, incomplete or names another commit." | source.md:1 | containment, Task 4 (0.75); real mapping Tasks 1 to 3 |
| INF-003 | "Touch the guard code, its protocol doc refs/merge-guard.md (and the plugins/superclaude mirror if one exists), and tests under tests/pr_submit." | source.md:1 | containment, Task 4 (0.6875); real mapping Tasks 1 to 4 |
| INF-004 | "Validation: uv run pytest tests/pr_submit, the full suite, make lint, make verify-sync." | source.md:1 | containment, Task 4 (0.9167) |

No inferred row was dropped. The spec line is a single line, so the four quotes cite source.md:1; the matcher gives every row to Task 4 (the longest task text), see C-009.

## Grounding Gaps

Dropped by the evidence validator (11 citations of 103). None changes a finding; each is a wrong line number, an inexact quote or a claim wider than its cited range. Corrected locations are given so the next reader can use them.

| # | Where in the merged verdict | Cited | What was claimed | What the file says | Correct location |
|---|---|---|---|---|---|
| 1 | C-001 evidence | live-receipt-evidence.md:7 | reviewed-commit label | line 7 is the receipt's first line | label at line 10 |
| 2 | INV-001 | source.md:1 | quotation "the 'Codex Security Review' receipt comment ..." | the text reads "Codex's 'Codex Security Review' receipt comment" | same line, quotation not verbatim |
| 3 | INV-002 | reviewers.py:210-247 | `classify_codex` reads only `code_review` | that range is `_codex_selection` | object selection at 125-133, classifier at 250-258 |
| 4 | INV-002 | probe-results.md:24 | receipt 13:18:55 before the code-review marker 13:18:57 | line 24 has the receipt time only | lines 18 and 24 together |
| 5 | C-002 | live-receipt-evidence.md:1 | "receipt line 1" | line 1 is the document title | line 7 |
| 6 | C-002 | live-receipt-evidence.md:3 | "receipt line 3" (heading) | line 3 describes the evidence source | heading at line 8, automatic variant at 12 |
| 7 | C-002 | live-receipt-evidence.md:1-3 | "summary-comment lines 1 to 3" | lines 1-3 are title and source description | lines 16-18 |
| 8 | C-003 | probe-results.md:78 | code-review receipt without the heading | line 78 records times and "no findings", no receipt body | live comment 7702029168 (not checkable by Read) |
| 9 | INV-005 | live-receipt-evidence.md:17 | findings flags `null` in every sample | line 17 shows one extract | claim holds for the extract only |
| 10 | INV-006 | poll-augment-review.sh:44 | requires a 40-hex head | line 44 extracts `headRefOid` | validation at lines 39-40 |
| 11 | advisory gap | live-receipt-evidence.md:5 | clean-review wording | line 5 is the receipt metadata heading | line 9 |

Citations Read cannot check (GitHub comment ids, pull request numbers, timings): 17 distinct references, 33 occurrences; they stay in the report as live-state claims, re-checked here only by the read-only GitHub calls named above.

## Recommendations

### Recommendation R-001: decide what "answered" means (INV-001)

- **File:** plan Task 1 (lines 32-35), Task 4 (line 84) and source.md:1
- **Change:** pick one of the three options of INV-001; this run recommends option 1 (marker-only for the current head): the marker is Codex's own state for the head, is the signal present on every sampled final head, and carries the same author check as the receipt. It departs from the spec sentence "keep holding when the receipt is missing", which is why it is the owner's call.
- **Verifier:** a test with the live summary comment (marker `completed` for the head, no receipt) returns `answered`; a marker for another head or with a status other than `completed` returns `unobservable`.
- **Linked deviation(s):** INV-001
- **Priority:** P0

### Recommendation R-002: make the final decision read fresh security evidence (INV-002)

- **File:** src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md (section 5, step 2, the `security_review` row) and plan Task 4 (line 84)
- **Change:** pick one of the options of INV-002; this run recommends option 1 (one fresh comment poll right before the final decision) as the minimal change, with the bounded wait as a follow-up if holds persist after it.
- **Verifier:** a scenario case in tests/pr_submit/test_merge_guard_scenarios.py where the first poll lacks the marker and the fresh poll has it releases; with neither it holds.
- **Linked deviation(s):** INV-002, C-006
- **Priority:** P0

### Recommendation R-003: correct the receipt label and the fixtures (C-001, C-002, C-003)

- **File:** plan Task 1 (line 34), Task 2 (lines 50, 52, 56), Task 3 (line 65)
- **Change:** use the exact live receipt and summary text (live-receipt-evidence.md:7-18) in the rule and the literals; add a negative case with the live code-review receipt (comment 7702029168 on PR 1354); add "removing the heading check" to the removal list.
- **Verifier:** the live-body case passes, the code-review-receipt case returns `unobservable`, and each removal in the list makes a test fail.
- **Linked deviation(s):** C-001, C-002, C-003
- **Priority:** P0

### Recommendation R-004: record the departure from the draft and fix the reference sentence (C-004, C-005)

- **File:** plan Constraints (after line 19) and Task 4 third bullet (line 86)
- **Change:** one sentence saying the classifier is placed in reviewers.py and why; replace the pointer sentence so it states the operative signature.
- **Verifier:** `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -v` passes with a pinned phrase for the new bullet.
- **Linked deviation(s):** C-004, C-005
- **Priority:** P1

### Recommendation R-005: state the unanswered-review and formal-review-body rules (INV-003, INV-004)

- **File:** plan Task 4 and Task 3 (a scenario case)
- **Change:** say whether an automatic security receipt counts as a started review, and whether receipts in formal review bodies are out of scope.
- **Verifier:** a scenario case for each rule.
- **Linked deviation(s):** INV-003, INV-004
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 103` = 0.00
