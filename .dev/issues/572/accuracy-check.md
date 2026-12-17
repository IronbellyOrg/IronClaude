## Accuracy check for #572

**Verdict:** out_of_date

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (200 or more, list truncated: yes; the four that change agent files are listed below). Done by the claim session itself, which could not spawn the tier-1 worker.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "There are 48 agent files in `src/superclaude/agents/`." | changed | 54 agent files on integration. New since filing: finding-grader (#1035), issue-estimator, issue-judge-t1/t2/t3 (#967), workflow-reviser. |
| 2 | "`rf-*` (8) ... Appears to belong to `task`, `task-builder` and the documentation skills" | changed | The task, task-builder, prd and tdd skills are no longer in `src/superclaude/skills/` (removed by #640, #656, #658, #664). All eight rf-* files remain. |
| 3 | "Wait until the removals in #571 have landed on `integration`." | gone | Those removals have landed; the wait no longer applies. |
| 4 | rf-task-executor and rf-team-lead as removal candidates (Clay's 2026-11-18 usage study) | still true | No skill or command names either one; only other rf-* agent files and templates under `src/superclaude/templates/` do (`git grep` on integration). |
| 5 | "`rf-task-builder.md:61-84` still mandates the old complex task template" (comment of 2026-11-24) | still true (lines moved) | `src/superclaude/agents/rf-task-builder.md:69`, `:81`, `:115`, `:319-378` still route to template 02. No skill or command names rf-task-builder. |
| 6 | "`rf-qa.md:307-316`: its task-integrity trigger still names the removed tech-research stage" | still true | `src/superclaude/agents/rf-qa.md:308` says "After task file creation (A.8 in tech-research)". |
| 7 | "`rf-qa` is still referenced by reflect and spec-panel, so it is not unused." | still true | `commands/reflect.md`, `commands/spec-panel.md`, `commands/spec-panel-stoprule.md`, `skills/sc-reflect-protocol/SKILL.md`. rf-analyst, rf-assembler, rf-task-researcher and rf-qa-qualitative are named only by reflect. |
| 8 | Eval agents held for the eval harness decision | changed | The eval harness skill `sc-cli-eval-protocol` now exists and names all three eval agents (`SKILL.md`, `refs/create-pipeline.md`, `refs/run-pipeline.md`). |
| 9 | Issue workers belong to `sc-issue-protocol` | still true | `skills/sc-issue-protocol/refs/tiers.md`; the three new issue-judge agents and issue-estimator also belong to issue work. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #862 | perf(agents): trim agent start-up tokens (Refs #769) | 29 agent files, incl. six rf-* | Agents were trimmed; a remove or simplify call must use the trimmed text. |
| #967 | feat(issue): check existing issues before /sc:issue --create posts | issue-judge-t1/t2/t3, issue-worker-t1/t2/t3 | Adds three agents that need a disposition. |
| #1035 | feat(spec-panel): promote the stoprule variant | finding-grader.md | Adds one agent that needs a disposition. |
| #852 | fix(issue): ask only on a supported contradiction | issue-worker-t1/t2/t3 | Issue workers changed; they stay in use. |

<!-- sc:issue:accuracy-check -->
