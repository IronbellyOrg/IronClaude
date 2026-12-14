# Evidence-validator result (Wave 5, agent evidence-validator, full re-read of 52 citations of the findings block)

Result: 52 citations, 47 VERIFIED, 4 PARTIAL, 1 DROPPED. The validator edited no files and suggested status partial: one citation was dropped (F7, P:119) and F7's claim no longer has support. The orchestrator dropped F7 from the report and the findings block (17 findings remain) and applied the wording corrections listed under "Claims not supported" before the report was built.

Path keys: P = the plan `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`; S = `source.md` in that folder; MR = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`; REF = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; REM = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; TEST = `tests/skills/test_workflow_remediation.py`.

## (1) Citation table

| finding | citation | verdict | reason |
|---|---|---|---|
| F1 | P:109 | VERIFIED | Quote verbatim; Task 6's first bullet. |
| F1 | P:110 | VERIFIED | Quote verbatim; old-package case, same CLI-test problem. |
| F1 | P:55 | VERIFIED | `test_cli_route_validates_the_package` is named there; it is a CLI test. |
| F1 | P:119 | VERIFIED | "so the CLI route tests stay red until then" verbatim. |
| F1 | P:132 | VERIFIED | Task 8 carries the `--package` wiring; S:104-120 and MR 1.3/1.4 name no Task 6 helper, so tests reach them only through the CLI. |
| F2 | P:287 | VERIFIED | Task 19 bullet names `pr-notes.md (task 21)`. |
| F2 | P:280 | VERIFIED | "Depends on: Task 16". |
| F2 | P:310 | VERIFIED | Task 21 writes `./artifacts/pr-notes.md`. |
| F2 | P:24 | VERIFIED | The no-forward-result rule is verbatim. |
| F3 | P:137 | VERIFIED | The `-k` string is verbatim. |
| F3 | TEST:1158 | VERIFIED | The `def` line has "package" in its name; the substring filter selects it. |
| F3 | P:79 | VERIFIED | Task 4 rewrites the pin at 1158-1169 to Task 12's sentences. |
| F3 | P:185 | PARTIAL | Shows only "Depends on: Task 11"; what Task 12 rewrites (P:187) and Task 8's dependencies (P:130, P:171) are in the prose, correctly. |
| F4 | REF:83 | VERIFIED | The "when `route` reads it" clause and the last sentence "repeats these flags unchanged" are there. |
| F4 | REF:90 | VERIFIED | The unconditional "on the regenerate route repeat `--supersedes ...`" is verbatim. |
| F4 | REF:91 | VERIFIED | "this same call also repeats" is verbatim. |
| F4 | P:187 | PARTIAL | Lists line 88, a clause of 83, line 93 and line 84, omits 90 and 91; the same line says "apply MR sections 4.3 and 6" and MR:303 changes `:90` and `:91`. |
| F4 | MR:302 | VERIFIED | "`:83` unchanged (pinned at ...)" verbatim. |
| F4 | S:253 | VERIFIED | "lines 83 and 88 keep sentences the new rule makes false" is there. |
| F5 | P:308 | VERIFIED | Nine dependencies: 8, 9, 10, 12, 13, 14, 15, 19, 20. |
| F5 | P:267 | VERIFIED | Task 18 depends on Task 4 only; nothing says "Depends on: Task 18". |
| F5 | P:313 | VERIFIED | `test_worker_contract.py` is in Task 21's first bullet. |
| F6 | P:68 | VERIFIED | The failure-injection, id-order and refusal tests are unnamed. |
| F6 | P:137 | VERIFIED | Same filter as F3. |
| F6 | P:55 | VERIFIED | Name present; task 2 says nothing about how fixtures are built; REM:702 `place` has no route parameter. |
| F7 | P:79 | VERIFIED | (finding dropped, see below) |
| F7 | P:119 | DROPPED | The quoted line says "apply source section 4.1"; S:58-72 is the `route()` code with `# R1` to `# R9` on every row and MR:333 describes the test reading those comments. The line refutes "never tells". |
| F7 | P:176 | VERIFIED | (finding dropped, see below) |
| F8 | P:158 | VERIFIED | Block-less rule "next to the report" verbatim. |
| F8 | S:243 | VERIFIED | Source rule verbatim. |
| F8 | REM:748 | VERIFIED | `place` writes `artifacts/prior-findings.md`; the contract is at 759-763, one level up. |
| F9 | P:106 | VERIFIED | The `supersedes` chain walk verbatim. |
| F9 | P:94 | VERIFIED | "applies a fixed value rule per key"; names three keys, not `supersedes`. |
| F9 | REM:656-664 | VERIFIED | The `tasks_dir` lookup is at 656. |
| F10 | docs/user-guide/flags.md:93 | VERIFIED | "Only blocking findings are repaired, in at most 2 fix cycles." verbatim. |
| F10 | P:287 | VERIFIED | Disposition scope limited to copies named in source section 5 and MR 5.3; `flags.md` has no match in the plan directory, source.md, the MR directory or `.dev/issues/1319`. |
| F11 | REF:67 | VERIFIED | "one line per blocking id" verbatim. |
| F11 | MR:242 | VERIFIED | "one line per id in the brief" verbatim. |
| F12 | P:72 | VERIFIED | Quote verbatim. |
| F12 | P:68 | VERIFIED | Only one report path is named in the task body. |
| F13 | P:315 | VERIFIED | `git diff --stat origin/integration` has no merge base. |
| F14 | S:243 | PARTIAL | Source text verbatim; the "no matrix row" claim rests on prose-only matrix lines (read by the validator: INF-139 at 242, INF-140 at 244, no row for 243). |
| F14 | S:247 | PARTIAL | Same, for the dropped half of 247 (INF-143 ends at "nearest first;"). |
| F15 | P:55 | VERIFIED | "at lines 637-700" verbatim. |
| F15 | TEST:699-707 | VERIFIED | The test starts at 699 and ends at 707. |
| F16 | workflow-reviser.md:14 | VERIFIED | "Wave 4R (surgical route)" verbatim. |
| F16 | P:228 | VERIFIED | Task 15 lists lines 3, 15, 19, 30, 35, not 14. |
| F17 | pragmatic.md:320 | VERIFIED | "never run a fourth review" verbatim. |
| F17 | P:243 | VERIFIED | "one final review outside the cap of 2 fix cycles" verbatim. |
| F18 | P:106 | VERIFIED | Quote verbatim; silent on unrelated archived contracts. |
| F18 | REM:1417-1424 | VERIFIED | `main` catches only `RemediateError` and `OSError`. |
| F18 | TEST:216-222 | VERIFIED | `pytest.skip("kernel lacks renameat2 ...")` at line 221. |

