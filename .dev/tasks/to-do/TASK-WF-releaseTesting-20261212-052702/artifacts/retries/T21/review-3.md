# T21 review 3: G08 entries `cmd: coordinator` and `skill: sc-coordinator-protocol`

Verdict: FAIL (one narrow blocking overclaim in the repaired Do paragraph; the prior blocking finding is resolved).

## (1) Prior blocking finding: resolved
- Expected sentence now reads "the command carries the blocking activation line". True: `~/.claude/commands/sc/coordinator.md` has `## Activation` with `**MANDATORY**` and `> Skill sc:coordinator-protocol`, and `## STOP rules` and `## Related Commands` follow it. It no longer claims the line is last.
- The three Do lines, run read-only: `file exit=0`, `1`, `1`. This equals the Expected text (`file exit=0`, `1`, `1`). The `argument-hint: ""` count of 1 supports "takes no arguments".
- The installed command is byte-identical to the checkout's `src/` copy (diff clean).

## (2) New Do-paragraph phrase: overclaims (blocking)
Phrase: "the skill is loaded before any usage stop, so there is no way to type it without that effect", where "that effect" is the sentence's list: opens a real coordinator session that loads the Orca guide, reads wakes and starts workers.

What is true:
- The command's STOP rules say "The skill is loaded first, so no output comes before it. Then print the usage block and stop, with no write, for any argument". The Activation section says "Wave 0 of the skill runs its loader first". `SKILL.md` Wave 0 says the loader runs "once, first, before any other step". So an argument does not skip the skill load, and the Orca guide load (Wave 0) comes before the usage stop.

What is not supported:
- Wakes are read in Wave 1 (`refs/wake.md`) and workers start in Wave 2. The command says that after the skill load it prints the usage block and stops for any argument. Nothing says an argument reaches Wave 1 or 2. So for an argument form, "no way to type it without that effect" is true only for the guide load, not for reading wakes or starting workers. As written, "that effect" is the whole list, so the phrase claims more than the command and skill show.
- The test `check_usage_stop_after_activation` in `tests/commands/test_coordinator_command.py` pins only the text order (Activation before the STOP rules, "any argument", "usage block", "no write"). It does not show that Wave 0 runs before the stop.

Smallest fix (one clause), for example: "...and the skill is loaded before any usage stop, so even a typed argument runs Wave 0 and loads the Orca guide first, and the bare form opens the session." That keeps the true core (no usage-only form) without claiming wakes or workers on the argument path. The reason for never typing the command still stands.

## (3) Other statements in the two entries: all true
- Cited tests exist: `tests/commands/test_coordinator_command.py`, and `tests/skills/test_coordinator_guide_load.py`, `test_coordinator_protocol.py`, `test_coordinator_return_contract.py`, `test_coordinator_startup_contract.py` (matches `tests/skills/test_coordinator_*.py`). They cover the command text, the skill layout, the guide loader and the return contract. "C1" is defined in the file's line 7 and in the README as the CI `Tests` run on this commit.
- Skill entry: `exit=0` is correct (SKILL.md exists). "The command file names `sc:coordinator-protocol` on its activation line" is true (the line is `> Skill sc:coordinator-protocol`).
- Both Expected counts (`1`, `1`) are correct.
- Hard rules in lines 115-143: no em or en dash, no non-ASCII character, no branch name, no `src/superclaude` path (grep found none).

## Not re-reported
Earlier Medium findings and the stale intro line 5.
