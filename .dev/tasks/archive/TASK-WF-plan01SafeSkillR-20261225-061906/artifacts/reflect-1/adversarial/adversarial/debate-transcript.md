# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 100% of diff points (8 of 8), status BLOCKED_BY_INVARIANTS (1 HIGH unaddressed item)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session)
- Note: a follow-up message to the Round 1 advocates was not possible (the launch-level guard blocks it), so Round 2 used a fresh advocate session per side that read the Round 1 files.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1-card, sonnet)


Short names used below. "Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md`, "source" is `source.md` (both in the package folder). "Blocking" means the finding must be fixed before the plan passes. Nothing was run; every claim about behaviour comes from reading code.

#### Position summary

Variant 1 is the stronger card on correctness: it alone found that a test the plan calls failing-first already passes on today's code, and it alone examined the steps that replace an installed skill. Variant 2 has the better blocking flag on the missing "merge before commit" rule, and it found a delivery-evidence gap that Variant 1 missed (which I rate Medium, not blocking).

#### Steelman of Variant 2

The strongest case for Variant 2: a review done before any code is written must first prove that every demand of the source is somewhere in the plan, because a builder working task by task will never do what no task or constraint says. Variant 2 walked the source and the coverage table and found imperative sentences that the plan drops: merge the development branch before each commit (source line 123), write the changelog as the last commit (line 124), paste the failing lines into the pull request (line 120), and close the issue with three pieces of evidence (line 125). Under the rule "a step required by the source is absent in substance", such gaps block, and each costs one line to fix.

What it gets right: the flag on the merge and changelog rules, the fact that no line assigns the publishing of evidence, and a clear verdict at the top.

#### Strengths claimed

1. **The main finding holds when traced in the code.** A dangling link is a link that points at nothing.
   - On today's code `exists()` is false for it, so both guards are skipped (`src/superclaude/cli/install_skill.py:40` and `:47`).
   - The copy at `:53` then tries to create a folder where the link sits and raises "File exists: <path>". Lines `:59-60` turn that into an ordinary failure result that includes the path.
   - pytest names each test's temporary folder from the first 30 characters of the test name (`.venv/lib/python3.11/site-packages/_pytest/tmpdir.py:321-325`). For `test_dangling_skill_link_is_refused` that is `test_dangling_skill_link_is_re`, which contains "link".
   - The install-all path reaches the same result, because `src/superclaude/cli/install_skills.py:102` is also false for a dangling link.
   - So all four cases (with and without `--force`, one skill and all skills) satisfy "a failure that contains link, link unchanged, nothing created" (plan line 44) before any fix. Task 1 requires the saved log to show failing-first cases failing (plan line 53), and source line 100 defines failing-first the same way. That acceptance check cannot be met as written.
   - The proposed repair (assert the phrase "is a link or a file, not a folder") still satisfies the source's "says link" (source line 110).
2. **It examined the replace steps.** Plan lines 89-90 give two instructions when Ctrl-C interrupts the swap and the put-back also fails ("raised again" against "return a failure"), and line 90 says nothing about a failed delete of the temporary folder after a good swap.
3. **It traced what the new tests do on unfixed code** (card line 13). That is what finds a test that passes too early; matching source rows to tasks cannot.
4. **Its flags are proportionate:** one blocking finding tied to a named acceptance check, the rest non-blocking with a stated consequence.

#### Weaknesses identified in Variant 2

1. **It missed the test that cannot fail.** Its audit says "All twelve required tests are specified, including both installer entry points for dangling links" (card line 10). That checks that the tests are listed, not that they can fail, and the example it praises is the broken one.
2. **It did not examine the replace steps.** It has no finding on plan lines 84-91, which is the part where a user's installed skill can be lost.
3. **Its third finding is partly aimed at the wrong file.** "The coverage matrix omits the required pre-start check" is about the review's own working table, not the plan. The plan-side gap behind it is real but very small (see U-007).
4. **Its second finding is over-graded.** The three pieces of closing evidence are produced by named files with acceptance checks: the failing lines (plan line 53), the passing run (line 117) and the by-hand results (lines 69 and 98). `.gitignore:90-92` keeps those logs from being ignored. Only the posting is unassigned, and posting happens after the plan ends.

#### Concessions

