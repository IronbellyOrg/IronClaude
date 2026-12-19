sha256 of the file the reader was given: 59ff79c896f5e85bcca2b4e69fad63ae715c837df6d91df0895fbdd5a5cd9e1d
reader prompt: ./artifacts/reader-prompts/guide-read-7.md

| Status | Result |
|---|---|
| DONE | I read the `/sc:iteration-plan` section of `docs/user-guide/commands.md` (lines 463-509) against the code, and sent the full report to team-lead. |
| NEXT | None. |

**WHAT:** I found no sentence in the section that states something the code contradicts (A), and none that leaves out a condition the code enforces (O). I found 3 wording-only notes (N).

The three notes, each backed by a code citation in the message to team-lead:
- **Refresh recording:** Line 469 says waves 8 and 12 "and the refresh" are recorded as "wave <n> not built in this version". Only waves 8 and 12 get that record line. The refresh is only refused.
- **Permission bits:** Line 491 says `--status` takes the group and other permission bits off "the folder". The code does it for the whole run folder and every file in it, and every verb that opens a run does it.
- **Config baseline:** Line 487 says `--amend-config` moves the baseline of the team file. That holds only when the amend changes at least one key, which the `--amend-config` row at line 489 says correctly.

I read the driver and library files you listed in full or in the parts the text names. I did not read `gh.py`, `tables.py`, `keys.py` or most of `render.py` directly. I read `rulings.py` only at lines 100-180. I did not read the `iterplan-worker` agent file or its guard hook.

- **Not checkable:** The usage-block rules and the "Start form only" and "Needs `--resume`" wording have no driver code behind them. The `v6.1.0` tag claim is also not checkable.
- **Not verified:** The "can only read and fill one stub file" phrase rests on the tool list in `workers.py`, not on the agent file.

**RECOMMENDED ACTION:** Treat this section as matching the code. The three notes change nothing a reader would act on, so edit them only if you want the wording exact.
