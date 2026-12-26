```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.72
citations_total: 33
citations_revalidated: 33
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review, made before any building starts, of the plan for issue 1418 (one naming rule for work branches, and the skills that create branches updated to follow it). The first plan had 5 defects that would have stopped the build and was written again; this report reviews the new plan. Two independent reviewers read it against the issue summary, a debate merged their two reports, and every file and line this report cites was read again.
What each answer does: No answer needed. The review found 1 defect that blocks, 2 medium weaknesses and 4 small ones; the planning step repairs the plan on a copy and reviews it again without a person.
Risks: The blocking defect is two sentences the coordinator requires in the pull request text that the plan passes on to nobody; if it stayed, every task could pass and the pull request would still break a binding decision. The debate graded it blocking with medium named as the fallback, so its grade is the least certain part of this report. The two medium repairs touch text a repository test reads line by line, so their wording must hold no pull request command text.

> **Citation budget: sampled mode**
> - `citations_revalidated: 33` — the sample is the whole set: all 33 citations were re-read.
> - `citations_dropped: 0` — drops observed in the sample.
> - `citations_dropped_extrapolated: 0` — population-level estimate.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Scope and method

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md` (9 tasks in 4 phases). It replaces the plan of package `TASK-WF-issueSummary-20261226-003123`, reviewed in `.dev/reflect/pre-issueSummary-20261226003905/REPORT.md`.
- Driving document: `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md` (8 numbered requirements, REQ-1418001 to REQ-1418008, plus the findings of the first review).
- Tier 2 was forced by the sparse-labelling guard (11 inferred requirements against 8 numbered ones, `coverage_degraded: parsed-sparse`); rule 4 of the tier rubric would also have fired (three domains: `src/`, `docs/`, `tests/`). Reviewers: reviewer 1 (analyzer, `claude-sonnet-5-6`) and reviewer 2 (qa, pinned `claude-haiku-5-5`, observed `gpt-6.1-sol`). The merge ran through the debate skill: convergence 1.0, base card reviewer 1, no unresolved point, no high-severity invariant left open, 5 medium invariant warnings carried as conditions.
- Input fingerprint unchanged between the start of the run and this report (`input_tree_sha256` 525234a3984c057d63b33ac04606bd39b4460f26e8503ec0fd988bf8260e6f13, 43 files).
- The five blocking findings of the first review are fixed in this plan: both reviewers and the first-tier pass checked them against the files, and reviewer 1 measured the guide section at 498 of 500 words and the `CLAUDE.md` edits at 19 of 61 bytes.

## Coverage

