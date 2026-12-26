observation-kind: categorical
producer-count: 3

The observed categorical value is the guard decision (exit code 0 = allowed, 2 = refused). The rows are the three places where the program name decides that value. Search used: Grep for the word `orca` as a name test in the two scripts under `src/superclaude/hooks/scripts/` (markdown excluded); 3 hits, 3 rows.

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/hooks/scripts/launch-level-guard.sh:600 | `orca)` (case label on the word's base name; the only branch that classifies an Orca call) | none observed taken | n/a | yes | probe rows `orca-ide agent launch`, `terminal send`, `worker-start` (rc 0) against `orca agent launch` (rc 2) | yes |
| P2 | src/superclaude/hooks/scripts/launch-level-guard.sh:645 | `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send\|ask)(( +${LL_RE_TOK})*) *\$"` (the raw command must start with `orca`) | none observed taken | n/a | yes | probe row `orca-ide orchestration send --body "orca orchestration send"` (rc 2) against the `orca` form (rc 0) | yes |
| P3 | src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 | `if (b == "orca" \|\| b ~ /^\$/) { isorca[o] = 1; ...` (command-word test of the worktree guard) | none observed taken | n/a | yes | probe row `orca-ide worktree create --name x` (rc 0) against the `orca` form (rc 2) | yes |

The three rows are not rival explanations of one value: P1 and P3 each produce the "allowed" result for their own guard, and P2 produces the "refused" result for the quoted-message send. Each has its own observed probe row, so the probe already separates them.

## Mechanism rows

(none)
