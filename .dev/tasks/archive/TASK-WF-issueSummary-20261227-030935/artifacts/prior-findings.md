review: 2 of 4

Reviewer: `reflect-reviewer` agent, read-only. Saved by the coordinator from the reviewer's reply. Candidate `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-030504/TASK-WF-issueSummary-20261227-030504.md` (sha256 1b908def9862757c7814c8d39aab79c75d94829db47357ce068b89ca2063c7e4), baseline `.dev/tasks/archive/TASK-WF-issueSummary-20261227-022549/TASK-WF-issueSummary-20261227-022549.md`, prior report `.dev/reflect/pre-issueSummary-20261227023056/REPORT.md`. Simple plan: no.

## Step 1: evidence block

BEFORE (baseline)

```text
6: slug: TASK-WF-issueSummary-20261227-022549

64: - Where the template is: `.github/PULL_REQUEST_TEMPLATE.md` of the checkout (`$WT` under `--worktree`). When that file does not exist, the supplied `--body` is used as given and this step does nothing more.

67: - Check: write the final description to a temporary file and run `scripts/check-pr-body.sh --template <template> --body-file <that file>`. Exit 0 passes, and that same text is the body `gh pr create` receives. Exit 1 → HALT before anything is created, status `terminal_halted`, reason `pr_body_template`, naming each heading from the `missing:` lines. Any other exit → the same HALT, saying the check could not run.

(no baseline line for the two added lines)
```

AFTER (candidate)

```text
6: slug: TASK-WF-issueSummary-20261227-030504

64: - Where the template is: `.github/PULL_REQUEST_TEMPLATE.md` of the checkout (`$WT` under `--worktree`), located from its repository root (M1). When that file does not exist, the supplied `--body` is used as given and this step does nothing more.

67: - Check: write the final description to a new, uniquely named (M1) temporary file outside the checkout (M1) and run `scripts/check-pr-body.sh --template <template> --body-file <that file>`. Only exit 0 with `pr_body_template: ok` passes (M1). Exit 1 → HALT before anything is created, status `terminal_halted`, reason `pr_body_template`, naming each heading from the `missing:` lines. Any other exit, and exit 0 without that line (M1), → the same HALT, saying the check could not run.
68: - Send (M1): when the template is used, `gh pr create` takes `--body-file <the checked file>` in place of `--body`, a stated exception to the `--body "..."` form in the `- **Wave 0 (all ordinals):**` bullet. The check and the create call use the same literal path; if the description changes after the check, check it again.

80: - (M1) That bullet holds the sentence that, when the template is used, `gh pr create` takes `--body-file <the checked file>` in place of `--body`; the new tests assert it.
```

## Prior blocking finding M1: resolved

M1 said the checked description could differ from the sent one, and that a wrong template path let any description pass. The new text fixes both.

- **Sending:** line 68 makes the create command read the checked file (`--body-file`), so the shell never interprets the description. The check and the create call use the same path, and a changed description is checked again.
- **Wrong path:** line 67 accepts only `pr_body_template: ok`. The checker's `no template` answer (exit 0) now stops the run.
- **Test:** line 80 requires a test for the `--body-file` sentence.

**The no-template case is consistent.** When the repository has no template, line 64 ends the step before the checker runs, and `--body` is sent as today. The stop on "exit 0 without that line" applies only after the template has been found. A `no template` answer at that point means the path handed to the checker was wrong, so stopping is correct.

**Existing tests are not broken by line 68.** It quotes the name of the first Wave 0 bullet inside the new bullet. The tests the reviewer found that look for that name match the start of a line or take the first occurrence, so they still find the real bullet.

## Findings

| Id | Grade | Origin | Finding | Correction |
|---|---|---|---|---|
| R1 | Medium: | unchanged, depends on changed line 6 (`slug: TASK-WF-issueSummary-20261227-030504`) | Task 4 (line 116) still passes `--owner TASK-WF-issueSummary-20261227-022549`, the archived plan's name. The owner value is meant to be the current plan's id (`src/superclaude/skills/sc-implement-protocol/refs/evidence.md:5`). The raw test output would be filed under the old plan's folder in `.dev/evidence/`. Line 117 reuses it with "the same `--owner`". No acceptance check reads it, so it does not block. | Use `TASK-WF-issueSummary-20261227-030504`. |
| R2 | Note: | changed | Lines 64 to 68 dictate what the new `SKILL.md` bullet says and now carry the review label "(M1)". An implementer could copy that label into the installed skill. | Say the "(M1)" marks are not part of the bullet, or remove them. |

## Follow-up candidates

- R1: the old plan name in Task 4's capture commands.
- R2: the review labels in the bullet text.

## What the reviewer covered

- **Read:** the revised plan, the earlier plan, the previous report and the source summary.
- **Changes reviewed:** the four changed places in the supplied comparison. The reviewer's reading of both plans matched it.
- **Dependencies checked:** the Wave 0 and worktree sections of `SKILL.md`, the other places in the skill folder that mention the create command, the existing tests that locate Wave 0 bullets, the pull request template, and the evidence capture code.
- **Not done:** no commands or tests were run and the file checksums were not verified by the reviewer. The earlier Medium findings and Notes were not rechecked.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"id": "R1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-issueSummary-20261227-022549 -- bash", "refs": [], "claim": "Task 4 files its raw check output under the archived plan's name instead of the current plan's id."}
{"id": "R2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "located from its repository root (M1)", "refs": [], "claim": "An implementer could copy the review label (M1) into the installed skill text."}
```
