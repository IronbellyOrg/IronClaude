# Round 2 rebuttal: advocate for Variant 2 (persona qa)

"Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md` and "source" is `source.md`, both in the package folder. "Blocking" means the plan cannot pass until the text is fixed. Nothing was run; every statement about behaviour comes from reading code and text.

## Response to criticisms

1. **"It missed the test that cannot fail."** Conceded. The Variant 2 card praised "both installer entry points for dangling links" (card line 10), and that is the test that already passes on today's code. It checked that the tests are listed, not that they can fail.
2. **"It did not examine the replace steps."** Conceded, and it costs more than Round 1 allowed: the replace steps hold a way to lose an installed skill (next section).
3. **"Its third finding is partly aimed at the wrong file."** Partly conceded. The card's suggested fix ("add the missing coverage row") points at the review's own working table, which has no row for source lines 127-129. The card's other sentence, "neither schedules that check nor cites prior completion", is about the plan and is true. It matters little: plan line 23 already carries the outcome of the check, so it stays a Note.
4. **"Its second finding is over-graded."** Conceded in Round 1 and unchanged. The evidence is produced by named files (plan lines 53, 69, 98, 117); only where to post it is unnamed. Medium.

## The interrupt path

**I agree it is blocking (Safety). I tried to refute it and could not. My side's Round 1 grade of Medium was wrong.** Round 1 said "the text does not order data loss" because line 90 keeps the folder when the put-back failed. That only covers a put-back that was tried.

**The path.** A rename moves a folder to a new name. A `finally` block is Python code that runs on every exit, including Ctrl-C.

- Plan line 88 moves the installed skill to `<temp>/old`, then moves the new copy into place.
- Line 89 orders a put-back only if "that second rename" fails.
- Line 90 says delete the temporary folder, except "when the put-back itself failed".
- Ctrl-C during or just after the first rename: the second rename never ran, so no put-back is ordered, so none failed, so line 90 says delete. `<temp>/old` is the only copy.

**Refutations tried.**

1. *"Delete at the end" means normal completion only.* This is the best one. A builder who writes the steps in a straight line, with no `finally`, loses nothing: the interrupt skips the delete and the old copy stays in `.install-*`. But line 89 raises the interrupt again and line 90 still wants the folder deleted, so the text invites cleanup that runs on an interrupt exit. A `finally` is the ordinary way to write that, and the function the plan cites as its pattern does exactly that (`install_codegraph.py:310` creates the folder, `:356-357` removes it in a `finally`). The text allows both the safe and the unsafe build.
2. *A test would catch the unsafe build.* No. `KeyboardInterrupt` appears once in the plan (line 89) and in no test. The swap tests (plan lines 41-42, source lines 107-108) only say the rename "raises". The unsafe build passes every test and acceptance check.
3. *The interrupt cannot land there.* Python raises Ctrl-C between its own steps, after the system call in progress returns, so the rename is done and the exception arrives before the second one. I infer this from how Python handles signals; nobody observed it.
4. *It is too rare to matter.* The blocking rule says Safety is never downgraded because an event is rare.

**Is the plan text alone at fault?** The text is at fault by omission; it does not order the loss. It ties "keep the folder" to one event (the put-back failed) instead of the state that matters (the folder holds the only copy), and nothing downstream catches a build that gets this wrong. That contradicts the plan's own goal, "a failed reinstall leaves the old skill in place" (line 15). The source has the same gap (lines 55-56), so the plan copied it faithfully. The accepted limit in the source (line 8, a killed process) leaves the old copy on disk; it does not accept deleting it.

**Fix.** The Variant 1 sentence works. In plain form: "Treat an interrupt at either rename the same way: put `<temp>/old` back if it exists and the target does not. Delete the temporary folder only when `<temp>/old` does not exist or the target does; otherwise keep it and print `The previous copy is at <temp>/old` before raising the interrupt again." It says "print" because a function that raises returns no message.

