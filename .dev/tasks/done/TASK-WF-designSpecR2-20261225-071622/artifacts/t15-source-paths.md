# Task 15: hits for `src/superclaude` in the changed installed files

Command (run 2026-12-25 after the agent file was replaced):

    grep -rn 'src/superclaude' src/superclaude/commands/auggie-review.md src/superclaude/agents/auggie-reviewer.md src/superclaude/skills/sc-auggie-review-protocol src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md

Five hits. None directs a reader to read or verify another primitive under that path, so nothing was changed.

| Hit | Kind | Reason it may stay |
|---|---|---|
| `src/superclaude/commands/auggie-review.md:38` | example target | A usage example: `--snapshot src/superclaude/cli/coord_standing/` is a folder to review, not a file the command reads to work. |
| `src/superclaude/commands/auggie-review.md:117` | example target | The same example folder in the Examples section. |
| `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json:31` | example target | The prompt of the snapshot eval case reviews that folder. |
| `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json:32` | example target | The expected output of the same case names the reviewed folder. |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:200` | labelled fallback | The codegraph guide is read at `~/.claude/CODEGRAPH.md` first; the `src/superclaude/core/CODEGRAPH.md` path is named after it as the labelled fallback for a dev checkout without an install. |

No hit in the agent file, the fallback file or the verify file.
