# Reviewer 1 card (UC-1 plan review)

**persona**: analyzer
**reviewer_model_self_report**: claude-gw-tier1b[1m]
**model_class**: sonnet
**Verdict: FAIL**

**F1. Blocking (Decision). Confirms and sharpens card F-A.**
- Claim: Task 7's name-only diff check is contradicted by the plan's own wonsol decision.
- Plan task: Task 7.
- Task 7 may relax the wonsol asserts in `tests/review/test_review_panel.py` and `tests/review/test_review_panel_live7.py`. The Constraints list of allowed test files omits both, and Task 7's own `git diff --name-only origin/integration` acceptance checks against that list. Relaxing either one makes the check fail as written.
- The asserts exist at `tests/review/test_review_panel.py:360` and `tests/review/test_review_panel_live7.py:44`.
- Affected action: the whole-change check, and the stated "only allowed files" criterion in the pull request body.
- Fix: add the two files to the Constraints list, or tell Task 7 to leave them and record "kept" for each.
- Citations: plan lines 19, 131 and 136; `tests/review/test_review_default_template.py:41` and `:74`.

**F2. Blocking (Missing). New finding.**
- Claim: Task 5 does not give `from_stoprule` the round and row keys that its own acceptance check needs.
- Plan task: Task 5, which sets the check Task 6 runs.
- Task 5's acceptance says `ledger.verdict`, `capture` and `render_merged_report` work on the result.
- The plan's round entry lists only `n`, `doc_sha256`, `verdict`, `decision` and `brief_ids`. It has no `reviewers` list.
- `capture` reads `rnd["reviewers"]` and `e["reviewer_id"]` (`ledger.py:380`).
- `render_merged_report` reads `rnd['reviewers']`, `e['block_ok']` and `e.get('report')` (`ledger.py:417-424`).
- The plan's row fields also omit `confidence`, which `render_merged_report` reads as `row['confidence']` (`ledger.py:435`). It needs the `members` entries to carry `round`, `reviewer_id` and `blocking` (`ledger.py:88-90`, `383-391`).
- Built as written, Task 6's round-trip test raises KeyError.
- Affected action: Task 6's round-trip test and the Task 5 acceptance check.
- Fix: add a `reviewers` entry for `stoprule` with `block_ok` true, `confidence`, `anchor2`, `span` and `refs` keys to the plan text.
- Citations: plan lines 97 and 103; `ledger.py:88-90`, `380`, `417-424` and `435`.

**F3. Medium. New finding.**
- Claim: the plan says the merged report never prints a null anchor, but this holds for only one of the two branches.
- Plan task: Task 2.
- Rows do not store citations, and the plan adds no file-awareness to rows.
- The member branch (`ledger.py:452`) can read the citation from the finding.
- The "open from an earlier review" branch (`ledger.py:458-462`) only has the row, so it still prints `null`. It also loses the file location for the reviser in later rounds.
- The acceptance test covers only the member branch.
- Fix: either store the first citation on the row, or narrow the claim and print `-` in that branch.
- Citations: plan line 49; `ledger.py:184-202`, `452` and `462`.

**F4. Medium. New finding.**
- Claim: the stoprule verdict and the ledger's blocking rows can disagree.
- Plan task: Task 5, and the equality check in Task 6.
- `compute_verdict` can FAIL for reasons that have no final row: a real audit hunk (`stoprule.py:1170-1172`); reason `unresolved-prior`, `incomplete` or uncovered hunks (`stoprule.py:1181-1184`).
- A claim linked to a frozen prior is counted once in the verdict (`defect_key`, `stoprule.py:1156-1159`). `final_records` emits both a claim row and a prior row for it (`stoprule.py:1296-1332`).
- So `from_stoprule` can return `verdict` FAIL with an empty `brief_ids`. `merge_round` always keeps FAIL equal to a non-empty brief (`ledger.py:273-274`).
- The Task 6 equality of the confirmed count and `len(brief_ids)` holds only on the fixture.
- Fix: either refuse or document these cases, or compute the verdict and `brief_ids` from the mapped rows.
- Citations: `stoprule.py:1156-1184` and `1296-1332`; `ledger.py:99-104` and `273-274`.

**F5. Medium. Confirms and sharpens card F-B.**
- Claim: the digest and sentinel check in Task 5 is exact, but the Task 6 fixture route is under-specified.
- Plan task: Task 6.
- The sentinel `ledger=` value is `sha256(ledger_text(report_text))[:12]` (`stoprule.py:1541`). `ledger_text` is the non-blank fence lines joined with newlines (`stoprule.py:170-173`). That matches the plan's digest, so the Task 5 refusal is sound.
- `check` (exit 0) recomputes the grade records from the stored `grade-raw` replies against the built batches (`stoprule.py:1608-1639`). That is hard to satisfy by hand-writing records, so the "pure functions" route in Task 6 is not practical. The plan should make the command route mandatory.
- The scaffolded priors have no path into `begin`. `scaffold_review2_report` sets `priors: {}` (`tests/skills/test_stoprule_script.py:1927`). Priors come from the prior report's `final` records through `begin --re-review` (`stoprule.py:1580-1588`). The resolved prior also needs a reviewer-side `prior` line before the seal. Plan line 110 does not say how either goes in.
- The stop rule at plan line 26 limits the damage if it fails.

**F6. Note. Refutes card F-C.**
- The plan's mapping of minor, minor-form and late-found to `open` with blocking false matches the existing semantics: `_brief_ids` only counts blocking open rows (`ledger.py:99-104`).
- `deferred` is a human command that rewrites the stored verdict (`ledger.py:350-361`). Using it for an imported report would be wrong.

**F7. Note. Confirms card F-D.**
- The departure from RP-4 rule 3 is recorded in `GRADING_STATEMENT` and in the pull request body (plan lines 76 and 84). Task 4 gives each of the 4 rules a test. Nothing blocks.

**F8. Note.** Two small fixes for Task 5 and Task 6.
- `claimed` labels in stoprule are lowercase and may be absent (`stoprule.py:1252`). `_SEV_RANK` needs `MINOR`, `MAJOR` or `CRITICAL` (`ledger.py:20`). Task 5 should name the uppercase mapping and a default.
- `CAP_SENTENCE` is longer than the quoted text (`stoprule.py:1153`), so the Task 6 test must use `in`.

**Tasks 1 and 3: nothing found.** The cited line ranges in `findings.py`, `findings_v2.py` and `verify_cmd.py` match the files. `cluster.py`, `card_convert.py` and `tests/review/test_review_cluster.py:794` are covered by the `_check_citation` alias. No other source file reads `["anchor"]` apart from `ledger.py`, which Task 2 handles.

**self_confidence**: 0.8
