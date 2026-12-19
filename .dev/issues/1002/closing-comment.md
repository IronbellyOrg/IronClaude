## Closing record for issue 1002

## What changed
Pull request: https://github.com/IronbellyOrg/IronClaude/pull/1068 (merged 2026-12-02T14:08:06Z).
Merge commit: 35c4a19f313c6668b3a50007a68b3c20e8d21b16.
Files delivered: source `src/superclaude/cli/review/findings.py`, `findings_v2.py`, `ledger.py`, `verify_cmd.py`; tests `tests/review/test_review_stoprule_roundtrip.py` (new), `test_review_findings.py`, `test_review_findings_v2.py`, `test_review_ledger.py`, `test_review_verify_citations.py`, `test_review_default_template.py`; fixture `tests/review/fixtures/stoprule_roundtrip/scaffold-prior-review2-finals.json`; plus plan, reflect-review and task records under `.dev/reflect/` and `.dev/tasks/`.

What the pull request body says it adds: one shared finding model. `findings.py` lets a finding carry citations instead of an anchor, with one shared citation shape check and one file-level check (advisory, no hard-fail parameter), and a GRADING_STATEMENT naming the 4 rule differences between findings-v1 and findings-v2. `verify_cmd.py` uses the shared file-level check. `ledger.py` gets an optional digest field, STOPRULE_STATUS_MAP, StopruleMapError and from_stoprule: a stoprule report maps into `review-ledger/1` or is refused with a named case (no-fence, unclosed-fence, non-json-line, no-sentinel, digest-mismatch, unsealed, seal-mismatch, not-finalized, unmappable-status, audit-hunk, uncovered-hunk, incomplete-verdict, verdict-mismatch).

