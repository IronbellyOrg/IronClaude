## Accuracy check for #790

**Verdict:** current

Checked against `origin/integration` at 2eba2d81f, and the pull requests merged since the issue was opened (85, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Nothing in this item is built yet." | still true | `git grep` on `origin/integration` finds no `Fixes <repo>`/`Refs <repo>` rule, no regression-gate line, no secrets line and no round block in `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` or `src/superclaude/core/WORKER-CONTRACT.md`. |
| 2 | "The coordinator's handoff template tells the worker to write `Fixes <repo>#<N>` ... only when the PR fully delivers ... `Refs` otherwise, in a fixed section order that a test pins." | still true (not built) | `worker-brief.txt` has sections `[head]`, `[marker]` and one row per stage (research, spec-design, spec-brainstorm, plan, debug). It carries no Fixes/Refs line and no nine-section order. `tests/issue_pipeline/test_brief.py` exists, but only for the current template. |
| 3 | S04-F22 "built from one template with fixed, ordered sections (identity ..., goal, the Orca task fields, rules, chain, reporting and stop condition)" | changed (a partial base now exists) | A single template with fixed lines (Guard, Chain, Plan approval, Report directory, Worktree, Outward actions, Relaunch) is built by `src/superclaude/cli/issue_pipeline/brief.py`. It has no goal section, no Orca task fields and no pinned section order. |
| 4 | S04-F26 "tells the worker never to print or commit secrets" | still true (not built) | The template says "Local commit: not authorized" and "Outward actions: none", but has no secrets line. |
| 5 | S02-F27 "names the repo's regression gate command and the worker must run it and report its result in `worker_done`" | still true (not built) | No regression-gate text in `worker-brief.txt`. `worker_done` outcomes are defined in `src/superclaude/core/WORKER-CONTRACT.md` (WC-5) with no gate-result field. |
| 6 | S04-F24 hand-back round block (round number, earlier PRs, remaining items) | still true (not built) | No round text in `worker-brief.txt` or `brief.py`. |
| 7 | S14-F27 "closeout reports `already_closed` when GitHub closed the issue at merge" | still true (not built) | `git grep already_closed` finds nothing under `src` or `tests` on `origin/integration`. |
| 8 | S10-F53 "the audit after the merge flags a `Fixes` line on a PR whose issue still has remaining items" | still true (not built) | No such audit found; the closest code is `src/superclaude/cli/issue_pipeline/complete.py` (closeout). |
| 9 | Plan files such as `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` are "local files, not pushed" | not re-checked | These are local files outside the checked tree; not verified. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #944 | feat: add Implement Status and stepwise Status movement to the issue pipeline (issue 891) | issue pipeline files | May change the stages the brief template covers; the implement stage must be reread before building. |
| #933 | feat(coordinator): bound API-error continuation to verified idle halts | coordinator code | Same coordinator area; no effect on the template items. |
| #959 | test(coordinator): simulated API-error detection and recovery run (issue 901 follow-up) | coordinator tests | Same area; no effect on the template items. |
| #860 | docs(issuecleanup): round 2 alignment review findings for issues 782 to 823 | `.dev/issuecleanup/b/3/790/findings.md` | Adds the findings file the issue's one comment links to; docs only. |

The other merged pull requests in the lookup file touch unrelated areas (models, sweep, rulesets, docs) and do not change this issue.

<!-- sc:issue:accuracy-check -->
