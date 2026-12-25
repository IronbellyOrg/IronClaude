# Round 2 rebuttal: advocate for Variant 1

"Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md` and "source" is `source.md`, both in the package folder. "Blocking" means the plan cannot pass until the text is fixed. Nothing was run; every statement about behaviour comes from reading code and text.

## Response to criticisms

1. **"The merge and changelog finding (F5) is graded too low."** Conceded, as in Round 1. The stress test below narrows what is actually missing.
2. **"No verdict line, plus a status table and a blocked-message note on the card."** Conceded. Presentation only.
3. **"The by-hand command finding (F6) has no consequence."** Conceded. `install_skill.py` (the single-skill installer) reads no environment setting, the command at `main.py:487-511` reads none either, and its default target follows `HOME`. It is a Note.
4. **"The cleanup finding (F4) leaves out that the copied pattern ignores cleanup errors."** Partly conceded. `install_codegraph.py:357` does use `ignore_errors=True`, so an executor who copies that line avoids the crash. But the plan cites only lines 310 and 350 (plan line 84), and the same function deletes without that flag at line 349, so the plan does not settle it. Medium stands. The same pattern also cuts the other way: line 356 is a `finally` (code that runs on every exit, including Ctrl-C), and a `finally` cleanup is what opens the deletion path in the stress test below.

**The correction to point X-002.** Accepted. The linked-skill test does fail on today's code: `install_skill.py:47-48` deletes through the link, that raises, and the `try` only starts at line 52. Only the dangling-link test (a link that points at nothing) passes early. The card's finding line said only that; its audit text and the diff analysis read wider.

## Stress test of the Round 1 agreement

### (a) Missing "merge before each commit" and "changelog last": is it really blocking?

**Strongest case against.**

- The changelog-last half is already met. The changelog is Task 5, which depends on Task 4 and is the last task (plan lines 124-126).
- The plan's executor, `/sc:implement`, commits only when a person types `--commit-tasks` (its `SKILL.md:63`). Its commit procedure has no merge step, and it expects the branch tip to stay at the task's starting commit while the task is open (`refs/commit-step.md:124`). A bare "merge before each commit" constraint could make the executor do something its protocol does not provide for.
- The reason source line 123 gives names two files this plan does not edit (plan line 19).
- All eleven sub-issue files under `.dev/issues/1766/sub-issues/` carry the same two rules, so they are series boilerplate, not something specific to this work.
- No test or acceptance check changes if the sentence is added.

**Check.** A search of the plan finds no occurrence of "merge". Source line 123 is a direct order under the source's "Safety rules for this work". The shared-file reason still holds for `CHANGELOG.md`, which every deliverable edits and which may be edited in parallel (source lines 131-146). A rule repeated across eleven pieces of work that share a file is not empty. The plan already states other commit-time rules (lines 25-26), so it cannot be read as leaving commits wholly to someone else.

**Result: the agreement survives, narrowed.** The missing thing is the merge, not the changelog order. The fix must be addressed to whoever commits, for example: "Whoever commits this work merges `origin/integration` first, between tasks and never while a task is open; the changelog is the last commit."

### (b) Interrupt plus failed put-back, and cleanup failure: are they only Medium?

**Direct answer: yes, there is a path in which the only copy of the installed skill is deleted, and there are paths in which it is left unnamed.** The plan's text permits them; it does not force the deletion.

The relevant text:

- Line 88: rename the installed folder to `<temp>/old`, then rename `<temp>/new` to the target.
- Line 89: if **that second rename** fails, including by `KeyboardInterrupt` (Ctrl-C), rename `old` back; raise the interrupt again.
- Line 90: "Delete the temporary folder at the end. Exception: when **the put-back itself failed**, keep it".

**Deletion path.** To delete the temporary folder after a re-raised interrupt (lines 89 and 90 together), the natural code is a `finally` with a "put-back failed" flag, which is also the shape of the referenced function (`install_codegraph.py:356-357`). Press Ctrl-C while the **first** rename is running. Python raises the interrupt after the rename has completed (I infer this from how Python delivers signals; not observed). The installed skill is now at `<temp>/old`. The failing step is not "that second rename", so line 89 orders no put-back. No put-back failed, so line 90's exception does not apply. "Delete the temporary folder at the end" then removes both `old` and `new`. The target is missing and no copy exists. The same happens for an interrupt between the two renames, and for a second Ctrl-C during the put-back if the flag is set only for ordinary errors.

**Unnamed paths.** If the put-back fails during an interrupt, line 89 says raise and line 90 says return a message naming `old`. Obeying line 89 keeps the folder but names it nowhere. If the cleanup is not in a `finally`, the first-rename interrupt leaves `old` in an `.install-*` folder with no message.

