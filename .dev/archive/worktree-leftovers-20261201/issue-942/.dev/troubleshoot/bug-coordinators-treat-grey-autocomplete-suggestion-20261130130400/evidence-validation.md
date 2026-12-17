# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/REPORT.md.draft
**Timestamp**: 2026-11-30T13:18:03Z
**Total citations**: 11
**Verified**: 9
**Dropped**: 1
**Passed through (command, no reexec)**: 1
**Suggested report status**: partial
(Persisted by the parent on receipt from the evidence-validator agent; verbatim in substance, tables condensed.)

Citation 11 is dropped. A5 also fires, and both give partial. No A-rule gives blocked. No A-rule gives FAIL, although A6 could not be evaluated.

## Verified citations

1. src/superclaude/core/WORKER-CONTRACT.md:124 verified (S3 "the screen shows an empty prompt with no tool running").
2. WORKER-CONTRACT.md:132 verified (S11 row text exact).
3. WORKER-CONTRACT.md:139 verified (A3 "only when the probe positively shows an idle, empty prompt: type ONE copy").
4. WORKER-CONTRACT.md:141 verified (input veto including "Without a positive idle identification, skip to A4").
5. WORKER-CONTRACT.md:173 verified (the sentence "Empty input, an old error, ... is never permission to type." is inside the long bullet at 173).
6. WORKER-CONTRACT.md:174 verified ("an empty prompt, no running tool and no pending ask").
7. WORKER-CONTRACT.md:323 verified ("only when the idle-prompt probe shows an idle, empty prompt").
8. tests/skills/test_worker_contract.py:4007 verified; the claim that no test covers a suggestion holds (grep for suggestion, autocomplete, ghost in that file: 0 matches).
9. src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1611 and :1617 verified; "only reader keeps `tail`, never reads `draft`" holds (grep of src/superclaude/**/*.py: `orca terminal read` only in this file, :1611 plus a docstring at :14).

## Dropped citations

| # | Type | Location | Reason | Recommended action |
|---|---|---|---|---|
| 11 | file:line | .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/behaviour-definitions.md:5 | line-mismatch: line 5 is the table row with a paraphrase; the two quoted strings ("The suggestion shows only while the prompt box is empty and has no attached files" and "Pressing Enter before you accept the suggestion doesn't send it.") appear verbatim at :11. | Re-cite as :11 (quotes) and :5 (the row). |

## Passed-through citations (command, allow_command_reexec=false)

10. `orca help terminal read` (2026-11-30): not re-executed by policy. The quoted line is recorded verbatim at tier1-observation.md:11. It is help text, not failing-run output.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | Summary and Diagnosis carry no definite enum token (UNDETERMINED); observation corpus empty |
| A2 | skipped | none | none | input absent: diff_path (null); the pending D1-D8 rows carry predictions and mappings (diagnosability-tasklist.md:21-28) |
| A3 | no | none | none | draft Date 13:18:03Z is within 5 minutes of the latest artifact mtime (13:17:35Z), not T00:00:00Z |
| A4 | no | none | none | Closure verdict `blocked` is in the allowed set |
| A5 | yes | consensus_on_unobserved | partial | candidate-fixes.md: consensus, adversarial skipped; calibrations score evidence source_static + doc_static, Runtime check 0.0 for a mixed claim with an environment_dependent part; root-cause-analyst and quality-engineer calibrations also record source_only_dynamic_claim |
| A6 | skipped | none | none | the tasklist has no Reference-context column; first_instrumented_run is {} so no exact `n/a` is exempt (see caveat) |
| A7 | no | none | none | execution-locus.md:4 names concrete RUN-SITE lines; producers.md has P1-P6 |
| A8 | no | none | none | OBSERVE-VIA is artifact-file; the failing arm is a coordinator session, not a CI job |
| A9 | skipped | none | none | no reference-arm observation captured |
| A10 | no | none | none | capability-verdict is n/a |

## Notes

- The dropped citation is the draft's own artifact (wrong line number), not a contract citation. All eight contract and test citations and the source citation survived independent Reads.
- A5 caveat: the validator read the calibration files but not the four hypothesis cards. The draft already says no adversarial debate ran and that the cards are "compatible with the evidence, not confirmed by it". A5 still contributes partial by rule.
- A6 caveat: if D1's value-if-true were treated as a Reference-context value it has a parenthetical conditional clause, and with first-run unknown `n/a` would not be exempt either. Re-check before publication; no FAIL assumed.
- Outside the Evidence section: SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 restates the S3 row. docs/designs/issue-watcher-status-pipelines.md:178 and :193 were long lines the validator did not verify (the parent Read both). The follow-up claim "WORKER-CONTRACT.md:165 logs sends only" is weakly supported (line 165 introduces the nudge "with its receipt logged").
- Citation form: the draft uses the full orca_worktree.py path, resolving the bare-name problem the calibrators flagged.
- No violations of IronClaude repo rules found in the draft.
- assertion_skipped: A2 (diff_path), A6 (no Reference-context column), A9 (no reference-arm observation).
