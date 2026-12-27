# Round 2 rebuttal: advocate for variant 1 (reviewer card, analyzer persona)

Paths: PLAN = `TASK-WF-part13Source-20261227-002139.md` in the task folder; SOURCE = `source.md` beside it; INSTALLER = `src/superclaude/cli/install_user_setup.py`; TESTS = `tests/cli/test_install_user_setup.py`; GUIDE = `docs/getting-started/installation.md`; V1 = `variant-1-original.md`. All checks by reading and searching; nothing was run.

## Response to criticisms

**1. "The 'Run it only after' half of the first finding (F1) is overstated." Accepted.**
- PLAN:111 says "Rewrite the paragraph" and then lists what survives. The sentence at GUIDE:488-490 is not on that list.
- "Is silent on" (V1:14) is accurate. "So both mislead" is not, because silence orders nothing kept.
- What is left is small. The builder may keep the sentence, which reads wrongly for a user with only the unpinned copy, or drop it, which loses the order warning for a user with both. The second harm is short-lived: a pinned id set to `true` is installed by the next run (PLAN:55, INSTALLER:545-549).
- The Medium grade rests on GUIDE:486 alone.

**2. "The second finding (F2) does not say why leaving the line is reasonable." Partly accepted.**
- It does give one reason: "Only line 41 may change", with a citation to SOURCE:33 (V1:15).
- It misses the second reason, and the other side is right about it. An edit to the catalog makes the installer rewrite the catalog file on a machine with a catalog plugin on, and run a marketplace update where the marketplace is registered (INSTALLER:420-424, 509-513, 529-531).
- The grade stays Note.

**Correction to my own side's Round 1.** It said the "both ids `true`" case is covered at TESTS:917. That test runs the install step only, not the settings merge. See N-2.

## Updated assessment of variant 2

- Its verdict (no blocker) is right, and I have found nothing that overturns it.
- Its one finding (the review's own coverage table lacks two rows) is true and is a Note. The other side now says the same. It changes no plan text.
- The card missed the guide clause and the catalog description line. Its advocate concedes the first and accepts the second as a Note.
- Its advocate added useful material that the card does not hold: the catalog rewrite cost, the change of list order (N-1) and the missing "both `true`" start value (N-2). That credits the debate, not the card.
- Variant 1 remains the better card.

## Final positions

| Point | Better variant | Grade | Reason |
|---|---|---|---|
| S-001 (card layout) | Variant 1, narrowly | Note | Says more exactly what was and was not checked; variant 2 has the clearer PASS word. |
| C-001 (guide removal paragraph) | Variant 1 | Medium | PLAN:111 orders a clause kept (GUIDE:486) that assumes a pinned copy. No named decision, acceptance check or command changes. |
| C-002 (catalog says "installs by default") | Variant 1 | Note | True and visible, but SOURCE:33 allows only line 41 of that file to change. |
| C-003 (two rows missing from the review table) | Variant 2 on the fact | Note | True, but not a defect of the plan. |
| X-001 (what deserves Medium) | Variant 1 | C-001 Medium, C-003 Note | Only C-001 is a defect of substance in the plan. |
| A-001 (new work list harms no other plugin or opt-out) | Variant 1: it at least states no extra install today | No finding | PLAN:55 keeps only `is True` and skips listed ids; see N-1 for order. |
| A-002 (uninstall plus `false` or deleted key removes for good) | Variant 1: it says the command was not verified | Note | The installer half holds (INSTALLER:262-277, PLAN:55). The `claude` command itself stays unverified. |

## New points N-1 to N-4

**N-1: the new list order (this plugin moves to the end). No finding.**
- The fact holds: PLAN:55 appends catalog ids, so a hand-switched copy now installs after Ponytail and TypeSafe and is the first of the three cut when the shared time budget runs out (INSTALLER:47, 558-562).
- No existing test breaks. The order checks across commands are "marketplace add before install" (TESTS:787, 791, 802; the plan removes 802). The exact command lists (TESTS:856, 891, 1104, 1160, 1222) each concern one plugin's commands. A search for `Plugins: installed` in TESTS finds no check of the joined success line (INSTALLER:593).
- No requirement in SOURCE or PLAN states an order. The effect favours the plugins that are still defaults, and a cut plugin is reported by name and retried.

**N-2: no start value with both ids `true` in PLAN:46. Note.**
- The state is real: it is what the part 03 default produced for a user with the unpinned copy (GUIDE:470-472, TESTS:366).
- It runs no separate code path. The merge only walks ids in the defaults (INSTALLER:262-277), and after line 41 is deleted neither id is there. TESTS:917-927 covers the install step for this state and checks that no command names the old id.
- Adding `{old: True, new: True}` to the list is a cheap completeness fix.

**N-3: the plan records the coordinator's answer but nothing waits for it. Note.**
- SOURCE:40 already requires the change: "the work list must also hold every id of the shipped catalog that the user's settings switch on". The builder is not choosing it.
- PLAN:23 says the change is "named to the coordinator with this plan", so it reaches the coordinator before anyone runs the plan. I did not verify that it was sent.
- PLAN:30 bars commit and push without the coordinator's word, so a "no" is still reversible.
- Leftover wrinkle: if no answer exists when PLAN:140 is written, the builder should write "no answer yet", not supply one.

**N-4: replacement wording for PLAN:111.** Add after "what it removes and what it does not touch":

> In those sentences leave out the words "which the pinned copy goes on using" (guide line 486). Write the last sentence (guide lines 488 to 490) as: "If the pinned copy is also switched on and you want to keep it, run the command only after the installer has printed that line, so that the pinned copy is in place first; otherwise you can run it at any time."

The builder keeps that last sentence after the sentence about the printed advice line, so "that line" still has something to point to. No decision, check or command changes.

## New evidence

- **C-001 reaches the paragraph's main reader, not an edge case.** A case-tolerant search of `CHANGELOG.md` finds Understand-Anything only at lines 42-46, under `[Unreleased]`. So the pinned default is in no released section, and a user coming from a release has no pinned copy from the installer. Users who ran an unreleased build with part 03 can have both.
- The disputed clause would also sit in the same paragraph where PLAN:111 says the installer "no longer adds the pinned copy beside it".
- **A-002:** I found no repository evidence for which scope a bare `claude plugin uninstall` acts on. GUIDE:439 passes `--scope local`; GUIDE:624 names the command with no scope and says nothing about which level it acts on. The command was not run.

Not checked: no test, linter, installer or git command was run. That part 10 is merged comes from the session-start git snapshot, not from a command of mine.