## What was run
- Plan review before code (reflect pre-review, tier 2, three reviewers and a debate): verdict FAIL with 2 blocking findings (M1, M2), 8 Medium and 6 Note. M1: the plan's wonsol-assert task needed two test files that its allowed list left out. M2: the plan's count checks would have failed on its own fixture (the verdict's confirmed count leaves out unresolved prior rows, but the status map turned one into an open blocking row; a second count missed two MAJOR prior rows). A revised plan fixed both (`artifacts/revision-log.md`), and work started from the revised plan.
- Build: 7 tasks, each marked compliant by a fresh reviewer, then a final pass (`progress.md`): T1 finding model, T2 ledger digest, T3 shared citation check, T4 v2 rules, T5 status map, T6 round-trip test, T7 wonsol asserts.
- Tests added: `tests/review/test_review_stoprule_roundtrip.py` (20 tests) builds a finalized review-3 report from the real control-r1 files with stoprule's own commands, runs `stoprule.py check` (exit 0), and maps it into the ledger. Refusal tests cover the named cases. Citation and rule tests were added to the findings, ledger and verify-citations test files.
- Gate G-A on a branch up to date with origin/integration: sync, verify-sync, lint clean; 1362 passed, 1 skipped; 38 verdict-mapping tests.

## Why it was run
- Step 5 of 14 under parent 992. Stoprule keeps its own sealed ledger, and two finding formats (v1 and v2) differ on four rules. Owner card D1-a chose one shared model: v1 plus `review-ledger/1`, v2 as reflect's extension, stoprule mapped through a digest field. This issue builds it, so later steps rest on one model (the issue names 1041 and 1043 as blocked by it).
- The stop rule was: if the round-trip test cannot pass, card D1 goes back to the owner. It did not fire.

## Why the results were what they were
- The round trip passed because the digest field and status map are additive: a ledger without the field still loads, and a report that cannot map is refused with a named case rather than guessed. The first plan would have failed its own count checks, which is why the plan review mattered.
- Size is about 1350 changed lines against the 800 budget (the issue's own estimate was under 600, marked INFERRED). The pull request body says the new round-trip test file (514 lines, 20 tests) accounts for most of the overage. Source is +375 -95 and tracked tests +347 -1. The pull request kept all required tests rather than cut them.
- `test_review_default_template.py` is outside the issue's list because RP-4 section 6.5 and owner card D5-A require relaxing its wonsol assert to check only that the default pointer resolves. The other three wonsol asserts were kept, with reasons in `wonsol-asserts.md` (before-state of a pointer-edit test, precedence baseline, and a test about wonsol's identity).
- The departure from RP-4 section C3 rule 3 happened because no core caller asks for coverage proof; the callers that do (`cluster_cmd.py`, `verify_cmd.py`) already use the v2 parser, so a core parameter would be code nobody calls.
- G5 reads as unverified because the body names no four tests. The four rule differences are pinned by one test that names all four (`test_grading_statement_names_all_four_rules_and_the_rule_3_departure`).
- The reflect folder is untouched because the issue forbids changes to reflect's contract; both diffs against integration are empty.
- Citation-only rows have no span, and an imported stoprule ledger holds one round; both are pinned by tests and carried to 1004 or 1043.

## Done when, item by item

- Round-trip test (stoprule report maps into `review-ledger/1` with the digest field): delivered. `tests/review/test_review_stoprule_roundtrip.py` (20 tests per the body) builds a finalized review-3 report from the real control-r1 files, `stoprule.py check` exits 0 on it, and it maps into a ledger whose verdict, capture, digest and counts match.
- Paired negative test (a report that cannot map is refused with a named error): delivered, same file. It has refusal tests, for example `test_refuses_a_report_with_no_fence`, `test_refuses_a_wrong_digest` and `test_refuses_an_unsealed_ledger`.
- G4, one shared citation check, `review verify-citations` unchanged, a core finding with a bad citation flagged: delivered. `test_the_shared_check_flags_a_findings_v1_core_finding_with_a_bad_citation` is in `tests/review/test_review_verify_citations.py`, and `test_core_finding_rejects_a_bad_citation_or_no_anchor_and_no_citation` is in `tests/review/test_review_findings.py`; both files are in the passing G-A run.
- G5, each of the 4 rule differences has a test that pins where it applies (four tests, named in the pull request): unverified. The pull request body does not name four tests. The body and `test_grading_statement_names_all_four_rules_and_the_rule_3_departure` show the four differences are named in GRADING_STATEMENT; one test per rule was not shown.
- Reflect diff is empty: delivered. The body says both reflect diffs against origin/integration are empty, and no reflect file is in the pull request's file list.
- G-contract, no change to `src/superclaude/cli/reflect/contract.py`: delivered, covered by the same statement (the contract file sits under the reflect folder).
- G-A baseline gate passes: delivered as stated in the pull request body (see Gate output).
- Tests, lint and sync pass, and only the allowed files changed: not as written. `tests/review/test_review_default_template.py` (the wonsol assert relaxed at line 41) is not on the issue's allowed list. The body states about 1350 changed lines against the 800 budget (src +375 -95, tracked tests +347 -1, new round-trip test file 514 lines, fixture 18 lines). The `.dev/` records are also outside the list.
- The last comment on #1002 states what changed, the gate output, old items and later-step changes: this comment.
- The pull request goes through `/sc:pr-submit --monitor 3`: unverified. The body does not name the command; it states earlier bot findings are fixed and their threads resolved, and quotes the owner's instruction to fix every Medium or higher bot finding. All six CI checks show SUCCESS.

## Gate output

From the pull request body, branch up to date with origin/integration (the body gives no commit hash): `make sync-dev`, `make verify-sync` and `make lint` clean; pytest over tests/review, tests/cli/reflect, tests/skills/test_spec_panel_review_loop.py, tests/commands/test_workflow_command.py and tests/skills/test_model_alias_policy.py gives 1362 passed, 1 skipped; `test_verdict_mapping.py` holds 38 tests.

## Old items it closed

The issue says 520 AC1b moves here. The pull request body says "Issue 520 AC1b is not reworded and no card is decided here". It does not state AC1b closed. Nothing is stated as closed.

## What changes for later steps

- Departure from RP-4 section C3 rule 3: RP-4 says the core accepts an empty block "unless the caller asks for coverage proof". This change adds no core parameter, because no core caller asks for proof; the callers that do (cluster_cmd.py, verify_cmd.py) already use findings_v2.parse_block. It is stated in GRADING_STATEMENT.
- Wonsol asserts (owner card D5-A): `test_review_default_template.py:41` relaxed to `== name`; `test_review_default_template.py:74`, `test_review_panel.py:360` and `test_review_panel_live7.py:44` kept. Reasons are in `.dev/tasks/done/TASK-WF-implementIssue10-20261202-075451/artifacts/wonsol-asserts.md`.
- Citation-only ledger rows have no span, so a revision never resolves them; `ledger.defer` is the way out (pinned by a test).
- An imported stoprule ledger holds one round and does not take a next round (pinned by a test); continuing it belongs to issues 1004 or 1043.
- 8 Medium and 6 Note findings of the plan's own reflect review stay as optional follow-ups in `.dev/reflect/pre-implementIssue10-20261202072658/REPORT.md`.

## Not delivered or unverified

- G5: the four named tests are not shown in the pull request body.
- "Only the allowed files changed": `tests/review/test_review_default_template.py` and the `.dev/` records are outside the issue's list, and the size is about 1350 lines against 800.
- `/sc:pr-submit --monitor 3` use is not stated in the pull request body.

## Accepted by the owner
On 2026-12-02 the owner accepted the size overrun (about 1350 lines against 800), the file outside the allowed list (`tests/review/test_review_default_template.py`) and the departure from RP-4 section C3 rule 3 (option A, accept and close). The four rule differences are pinned by one test naming all four.
