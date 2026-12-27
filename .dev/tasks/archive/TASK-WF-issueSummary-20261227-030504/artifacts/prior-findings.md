```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 67
citations_revalidated: 67
citations_dropped: 3
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review of the plan for issue 1576 (make `/sc:pr-submit`, the command that opens pull requests, build each description from the repository's pull request template and refuse to open one that lacks a template heading). Two reviewers on different models read the plan against its source, a debate merged their reports, and every file reference below was read again by a separate checker.
What each answer does: No answer needed. The verdict is FAIL with one blocking finding (M1), which the plan workflow repairs on a copy of the plan and reviews again without asking anyone.
Risks: If the plan were built as written, text in a description (backticks, `$(...)`) could be run by the shell when the pull request is created, so the description that is sent could differ from the one that was checked. The six Medium findings are real weaknesses that do not block.

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md` ("the plan" below). Source: `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/source.md` ("the source" below). SKILL.md below means `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`.

## Verdict

verdict: FAIL (1 blocking finding, 6 Medium, 5 Notes). Merge method: adversarial debate, both sides agreed on all 7 points of difference (convergence 1.0). Reviewer 2's PASS was withdrawn by its own advocate in round 2.

## Findings

| Id | Grade | Finding | Evidence | Correction |
|---|---|---|---|---|
| M1 | Blocking (Safety) | The description is checked in a file, but the only create command shown passes it inside double quotes, where bash runs backticked text; the sent text can differ from the checked text. A mistyped template path also passes any description. | the plan:67 ("that same text is the body `gh pr create` receives"); the plan:62 ("Change no existing sentence"); SKILL.md:346 (the `--body "..."` form); `.github/PULL_REQUEST_TEMPLATE.md:59` (backticked command text); the plan:39 (missing template exits 0); the source:23 ("check the final description before it is sent") | In the new Wave 0 bullet: when the template is used the create command takes `--body-file <the checked file>` in place of `--body`, as a stated exception; the checked file is a new uniquely named file outside the checkout and the same literal path is used by the check and the create call; a change after the check means checking again; the template is located from the repository root; once the template is found, anything other than `pr_body_template: ok` halts; a static test asserts the `--body-file` sentence. |
| M2 | Medium: | The new step runs at every level, while kept sentences say the open-only level is "byte-for-byte identical to today". | the plan:25; the plan:62; SKILL.md:254; `src/superclaude/commands/pr-submit.md:25` | The new bullet says it also runs at the open-only level and that the description is the one stated exception. |
| M3 | Medium: | The source says a built description must keep the template's two pinned checklist lines; the plan keeps and checks heading lines only. | the source:84; the plan:65; the plan:40; `tests/core/test_pr_template_launch_contexts.py:13` | The build rule keeps the template's checklist lines. |
| M4 | Medium: | Moving the caller's text into template sections can drop a heading of the caller's own that another check needs. | the plan:65. [INFERRED] That another check needs such a heading (the Generator-Constraint workflow) has no surviving citation. | The build rule keeps every `## ` heading of the caller's own text. |
| M5 | Medium: | The source says the check "must enforce exactly this list" of seven headings; the plan enforces every `## ` line of the template (11 today) and does not say why. | the source:83; the plan:23; `tests/core/test_pr_template_headings.py:7` | Record the reason in one Constraints line (a superset of the seven, read from the file so the installed skill works in other repositories). |
| M6 | Medium: | Task 4 drafts the acceptance table before the full test run and says that draft is what the submit step sends, so some rows can be stale. | the plan:113; the plan:118; the plan:124 | Say that the table rows and the issue line are refreshed after the full run, before submission. |
| M7 | Medium: | No step records the new test failing without the change, though the criterion asks for it. | the plan:50; the source:93 | Capture the failing run in Task 1. |
| N1 | Note: | The capture command mixes repository-root paths with `--out ./artifacts/...`; run from the root it writes to the root `artifacts/` folder. | the plan:114 | Spell out the plan folder path. |
| N2 | Note: | The 150-line limit is measured only in Task 4, which may not edit the files that would need trimming. | the plan:22; the plan:123 | Check the count at the end of Task 3. |
| N3 | Note: | Task 3 leaves the command file's Required Input table unchanged although the source names it; the requirement list omits three spans of the source. | the source:76; the plan:92 | Record the departure as a documentation note. |
| N4 | Note: | Plain-line heading comparison has edge cases (no heading in the template, a heading inside a code block, a template trimmed on the branch). | the plan:40; the plan:64 | Name them in the script's `shortcut:` comment. |
| N5 | Note: | A heading-only check lets an unfilled template pass; the result must not claim more than heading presence. | the plan:47; the plan:23; the source:92 | The result report claims heading presence only. |