1. **The merge and changelog finding should be blocking.** Variant 1 marked it non-blocking; Variant 2 is right. Source lines 123-124 are direct orders, the plan says nothing about either, and the plan already carries other commit-time rules (lines 25-26), so "commits are not the plan's job" does not hold. In Variant 1's favour only: the reason source line 123 gives names two files this plan does not edit. The changelog is still shared by every deliverable (source line 146).
2. **Variant 1 missed** the publishing of evidence (U-006) and the check of issue 1787 (the separate task that owns a fallback path in the same file).
3. **Variant 1's second finding is overstated.** The command-line `..` test passes too early only when the temporary home lies outside the folder that `..` resolves to (the parent of the target). If the target sits directly under pytest's temporary folder, `..` is that folder, the home is inside it, and the test fails as it should. The requirement to fix the layout and put files in the home first is still right.
4. **Only one of the two tests named in the first finding passes today.** The live-link test does fail on today's code, because the delete at `install_skill.py:48` raises on a link outside any `try`. Its "link" check is weak after the fix, but Task 1's log will show it failing.
5. **Presentation:** no verdict line, and a status table plus a note about a blocked message that do not belong on a review card.

#### Per-point positions

| Point | Better variant or verdict | Reason |
|---|---|---|
| S-001 (verdict line) | Variant 2 | A stated verdict with its reason is easier to act on than one that must be worked out from the findings. |
| S-002 (off-format content) | Variant 2 | The status table and blocked-message note in Variant 1 add nothing to the review. |
| C-001 (replace steps) | Variant 1 | It read the failure paths and found two unstated behaviours at plan lines 89-90; Variant 2 has no finding on them. |
| C-002 (coverage method) | Variant 1 | Checking what the tests do on unfixed code found the one broken acceptance check. Variant 2's row-by-row source check is a useful second method that found two omissions. |
| C-003 (delivery rules) | Variant 2 | It covered all four delivery rules (source lines 120-125); Variant 1 covered two. |
| X-001 (merge rule blocking?) | Variant 2 | The source orders the step and the plan has nothing in its place, which meets the "Missing" test. |
| X-002 (tests adequate?) | Variant 1 | The dangling-link test passes on today's code, shown by the code and pytest trace under "Strengths claimed", item 1. |
| U-001 (the "link" check cannot fail) | Real, blocking | Task 1's acceptance check (plan line 53) cannot be met by the assertion the plan prescribes (plan line 44). |
| U-002 (target folder placement) | Real, Medium | Plan line 34 puts the target "under `tmp_path`" without saying inside the home, and never says to put files in the home, so a bad layout passes early. The builder can choose a good layout and the saved log exposes a bad one. |
| U-003 (interrupt plus failed put-back) | Real, Medium | Plan lines 89-90 conflict on raise against report. The keep-the-old-copy rule at line 90 still protects the data, and no acceptance test rests on the choice. |
| U-004 (failed delete after a good swap) | Real, Medium | An unguarded delete would report a crash for an installed skill; `update` calls the step with no guard (`main.py:413`). Today's delete at `install_skill.py:48` is unguarded too, so this is not a new kind of crash. |
| U-005 (by-hand commands set only `HOME`) | Real, Note | The default target is `~/.claude/skills` (`main.py:479`), expanded from `HOME`, and the source's own commands (lines 94-95) do the same. Only the plan's wording at line 20 disagrees with its own commands. |
| U-006 (evidence publication) | Real, Medium, not blocking | The evidence itself is delivered by named logs; only pasting it into the pull request and at issue close is unassigned. One handoff line fixes it. |
| U-007 (no check of issue 1787) | Real, Note | Source line 129 asks for the check, but plan line 23 already protects that issue's lines and source line 152 says this work is correct either way. |

#### Shared assumption A-001

**QUALIFY.** A delivery rule must be written in the plan when it governs how the plan's own output gets committed (merge first, changelog last). The builder command `/sc:implement` commits only when asked with `--commit-tasks` (`~/.claude/skills/sc-implement-protocol/SKILL.md:18`), so someone else usually commits and may work from the plan alone, and the plan already states such rules (lines 25-26). For acts that happen after the plan ends (pasting into the pull request, closing the issue), the plan only has to produce the inputs, which it does. Not naming the publishing step there is a handoff gap (Medium), not a missing deliverable.

