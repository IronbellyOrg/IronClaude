```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 31
citations_revalidated: 31
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): TASK-WF-issueSummary-20261211-024117

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/TASK-WF-issueSummary-20261211-024117.md
Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md
Run folder: .dev/reflect/pre-issueSummary-20261211024633/

## Verdict

The plan covers all four acceptance criteria (REQ-1053001 to REQ-1053004) and its claims about the code are right. One blocking defect: the first regression test of Task 7 would pass before and after the documentation edits for three of the four files, so it guards nothing there. One Medium and five Notes follow. Tier 2 ran (reason: parsed-sparse labeling, three domains, calibrated confidence 0.81 at Tier 1); two reviewers (haiku and opus class, sonnet excluded because this session wrote the plan) and an adversarial merge converged at 1.0.

## Coverage (UC-1)

- Parsed requirements 4, matched 4: coverage_pct 1.0 (exact ID match on the `Covers:` lines of the plan).
- Pass 2 found 10 inferred rows, so inferred_count (10) is greater than parsed_count (4): `coverage_degraded: parsed-sparse`, Tier-1 stop forbidden.
- The deterministic containment rule matched 2 of the 10 inferred rows (coverage_pct_union 0.4286, S_dev_density 0.5714 by that rule). Reading shows 7 more are carried by the plan's Constraints or tasks whose wording did not reach the 0.6 ratio; only INF-008 (baseline for tests/skills/test_worker_contract.py) is not carried (Note N2). The matrix is in .dev/reflect/pre-issueSummary-20261211024633/artifacts/coverage-matrix.md.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Make closeout's instructions describe when each step checks whether a pull request merged, without changing execution order, status tokens, output-line shapes or exit codes. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:25 | containment, Task 7 (0.64) |
| INF-002 | Entry-step changes belong to #1088 and remain explicitly excluded here, even though that step still exists today. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:25 | none by rule; carried by Constraints bullet 2 |
| INF-003 | Preserve Markdown table structure. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:34 | none by rule; carried by Constraints bullet 4 and Task 6 |
| INF-004 | The optional AUDIT missing-field explanation also remains incomplete. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:34 | none by rule; carried by Task 1 second paragraph |
| INF-005 | Correct the general merge-check wording and section 5.4 preflight; update the duplicate task-lookup sentence in section 5.6. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:36 | containment, Task 4 (0.67) |
| INF-006 | Read for context; no new option or command change is needed for #1053. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:37 | none by rule; carried by Task 8 first paragraph |
| INF-007 | Preserve all three; none delivers this issue's requested wording. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:43 | none by rule; carried by Constraints bullet 5 |
| INF-008 | This Coordinator checkout has a local modification to this file, so use the default-branch revision as the implementation baseline. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:41 | none; partly carried by Task 8 acceptance (compare failures with the default branch) |
| INF-009 | Maintainer sync regenerates the project `.claude/` mirror from source; do not author the fix in that generated mirror. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:42 | none by rule; carried by Constraints bullet 3 |
| INF-010 | Assuming a focused regression assertion is needed, cover the revised fixed sentence and its acceptance by the closed-token check without changing expected status tokens or exits. | .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/source.md:14 | none by rule; carried by Task 7 |

## Findings

### Finding B1 (Blocking, Decision): the first Task 7 test cannot fail for three of four files

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/TASK-WF-issueSummary-20261211-024117.md:133 and :141
- **What is wrong:** the test asserts that "before any other read or write of the step" is absent from refs/settle.md, SKILL.md, the settle.sh header and the design. That phrase exists only at src/superclaude/skills/sc-closeout-protocol/refs/settle.md:36. The old sentences in src/superclaude/skills/sc-closeout-protocol/SKILL.md:63, src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:22-23 (wrapped over two comment lines) and docs/designs/sc-closeout.md:187 use other words. So the test passes today for those three files and still passes if Tasks 2, 3 and 4 are never done; plan line 141 ("each new test fails when the matching text or order is reverted") is false for it.
- **Why a whole-file or paragraph check does not repair it:** `evidence` and `not_reached` already occur in SKILL.md lines 61-68 (one paragraph) and in the design.
- **Repair:** build one logical line per file from a text anchor (SKILL.md: the line holding "**Wave 2, settle.**"; refs/settle.md: the line starting "`--match differs` is checked first in every step"; the design: the line starting "`--match` carries"; settle.sh: the header comment with each `#` removed and whitespace collapsed, ending before `set -u -o pipefail`); require that each line no longer holds its own old fragment and does hold the new exception wording (`not_reached` in all four, `evidence` also in the SKILL.md, refs/settle.md and design lines). Do not require the literal "without --dispatch and without --issue-done".
- **Grade rationale:** correcting it changes a named acceptance check the plan rests on (plan line 141); both advocates and the calibrator agree.

