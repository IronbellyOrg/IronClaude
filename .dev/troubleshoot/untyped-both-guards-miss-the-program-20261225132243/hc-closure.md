# Pipeline hardening closure card (Wave 4.5)

## HC0: applicability and boundary scan

pipeline_hardening_applicable: true (set once, here)

Reason: the defect is an escape through a checking pipeline. One command text is judged by two separate programs that each keep their own list of program names, and a third sibling script keeps a wider list.

| Boundary | Type | Where | Finding |
|---|---|---|---|
| Claude Code hook call to the launch guard | CLI / subprocess | `src/superclaude/hooks/hooks.json:67` and `:150` | The command text arrives as JSON on standard input; the answer is the exit code |
| Claude Code hook call to the worktree guard | CLI / subprocess | `src/superclaude/hooks/hooks.json:110` | Same input, a second evaluator with its own name test |
| Two evaluators of one input | duplicate-evaluator | `src/superclaude/hooks/scripts/launch-level-guard.sh:600`, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` | Each tests the base word against the one name `orca`; they share no list |
| Sibling script with a wider list | sibling-pipeline | `src/superclaude/hooks/scripts/run-ledger-record.sh:37` | Already accepts `orca` and `orca-ide` and a name from an environment variable; it only records, it never refuses |
| Installed copy against repository copy | install boundary | `src/superclaude/cli/install_hooks.py:80` and `:88` | The running guard is the installed copy; a version line and a claim-time check tie it to the repository copy |

Mechanism statement, free of the feature: a check that recognises a program by one exact base name lets the same program through under any other installed name, and two checks with separate name lists drift apart.

## HC1 to HC5

| Check | Status | Card | One line |
|---|---|---|---|
| HC1 runtime entry point | PASS (accepted substitute) | runtime-entrypoint-card.md | The real scripts were run through the tests' own hook call with a temporary home folder; the installed copy was not run with the fix, because the fix is not installed |
| HC2 contract list | PASS | contract-ledger.md | 19 rows: every pin of the version, the plugin copies, the refusal text, the timing limits |
| HC3 sibling sweep | FAIL | unmask-sweep.md | The documented family has four names; the fix covers two. `orca-dev` and `orca.cmd` stay unseen (Run 5) |
| HC4 effective input | N/A with rationale | none | No indirect selector exists in this change: the reviewers were handed explicit file paths, and a file comparison of the scratch copies against the repository shows exactly five changed lines (584, 600, 628, 645 in the launch guard; 145 in the worktree guard) |
| HC5 review by a reader off the path | PASS (decision: performed) | self-review.md | An independent reader with explicit paths reviewed the merged proposal; its two Medium findings were measured in Run 6 and are carried into the plan |

## Verdict

Truth table row 2 applies first (any HC1 to HC5 status is FAIL).

- pipeline_hardening_verdict: blocked
- report language: NOT PROVEN — failed hardening wave: HC3
- waiver_status: none
- backtest_status: not_run
- off_path_review_decision: performed
- known_escapes_caught: [] (none claimed)

What the verdict means here: the diagnosis and the fix for the name `orca-ide` stand, but the claim "every name of this program is now seen by both guards" is not proven and is not made. The verdict travels with the plan and no later step may turn it into a pass.
