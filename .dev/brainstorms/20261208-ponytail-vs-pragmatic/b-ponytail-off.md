# Option B: turn Ponytail off, keep Pragmatic as it is

## Position

Pragmatic already carries the ladder, the root-cause rule, the simplicity guardrails and the never-simplify list (F7). Ponytail repeats them. Turn Ponytail off and keep the one file that the rest of IronClaude depends on (F10).

## Evidence

- Ponytail's rules say what Pragmatic already says: 12 of 16 rule lines have a counterpart (F8). The model gets the same instruction twice.
- Ponytail injects its rules at SessionStart and again into every subagent (F3), on top of Pragmatic's 8,580 tokens (F6). Removing it takes about 730 tokens off each subagent and about 1,260 off each session start (rules plus the 530-token map, F1, F2).
- The two disagree on how a reply ends (F11). Removing Ponytail removes the clash.
- Ponytail's cost saving is Claude-specific and reversed on OpenAI reasoning models (F13). IronClaude's defaults list GPT-class models, so the saving may be negative for part of the workload.
- Ponytail's benchmark was run with no output style installed (F12). Nobody has measured it on top of Pragmatic.

## Cost (R-1)

- Saves about 730 tokens per subagent start and about 1,260 per session start, at every level, because lite and full carry the same text (F1). The lite-versus-full question stops mattering.
- Gives up the measured 45% output-token saving on code tasks, but only where Pragmatic's ladder does not already deliver it (UNVERIFIED).

## Overlap (R-2)

See F7 and F8: the ladder block is 3,260 B (815 tokens) and is the duplicate.

## Lost (R-3)

The codebase map, the levels, the `/ponytail-review`, `-audit`, `-debt` and `-gain` skills, the status line badge, and the `shortcut:` comment form (F9).

## Risk and check (R-4)

Risk: code quality or code size gets worse without Ponytail's wording. Check: run the same three small coding tasks with and without Ponytail on the models you use and compare lines of code and output tokens.

## Rollout (R-5)

Set `"ponytail@ironclaude": false` under `enabledPlugins` in `~/.claude/settings.json` (do not delete the key, F14). For new workspaces change `user_settings_defaults.json` so the shipped default is `false`. Existing users keep `true` until they edit their file.
