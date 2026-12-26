Issue 1793 deliverable 3: simplify the instruction texts of /sc:auggie-review without changing behaviour. Source of the changes: /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/issues/1793/ponytail-review-d3.md (apply items 1 to 5 in one commit; item 6 with its wording-only test change of FLOOR_SENTENCE in its own commit; items 7 to 23 are rejected and stay). Files: src/superclaude/commands/auggie-review.md, src/superclaude/skills/sc-auggie-review-protocol/SKILL.md, tests/commands/test_auggie_review_engine.py (item 6 only). No change to src/superclaude/agents/auggie-reviewer.md, refs/auggie-prompts.md, refs/severity-rubric.md, refs/remediation-handoff.md or the Unattended mode section. Boundary, from requirements FR-3.1 to FR-3.5 in /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md lines 452-470: (1) write the frozen behaviours list before the first cut, each entry with a passing named test; (2) every test of deliverables 1 and 2 passes unedited in the commit of items 1 to 5; (3) deletion inventory: each deletion names the rule that stays and covers it, or why it is obsolete; (4) paired run: one review of the FR-1.44 target before the cuts and one after, same header lines, no finding with a wrong line, no Critical or High lost without a written reason; (5) repeat the checks of the four target modes (pull request number, pull request URL, local diff, snapshot), evidence, fallback and worker mode after the cuts; (6) report lines before and after; (7) make sync-dev and make verify-sync, make lint, the affected test files. The auggie program is never installed or called; no test calls a paid model or a GLM model.

## Findings of the first plan review that the new plan must repair

The first plan (package TASK-WF-issue1793Deliver-20261225-231314) failed its review with 7 blocking and 5 Medium findings. Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/reflect/pre-issue1793Deliver-20261225231811/REPORT.md. The new plan repairs every one of them.

Blocking findings to fix:

- M1. A check that the status listing of tracked files prints nothing cannot pass once the plan folder under `.dev/tasks/` is staged, which a standing rule requires. Every such check is limited to the delivery paths `src` and `tests`.
- M2. The check "no wave tells the reviewer to mention the base branch in the report header" is false: the Wave 3 header template always writes the line that starts `**Base ↔ Head**`. The inventory row for the deleted base-branch warning names that header line as the text that stays and covers it, the check is that this line is still present, and the comparison of the paired runs looks at this line (the target's base branch is not the default one).
- M3. A behaviour row may not say "no test": a row with no passing test stops the work before any cut and goes to the coordinator. Point 2 of the requirement has 17 behaviours; the evidence row is an eighteenth row that comes from point 5 of this source.
- M4. After the cuts, the review must run by pull request number and by pull request URL as well as on a local diff and a snapshot. The paired run after the cuts uses the number, as the run before the cuts does; one small run uses the URL.
- M5. The complete test baseline, including `tests/commands/test_impact_command.py` and every other test file that reads the command or the skill, runs on items 1 to 5 before any test file is edited, and again on the final text. Because no task may make a commit, the tested state of items 1 to 5 is saved as a patch file, and the first commit made after the run must equal that patch.
- M6. Each live review must follow the project copies of the command and the skill under `.claude/`, and the record must prove it. The installed copies under the home folder are older: the installed skill stops without the auggie program, and the installed command still holds the sections that items 1 to 3 delete. Each run reads both project files with the Read tool and follows them, and the record holds their sha256 values (equal to the source files) and one quoted line that only that version of the text has. `make sync-dev` and `make verify-sync` run before the first live review.
- M8. The deleted warning about more than 30 files also advised the `--focus` option, and the line that stays (Wave 1, "Emit `WARN` to the audit log when more than 30 files changed.") does not carry that advice. The advice is kept: that Wave 1 line gains the words "(recommend `--focus` to scope down)", and the inventory row says so.

Medium findings, as text the new plan must not repeat:

- M7. Both paired reviews run in one session, so the lead of the second run has seen the first. The record says so. When the first run has no Critical or High finding, the record says so and names what the comparison then rests on.
- M9. The mode checks after the cuts need pass conditions: `audit.log` and, for the local diff run, the saved diff must exist. The record says that the codegraph fallback was checked by tests only unless a run met it. The text of the snapshot fixture is copied into the record with line numbers before the fixture folder is removed.
- M10. A status listing is saved before the mode checks, and the last listing is compared with it.
- M11. The local diff run reviews everything that differs from the branch point, staged files included, so the staged plan folder is part of it. The plan says what the diff holds and judges the cited-line check on the three delivery files.
- M12. The second paired run gets the same check of the second reviewer's served model as the first.

Notes of the same review, repaired on the way: the plan gives no estimated number of removed lines (the real counts are taken at the end); a failing test on the changed word "Auggie call" stops the work and goes to the coordinator, with no fallback; the size estimate of the paired run says it was measured with an Opus second reviewer.

## Revision 1

- Replaces package: TASK-WF-issue1793Deliver-20261225-235554 (archived under .dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-235554/)
- Review report: .dev/reflect/pre-issue1793Deliver-20261226000200/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1793Deliver-20261226-004335 (archived under .dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/)
- Review report: .dev/reflect/re-issue1793Deliver-20261226010000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
