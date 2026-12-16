# Reader report: docs/user-guide/commands.md
Status: complete
## Findings
none
## Checked
Read: docs/user-guide/commands.md lines 1-20 and 455-515 (line 11 and the whole `/sc:iteration-plan` section: Status, When to use, What it does, Syntax, the usage-stop paragraph, Options table, Examples, Output, Related); src/superclaude/commands/iteration-plan.md in full (Usage, Options table, Examples, Outputs, STOP rules); src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md (Inputs, Rules, Waves, waits, Return contract).

Code and data compared, with what held:
- scripts/lib/config.py:20 default team file `~/.config/superclaude/iteration-plan.json`; config.py:47-49 and :227-229 a `<...>` placeholder is refused, and templates/team.example.json:6 holds one, so the example is refused as it stands.
- scripts/lib/intake.py:204-222 and :199 (iterations sorted by start): the default is the first iteration starting after today, a title is matched exactly, and both failures give E-ITER-NO-ITERATION (exit 2).
- scripts/lib/brief.py:449, :455-520: the approval line is `approved ap-<run id>-plan-<plan code>`, then `without <kind>[,<kind>]`, `no-publish`, `accept-findings <target>:<ledger id>[,...]`, in that order.
- scripts/lib/qa.py:27 and :120-140: review cap of 3 rounds.
- scripts/iterplan.py:2499-2551 and :2551 `register("status", ..., needs_run=False)`; main at :395-405: `status` takes no run lock. closeout.py:260 `outcome_of`: partial when unfinished items exist; data/vocabulary.json:299 `unbuilt_waves` = 8 and 12, so a run ends `partial`. closeout.py:321 and SKILL.md: nine keys; a wait prints no block.
- scripts/iterplan.py:826-840 and state.py:195-201: `--take-over` moves the lock of a run that has one; state.py:179-192 refuses a stopped run; data/error-codes.json E-ITER-CONFIG-INVALID lists the keys an amend cannot change.
- data/qa-reads.json: the links review reads live GitHub; the plan review reads live too. snapshot.py:69: open issues are read; cards.py/refs/cards.md: one card per open in-scope issue. readycheck.py:1-15: `ready-check` repeats the watcher's checks per approved story. apply.py:324: rows one story after another, written once and read back. cards.py:95-105: closeout "remaining" note is carried over.
- iterplan-worker agent tools (Read, Grep, Glob, Edit) match "can only read and fill one stub file".
- Line 11 (command count and the five added commands) names `/sc:iteration-plan` and the command file exists; the counts and the tag history are not decided by the driver or data, so not checked.
- Flags in the guide's Syntax, Options and Examples match the command file's Usage, Options and Examples one for one, including defaults, the start-form-only flags, the `--resume` refusals, the `--refresh` "not built" note and the usage-stop list.
## Counts
blocking=0 medium=0 note=0
