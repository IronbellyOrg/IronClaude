Owner answers for decisions D11 to D13 of the brainstorm on this issue, recorded from the owner's chat answers of 2026-11-27. They complete the list: D1 and the access override are in the first comment on this issue, and D2 to D10 are in https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969.

| ID | Owner answer | How it was read |
|---|---|---|
| D11 | Change it: reflect's default orchestrator model (`_DEFAULT_MODEL = "opus"` in `src/superclaude/cli/reflect/commands.py`, line 37) is no longer Opus. | Done through a separate issue, outside 915 and 916. The owner then said to file it: https://github.com/IronbellyOrg/IronClaude/issues/927. The replacement default (`sonnet` or the caller's model) is an open question in that issue. |
| D12 | Accept as exceptions. | The per-call aliases written inside skills (`sc-recommend`, and `sc-adversarial-protocol`) stay as listed alias exceptions until the Agent tool's allowed model list widens. Whether the `sc-adversarial-protocol` "opus or sonnet" text is a real launch value is UNVERIFIED. |
| D13 | The recommendation is approved. | Tier ladder for the 14 agents that carry an alias today: each gets the tier its alias already resolves to, so its behavior stays the same. Named ids only where an eval gives a reason. |

All thirteen decisions are now answered. Nothing has been implemented yet: no agent file, test or policy change, and the stage-one pilot has not run.
