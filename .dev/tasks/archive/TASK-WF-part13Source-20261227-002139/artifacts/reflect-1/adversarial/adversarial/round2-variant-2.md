# Round 2 rebuttal: advocate for variant 2 (reviewer card, qa persona)

Short names: PLAN = the part 13 plan file in the task folder; SOURCE = `source.md` beside it; INSTALLER = `src/superclaude/cli/install_user_setup.py`; TESTS = `tests/cli/test_install_user_setup.py`; GUIDE = `docs/getting-started/installation.md`; DEFAULTS = `src/superclaude/cli/user_settings_defaults.json`; V1/V2 = the two original cards. All checks were made by reading and searching; nothing was run.

## Response to criticisms

1. **"The card says the guide changes were checked and misses the clause at GUIDE:486." Accepted.** PLAN:111 orders the "does not touch" sentences kept, and GUIDE:484-487 is one of them.
2. **"Its one finding is not a defect of the plan." Accepted.** Adding rows to the review's own requirement table changes no plan text, task or check.
3. **"Half of it is already met." Accepted.** The session's git snapshot shows part 10 merged. I ran no git command.
4. **"MAJOR / Medium is the wrong label." Accepted.** It is a Note.
5. **"'Meaningful checks' cites no plan, test or code line." Accepted for the card as written.** I have now traced the predicted test failures, and they hold (see New evidence). The one check I would not pass as worded is PLAN:119.
6. **One criticism of mine was wrong.** My Round 1 said V1's catalog-description finding gives no reason for leaving the line. It does: "Only line 41 may change" (V1:15). Withdrawn. The catalog rewrite cost is an extra reason, not a missing one.

## Updated assessment of variant 1

- Variant 1 is still the better card. Its solid find is the guide clause "which the pinned copy goes on using" (GUIDE:486).
- The other half of that finding (the "Run it only after" sentence) is weak, as its advocate now says. The card's "so both mislead" (V1:14) goes too far for a sentence PLAN:111 never orders kept.
- Its advocate's Round 2 is wrong in two places:
  - It says SOURCE:40 "already requires the change". SOURCE:40 is headed "Fact found by the worker in the code", not the coordinator's words, and their own Round 1 said exactly that (round1-variant-1.md:69). The requirement really follows from the coordinator's point 3 (SOURCE:35: true stays true and is installed at the pin), which cannot be met without the change.
  - Its replacement guide wording fails for one settings state (see N-4).

## Final positions

| Point | Better variant | Grade | Reason |
|---|---|---|---|
| S-001 (card layout) | Variant 1, narrowly | Note | More exact on what was and was not checked; variant 2 has the clearer PASS word. |
| C-001 (guide removal paragraph) | Variant 1 | Medium | PLAN:111 keeps a clause that assumes a pinned copy (GUIDE:486). Not Blocking: no decision, command or check in PLAN:117-121 changes, and SOURCE:22 ("says nothing false about it") is about what an install does and says, not the guide. |
| C-002 (catalog says "installs by default", DEFAULTS:58) | Variant 1 | Note | True, but SOURCE:33 allows only line 41 to change. Tell the approver. |
| C-003 (two rows missing from the review table) | Variant 1, by not raising it | Note | True, but a gap in the review record, not in the plan. |
| X-001 (what deserves Medium) | Variant 1 | C-001 Medium, C-003 Note | Only C-001 is a defect of substance in the plan. |
| A-001 (the new install list harms no other plugin or opt-out) | Variant 1 | Note (holds, no defect) | PLAN:55 keeps only `is True` and skips ids already listed; Ponytail and TypeSafe are defaults already (DEFAULTS:42-43). |
| A-002 (uninstall, then key `false` or deleted, removes for good) | Variant 1, it says the command was not verified | Note | The installer half holds (INSTALLER:262-277, PLAN:55). What a bare `claude plugin uninstall` does stays unverified. |

## New points N-1 to N-4

