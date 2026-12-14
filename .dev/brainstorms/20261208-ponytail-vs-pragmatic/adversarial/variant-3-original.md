# Option C: turn Pragmatic off, keep Ponytail

## Position

Pragmatic is 34,310 B (about 8,580 tokens) injected into the main session and into every subagent (F5, F6). Ponytail is 2,916 B. Switch to a lighter output style and keep Ponytail, which has measured results (F12).

## Evidence

- Pragmatic is by far the larger cost: about 92% of the style tokens in every subagent (F6).
- Ponytail's rules have a published benchmark: output tokens -45%, cost -26% on code tasks (F12). Pragmatic has no measurement of what its 8,580 tokens buy.
- Ponytail covers the engineering rules in 490 words. Pragmatic spends 505 words on the same ground (F7) and another 4,900 on process rules.
- Much of Pragmatic is process text for delegation, artifacts and review grading (F10) that could live in the skills that use it.

## Cost (R-1)

Saves about 8,580 tokens per subagent start and per main-session prompt prefix. This is the largest saving of the four options. The lite-versus-full question stays open (F1).

## Overlap (R-2)

With Pragmatic gone the 815-token ladder block (F7) disappears together with its duplicate meaning in Ponytail.

## Lost (R-3)

The plain-English rule set, the DONE / NEXT table, the reply templates, decision-request rules, evidence rules and delegation rules (F10). The sweep chat-summary exception defined in `pragmatic.md` is the rule that `sc-sweep-protocol` points to, and at least 19 files in IronClaude name the style, including a test of the plain-English rules (F10).

## Risk and check (R-4)

Risk: the owner's explicit communication rules stop applying, and `tests/commands/test_pragmatic_plain_english.py` and the sweep tests fail. Check: run `uv run pytest tests/commands tests/skills -q` with the style removed and list what fails.

## Rollout (R-5)

Set `outputStyle` in `~/.claude/settings.json` to another style, and remove the SubagentStart entry in `hooks.json:173`, or subagents still receive Pragmatic (F14). Both are IronClaude source changes, plus updates to the 19 files and their tests.
