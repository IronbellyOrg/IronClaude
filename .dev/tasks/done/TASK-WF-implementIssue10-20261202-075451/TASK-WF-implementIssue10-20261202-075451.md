---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue10-20261202-075451
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# RP-5: one shared finding model in the review kernel (issue 1002)

Source: ./source.md
Goal: The review kernel in src/superclaude/cli/review/ holds one shared finding model (owner card D1-a: findings-v1 plus review-ledger/1 shared, findings-v2 as reflect's extension). A finalized stoprule report maps into review-ledger/1 through an optional digest field and a status map, and is refused with a named error when it cannot map; one shared citation check serves core findings and the verify-citations command; one written grading statement places each of the 4 rule differences between findings-v1 and findings-v2, with one test each.

## Constraints

- Code changes stay in src/superclaude/cli/review/ and tests/review/ (with the fixture folder tests/review/fixtures/). Allowed source files: ledger.py, findings.py, findings_v2.py, verify_cmd.py. Allowed test files: test_review_ledger.py, test_review_findings.py, test_review_findings_v2.py, test_review_verify_citations.py, the new test_review_stoprule_roundtrip.py, and test_review_default_template.py (owner card D5-A, RP-4 plan section 6.5). Also test_review_panel.py and test_review_panel_live7.py, edited only when Task 7 decides to relax that file's wonsol assert (M1). ledger_cmd.py changes only if the mapping needs a command, and this plan adds none.
- Owner decisions relayed by the coordinator on 2026-12-02 (about 12:53 UTC), in the coordinator's words: "Fix every Medium or higher finding that the review bots (Augment and Codex) left on your pull request" and "Live model runs that are part of your plan are always approved by the owner: no extra go is needed from me or from the owner." This plan has no live model run. The message said decisions were listed below it but carried none, so no other decision is recorded here. "Do not run /sc:implement until I send it": implement waits for the coordinator, who merges the pull requests of issues 1000 and 1001 first.
- Reflect stays untouched: no change under src/superclaude/cli/reflect/ or src/superclaude/skills/sc-reflect-protocol/, and no change to tests/cli/reflect/test_verdict_mapping.py. Edit src/superclaude/ and never the .claude/ copies.
- cluster.py and card_convert.py are not allowed files and import findings_v2._check_citation (and card_convert.py imports findings._ID and findings.flat); tests/review/test_review_cluster.py:794 pins what cluster.py imports. Keep every one of those names importable, and do not rename findings private helpers (the RP-4 section C1 public-helper rename belongs to issue 1043).
- The shared citation check stays advisory, as verify_cmd._check is today. Do not add a hard-fail parameter: issue 1041 owns that and reuses the function built here.
- RP-4 plan reading: git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md (sections 3 rows 1, 2, 4 and 5; 6.4; 6.5; Convergence C1 to C3). If pull request 1067 has merged, read it from origin/integration instead. The claim summary and accuracy check are in the untracked folder .dev/issues/1002/.
- Stop rule: if the stoprule round-trip test cannot pass, do not reword issue 520's AC1b and do not decide a card. Stop, write the failure into the pull request body, and card D1 goes back to the owner.
- Diff budget from the issue: under 800 changed lines. If the required work exceeds it, keep every required test and record the real size and the reason in the pull request body.
- Post nothing on any issue and touch nothing on issues 550, 877, 733, 734 or 890. Delete no worktree or branch.

## Phase 1: Core finding rules

## Task 1: Make the core finding accept citations and a missing anchor

Edit src/superclaude/cli/review/findings.py and src/superclaude/cli/review/findings_v2.py.

In findings.py add the shared pieces that today live only in findings_v2.py: the ROLES tuple (moved from findings_v2.py line 35), a public check_citation_shape(c) holding the body of findings_v2._check_citation (lines 59-81, with its small helpers), and check_anchor_or_citations(obj), which returns an error message or None using exactly the rule and messages of findings_v2.check_finding lines 122-134 ("a finding needs an anchor or citations", "citations must be a list of 1 to 8 citations", then the anchor check of 12 to 200 characters when an anchor is present). In _check_finding (findings.py lines 90-121) replace the required-anchor check at lines 104-106 with a call to check_anchor_or_citations, so a core finding may carry optional citations and may omit the anchor only when it has at least one citation and every citation passes check_citation_shape. This is rule 1 of the grading statement (anchor).

In findings_v2.py replace lines 122-134 of check_finding with the same call, import ROLES and check_citation_shape from findings, and keep the name _check_citation as an alias of check_citation_shape with a one-line comment that cluster.py, card_convert.py and test_review_cluster.py:794 depend on it. fv2.ROLES must still resolve.

Make findings.annotate (line 346) tolerate a finding with no anchor: no locate call, span and span2 None, anchor_status "no-anchor", the section "none". refs_norm already uses .get for the anchor.

Acceptance criteria:
- A findings-v1 block line with citations and no anchor parses as ok in findings.parse_block; the same line with a malformed citation (for example a path with "..", or line_end below line_start) or with neither anchor nor citations is rejected with the same message findings_v2 gives.
- New tests in tests/review/test_review_findings.py cover those three cases and annotate on an anchor-less finding; every existing test in tests/review/test_review_findings.py, test_review_findings_v2.py, test_review_cluster.py and test_review_card_convert.py still passes unchanged.
- findings_v2.check_finding gives byte-identical messages for the cases tests/review/test_review_findings_v2.py already pins, and fv2._check_citation is fnd.check_citation_shape.

## Task 2: Let the ledger hold a finding that has no anchor

Depends on: Task 1

Edit src/superclaude/cli/review/ledger.py. Dependents of anchor in this file: merge_round builds a new row with first["anchor"] (line 194) and re-anchors with current["anchor"] (line 228), and render_merged_report prints m['anchor'] (line 452) and row['anchor'] (line 462). Change these to .get, and in render_merged_report print the first citation as path:line_start-line_end when the finding has no anchor (a finding with citations and no anchor), so the merged report never prints a null anchor. When merge_round builds a row for a finding that has no anchor, also store that first citation as display text path:line_start-line_end in a new optional row key location, and make the carried-row branch of render_merged_report (ledger.py:458-462, a blocking row a later round does not report again) print the row's location, or a dash when there is none, instead of a null anchor; location is display only and adds no file-aware matching: issue 1040 owns ledger/2 (RP-4 section C4). shortcut: an anchor-less finding has no span, so it clusters only by refs, and a revision never moves its row to resolved_check (apply_revision needs a span that a hunk touches, findings.hunks_touch(None, ...) is false at findings.py:442-447, and merge_round clears only resolved_check rows at ledger.py:254-258); a blocking citation-only row therefore stays open and keeps the verdict FAIL until a person runs the existing ledger.defer; upgrade when ledger/2 (issue 1040) stores the location (review finding on PR 1068).

Acceptance criteria:
- A new test in tests/review/test_review_ledger.py merges a round whose reviewer block holds one citation-only findings-v1 line: merge_round returns without error, the row has anchor None and a span of None, and render_merged_report prints the citation instead of a null anchor.
- A further new test in tests/review/test_review_ledger.py saves and reloads that ledger, merges a later round whose reviewer reports no findings, and checks that render_merged_report prints the row's location, not a null anchor, for the carried blocking row.
- A second new test in tests/review/test_review_ledger.py pins the limit above: after apply_revision names that row as applied the row is still open and the verdict is still FAIL, and ledger.defer on it removes it from brief_ids.
- Every existing test in tests/review/test_review_ledger.py and tests/review/test_review_cli.py still passes unchanged.

## Phase 2: One citation check and one grading statement

## Task 3: Lift the citation check out of verify_cmd into findings.py

Depends on: Task 1

Move verify_cmd._check (verify_cmd.py lines 42-73) into src/superclaude/cli/review/findings.py as check_citation_file(citation, snapshot, root, cache), with the same flags and reasons (missing-file with not-in-snapshot, outside-root or not-readable; out-of-range; quote-not-found) and the whitespace normalisation of verify_cmd._norm (equal to findings.flat). Add check_finding_citations(finding, snapshot, root, cache), which returns one row (citation number counting from 1, the citation, flag, reason) for every citation of the finding that passes check_citation_shape and skips a malformed one while still counting it. Rewrite the loop in verify_cmd.command (lines 139-157) to call check_finding_citations, and delete verify_cmd._check and verify_cmd._norm. Keep _snapshot_paths in verify_cmd.py. The module docstring and the advisory behaviour of verify_cmd stay as they are, so there is one copy of the check and none left in verify_cmd.py.

Acceptance criteria:
- tests/review/test_review_verify_citations.py passes unchanged, including the byte-identical second run, so the precheck.json output of verify-citations does not change on its fixtures.
- A new paired test in tests/review/test_review_verify_citations.py (or test_review_findings.py) feeds check_finding_citations a findings-v1 finding built through findings.parse_block that cites a missing file, one citation past the end of its file and one with a quote that is absent, and gets the three flags; the same finding with a good citation gets none.
- grep for the names _check and _norm in src/superclaude/cli/review/verify_cmd.py finds no definition.

## Task 4: Write the grading statement and pin each of the 4 rules with a test

Depends on: Task 1

In src/superclaude/cli/review/findings.py add a module constant GRADING_STATEMENT (and mention it in the module docstring): one written statement that names consequence grading as the core rule (PR 582; the command that applies it is review fixcheck in fixcheck.py) and places each of the 4 rule differences between findings-v1 and findings-v2 as applying to the core format or only to reflect's extension, following RP-4 section C3. The four rules, with the direction to state:

- Anchor (rule 1): core accepts a missing anchor only when at least one citation validates; findings-v2 inherits the same rule through check_anchor_or_citations. "Validates" means it passes check_citation_shape at parse time; the file-level check is advisory (Task 3).
- Prior lines (rule 2): core accepts them (the 3-review cap depends on that round memory); findings-v2 refuses them because it serves one-pass callers such as reflect.
- Empty block (rule 3): core accepts a bare empty block as "no findings"; findings-v2 accepts an empty block only when coverage rows were assigned and every one is observed. RP-4 says the core accepts "unless the caller asks for coverage proof"; record the departure that this plan makes: no core parameter is added, because no core caller asks for proof and the callers that do (cluster_cmd.py:151, verify_cmd.py) already use findings_v2.parse_block.
- MAJOR grading (rule 4): core lets a MAJOR finding be non-blocking; only with reflect_category set does findings-v2 force severity and blocking to agree, and that stricter rule stays confined to reflect's extension.

Update the findings_v2.py module docstring (lines 1-7) to point to GRADING_STATEMENT instead of restating the rules. Add four tests to tests/review/test_review_findings_v2.py, one per rule and each asserting both sides (core and extension): test_grading_anchor, test_grading_prior_lines, test_grading_empty_block, test_grading_major_blocking. Add one more assertion that GRADING_STATEMENT names all four rules.

Acceptance criteria:
- uv run pytest tests/review/test_review_findings.py tests/review/test_review_findings_v2.py -q passes, and the four test names above exist in test_review_findings_v2.py.
- Each of the four tests fails when its rule is flipped on one side (for example, if findings_v2 started accepting prior lines or findings-v1 forced MAJOR to block); the executor confirms this by reading the assertions, not by editing the code.
- GRADING_STATEMENT states the departure in rule 3 in one sentence so the pull request body can quote it.

## Phase 3: Stoprule report maps into review-ledger/1

## Task 5: Add the digest field, the status map and the stoprule mapping to ledger.py

Depends on: Task 2

Edit src/superclaude/cli/review/ledger.py (the only source file; no CLI command). Additive only: a ledger without the new field must still load, and `load`, `new_ledger` and every existing function keep their behaviour. Add:

- An optional top-level field digest on a ledger: {"source": "stoprule-ledger", "sha256": <sha256 of the report's stoprule-ledger fence text, non-blank lines joined with newlines>}. Document it in the module docstring.
- class StopruleMapError(LedgerError), the named refusal.
- STOPRULE_STATUS_MAP from the final status of a stoprule claim (stoprule.py claim_statuses lines 913-949 and frozen_priors lines 902-910) to a ledger status: confirmed, confirmed-audit and unresolved-prior map to open with blocking true; minor, minor-form and late-found map to open with blocking false (stoprule lists them and never loops on them); resolved maps to resolved. unconfirmed and pending have no ledger status: they are refused.
- from_stoprule(report_text) returning a review-ledger/1 dict built from a finalized stoprule report. Read stoprule.py before writing it: load_ledger (150-167), reviewer_lines and reviewer_hash (202-207), final_records (1290-1333), verdict_record (1336-1348), render_tail's sentinel (1537-1543) and cmd_check (1600-1726). Do not import stoprule.py (it is a skill script, not package code); parse its fence and JSON lines directly. The result: doc from begin.spec_path, cap_reviews from begin.cap, one round entry n = begin.review with doc_sha256 = begin.spec_sha, the verdict and decision (decision through the existing _decision function), brief_ids = the blocking open row ids, and one row per final record (lid L1 upward, fp from the final record's qh, anchor from its quote, claim from its outcome, severity_max from the claim's claimed label upper-cased (stoprule writes lowercase labels such as major, and ledger.py:20 ranks only MINOR, MAJOR and CRITICAL, so a lowercase value would raise KeyError later) with MAJOR for a frozen prior or any label outside those three, category other, members naming reviewer stoprule, history with the stoprule trail). Set digest on the result.
- Refusals, each with a distinct message that begins with the case name: no stoprule-ledger fence or an unclosed one or a non-JSON line; no sentinel line, or its ledger= value differs from the first 12 hex characters of the digest; no seal record or a seal sha256 that differs from the recomputed reviewer hash; no verdict record (not finalized; key this refusal on the verdict record, never on the final records, because stoprule.final_records legitimately returns an empty list for a report with no claims and no frozen priors, and such a clean PASS report must map to a ledger with zero rows and brief_ids empty); a claim whose status has no ledger status (unconfirmed or pending); a report that holds a real audit hunk (stoprule.audit_hunks_real) or an uncovered-hunk record, or whose verdict reason is incomplete, whether or not it also holds a confirmed claim, because stoprule.py compute_verdict (lines 1162-1205) counts them as defects while final_records (lines 1290-1333) emits no row for them, so mapping would silently drop them. Mirror stoprule's own check only where the logic is exact and short; where it is not, refuse on the case and leave the full tamper check to stoprule.py check.
- shortcut: the imported ledger is a record with one round numbered by the stoprule review, so merge_round on it refuses the next round by its existing round-number check; upgrade when a stoprule loop needs to continue on the shared stack (issue 1004 or 1043).

Acceptance criteria:
- tests/review/test_review_ledger.py gains a test that a ledger JSON written without the digest field still loads and merges a round, and a test that save and load keep a digest.
- ledger.verdict, capture and render_merged_report work on a ledger returned by from_stoprule (checked in Task 6's tests).
- Existing ledger tests and tests/review/test_review_cli.py pass unchanged.

## Task 6: Add the stoprule round-trip fixture and test file

Depends on: Task 5

Create tests/review/test_review_stoprule_roundtrip.py and the fixture folder tests/review/fixtures/stoprule_roundtrip/. Fixture decision (RP-4 section 6.4): use tests/skills/fixtures/stoprule/ctl-r1/ (review3-claims.jsonl, review3-expected.json, spec-v2.md, spec-v3.md) read in place from the repository root, wrapped the way scaffold_review2_report does in tests/skills/test_stoprule_script.py (line 1901). All 8 claims there have prior null, so add scaffolded prior records (one resolved prior and one unresolved prior) as a JSON file in the new fixture folder whose name and test docstring say it is test scaffolding.

Load stoprule.py by path with importlib exactly as tests/skills/test_stoprule_script.py lines 20-24 do. Build a finalized review-3 report from the real fixture: drive stoprule's own commands the way that test file does (begin, seal, grade-prep and apply-grades with canned grader replies, finalize) where an existing helper makes that practical, otherwise write the records with stoprule's own pure functions (chained, final_records, verdict_record, render_tail). Either way the built report must pass stoprule.py check with exit 0, so the fixture is a real report and not a lookalike. Tests, each its own function:

- Round trip: from_stoprule maps the report; the result passes ledger.load after ledger.save, verdict and capture work, the digest equals the sha256 of the fence text, and the derivable counts match: the verdict record's confirmed count equals the number of open blocking rows that come from claims, prior rows excluded (M2), and the critical-plus-major count of rows that come from claims with no prior equals stoprule.label_counts m0_label_cm for this fixture (M2; no claim is dropped before the seal in it). Every mapped row's severity_max is MINOR, MAJOR or CRITICAL (a ledger._SEV_RANK lookup succeeds for every row). The outside-scope count stays in stoprule's count command and is not compared (RP-4 table 3 row 1).
- Status map: the scaffolded resolved prior becomes a resolved row, the unresolved prior becomes an open blocking row, and a minor claim becomes an open non-blocking row; assert the two prior rows separately from the claim rows (M2).
- Empty report: a finalized stoprule report with zero claims and zero frozen priors (begin, seal with no claims, a negative audit, finalize; it has a verdict record, PASS, no final records, and passes stoprule.py check with exit 0) maps to a review-ledger/1 ledger with zero rows, empty brief_ids, verdict PASS and the digest set; it is not refused as not finalized.
- One refusal test for each case from_stoprule refuses that ledger.py:150-157 does not cover (no fence, an unclosed fence, a non-JSON ledger line, no sentinel or wrong digest, unsealed, seal hash mismatch after editing a claim line, not finalized (no verdict record), an unconfirmed claim, a real unclaimed audit hunk, alone and together with a confirmed claim, modelled on tests/skills/test_stoprule_script.py::test_audit_real_true_on_an_unclaimed_hunk_is_a_confirmed_audit_defect, an uncovered-hunk record, alone and together with a confirmed claim (its own test, so the uncovered-hunk refusal cannot regress unseen), and a FAIL verdict with reason incomplete that holds neither an audit hunk nor an uncovered-hunk record), each asserting StopruleMapError and the case name in the message; for the seal-hash case also assert stoprule.py check exits 6 on the same edited file.
- Cap agreement: the default of stoprule's --cap argument (stoprule.py line 1940, read through build_parser), ledger.new_ledger's cap_reviews and stoprule.CAP_SENTENCE ("at most 2 fix cycles (3 reviews)") agree, and ledger._decision returns ESCALATE for a FAIL at review 3 and REVISE at review 2. Do not use or mention reflect's _REFLECT_MAX_REVIEWERS (panel.py line 73): it caps reviewers per round and is a different number.
- Continuing the imported ledger: merge_round on it for the next round is refused by the existing round-number check (pins the shortcut of Task 5).

Acceptance criteria:
- uv run pytest tests/review/test_review_stoprule_roundtrip.py -q passes, and the file holds the tests above by name in its docstring list.
- If the round-trip test cannot pass, the executor follows the stop rule in Constraints and does not weaken the test, reword issue 520 AC1b or decide card D1.
- Nothing under tests/skills/ or src/superclaude/skills/ is modified.

## Phase 4: Default-template test and whole-change check

## Task 7: Relax the wonsol pin and close out the change

Depends on: Task 6

Owner card D5-A (RP-4 plan section 6.5): wonsol stays the default and stays provisional; gates check only that the default pointer resolves. In tests/review/test_review_default_template.py change line 41, `assert pnl.load_panel()["template_id"] == name == "wonsol"`, to check only `== name` (the pointer resolves to a packaged template). Then read the three other asserts that name wonsol (tests/review/test_review_default_template.py line 74, tests/review/test_review_panel.py line 360, tests/review/test_review_panel_live7.py line 44, the last in test_default_is_wonsol_and_classic_and_live7_keep_their_size) and decide for each whether it still serves the owner's answer. Change one only when it pins the default's name and nothing else; leave the size and shape checks. Write the decision for each of the four lines (kept or relaxed, and why) into ./artifacts/wonsol-asserts.md for the pull request body. The default itself does not change.

Whole-change check owned by this task (run on a branch rebased onto a fresh origin/integration; if pull request 953 or 951 has merged, this is the run that counts):
- make sync-dev, make verify-sync, make lint, then uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q, then grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py.
- git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol prints nothing, and git diff origin/integration -- src/superclaude/cli/reflect/contract.py shows no change.
- git diff --name-only origin/integration lists only files in the allowed lists of Constraints plus the task package, and git diff --shortstat origin/integration reports the changed-line count to quote against the 800-line budget.

Acceptance criteria:
- tests/review/test_review_default_template.py line 41 no longer contains the literal "wonsol" on its assert, and ./artifacts/wonsol-asserts.md has one decision line for each of the four wonsol asserts.
- make sync-dev and make verify-sync report no drift, make lint is clean, the pytest command prints zero failures and zero errors against RP-1's baseline (1325 passed, 1 skipped on its commit; RP-4 saw 1326 passed on integration ef96fe409, plus the new tests), and the grep count prints at least 38.
- The reflect diffs above print nothing, and the changed-line count is reported in the pull request body with the departure from RP-4 direction in rule 3 and the decision for each wonsol assert.