**Cleanup failing after a good swap** stays Medium: the new copy is already in place.

## The merge finding

**Agree that the merge line must be addressed to whoever commits. Disagree that the changelog half is already met. It is half met.**

Source line 124 asks for two things: "as the last commit" and "after taking in the newest development branch".

- *Last:* Task 5 depends on Task 4 (plan line 126), so the entry is written last. Writing order is not commit order. The plan's builder, `/sc:implement`, makes no commit unless a person types `--commit-tasks` (`commit-step.md:117`), and someone committing by hand can easily put the entry in the same commit as the code.
- *After taking in the newest branch:* not met at all. The word "merge" does not appear in the plan. Source line 146 repeats this condition because every deliverable edits `CHANGELOG.md`.

On who does it: the builder must not have the branch tip move while a task is open (`commit-step.md:124`). So the line should read like this: "Whoever commits this work merges `origin/integration` before each commit, never while a task is open. The changelog entry is its own last commit, made after that merge."

The finding stays blocking (Missing): the source orders a step and the plan has nothing for it.

## Updated assessment

| Point | Verdict | Changed since Round 1 | Reason |
|---|---|---|---|
| S-001 (is there a verdict line) | Variant 2 | No | It states FAIL, though its reasons miss both the code-safety and the test defect. |
| S-002 (off-format content) | Variant 2 | No | Presentation only. |
| C-001 (the replace steps) | Variant 1 | Yes | Only it looked. Neither card found the interrupt at the first rename, and my "both cases are Medium" no longer covers the whole area. |
| C-002 (how coverage was checked) | Variant 1 overall | No | Tracing tests on unfixed code found the broken check; the row-by-row source pass is a useful second method. |
| C-003 (delivery rules) | Variant 2 | No | It raised all of the dropped rules (source lines 120-125). |
| X-001 (is the missing merge rule blocking) | Variant 2: blocking (Missing) | No | The merge is absent, and with it the "after the newest branch" half of the changelog rule. |
| X-002 (are the twelve tests adequate) | Variant 1 | No | The dangling-link test passes before the fix. |
| A-001 (delivery rules must be in the plan) | Qualify | Yes | Yes for rules that change what gets committed, addressed to whoever commits. |
| U-001 ("link" check cannot fail) | Real, blocking (Decision) | No | Plan line 53 demands a failure that the check at line 44 cannot produce. |
| U-002 (where the target folder sits) | Real, Medium | No | A bad layout passes early; the saved failing log would show it. |
| U-003 (interrupt and put-back) | Real, **blocking (Safety)** for the first-rename path | Yes | Line 90 permits deleting the only copy. The "raise or report" conflict on its own stays Medium. |
| U-004 (delete fails after a good swap) | Real, Medium | No | Possible crash and leftover folder; the new skill is installed. |
| U-005 (by-hand runs set only `HOME`) | Real, Note | No | No effect on what the command does. |
| U-006 (posting the evidence) | Real, Medium | No | The logs are produced; only the destination is unnamed. |
| U-007 (check of issue 1787, the task that owns the fallback lines) | Real, Note | No | Plan line 23 keeps those lines, and source line 152 says this work is correct either way. |

## New evidence

1. **The interrupt gap comes from the source** (source lines 54-56). The fix is stricter than the source and agrees with its goal (source line 12), so it should be recorded as a tightening, not as the plan departing from its source.
2. **No test covers line 89's interrupt rule.** I confirm the Variant 1 point. A required behaviour with no check is Medium on its own. The blocking fix should add it: one case raising `KeyboardInterrupt` from the first rename and one from the second.
3. **Fresh install with a failed swap.** Confirmed as a gap: line 88 moves an old copy only "if an installed folder exists", but line 89 orders the put-back without that condition. Followed literally, it reports a previous copy that never existed. Medium, since most builders would add the condition and no data is lost. The "if it exists" wording in the fix above covers it.