**Why this beats my side's Round 1 grade.** Round 1 said "the keep-the-old-copy rule at line 90 still protects the data". That was wrong: the rule is tied to one event (the put-back failed), not to the state that matters (the temporary folder holds the only copy). The result contradicts the plan's own goal, "a failed reinstall leaves the old skill in place" (line 15). It is also worse than the accepted limit for a killed process, where the old copy at least stays on disk (source line 8).

**The best case for keeping Medium.** The timing window is a few instructions wide. A successful `--force` discards the old copy anyway (source line 151). Today's code is worse, since any interrupt during its copy leaves no skill. The plan repeats the source's wording (source lines 55-56). All four are true. None removes the path, and the data-loss rule I am grading under has no exception for rare events that I can point to.

**Result.**

- **Interrupt gap: the agreement does not survive.** I now grade it **blocking (Safety)**. A judge who reads "would lose" as "every faithful implementation loses data" would keep it Medium.
- **One-sentence fix:** "Protect both renames, not only the second, and delete the temporary folder only when `<temp>/old` does not exist or the target exists; otherwise keep it and name `<temp>/old`, including before an interrupt is raised again."
- **Cleanup failure after a good swap: Medium survives.** The new copy is already in place, so nothing that is the only copy of the skill is at risk. The worst outcome is a crash message from `update` (`main.py:413` has no guard) and a leftover `.install-*` folder that is not counted as a skill.

## Updated assessment

| Point | Verdict | Changed since Round 1 | Reason |
|---|---|---|---|
| S-001 (verdict line) | Variant 2 | No | A stated verdict with its reason is easier to act on. |
| S-002 (off-format content) | Variant 2 | No | The status table and blocked-message note add nothing to a review card. |
| C-001 (replace steps) | Variant 1 | Yes | Still the only card that looked, but it also missed the worse path (interrupt at the first rename). |
| C-002 (coverage method) | Variant 1 | No | Tracing what tests do on unfixed code found the broken check. Variant 2's row-by-row pass is a useful second method. |
| C-003 (delivery rules) | Variant 2 | No | It raised all of the source's delivery rules (source lines 120-125). |
| X-001 (merge rule blocking?) | Variant 2: blocking | No | Grade unchanged; the missing part is narrowed to the merge. |
| X-002 (tests adequate?) | Variant 1 | No | The dangling-link test passes before the fix. The linked-skill test fails for a different reason. |
| A-001 (delivery rules must be in the plan) | Qualify | Yes | Yes for rules that change what gets committed, but the line must address whoever commits, not the executor in the middle of a task. |
| U-001 ("link" check cannot fail) | Real, blocking (Decision) | No | Plan line 53 demands a failure that the assertion at line 44 cannot produce. |
| U-002 (target folder placement) | Real, Medium | No | A bad layout passes early; the saved failing log would show it. |
| U-003 (interrupt and put-back) | Real, **blocking (Safety)** | Yes | The cleanup rule at line 90 is tied to the wrong condition and permits deleting the only copy. The raise-or-report conflict alone would stay Medium. |
| U-004 (cleanup fails after good swap) | Real, Medium | No | Possible crash and leftover folder; the new skill is installed. |
| U-005 (by-hand commands set only `HOME`) | Real, Note | No | No effect on what the command does. |
| U-006 (publishing the evidence) | Real, Medium | No | The logs are produced (plan lines 53, 69, 98, 117); only where to post them is unnamed. Unlike the merge, this does not change what gets committed. |
| U-007 (no check of issue 1787, the task that owns the fallback lines) | Real, Note | No | Plan line 23 keeps those lines, and source line 152 says this work is correct either way. |

## New evidence

1. **Interrupt at or just after the first rename** (plan lines 88-90). Covered in the stress test; neither card nor either Round 1 statement raised it.
2. **No check exercises Ctrl-C.** The swap test only "makes the rename of the new copy into place raise" (plan line 42, source line 107), with no interrupt named, so an implementation that ignores line 89's interrupt clause still passes every test and acceptance check. Medium. Making one case of that test raise `KeyboardInterrupt`, and one raise it from the first rename, would close this and test item 1.
3. **Fresh install with a failed swap** (plan lines 88-90). Line 88 moves an old copy only "if an installed folder exists", but line 89 orders the put-back without that condition. Followed literally, the put-back of a folder that was never made fails, and line 90 then keeps the temporary folder and reports "The previous copy is at `<temp>/old`" for a path that does not exist. Medium. The fix sentence above covers the cleanup; the put-back also needs "when an old copy was moved".
