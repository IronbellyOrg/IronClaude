---
name: sc:{{x}}-protocol
description: "{{fill: one or two sentences: what the skill does and when to use it}} Not for {{fill: the nearby requests it is not for, and the command to use instead}}."
allowed-tools: "{{fill: the tool names its waves use, copied from a sibling skill, for example Read, Write, Edit, Bash}}"
---

# /sc:{{x}} protocol

Runs only through `/sc:{{x}}` (`~/.claude/commands/sc/{{x}}.md`, or `.claude/commands/sc/{{x}}.md` in a dev checkout). The command has already checked the arguments and stopped on a bad line; this skill starts at wave 0.

`<skill base>` below is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-{{x}}-protocol/` when installed; the project `.claude/skills/sc-{{x}}-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.

The `allowed-tools` list above pre-approves tools; it forbids nothing and is not a safety boundary. The rules below are what keep a run safe.

{{fill: two to four sentences: what the skill does, its waves in one line, and the result it ends with}}

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/{{fill: ref file name}}.md` | {{fill: wave N only: what the session reads it for; one row per file of the folder}} |
| `templates/{{fill: output template name}}.md` | {{fill: wave N: the stub of the file that wave writes; delete this row when no wave writes a file}} |

Every output file starts as a copy of its template (stub first) and is filled in place.

## Waves

Run the waves in order. A wave starts only after the wave before it reached its "Ends when" state.

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Preflight | none | none | none | the arguments the command passed are read, {{fill: the skill's own checks, for example the checkout, the branch and the tools it needs}} pass, and nothing was written |
| {{fill: wave number, from 1, one row per wave}} | {{fill: wave name}} | {{fill: `refs/<file>.md`, or none}} | {{fill: the commands or scripts it runs, or none}} | {{fill: `templates/<file>.md` when the wave writes a file, else none}} | {{fill: the proof that the wave finished, naming the file or value that shows it}} |

Each ref is read only when the session reaches that wave.

## Nesting

{{fill: keep this section only when a wave calls another /sc: command; otherwise delete it, heading included}}

| Callee | Wave | Exact call | On failure |
|---|---|---|---|
| {{fill: `/sc:<callee>`}} | {{fill: wave number}} | {{fill: the exact call, every flag written out}} | {{fill: stop with which code, or go on with which warning}} |

Each callee is called the way its own file says, with one spelling per callee in the whole skill.

## Result

Print the result block last, also after a stop. It is the only summary: there is no second one. A usage stop of the command prints only the usage block and no result block.

```yaml
{{x}}:
  status: complete | partial | stopped
  stop: <code of the error table, or null>
  {{fill: one key per line for each value the run reports, with its allowed values}}
  warnings: [<W- code: one plain sentence>]
```

`stopped` means a code of the error table fired; the stop names the wave, the code and, in one plain sentence, what to fix before a rerun. {{fill: what complete and partial mean for this skill}}

## Error handling

Codes are `E-{{X}}-<NAME>` stops and `W-{{X}}-<NAME>` warnings; each code appears only in this table and where it is used. Every stop prints its code and one plain sentence, then the result block with `status: stopped`.

| Code | When | What the session does |
|---|---|---|
| `E-{{X}}-{{fill: NAME}}` | {{fill: the wave and the condition}} | {{fill: stop before or after which write, and what the person fixes before a rerun}} |
| `W-{{X}}-{{fill: NAME}}` | {{fill: the wave and the condition}} | {{fill: the warning sentence in the result; the run goes on}} |

## Will Do

- Run the waves in order and read each wave's ref only when the session reaches that wave.
- Write each output file as a copy of its template first, then fill it in place.
- Print the result block last, also after a stop.
- {{fill: what the skill does, one line per action; the command's Will line names the same actions}}

## Will Not Do

- Write a file that its spec does not name; the files its waves write are named in `## Waves`.
- Stage a `.claude/` path other than `.claude/settings.json`, or stage an ignored path with the force option.
- Run a `gh` command that does not name its repository.
- Print or write a secret.
- Put a change code, a requirement id or a line-number pointer into another skill in shipped text.
- Tell an agent to read another skill, command or agent through a source-tree path; name its installed path and its project `.claude/` twin instead.
- Type a branch name in installed text; name the branch role instead, read from `.github/branch-roles.conf`.
- {{fill: what the skill never does, one line per limit; the command's Will Not line names the same limits}}

## Changing this skill

1. Edit the section that owns the rule, in place. Never append a patch section, a second copy of a list or a lettered step such as 4b; renumber instead.
2. A file added or removed: update `## Files of this skill` and the wave row that names it.
3. A wave added: record what it does, its dependencies and its completion check. Include references, templates, scripts or other components as needed, and test the resulting behaviour.
4. A code added: add its row to `## Error handling` and use it where its wave stops.
5. A flag added: update Usage, Options and `argument-hint` together, and add a STOP rule when it takes a value.
6. A line that spells out a git or `gh` write needs a row in the write-verb classification of the worker-contract test; reword it instead where possible.
7. Run the skill's test file (named after the skill, in the repository's skill tests), which runs the shared skill checks, then `make sync-dev` and `make verify-sync`.
