# T21 review 4: G08 entry `cmd: coordinator`, paragraph after the Do block

Status: complete

Verdict: FAIL (one blocking finding)

Scope: only the clause "the skill is loaded before any usage stop, so even a typed argument runs Wave 0 and loads the Orca guide first, and the bare form opens the session" (G08-coordination.md line 125), its sentence, and agreement with the entry's Do block and Expected result.

## Blocking

B1. The clause "even a typed argument runs Wave 0 and loads the Orca guide first" is not supported by the command file.

- `~/.claude/commands/sc/coordinator.md`, STOP rules (lines 65-67): "The skill is loaded first, so no output comes before it. Then print the usage block and stop, with no write, for any argument: this version takes no flags." The order is: load the skill, then print usage and stop. Nothing there says Wave 0 (the loader run) happens between those two steps.
- `~/.claude/commands/sc/coordinator.md`, Activation (lines 59-63): the skill is invoked "Before executing any protocol steps". Wave 0 is a protocol step (`~/.claude/skills/sc-coordinator-protocol/SKILL.md` line 38 onward, "Run the loader once, first, before any other step of this skill"). Loading the skill text is not the same as running its Wave 0.
- `SKILL.md` has no argument handling and no usage-stop of its own. It never says that Wave 0 runs for a typed argument. The only supported reading of the STOP rule for an argument is: skill loaded, usage printed, stop. That reading means the Orca guide is not loaded for an argument.

So the true part is "the skill is loaded before any usage stop". The consequence drawn from it ("so even a typed argument runs Wave 0 and loads the Orca guide first") does not follow and is not stated in either file. It is the same kind of overclaim the prior reviewer flagged, moved one step later.

Supported part: "the bare form opens the session" is true. The command's Usage block is the bare `/sc:coordinator`, the opening paragraph says it "opens the long-running session of one project", and SKILL.md runs Wave 0 first and then Waves 1 to 9 for that session.

Suggested replacement for the clause (stays within what the files say, ASCII only, no dash):
"and the skill is loaded before any usage stop, so a typed argument still loads the skill first and then prints the usage block and stops with no write, and only the bare form opens the session."

## Agreement with the Do block and Expected result

- Do block line 120: `test -f ~/.claude/commands/sc/coordinator.md` gives `file exit=0` for the existing file. Matches the Expected result.
- Do block line 121: the pattern `^> Skill sc:coordinator-protocol$` matches exactly one line (command line 60). Expected `1`: correct.
- Do block line 122: the pattern `^argument-hint: ""$` matches exactly one line (command line 9). Expected `1`: correct, and it agrees with "takes no arguments".
- The paragraph's other claims agree with the files: the session loads the Orca guide (Wave 0), reads wakes (Wave 1, `refs/wake.md`) and starts workers (Wave 2, `refs/start-worker.md`). Apart from B1, the Do block, the paragraph and the Expected result are consistent.

## Notes

N1. Internal tension in the paragraph even if B1 were ignored: it says the command "takes no arguments" and then describes what a typed argument does. The suggested replacement removes the tension by saying an argument only gets the usage stop.

N2. The paragraph has no em dash, no en dash and no non-ASCII character. A non-ASCII grep over the whole G08 file found no matches.