Pre-check items: REM 125-136 (`_cmd_route`) appears only in "What holds" prose and matches; REF:90 and REF:91 verified; the two coverage-matrix ranges are prose-only (INF-139/INF-140 at 1793-1813, INF-143 at 1840-1849) and inferred-requirement rows are out of scope of the counts.

Prose line numbers checked: S:204 (the return-contract, designs, severity-guide and commands.md row marked "no"), S:138 ("the longest chain is four reviews") and S:207 (names two files) are correct.

## (2) Claims not supported by their evidence (and what the orchestrator did)

- F7: "task 7 never tells the executor to write R<n> comments" is wrong (source section 4.1, applied by P:119, carries them). Dropped from the report and the findings block.
- F4: the heading said task 12 leaves lines 90 and 91 false; task 12 applies "MR sections 4.3 and 6" and MR:303 rewrites them, and TEST:1162-1166 pin part of line 83. Corrected: the finding now centres on the last sentence of line 83 and says lines 90 and 91 are covered only by that pointer and by no pin.
- F15: the claim said "Tasks 2, 5 and 9"; only P:55, P:60 (task 2) and P:97 (task 5) cite 637-700. Corrected to "Tasks 2 and 5".
- F11: the prose said "MR section 6" for line 67; MR section 6 never mentions `:66` or `:67`. Corrected to MR section 4.2.
- F14: the JSON citations show only source text; the matrix claim is prose-only (kept, tagged in the report as resting on the validator's read of the matrix).
- F17: "eleven files carry S3" and "fourth review" are not in the JSON citations; true per tests/skills/test_review_severity_rule.py:197-204 and S:138 (tagged [INFERRED] in the report).
- F6: a hedged risk, not a demonstrated red test (tagged [INFERRED] in the report).

## (3) Counts

citations total 52, verified 47, dropped 1, partial 4.