### Finding M1 (Medium): section 5.4 test has no marker, line 141 overstates

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/TASK-WF-issueSummary-20261211-024117.md:135 and :141; docs/designs/sc-closeout.md:377-384
- **What is wrong:** the third test compares positions in section 5.4, which holds no "pull request", "gh pr view" or "mergedAt" text today, so it would fail by lookup error; the two behavior tests (plan lines 136-137) go red only when the code order is reverted.
- **Repair:** assert `not_merged` is present in section 5.4 before comparing positions; word plan line 141 as "the text tests fail on today's files, the behavior tests fail if the code order is reverted".

### Notes

- N1: the coverage matrix understates what was checked; source.md:33 and source.md:44 are carried by plan lines 19 and 20.
- N2: no plan line names the default-branch baseline for tests/skills/test_worker_contract.py (source.md:41); plan line 158 compares failures with the default branch and the worktree is clean.
- N3: tests/skills/test_worker_contract.py:2815 and :2856 scan skill prose for `gh pr` and `git merge` wording; new prose naming such a command creates an unclassified hit.
- N4: Task 7 reads the design unguarded; the existing test guards with `SPEC_FILE.is_file()` (tests/skills/test_closeout_protocol.py:4082, constant at :3688).
- N5: the Task 6 sentence (plan line 112) says "the pull request may not have merged"; in the branches that print `task_lookup_failed` after the merge is proved (for example src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1311) the hedge is imprecise; three later readings find it acceptable.

Dropped before the report: reviewer 2's finding R2-F5 (SKILL.md has no `not_reached` row); false, SKILL.md:95 is that row, and its own advocate withdrew it.

## Dropped citations

The evidence validator re-read 31 distinct citations (full re-read, stricter than the sampling that more than 20 citations would allow) and dropped 1: the citation src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1263 in Note N5. That line is the `gh pr view` read that prints `task_lookup_failed` when the pull request cannot be read, which happens before the merge is proved, so it contradicts the sentence it was cited for. Note N5 keeps settle.sh:1311 and its conclusion stands. A dropped citation forces `status: partial`; no grounding-gaps file was written and no human decision is needed.

## Follow-up candidates (Medium and Note findings; not repaired by this run)

M1, N1 to N5 as above. The top-level session asks once whether to open an issue for them.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 31 = 0.00

## Recommendations

### Recommendation R-001: Rewrite the first Task 7 test bullet

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/TASK-WF-issueSummary-20261211-024117.md
- **Change:** replace the first bullet at line 133 with the repair of Finding B1.
- **Verifier:** after the Task 7 implementation, restoring each file's old fragment makes the test fail (check on a scratch copy); `uv run pytest tests/skills/test_closeout_protocol.py -k not_merged` passes on the final files.
- **Linked deviation(s):** B1
- **Priority:** P0

### Recommendation R-002: Add the marker and the honest acceptance wording

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261211-024117/TASK-WF-issueSummary-20261211-024117.md
- **Change:** amend lines 135 and 141 as in Finding M1.
- **Verifier:** re-read lines 135 and 141; the section 5.4 test names `not_merged` before the position check.
- **Linked deviation(s):** M1
- **Priority:** P1

### Recommendation R-003: Guard the design read and keep command names out of skill prose

- **File:** tests/skills/test_closeout_protocol.py
- **Change:** read the design through `SPEC_FILE` guarded by `is_file()`; write no `gh pr` or `git` command text into SKILL.md, refs/settle.md or the settle.sh header.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py` shows no new unclassified hit.
- **Linked deviation(s):** N3, N4
- **Priority:** P2