- Numbered requirements: 8 of 8 map to a task (`coverage_pct` 1.0). REQ-1418001 Task 2; REQ-1418002 Tasks 3, 4, 5; REQ-1418003 Tasks 5, 6; REQ-1418004 Task 7; REQ-1418005 Task 8; REQ-1418006 Task 9; REQ-1418007 Tasks 1, 9; REQ-1418008 Tasks 2, 5, 9.
- With inferred requirements: 13 of 19 (`coverage_pct_union` 0.6842). Unmatched by the mechanical rule: INF-003, INF-004, INF-007, INF-009, INF-010, INF-011.
- [INFERRED] The six unmatched rows are delivered in substance: INF-003 by Tasks 5 to 9, INF-004 by Task 1, INF-007, INF-009, INF-010 and INF-011 by the plan's Constraints and by Tasks 2 and 3. The mechanical rule compares task bodies only and misses them. Reviewer 2 states the same for all eleven rows; the debate did not recheck it.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Keep the routing guide's "Worktrees and branches" section as the one place that states how to name work branches, including every exception." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:43` | Task 2 (0.750) |
| INF-002 | "Change the root instructions, contributing guide, shared rules and Git standards guide to point to it and drop the `feature/`, `fix/` and `docs/` prefixes." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:43` | Task 3 (0.733) |
| INF-003 | "Have the git and pull request skills warn about a non-matching name without refusing it, and have the issue, release, coordinator and worker instructions refer to the rule." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:43` | unmatched (best 0.529, threshold 0.6) |
| INF-004 | "Add one small test that fails when the repeated rule text or a required pointer drifts." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:43` | unmatched (best 0.583, threshold 0.6) |
| INF-005 | "Claim worktree name `issue-<N>`; keep unchanged." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:61` | Task 7 (0.833) |
| INF-006 | "F1: adding a sentence to `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` changes a file that `tests/skills/test_issue_protocol.py` pins whole with a checksum (`STAGE_TEXT_PINS`, entry `whole-file`, digest at line 2840), while the plan forbade changing any existing assertion. The task must refresh that one digest with a comment that names the previous digest (as lines 2821 to 2839 do), list the test file among its edits, state this as the one written exception to the rule against changing assertions, and put the new sentence outside the `stage.md` clause (template lines 32 and 70)." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:93` | Task 7 (0.667) |
| INF-007 | "F2: line 155 of `CLAUDE.md` lies inside the section "### Parallel Development with Git Worktrees" (it starts at line 139), which `tests/core/test_project_claude_md_absolute_rules.py` pins with a checksum that only the owner of issue 769 may refresh. The plan must not edit line 155 or any other line of that section." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:94` | unmatched (best 0.481, threshold 0.6) |
| INF-008 | "F3: `CLAUDE.md` is 18785 bytes and the same test allows 18846, so 61 bytes of room. The edits of lines 128 and 132 together must add at most 61 bytes, and the task must run that test." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:95` | Task 3 (0.650) |
| INF-009 | "F4: the check of the guide task excused missing pointers only in files changed by "Tasks 3 to 8", but two files get their pointer in Task 9. The range must reach the last task that adds a pointer." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:96` | unmatched (best 0.545, threshold 0.6) |
| INF-010 | "F5: the guide trim dropped "several worktrees" and "a worktree missing from `orca worktree list`" as reasons to stop and ask. Both must stay; room is made by trimming explanatory wording only." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:97` | unmatched (best 0.524, threshold 0.6) |
| INF-011 | "F8: the effort row p13 above names lint, formatting and a review of the whole diff, and the first plan gave them to no task and no later step. The new plan must say who runs each." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:101` | unmatched (best 0.364, threshold 0.6) |

## Findings

Grades: blocking 1, medium 2, note 4 (the blocking flag, severity MAJOR not blocking, severity MINOR). "Plan" below means the plan file named under Scope. Finding ids are those of the merged card `.dev/reflect/pre-issueSummary-20261226013500/adversarial/merged-card.md`.

### F7 — Blocking (a rule is lost): two required pull request statements are passed on to nobody

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:29-30`; binding source `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md:105`; decisions `.dev/issues/1418/decisions.md:17-18`.
- **Defect:** The coordinator's decisions, which bind the plan, require two statements in the pull request text: nothing in this repository creates an `auto/upstream/...` branch today, and the documentation-index edit is a file outside the issue's list. The plan's summary of the decisions carries both decisions but drops both statements, and passes on only follow-ups to the submitting session.
- **Grade note:** both debate advocates graded it blocking on the ground that the plan is the only carrier of the rule, and both named medium as the fallback.
- **Sources:** reviewer 2 F1. Calibrated confidence 0.65.

### F1 — Medium: the new pull request skill line can trip a line-by-line audit test that Task 6 does not run

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:144`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:150`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:171`.
- **Lines:** `tests/skills/test_worker_contract.py:3282-3285`, `tests/skills/test_worker_contract.py:3339-3346`, `tests/skills/test_worker_contract.py:5326-5327`, `tests/skills/test_worker_contract.py:5330-5335`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:350`.
- **Requirement:** REQ-1418003.
- **Defect:** Task 6's new note must read a pull request's branch. A repository test lists, word for word, every skill line that holds pull request command text; a new line that holds such text and has no row in that list fails the test. Task 6 does not run that test and no task adds a row, so a break would first show in Task 7. It happens only if the implementer writes that text.
- **Sources:** reviewer 1 F1, regraded from blocking in the debate. Calibrated confidence 0.76.

### F2 — Medium: release pull requests would get a false naming warning

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:72`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:144`.
- **Lines:** `src/superclaude/skills/sc-release-protocol/scripts/release.sh:553-561`, `src/superclaude/skills/sc-release-protocol/scripts/release.sh:648-649`.
- **Requirement:** REQ-1418003, REQ-1418005.
- **Defect:** The warning checks the source branch of every pull request. The release script opens pull requests from the staging branch and from the release branch, and the guide's list of allowed names holds neither, so each such run would print a naming warning that is wrong. The run continues.
- **Sources:** reviewer 1 F2. Calibrated confidence 0.74.

### F3 — Note: the launch prompt paragraph is stricter in words than the guide

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:163`.
- **Defect:** The paragraph says the branch keeps the name it was created with, while it forbids only the renaming of a pushed branch. Sources: reviewer 1 F3. Calibrated confidence 0.57.

