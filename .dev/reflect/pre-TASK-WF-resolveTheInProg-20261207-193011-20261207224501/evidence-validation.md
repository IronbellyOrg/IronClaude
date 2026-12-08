# Evidence Validation Report

Persisted by the orchestrator main session from the evidence-validator agent's three returned chunks (read-only agent: Read, Grep, Glob; it wrote no file). Content kept, tables condensed only where rows say the same thing.

**Report under validation**: .dev/reflect/pre-TASK-WF-resolveTheInProg-20261207-193011-20261207224501/REPORT.md (the draft with unfilled count placeholders)
**Timestamp**: omitted by the validator (input_absent: now_iso); orchestrator received it 2026-12-07 about 23:30Z
**Total citations**: 57 (27 Evidence rows + 15 INF quotes + 11 inline-only citations + 4 extra claims a-d)
**Verified**: 57
**Dropped**: 0
**Passed through (command, no reexec)**: 0
**Suggested report status**: success (citation-only; no assertions_path given, so no structural table)

How the validator checked: every location re-Read or Grepped independently at its cited line (Read at +-5 lines or more; Grep -o for long single-line files); quotes compared as substrings, no semantic leniency.

## Verified citations
- Evidence table rows 1-27: all verified. Conflict markers in src/superclaude/core/WORKER-CONTRACT.md at 67, 69, 71, 438, 477, 482 are the only markers in that file; row 7 (`never the coordinator's own word`) sits at :478; row 8 exact at :481; row 9 `No order changes WC-3` at :332; row 10 at :60; plan rows 11-17 at PLAN:20, :23, :29, :31, :34, :36, :46; tests rows 18-20; .pre-commit-config.yaml:32; src qa.md :254, :255, :258; retry.md:224 (substring of a longer command line in a document); commit-step.md:120; source.md:1.
- Inferred requirements: all 15 quotes are exact full-sentence substrings of source.md line 1.
- Inline-only citations (11): WORKER-CONTRACT.md:439-476 is exactly 38 lines; :458 integration Plan approval bullet has no "never the coordinator's own word" sentence; :460 integration Completion is longer than production's :480; :476 integration Never bullet contains "post an issue write without that issue's grant row"; PLAN:19, :21, :22, :50, :51; architecture reference :720; WORKER-CONTRACT.md :59-65 passes with a note (the definition proper is :60-65; :59 is the parent bullet).
- Extra claims (a)-(d): (a) the exact phrase occurs only at :478 (whole-file count 1; line 70 carries the different wording "the coordinator's own word is never the approval"); (b) the plan names only the first contract hunk (plan line 29 names the worker plan-approval paragraph and the QA paragraph; nothing on Issue pipeline duties, the Plan approval bullet at :458, the Never bullet or grant rows); (c) hunk 2 is integration :439-476 and production :478-481 (:478 Plan approval, :479 Route B, :480 Completion, :481 Never), markers 438/477/482; (d) tests/skills/test_worker_contract.py:5891 and :4659 contain the quoted code; `_bullet()` (test_worker_contract.py:4909-4912) asserts exactly one line starts with the given prefix, and the file currently has two lines starting "- **WC-17." (one per side), which the `next(...)` at :4659 would not catch.

## Dropped citations
None (line-mismatch, file-missing, snippet-mismatch: 0 each).

## Passed-through citations (command, allow_command_reexec=false)
None.

## Structural assertions
Not emitted: assertions_path was not passed (assertion_skipped: A1-A10, input absent: assertions_path); legacy citation-only behavior applies.

## Notes
1. The report's "four conflict hunks" is right: marker grep over src and plugins finds WORKER-CONTRACT.md (two hunks: 67-71 and 438-482), src qa.md (254-258) and plugins qa.md (254, 258); no other marker lines.
2. N3 holds: ledger.md has a "## Ruling" heading at :62 with no "authorizes no commit" text (that phrase appears only at qa.md:255); the word "commit" first appears in ledger.md at :139; the rule text is at commit-step.md:120. The validator did not read the Ruling section's last line.
3. Draft pathology: REPORT.md still had unfilled placeholders for status, citations_total, citations_revalidated, citations_dropped, citations_inferred, citation_budget_policy, citations_inferred_audit and inferred_fraction. citations_dropped = 0.
4. Not checked by design: deterministic numbers (coverage_pct_union 0.3333, S_dev_density 0.6667), calibration scores (0.87, 0.89, 0.84, 0.60), debate and scoring figures, tier decision and process-record claims; these cite run artifacts, not file:line. M5's [INFERRED] claim was not tested.
5. Looser-but-passing items: row 25 quotes a substring of a longer command line; row 7 and claim (a) hold for the exact phrase only; N4's ":59-65" includes the parent bullet :59.
6. No quote was found at a different line than cited.
7. Repo-rule scan: no violations observed (no `.claude/` staging, no gh pr create without --repo, no installed-primitive src/superclaude path instructions).

## Orchestrator audit notes
- zero-drop-flag: true. A pass that drops nothing is an audit flag, not a green light. Mitigations seen: the validator examined 57 items by independent Read/Grep, and it noted looser items (rows 7, 25, N4 range); the two upstream claim errors found earlier in this run (V1's ":96 satisfied by WC-17" claim and V2's calibrator's "WC-17 also contains both strings") were caught by the orchestrator's own Grep and the scorer, not by this gate.
- Follow-up wording fix made by the orchestrator after this report: N4's ":59-65" changed to ":60-65" in REPORT.md and merged-reviewers.md.