Withdrawn in the debate, not findings: that the later submit step passes this change's own description through the shell, and that the drafted description "says Refs even if everything passes".

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Use the repository template at `.github/PULL_REQUEST_TEMPLATE.md` when opening a pull request, fill its sections from the actual change and verification evidence, and check the final description before it is sent." | the source:23 | Task 2 |
| INF-002 | "It requests a regression test that fails before the change and passes afterward, followed by the stated tests, lint, sync and submission checks." | the source:23 | none by text matching; covered in substance (the plan:50) |
| INF-003 | "Do not edit the template, rewrite old pull requests, or revive unrelated findings from the earlier closed template issue." | the source:25 | none by text matching; covered in substance (the plan:20, the plan:21) |
| INF-004 | "Keep implementation inside `src/superclaude/skills/sc-pr-submit-protocol/`, `src/superclaude/commands/pr-submit.md`, and a new test file, with the issue’s under-150-changed-lines limit." | the source:25 | Task 2 |
| INF-005 | "The issue has no recorded answer to this choice; return it to the parent before implementation." | the source:14 | none by text matching; covered in substance (the plan:19) |
| INF-006 | "Cover missing and complete headings, no template, and attachment or resumption without rewriting an old body." | the source:45 | none by text matching; covered in substance (the plan:46, the plan:78) |
| INF-007 | "State the settled body policy here and keep its required skill activation." | the source:40 | Task 3 |
| INF-008 | "Put composition and checking before that write, without changing review monitoring or its existing checks." | the source:39 | none by text matching; covered in substance (the plan:62) |

Coverage: 4 of 4 labelled criteria are mapped to a task (the source:92 to the source:95). Counting the 8 unlabelled requirements, 7 of 12 matched by text (0.5833); the five misses are wording misses that reviewer 2 checked by hand.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 67` = 0.01
- The evidence checker re-read all 67 citations and dropped 3 (M4: the workflow file line 37 is only `steps:`; M7: the plan:124 does not mention a failing run; N3: the plan:26 is about the guide documents). Every finding keeps at least one valid citation. A dropped citation sets `status: partial`; the verdict is unchanged.

## Recommendations

### Recommendation R-001: Send the checked file, not a quoted copy

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md
- **Change:** Apply the M1 correction to Task 2's bullet list and its acceptance criteria.
- **Verifier:** A re-review of the repaired plan marks M1 resolved.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Repair the six Medium findings in one pass

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md
- **Change:** Apply the corrections of M2 to M7 once no blocking finding is open.
- **Verifier:** The final review of the plan reports no blocking finding.
- **Linked deviation(s):** M2, M3, M4, M5, M6, M7
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"The description is checked in a file but the only create form shown is --body \"...\", where bash runs backticked text, so the sent description can differ from the checked one.","refs":["REQ-1576001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":67,"line_end":67,"quote":"that same text is the body `gh pr create` receives"}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The new step runs at every level while kept sentences say the open-only level is byte-for-byte identical to today.","refs":["REQ-1576001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":25,"line_end":25,"quote":"return, byte-for-byte identical to today (AC-1)."}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"A built description is not required to keep the template's two pinned checklist lines.","refs":["REQ-1576001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":65,"line_end":65,"quote":"fill each section from the actual change"}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Placing the caller's text into template sections can drop a heading of the caller's own that another check requires.","refs":["REQ-1576001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":65,"line_end":65,"quote":"text in the sections it belongs to"}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan enforces every template heading where the source lists exactly seven, with no recorded reason.","refs":["REQ-1576001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":23,"line_end":23,"quote":"Required headings are every line of the template that starts with"}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The acceptance table is drafted before the full test run and sent as drafted, so rows can be stale.","refs":["REQ-1576003","REQ-1576004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":118,"line_end":118,"quote":"this task delivers the description that step sends and the local evidence it rests on"}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No step records the new test failing without the change.","refs":["REQ-1576002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":50,"line_end":50,"quote":"and the same tests fail when the script is absent"}]}
{"id":"N1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The capture command's output path is ambiguous from the repository root.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":114,"line_end":114,"quote":"--out ./artifacts/t4-body-check.md"}]}
{"id":"N2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The 150-line limit is measured only in Task 4.","refs":["REQ-1576003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":123,"line_end":123,"quote":"a total under 150 changed lines"}]}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 leaves the Required Input table unchanged although the source names it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":92,"line_end":92,"quote":"the Required Input table and every other row stay as they are"}]}
{"id":"N4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Plain-line heading comparison has unlisted edge cases.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":40,"line_end":40,"quote":"require the same whole line in the body"}]}
{"id":"N5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A heading-only check lets an unfilled template pass.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md","line_start":47,"line_end":47,"quote":"A description equal to the template text exits 0"}]}
```
