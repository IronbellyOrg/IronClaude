# Option D: keep both, refactor Pragmatic to remove the duplicated engineering rules

## Position

Keep Ponytail at lite. Cut the duplicated meaning out of Pragmatic: the ladder, root-cause and simplicity blocks (lines 152-185, 3,260 B, about 815 tokens, F7) and let Ponytail be the single source for how to size a code change. Keep every communication and process rule in Pragmatic.

## Evidence

- The ladder block is a duplicate in meaning of Ponytail's rules (F7, F8) and sits in every subagent injection (F6).
- Ponytail's rules are the better-measured copy (F12), and the plugin is pinned and maintained upstream.
- Pragmatic's other 90% (F10) is unique and other files depend on it, so it stays.
- The never-simplify rule and the edge-case rules are in both, so nothing safety-related is lost when one copy goes (F8, Ponytail's "never cut" line).

## Cost (R-1)

Saves about 815 tokens per Pragmatic injection (main session and each subagent), about as much as Ponytail's own 730. Smaller than option C, no larger than option B, and no capability is lost. The lite-versus-full question is unchanged (F1).

## Overlap (R-2)

This option removes the duplicate itself: the 505-word ladder block (F7).

## Lost (R-3)

Pragmatic would no longer carry the engineering rules on its own. If Ponytail is off (a user opt-out, F14), the session has no ladder at all. Subagents get Ponytail's rules too (F3), so they are covered while it is on.

## Risk and check (R-4)

Risk: a user or workspace that opts out of Ponytail, or a model where Ponytail's hook does not run, loses the ladder entirely. Pragmatic's text may also be quoted by tests and docs. Check: `grep -rn "ladder" src tests docs` and run `uv run pytest tests/commands tests/skills -q` after the cut.

## Rollout (R-5)

Edit `src/superclaude/output-styles/pragmatic.md` in IronClaude, remove lines 152-185, run `make sync-dev`, and ship through a pull request. Users get it with the next install. Workers need no change.