### F4 — Note: wrong line range for the worker contract section

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:207`; section at `src/superclaude/core/WORKER-CONTRACT.md:311-321`.
- **Defect:** The plan gives lines 311 to 316; the section runs to line 321. Sources: reviewer 1 F4. Calibrated confidence 0.85.

### F5 — Note: the release procedure sentence has no stated place outside the command block

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:185`; block at `docs/developer-guide/release-procedure.md:253-256`.
- **Defect:** Line 255 is inside a command block and the plan does not say the new sentence goes outside it. Sources: reviewer 1 F5. Calibrated confidence 0.70.

### F6 — Note: one template outside the issue's list still shows an old prefix

- **Plan lines:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md:15`; example at `src/superclaude/templates/documents/readme_template.md:418`.
- **Defect:** The goal says every other instruction file drops the old prefixes; the README template still shows `feature/your-feature`. The issue does not list that file. Sources: reviewer 1 F6. Calibrated confidence 0.60.

## Follow-up candidates

- F1 and F2 (medium) and F3 to F6 (notes) above.
- From the invariant probe, not findings of the plan: after the repair of F7 nothing checks that the two statements reach the pull request text (INV-007), so the submitting session must check its own pull request text against `.dev/issues/1418/decisions.md`.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 33` = 0.03

## Recommendations

### Recommendation R-001: Pass the two pull request statements on in the Constraints

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md`
- **Change:** Add to the Constraints, beside the sentence on follow-ups, that the session that submits writes two statements into the pull request text and names both in its closing report: nothing in this repository creates an `auto/upstream/...` branch today; `docs/developer-guide/documentation-index.md` is a file outside the issue's list.
- **Verifier:** Read the plan's Constraints for both statements and their owner.
- **Linked deviation(s):** F7
- **Priority:** P0

### Recommendation R-002: Keep pull request command text out of the new skill line and run the audit test in Task 6

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md`
- **Change:** Task 6 says the new note takes the name from the `--head` value or else from the branch of the checkout, also with `--pr <N>` (the head binding step compares the checkout with the pull request from level 1 up), that the new line holds no `gh pr` and no `gh api` text in any form, and adds `tests/skills/test_worker_contract.py` to the test run of Task 6.
- **Verifier:** Read plan Task 6; later, `uv run pytest tests/skills/test_worker_contract.py -q` passes after Task 6.
- **Linked deviation(s):** F1
- **Priority:** P1

### Recommendation R-003: Exempt protected branches from the pull request naming note

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md`
- **Change:** Task 6 says the note is skipped for a protected branch (a role value of the project's `.github/branch-roles.conf`, such as the staging or release branch; with no roles file nothing is skipped), in the skill note and not in the guide section, which has room for 2 words only.
- **Verifier:** Read plan Task 6; the guide section draft still measures 498 words.
- **Linked deviation(s):** F2
- **Priority:** P1