**N-1, this plugin moves to the end of the install list: no finding.**
- The fact holds: today it sits before Ponytail and TypeSafe (DEFAULTS:41-43); under PLAN:55 it is appended after them, so it is cut first of the three when the shared 30 seconds run out (INSTALLER:47, 558-562).
- No existing test breaks. Every exact command list concerns one plugin (TESTS:856-859, 891-894, 1005-1008, 1042-1045, 1104, 1160-1163, 1222). The only cross-command order checks are "add the marketplace before install" (TESTS:787, 791, 802). No test reads the joined success line (no match for `Plugins: installed` under `tests/`).
- No line of SOURCE or PLAN requires an order. The other side's answer holds.

**N-2, no starting case with both ids `true` in PLAN:46: Note.**
- The merge only walks ids in the defaults (INSTALLER:262-277). After line 41 is deleted neither id is there, so no separate code path exists for this state.
- The install step for it is tested (TESTS:917-927 and 955-961). Adding the case is cheap. The other side's answer and correction hold.

**N-3, PLAN:140 records an answer that no task waits for: Note.**
- The change is forced by SOURCE:35, so it is not the builder's free choice; SOURCE:34 ("No new mechanism") is why it is still put to the coordinator (PLAN:23).
- Commit and push wait for the coordinator (PLAN:30), so a "no" can still be reversed.
- The other side's fallback, writing "no answer yet", would not meet PLAN:140 as worded ("with the coordinator's answer to it"). A checker would have to fail that clause. In practice the answer should arrive with the go to build; I cannot verify that it has.

**N-4, the proposed replacement wording for PLAN:111: Note (not a plan defect; fix one phrase before using it).**
- Dropping "which the pinned copy goes on using" is correct and the sentence still reads.
- The new last sentence is wrong for one state. It says: if the pinned copy is switched on and you want to keep it, wait for the printed line. The line prints only when BOTH ids are `true` (INSTALLER:492-497). With the old id `false` and the new one `true` (a listed case, PLAN:46 and TESTS:368), it never prints, so that user is told to wait for ever.
- Correct wording: "If both copies are switched on and you want to keep the pinned one, run it only after the installer has printed that line."
- Today's guide sentence (GUIDE:488-490) has the same limit, so this is not made worse, only not fixed.
- It changes no decision of the source: the removal commands stay (SOURCE:15, 36).

## New evidence

**One small defect neither card found: PLAN:119 gives the wrong counting rule (Note).**
- It says to count "top-level keys without the catalog". DEFAULTS has 14 such keys: 10 single values and the 4 groups `env`, `modelSettings`, `enabledPlugins`, `extraKnownMarketplaces`.
- Followed literally, the sum is 14 + 3 + 5 + 8 + 1 = 31, but PLAN:113 requires 27. The right rule is "top-level keys without the catalog and the four groups" (10).
- The numbers 27 and 8 are correct, and the loose phrase is copied from GUIDE:666, so a builder will most likely read it right. Wording, not a wrong target.

**Predicted failing tests, traced against the code (not run): all hold.**
- Before the default is deleted: the six tests named at PLAN:59 fail, each on the old default. For the Ponytail opt-out test, without TESTS:341 the plugin stays on, so the catalog folder is written and TESTS:354 fails.
- After the deletion, before the list change: the list at INSTALLER:460 no longer holds the plugin, so the new switched-on test runs no command, TESTS:891 gets an empty list, and TESTS:944 sees the advice (INSTALLER:492-497) because `stale` is empty.
- The new switched-on test passes before the deletion, as PLAN:59 says.

**Other checks that looked doubtful and are fine.**
- "The diff of this task" (PLAN:99, 121) is checkable without commits: the build skill diffs each task against its own starting snapshot (`~/.claude/skills/sc-implement-protocol/SKILL.md:146`).
- The minimum kept list (PLAN:88-90) leaves out the changed assertion in `test_plugins_install_missing_enabled_defaults`, but PLAN:97 requires every hit to be covered, so it cannot slip through.
- The closing test run omits `tests/cli/test_settings_write_safety.py`; a search of it finds no plugin list, plugin name or added-entry count.
- The changelog lines PLAN:132 names are where it says (CHANGELOG.md:42-48).

Not checked: no test, linter, installer or git command was run, and no outside documentation was read.