### Variant 2 Advocate (reviewer-2-card, sonnet)


Nothing was run. All points below come from reading the plan, the source, both cards, the diff analysis and the code. "Plan" means `TASK-WF-plan01SafeSkillR-20261225-061906.md`; "source" means `source.md`.

#### Position summary

Variant 2 has the better reading of the source's delivery rules: merging the development branch before each commit is a required step that the plan drops completely, so it is blocking. It does not have the better card overall: it missed a real blocking test defect that Variant 1 found, and it did not examine the replace steps at all.

#### Steelman of Variant 1

The strongest case for Variant 1: a plan review should ask "if the executor follows this text, will the fix be right and will its checks prove it?". Variant 1 answered that by reading the code and working out what the new tests do on unfixed code. That is how it found a check that cannot fail where it must: pytest names a temporary folder after the first 30 characters of the test name, `test_dangling_skill_link_is_re` holds "link", and the error text on today's code holds the path. On its delivery-rule finding, the best case (my reconstruction, since the card gives no reason for the non-blocking flag) is that commit order is the job of whoever submits the work, and that no code, test or acceptance check changes if the line is added, so it is a real gap but not a blocker.

The test finding holds up:

- pytest cuts the name at 30 characters (`.venv/lib/python3.11/site-packages/_pytest/tmpdir.py:321-324`).
- On today's code a dangling link gives `exists()` false, so nothing is removed (`install_skill.py:47-48`), and `copytree` fails inside the `try` and returns the error with the path in it (`install_skill.py:52-60`). The link is not followed. The "all skills" route reaches the same result because `install_skills.py:102` also sees `exists()` false, and the failed entry makes the run return `False`.
- The plan asks the test only for a failure containing "link", an unchanged link and nothing at the target (plan line 44), and then demands that failing-first cases fail (plan line 53). This test passes before the fix, so that acceptance check cannot be met as written.

#### Strengths claimed

1. **The merge and changelog order is correctly marked blocking.** The source requires "Merge `origin/integration` (the development branch) before each commit" (source line 123) and the changelog "as the last commit, after taking in the newest development branch" (line 124). The plan has no word of either merge: its constraints are lines 19-26 and its changelog task is lines 122-132. The blocking rule's "Missing" test names a step "required by the source" that is "absent in substance", which is this case. Task 5 being the last task does not order a merge before it.
2. **The plan does set commit-time rules, so the omission is not a deliberate boundary.** Plan line 25 orders the full test run "once, before the commit" and line 26 says "`.dev/tasks/` is staged with the change". The plan also copies the source's neighbouring safety rules (source lines 118, 119, 121 into plan lines 20, 21, 19). It carries some rules about the commit and drops the two that protect shared files. The source gives the reason for the merge: other open issues touch `tests/unit/test_cli_install.py` and `main.py` (line 123).
3. **It checked the whole coverage table against the source**, not only the rows the text matcher left unmatched, and found that the source's "check it before starting" note about issue 1787 (source line 129) has no row. A search of `artifacts/inferred-requirements.md` for `source.md:127` to `:129` returns nothing, so the claim is true.
4. **It states a clear verdict and keeps to the card format**, so a reader or a merge step does not have to infer the outcome.

#### Weaknesses identified in Variant 1

1. **Its delivery-rule finding (F5) is graded too low.** The card says "No constraint or task says either", which is exactly the "absent" condition of the blocking rule, and then marks it non-blocking without giving a reason.
2. **It has no verdict line** and carries a status table and a note about a blocked message inside the card (Variant 1 card, lines 19-24). Presentation only.
3. **The by-hand command finding (F6) has no consequence.** The mismatch with plan line 20 is real, but `install-skill` reads no `CLAUDE_CONFIG_DIR` (`main.py:487-511`; a search of `src/superclaude/cli` shows that variable only in other modules), its default target follows `HOME`, and the source's own command at line 95 has the same form. Note at most, which the card's "MINOR" already implies.
4. **The cleanup finding (F4) leaves out a fact that lowers it.** The pattern the plan tells the executor to copy removes its temporary folder with `shutil.rmtree(tmp, ignore_errors=True)` (`install_codegraph.py:357`). The plan cites lines 310 and 350 of that file, not 357, so the gap is real, but an executor who follows the pattern will not hit it.

#### Concessions

