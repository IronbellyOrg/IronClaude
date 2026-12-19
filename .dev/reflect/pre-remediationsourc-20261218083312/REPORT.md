# Reflect report: plan for issue 1448, pre-execution review (Tier 1, depth quick)

```yaml
contract_version: 1.9.0
status: partial                  # one citation dropped by the validator (forced by section 11.2); the plan verdict is unaffected
mode: pre
tier_reached: 1
confidence_calibrated: 0.67
citations_total: 62
citations_revalidated: 62        # the validator wrote 61 held + 1 dropped
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

> **WARN, explicit tier pin:** this plan was reviewed at Tier 1 only because the caller passed `--depth quick`. Two things would otherwise have sent it to Tier 2: the source has no labelled requirement IDs (`coverage_degraded: parsed-sparse`, step 1B.2b) and the calibrated confidence is 0.67, under the 0.85 line of rule 6. The pin outranks both (section 5.1). No second reviewer looked at this plan.

## Verdict

The plan is fit to run. It has no blocking finding, no medium finding and two notes. Every place it points at in the real files is where it says it is, the four texts it tells the implementer to insert are word for word in its source, and, reading each pinned assertion against that wording, none of the tests that read the two edited files should break on it (not run: nothing is implemented yet). The confidence of 0.67 grades how well this single reviewer's write-up shows its reasoning. It is not a defect found in the plan.

## Coverage

- 19 of 23 requirement statements map to a task by the fixed rule: `coverage_pct_union: 0.8261` and `S_dev_density: 0.1739`. The source has no labelled ID, so `coverage_pct` is null.
- The four rows the rule leaves unmapped (INF-004, INF-019, INF-020, INF-021) are covered elsewhere in the plan, by its Constraints section or its acceptance criteria (see the table below). No requirement is missing.
- Limit of the rule: INF-010 and INF-017 matched Task 3 and Task 1 on word overlap alone. Their real homes are plan Constraints bullet 2 (plan line 20) and Task 4's acceptance (plan line 87). Both are covered either way, so the number does not change.

## What was checked against the real files

- The places the plan points at exist as described. In `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: the Wave 3 line with the stop sentence is at line 75, its Exit bullet at line 76, the Return contract heading at line 78 with its one paragraph at line 80, the Error handling heading at line 82, and the Will Not Do list at lines 115 to 123. The phrase "Read back only" also sits in the Wave 2 line at SKILL.md:66, so Task 1's cut must start at Wave 3, as the plan says.
- In `src/superclaude/commands/release-prep.md`: the Outputs paragraph is at lines 39 to 40, Boundaries at line 55, the Will Not list at lines 64 to 71, Activation at line 73 and its MANDATORY line at line 74.
- In `tests/skills/test_release_prep_ends_at_open_pr.py`: the docstring sentence to reword is on lines 5 to 6, the last test of the named section is at line 73 and the next section comment is at line 86.
- Case four passes today: a Grep for `pr ready`, `--merge-guard` and `--resume` over both edited files found nothing.
- The pinned text tests accept the new wording: `tests/skills/test_release_prep_protocol.py:138-166` (no `gh pr`, no `integration` or `master`, no dash, no new slash command in the Waves), `tests/commands/test_release_prep_command.py:88-92` (the two Will Not lists must be equal and in order), `tests/skills/test_release_prep_runs_post_release.py:81-88` and `:123-130` (no `post-release` in the Waves or in Will Not Do) and `tests/skills/test_release_prep_recovery.py:109-132` (the Return contract keeps its first STOPPED template and names no `E-` code). A script check found none of those strings in the four insertion texts (its output, ALL_OK, is row 1B.verbatim of `audit.log` in this report's folder; it is a run result, not a citable line).
- The stage and commit pins match whole lines, not line numbers (`tests/skills/test_worker_contract.py:5110-5135`, `tests/skills/test_release_prep_recovery.py:151-197`), and the new text sits after those lines, so nothing shifts.
- `merge_guard_live` is a real pr-submit result field that is printed first when it disagrees with `merge_guard` (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:284`), which matches the plan's disagreement rule.
- `make lint` is the architecture check plus `ruff check`, and there is no type checker (`Makefile:48-50`).
- Who reads the two edited files: eight test files, and the plan's final check (plan line 87) names all eight. `tests/release_prep/test_parity.py:273-277` reads only the stage line's paths. A search of `plugins/` found no copy of either file. The `.claude/` mirror comes from `make sync-dev` (plan line 88).
- Dropped by the evidence validator: this report first said nine test files read the edited files. The ninth, `tests/docs/test_post_release_docs.py`, only quotes a changelog heading and reads the user guide, so it reads neither edited file. The claim and its citation were removed, which forces `status: partial`.

## Not checked

- No test was run: nothing is implemented yet. The plan's red run (cases one to three fail, case four and the older cases pass) is reasoned from the text and will be observed in Task 1's saved log.
- That the three field names reach release prep through the Skill-tool call was not observed, only that they exist in pr-submit's own text.

## Inferred requirements (Pass 2)

`source.md` below is `.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/source.md`; the plan is `.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/TASK-WF-remediationSourc-20261218-082959.md`. The source has no labelled requirement ID, so every row is inferred (23 rows, each with a verbatim quote). A match needs 0.6 of the quote's content words inside one task.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | SKILL.md: one new Wave 3 sub-bullet, one new Return contract paragraph, one new last bullet in Will Not Do | source.md:11 | Task 3 (0.846) |
| INF-002 | the same Will Not bullet as the last bullet under the Will Not heading, and one sentence added to the Outputs paragraph | source.md:12 | Task 1 (0.8) |
| INF-003 | four new test cases and a reworded module docstring line | source.md:13 | Task 1 (0.875) |
| INF-004 | The submission tool itself must not change, because it is documented to print its ready command in every held report. | source.md:7 | none by rule (0.583); below 0.6; covered by plan Constraints bullet 1 (plan line 19, do not change pr-submit) |
| INF-005 | Do not reword it. | source.md:17 | Task 1 (1.0) |
| INF-006 | Wave 3 sub-bullet, inserted in SKILL.md after the Wave 3 line and before its Exit bullet, indented like the Exit bullet and starting with a dash and a space | source.md:19 | Task 2 (0.929) |
| INF-007 | Return contract paragraph, a new paragraph in SKILL.md directly after the existing Return contract paragraph and before the Error handling heading | source.md:20 | Task 3 (1.0) |
| INF-008 | Will Not bullet, added as the last bullet of the Will Not Do section in SKILL.md and as the last bullet of the Will Not list in release-prep.md, identical in both files | source.md:21 | Task 4 (0.917) |
| INF-009 | Outputs sentence, appended to the end of the Outputs paragraph of release-prep.md that ends with the three-sentence limit | source.md:22 | Task 4 (0.909) |
| INF-010 | the pinned sentences stay word for word: the Wave 3 stop sentence at SKILL.md line 75, the Will Not bullet at SKILL.md line 118 and release-prep.md line 66, and the PREP_PR_OPEN table row. | source.md:26 | Task 3 (0.619) |
| INF-011 | A held draft is said in plain words with its reason and names no command, flag or snippet; the limit of three sentences above the result line and the result line itself stay intact. | source.md:27 | Task 3 (0.737) |
| INF-012 | Case one checks the Wave 3 sub-bullet only (the phrase Read back only also appears at SKILL.md line 66) | source.md:28 | Task 1 (0.812) |
| INF-013 | Case two checks the Return contract paragraph for takes its words from this skill | source.md:28 | Task 1 (0.889) |
| INF-014 | Case three checks that the skill's Will Not Do section and the command's Will Not block each contain the new bullet, file by file | source.md:28 | Task 1 (0.923) |
| INF-015 | Case four is a regression pin, labelled so, that neither file contains pr ready, --merge-guard or --resume. | source.md:28 | Task 1 (0.923) |
| INF-016 | Cases one to three fail on today's text and pass after the change; case four passes today. The module docstring no longer says that every case failed before the change. | source.md:29 | Task 1 (1.0) |
| INF-017 | These existing test files still pass: | source.md:30 | Task 1 (1.0) |
| INF-018 | make sync-dev and make verify-sync pass, and nothing under .claude/ is staged. | source.md:31 | Task 4 (0.875) |
| INF-019 | The change is limited to the files listed under Files. | source.md:32 | none by rule (0.5); below 0.6; covered by plan Constraints bullet 1 (plan line 19) and Task 4 acceptance (plan line 89) |
| INF-020 | No new lint or type errors introduced. | source.md:33 | none by rule (0.5); below 0.6; covered by Task 1 acceptance (plan line 43, ruff) and Task 4 acceptance (plan line 88, make lint) |
| INF-021 | The skill text must not contain the strings gh pr, gh api, integration or master, any dash character (em or en), or a new backticked slash command in the Waves section; the skill and the command Will Not bullets must be equal and in the same order. | source.md:37 | none by rule (0.583); below 0.6; covered by plan Constraints bullet 3 (plan line 21), near word for word |
| INF-022 | The Return contract keeps the first backticked RELEASE_PREP STOPPED template in its existing paragraph, names no E- code in the new paragraph, and keeps the word table; the new paragraph is therefore a separate paragraph. | source.md:38 | Task 3 (0.944) |
| INF-023 | The new Will Not bullet must not use the word post-release, and the skill may not name a scripts path other than scripts/release_prep.py. | source.md:39 | Task 4 (0.786) |

## Findings

Both are Notes: a true statement with a slip of form, and a limit the plan cannot close. Neither blocks and neither starts a repair. Counts: blocking 0, label HIGH 0, medium 0, note 2.

- **N1 (Note).** Task 4's "Start state" bullet names the launch path as `release-prep.md:74` (`.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/TASK-WF-remediationSourc-20261218-082959.md:90`). Task 4 adds one bullet to the Will Not list above that line (`src/superclaude/commands/release-prep.md:64-71`), so the line is 75 afterwards.
- **N2 (Note).** Every acceptance check proves that the instruction text exists and that older tests still pass. None shows that the model stops repeating the command. The troubleshoot report records that limit (`.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/REPORT.md:108`) and the one live run that would show it, which needs the owner's go (`.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/REPORT.md:117`). The pull request should say so.

## Calibration and tier

- Blind calibration (confidence-calibrator, given the card and the rubric only): citation grounding 0.88, coverage completeness 0.78, deviation-classification clarity 0.50, risk surface 0.62, recommendation actionability 0.55. The mean is 0.67. The calibrator printed 0.68, but its five scores average 0.666, so 0.67 is used.
- Why the low marks: the card classified its two findings only as Notes, gave no blast-radius reasoning and named no concrete edit in its recommendations. This report adds the blast-radius check above and gives each recommendation below a file, a change and a verifier.
- Tier: `--depth quick` pins Tier 1 (hard override, section 5.1, so `escalation_rule_matched` is null). Rule 6 (C under 0.85) would have escalated. No Tier 2 ran, so there is no adversarial merge and `convergence_score` is null.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / citations_total` = 0.00

## Recommendations

### Recommendation R-001: Say in the pull request that the new tests pin text only

- **File:** n/a (the pull request body, written at the pr-submit step)
- **Change:** Add one sentence: the new tests pin the instruction text and the older tests still pass; no run shows the model stops repeating the command, and the one live run that would is not done.
- **Verifier:** After the pull request is open, `gh pr view <n> --repo IronbellyOrg/IronClaude --json body -q .body` prints that sentence.
- **Linked deviation(s):** none (note N2)
- **Priority:** P1

### Recommendation R-002: Name the launch line as 75 after Task 4

- **File:** src/superclaude/commands/release-prep.md
- **Change:** No edit to the plan or the file. When Task 4's result is written up, cite the MANDATORY line as line 75.
- **Verifier:** `grep -n MANDATORY src/superclaude/commands/release-prep.md` prints `74:` before Task 4 and `75:` after it.
- **Linked deviation(s):** none (note N1)
- **Priority:** P2