1. **Variant 2 missed the dangling-link test defect.** Its line "All twelve required tests are specified" counted the tests and did not ask whether each assertion can fail. This is the most serious defect either card found, and it is blocking.
2. **Variant 2 did not examine the replace steps** (copy, swap, put-back, interrupt, cleanup). Variant 1 raised two real gaps there.
3. **I lower Variant 2's pull-request and closing-evidence finding (its F2) from blocking to Medium.** The evidence the source asks for is captured: the failing log (plan line 53), both by-hand logs (lines 69 and 98) and the passing log (line 117). What is missing is only the instruction to paste it into the pull request and the issue, and no plan task opens a pull request or closes an issue. The substance is present, which is not so for the merge step.
4. **Variant 2's issue 1787 finding (its F3) is weaker than its "MAJOR" label.** The outcome of that check is already in the plan (line 23: lines 91-95 stay), the source says the work is correct whether issue 1787 lands before or after (line 152), and triage recorded the overlap (`.dev/issues/1766/gate-facts.md:51`).

One correction to the diff analysis: its point X-002 says the "link" assertion of the linked-skill test also cannot fail. The assertion text proves nothing, but that test as a whole does fail on today's code, because `rmtree` on a link raises outside the `try` (`install_skill.py:47-48`; the `try` starts at line 52). Only the dangling-link test passes before the fix. Variant 1's finding line says exactly that.

#### Per-point positions

| Point | Better variant or verdict | Reason |
|---|---|---|
| S-001 overall verdict | Variant 2 | It says FAIL and why. Its stated reasons miss the test defect, so the verdict is right on incomplete grounds. |
| S-002 off-format content | Variant 2 | The card holds only the audit and the findings. This changes nothing about the plan. |
| C-001 replace steps | Variant 1 | It read the state handling and found two unstated cases; Variant 2 did not look. Both cases are Medium, not blocking. |
| C-002 coverage method | Variant 1 overall | Checking what the tests do on unfixed code found the one hard defect. Variant 2's full pass over the source rows is better at finding omissions, and both kinds of check are needed. |
| C-003 delivery-process rules | Variant 2 | It raised all of the dropped rules (source lines 120, 123, 124, 125), not only the merge and changelog order. The paste and closing part is Medium (concession 3). |
| X-001 merge rule blocking or not | Variant 2 | A source-required step is wholly absent, which meets the "Missing" test. The fix is one constraint line. |
| X-002 are the twelve tests adequate | Variant 1 | The dangling-link test passes before the fix. The linked-skill test still fails before the fix for another reason (see the correction above). |
| U-001 "link" assertion cannot fail | Real, **blocking** (Decision) | Correcting it changes an acceptance check: plan line 53 demands a failure that line 44's assertion cannot produce. Assert the refusal sentence "is a link or a file, not a folder". |
| U-002 target folder not stated to be inside the compared home | Real, **Medium** | Plan line 34 puts the target under `tmp_path` but compares only the home. A bad layout can let the `..` command-line case pass early, but the demand for failures at plan line 53 would expose that at run time. |
| U-003 interrupt plus failed put-back | Real, **Medium** | Plan line 89 says raise the interrupt again, line 90 says return a failure naming the old copy. Line 90 still says keep the folder whenever the put-back failed, so the text does not order data loss. Adding "never delete the folder while it holds the only old copy" is worthwhile. |
| U-004 cleanup fails after a good swap | Real, **Medium** | Plan line 90 does not say what happens. The referenced pattern ignores cleanup errors (`install_codegraph.py:357`), which limits the risk. |
| U-005 by-hand runs set only `HOME` | Real, **Note** | Contradicts plan line 20 in form. No effect: `install-skill` reads no `CLAUDE_CONFIG_DIR` and the default target follows `HOME`. |
| U-006 no pull-request or closing step | Real, **Medium** | All the evidence is captured (plan lines 53, 69, 98, 117); only its destination is unnamed. I withdraw Variant 2's blocking flag. |
| U-007 no coverage row for the issue 1787 pre-check | Real, **Note** | The row is missing from the coverage table, but the result of the check is already carried by plan line 23 and source line 152. |

#### Shared assumption A-001

**QUALIFY.** A source rule about how the work is delivered must be in the plan when whoever executes or submits the work needs it at that moment and nothing in the plan's own steps would make them do it. That covers the merge before each commit and the changelog order: the executor can commit (only when a person passes `--commit-tasks`, `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`), the plan already sets other commit-time rules (lines 25-26), and nothing else in the plan leads to a merge. It does not require the plan to carry a task for publishing evidence that the plan already captures. So the merge rule stays blocking and the pull-request paste is Medium. A judge who holds that all commit-time rules belong to the submitter would rate both Medium; I think plan lines 25-26 count against that reading.

## Round 2: Rebuttals

### Variant 1 Advocate (reviewer-1-card, sonnet)


"Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md` and "source" is `source.md`, both in the package folder. "Blocking" means the plan cannot pass until the text is fixed. Nothing was run; every statement about behaviour comes from reading code and text.

#### Response to criticisms

1. **"The merge and changelog finding (F5) is graded too low."** Conceded, as in Round 1. The stress test below narrows what is actually missing.
2. **"No verdict line, plus a status table and a blocked-message note on the card."** Conceded. Presentation only.
3. **"The by-hand command finding (F6) has no consequence."** Conceded. `install_skill.py` (the single-skill installer) reads no environment setting, the command at `main.py:487-511` reads none either, and its default target follows `HOME`. It is a Note.
4. **"The cleanup finding (F4) leaves out that the copied pattern ignores cleanup errors."** Partly conceded. `install_codegraph.py:357` does use `ignore_errors=True`, so an executor who copies that line avoids the crash. But the plan cites only lines 310 and 350 (plan line 84), and the same function deletes without that flag at line 349, so the plan does not settle it. Medium stands. The same pattern also cuts the other way: line 356 is a `finally` (code that runs on every exit, including Ctrl-C), and a `finally` cleanup is what opens the deletion path in the stress test below.

**The correction to point X-002.** Accepted. The linked-skill test does fail on today's code: `install_skill.py:47-48` deletes through the link, that raises, and the `try` only starts at line 52. Only the dangling-link test (a link that points at nothing) passes early. The card's finding line said only that; its audit text and the diff analysis read wider.

#### Stress test of the Round 1 agreement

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

#### Updated assessment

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

#### New evidence

1. **Interrupt at or just after the first rename** (plan lines 88-90). Covered in the stress test; neither card nor either Round 1 statement raised it.
2. **No check exercises Ctrl-C.** The swap test only "makes the rename of the new copy into place raise" (plan line 42, source line 107), with no interrupt named, so an implementation that ignores line 89's interrupt clause still passes every test and acceptance check. Medium. Making one case of that test raise `KeyboardInterrupt`, and one raise it from the first rename, would close this and test item 1.
3. **Fresh install with a failed swap** (plan lines 88-90). Line 88 moves an old copy only "if an installed folder exists", but line 89 orders the put-back without that condition. Followed literally, the put-back of a folder that was never made fails, and line 90 then keeps the temporary folder and reports "The previous copy is at `<temp>/old`" for a path that does not exist. Medium. The fix sentence above covers the cleanup; the put-back also needs "when an old copy was moved".

### Variant 2 Advocate (reviewer-2-card, sonnet)


"Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md` and "source" is `source.md`, both in the package folder. "Blocking" means the plan cannot pass until the text is fixed. Nothing was run; every statement about behaviour comes from reading code and text.

#### Response to criticisms

1. **"It missed the test that cannot fail."** Conceded. The Variant 2 card praised "both installer entry points for dangling links" (card line 10), and that is the test that already passes on today's code. It checked that the tests are listed, not that they can fail.
2. **"It did not examine the replace steps."** Conceded, and it costs more than Round 1 allowed: the replace steps hold a way to lose an installed skill (next section).
3. **"Its third finding is partly aimed at the wrong file."** Partly conceded. The card's suggested fix ("add the missing coverage row") points at the review's own working table, which has no row for source lines 127-129. The card's other sentence, "neither schedules that check nor cites prior completion", is about the plan and is true. It matters little: plan line 23 already carries the outcome of the check, so it stays a Note.
4. **"Its second finding is over-graded."** Conceded in Round 1 and unchanged. The evidence is produced by named files (plan lines 53, 69, 98, 117); only where to post it is unnamed. Medium.

#### The interrupt path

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

#### The merge finding

**Agree that the merge line must be addressed to whoever commits. Disagree that the changelog half is already met. It is half met.**

Source line 124 asks for two things: "as the last commit" and "after taking in the newest development branch".

- *Last:* Task 5 depends on Task 4 (plan line 126), so the entry is written last. Writing order is not commit order. The plan's builder, `/sc:implement`, makes no commit unless a person types `--commit-tasks` (`commit-step.md:117`), and someone committing by hand can easily put the entry in the same commit as the code.
- *After taking in the newest branch:* not met at all. The word "merge" does not appear in the plan. Source line 146 repeats this condition because every deliverable edits `CHANGELOG.md`.

On who does it: the builder must not have the branch tip move while a task is open (`commit-step.md:124`). So the line should read like this: "Whoever commits this work merges `origin/integration` before each commit, never while a task is open. The changelog entry is its own last commit, made after that merge."

The finding stays blocking (Missing): the source orders a step and the plan has nothing for it.

#### Updated assessment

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

#### New evidence

1. **The interrupt gap comes from the source** (source lines 54-56). The fix is stricter than the source and agrees with its goal (source line 12), so it should be recorded as a tightening, not as the plan departing from its source.
2. **No test covers line 89's interrupt rule.** I confirm the Variant 1 point. A required behaviour with no check is Medium on its own. The blocking fix should add it: one case raising `KeyboardInterrupt` from the first rename and one from the second.
3. **Fresh install with a failed swap.** Confirmed as a gap: line 88 moves an old copy only "if an installed folder exists", but line 89 orders the put-back without that condition. Followed literally, it reports a previous copy that never existed. Medium, since most builders would add the condition and no data is lost. The "if it exists" wording in the fix above covers it.

## Round 2.5: Invariant Probe

Ten items probed: 8 UNADDRESSED (1 HIGH, 5 MEDIUM, 2 LOW) and 2 ADDRESSED. Table in invariant-probe.md.

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001
The agreed fix for the interrupt path named test cases that "raise KeyboardInterrupt from the first rename"; a fake that only raises moves nothing, so the unsafe build would pass. The judge carries the correction into the merged finding (the fake does the real rename, then raises). No Round 3 runs at depth standard.

WARNING: 5 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-002, INV-003, INV-004, INV-005, INV-006
These do not block convergence; each is carried into the disposition of the merged finding it belongs to.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L2 | Variant 2 | 95% | Both advocates: a stated verdict with its reason is easier to act on. Its reasons were incomplete. |
| S-002 | L1 | Variant 2 | 95% | Both advocates: the status table and blocked-message note do not belong on a card. Variant 1's advocate conceded. |
| C-001 | L3 | Variant 1 | 88% | Only Variant 1 examined the replace steps; both advocates note it still missed the first-rename interrupt path found in Round 2. |
| C-002 | L2 | Variant 1 | 85% | Tracing the tests on unfixed code found the broken acceptance check; Variant 2's row-by-row pass is a useful second method. |
| C-003 | L2 | Variant 2 | 92% | It raised all four delivery rules of source lines 120-125; Variant 1 raised two. |
| X-001 | L2 | Variant 2 | 95% | The merge step is ordered by source line 123 and absent from the plan; Variant 1's advocate conceded the blocking flag in both rounds. |
| X-002 | L2 | Variant 1 | 97% | install_skill.py:40-60 and pytest's 30-character folder name show the dangling-link test passes before the fix; Variant 2's advocate conceded. |
| A-001 | L3 | QUALIFY (both) | 90% | Rules that change what gets committed must be in the plan, addressed to whoever commits; publishing evidence after the plan ends is a handoff gap. |

Dispositions of the unique contributions after Round 2 (both advocates agree on every row): U-001 real, blocking (Decision); U-002 real, Medium; U-003 real, blocking (Safety) for the first-rename interrupt path, the raise-or-report conflict alone Medium; U-004 real, Medium; U-005 real, Note; U-006 real, Medium (Variant 2's blocking flag withdrawn by its own advocate); U-007 real, Note.

## Convergence Assessment

- Points resolved: 8 of 8
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-002), L2 (S-001, C-002, C-003, X-001, X-002), L3 (C-001, A-001): all covered, no forced round
- Status: BLOCKED_BY_INVARIANTS (INV-001)
- Unresolved points: none among the diff points
