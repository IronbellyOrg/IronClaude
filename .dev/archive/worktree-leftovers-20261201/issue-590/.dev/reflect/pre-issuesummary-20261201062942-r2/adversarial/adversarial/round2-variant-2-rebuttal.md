# Round 2 Rebuttal: Variant 2 advocate (reviewer-2 card, qa persona)

"Plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md`. "Source" is `source.md` in that folder. All code and plan lines below were re-opened in this round. Where I could not open something, I say so.

## Responses to the Variant 1 rebuttal

**1. The new claim: guard-refused workers and the Task 4 sentence (plan line 64) and Constraints line 21.**

I tested this one hardest. The answer has two halves, and Variant 1 is right on one and over-reaches on the other.

What I verified:
- `_SETTLED_OUTCOMES = ("succeeded", "partial", "failed")` is at `classify.py:99`, and `_GUARD_REFUSED` is at `:100`.
- `_rule_finished` (`classify.py:273-279`) checks the body first. A body whose first line starts `guard refused:` returns `finished` before any contract check.
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:9` and `src/superclaude/core/WORKER-CONTRACT.md:275` say the worker sends `worker_done --outcome failed` with a `guard refused:` body, with no contract, and that nothing ran.
- `tests/sweep/test_classify.py:627-635` pins the finished class for such a row with no contract.
- `tests/sweep/test_report.py:457-461` and `:1310-1313` build exactly this case. `D2` is guard-refused, has no contract, and the test asserts it is `FINISHED`.

So a worker that settled in Orca (outcome `failed`) and has no contract, and is treated as finished, is a designed and tested state. Take plan line 64 at face value. It says workers that settled in Orca but have no readable contract "are listed under" the new group "and ... are never treated as finished". For guard-refused workers that is false on both counts. The same goes for Constraints line 21 ("A settled worker without a parsed contract ... is never reported as finished"). My Round 1 position that Task 4's sentence "is about the new group, so it is accurate" does not survive this. The sentence's subject is a population (settled, no readable contract). It is not "rows in the group". **Withdrawn.**

Can such a row ever carry the missing-contract note and be in the new group? **No.**
- `NOTE_NO_CONTRACT` is set in one place, `_rule_fallback` (`classify.py:342`). The condition is `_settled(orca) and row.contract is None`.
- A guard-refused row stops at rule 6, `finished`. The rules before it do not catch it: rule 1 needs a contract, rule 2 needs `worker_done_seen is False`, rule 3 needs fenced evidence, and rule 4 needs an agent wait or a ready Task. `classify()` stops at the first match (`:370-376`), so the fallback never runs for that row.
- If the transcript is unreadable, `_force_unknown` (`:359-367`) only merges the existing notes with `NOTE_TRANSCRIPT_UNREADABLE`. It never adds the no-contract note. Such a row becomes `could not determine` but is still outside the group.

So the Task 2 and Task 3 logic is safe. The group holds only fallback rows. Only the prose is overbroad (Constraints line 21 and the Task 4 sentence). The prose is also false for settled no-contract rows caught by other earlier rules (fenced, ready Task), so guard-refused is the designed example, not the only one.

Grade: **Medium**, and I agree with Variant 1 on that.
- Correcting the text means adding "except a guard refusal" or restricting the subject to "rows in the group". No decision, deliverable, test or acceptance check changes.
- The Task reviewer applies Constraints as global (`sc-implement-protocol/SKILL.md:111`). But Task 4's sentence agrees with Constraint 21, so no quoted breach arises. Both are wrong in the same way.
- The harm is a false sentence in an installed command file (`sweep.md`). It does not point toward unsafe closure. It says "never finished", which errs on the cautious side.
- I do not call it Safety.

**2. R3 graded Medium.** Agreed on the grade. The reasoning I now give is the one above, not my Round 1 reasoning.

**3. R1 label versus severity column, R2 under-specified, X-003, X-004, S-001.** I accept Variant 1's concessions. I add nothing, because these do not change a grade.

**4. R4 withdrawn to Medium (question (b)).** I do not follow the withdrawal. I keep **Blocking**, as the closest call in the debate.

Plan text:
- Line 87: "write the file with outcome `blocked` and the reason". Line 90 (bullet 1): "or a single `blocked:` line with the reason". Line 91 (bullet 2): "The file names the Run id, the sweep report path and the date, and says whether the Run is the original." Bullet 2 has no blocked exception.
- A file that is a single `blocked:` line cannot name three more items. If no sweep ran, no sweep report path exists. If no Run is reachable, there may be no Run id either. So the plan's own named outcome fails its own acceptance bullet.

Variant 1's recovery argument: a non-compliant verdict goes to the retry ladder, where the adviser "can dispute". I opened `sc-implement-protocol/refs/retry.md`.
- Line 72: a `dispute` counts only when it names a blocking finding or the AC itself.
- Line 107: such a dispute makes the run "append `halt review=<k> reason=dispute` and STOP `E-HALT-QA`". The same line says "A dispute is the operator's call (Ruling path)".
- So the "escape" is a stop that needs a person. The last task of the plan then cannot complete in the blocked scenario the plan itself names as acceptable.
- Task 6 depends on "the owner's authorization" (line 87) and a reachable Run. The blocked path is a first-class branch, not a rare one.

Variant 1's rubric argument says a literal reading would make "nearly every acceptance bullet correction Blocking". That proves too much in the other direction. Variant 1's own recovery argument would apply to every acceptance defect, including the missing `--run` (C-002), where no halt happens and the wrong data is only measured silently. The rubric text is "correcting the plan text would change ... an acceptance check the plan rests on". Here the correction (make bullet 2 conditional) changes exactly that, and it removes a path that pushes a worker to invent a Run id or report path. The plan itself says "do not substitute invented numbers". It is not a wording-only slip. Blocking (Decision), lower end.

What would move me to Medium: evidence that the blocked branch cannot occur, or a reviewer rule that lets a Task reviewer ignore the second bullet. I found neither. `SKILL.md:99-111` takes AC from the item's own block, which is the opposite.

**5. The "stale Coordinator" root claim (question (c)).** Variant 1's withdrawal is correct, and I add evidence.
- Source line 34 names no path. `analyze-sweep.md:7` and `:9` put the older Coordinator checkout at `/home/coder/workspaces/worktrees/IronClaude/Coordinator`, not at `/home/coder/workspaces/IronClaude`.
- I opened the baseline report header (`/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md`). Line 2 reads `Scope: Runs run_93bfa00cae2b . worktrees 18 ...`. Line 4 lists `git status /home/coder/workspaces/IronClaude` first and `claude project -home-coder-workspaces-IronClaude`. The list also includes Ironbrain, Ironeye, Coder and IronOrca worktrees, so `worktree ps` is global, not per repository.
- `_worktree_paths` (`probes.py:1543-1545`) starts from the root and adds the paths from `worktree ps`. `_read_transcripts` (`probes.py:1701-1702`) derives one transcript folder per path. So a different `--root` changes one scanned path and one transcript folder, and it changes where the report is written (`commands.py:99-102`).
- My Round 1 consequence line, "the root decides which transcript folders are read", was overstated. The root adds one path to a list of 18.

I cannot tell from the files whether `/home/coder/workspaces/IronClaude` itself is stale. So I withdraw the prescription `--root /home/coder/workspaces/IronClaude` as a required fix. The root point is **Note** (disclose it), not Medium. The `--run` omission carries the Blocking grade alone.

**6. Source line 26 does not bind Tasks 2 to 4 (question (d)).** Variant 1 is right about line 26, and I withdraw it as support.
- Source line 26 says the test_classify tests are extended or revised "only after the wording decision". No task edits `classify.py` or `test_classify.py`. Task 3 requires `test_classify.py:645-673` to pass unchanged (plan line 58).
- The support that holds: source line 11 ("needs an explicit decision rather than an assumption"), line 13 ("if retained"), and `analyze-sweep.md:50` ("before implementing anything") with `:89` (resolve the wording decision before wording changes). Task 2 is `report.py` work, which is implementing. Plan line 30 marks the choice "UNRESOLVED for the owner to confirm", and plan line 40 has Task 2 depend only on Task 1.
- One point both advocates skipped. The plan is itself the proposal, and a person who runs `/sc:implement` on it could be read as approving its choice. I looked for that and the plan text does not say it. It labels the choice unresolved and then builds on it. Any correction (a gate, or "resolved by plan approval") changes the status of a named decision. Blocking (Decision) stands, with moderate confidence.

**7. X-002.** Variant 1 now agrees with me. Blocking. The "not the original" label (line 87) discloses a mismatch after the fact and cannot make an untargeted command select `run_93bfa00cae2b` or "the largest available Run". `commands.py:266-280` takes the bound Run, else the ledger's Runs, else a binding error.

## Concessions kept and withdrawn

| Round 1 concession or claim | Re-test | Result |
|---|---|---|
| F7 to Note | `test_cli_contract.py:816-838` loads three captured workers and no contract. `:1032` asserts only `any(r["notes"] ...)`. I did not open the fixture JSON, so whether a captured worker is settled with no contract is not confirmed. A grep of `tests/` shows no test in `test_report.py` or `test_cli_contract.py` uses the note (only `test_classify.py:94, 651, 654, 673` do). | **Kept as Note.** The existing test is findable and the fixture is likely to work. The assertion is not covered by any acceptance bullet in Task 3. That is real but nothing named rests on it. |
| F9 to Note | `sweep.md:18` and `WORKER-CONTRACT.md:23` keep `/sc:sweep` away from workers. Task 6 runs the CLI, not the slash command, and plan line 87 requires owner authorization. | **Kept as Note.** |
| F12 to Note | The Constraints section can carry coverage of the spans (plan lines 19-23). | **Kept as Note.** |
| `--root /home/coder/workspaces/IronClaude` prescription over-specific | Point 5 above. | **Kept as withdrawn.** I also withdraw the claim that the root "decides which transcript folders are read". |
| F1's INF-002 / INF-005 "not really covered" | The coverage matrix is not in the plan file, so I cannot re-test it. | **Withdrawn as a claim.** One part has file evidence and I keep it as supporting text: `analyze-sweep.md:48` says the issue wants an unread finished result "not lumped into the unknown class". Task 3 (plan line 53) asserts the row keeps `class` = `could not determine`. So the chosen layout may not meet the wording. This is a reason for the owner gate, not a separate finding. |
| "Task 4's sentence is accurate" | Point 1. | **Withdrawn.** |
| Cited-line slips | See the citation re-check below. | One real slip found. |
| F8 (empty first table) | `report.py:331-333` handles no rows only for the whole section. Task 2 does not say what the first table does when every unknown row has the note. | **Lowered to Note.** Either behaviour satisfies grouping. |

## Citation re-check of Variant 2

I re-opened these.

| Citation | Result |
|---|---|
| `probes.py:1544` | Correct. The docstring "The root, then each distinct canonical path from `worktree ps`" is at 1544. The code is at 1545. |
| `probes.py:1701-1702` | Correct (`_project_key(p) for p in paths` and the `.claude/projects/key` folder). Its consequence for the root was overstated (see point 5). |
| `orchestrator-mode.md:300, 304, 343` | Correct. 300 "one page each, <= 100 rows". 304 and 343 carry `min(D, 50)`. |
| `report.py:331-333` | Correct (no rows prints `NO_RECORDS`). `:328-351` is the whole function. |
| `classify.py:342` | Correct. |
| `classify.py:359-367` | Correct (`_force_unknown` keeps the notes and adds none of its own). |
| `commands.py:266-280` | Correct. 266 creates the budget, 268-280 are the bound Run, then the ledger. |
| `commands.py:222-244` | Correct. |
| Plan lines 87, 90, 91, 92 | Correct. |
| Plan lines 15, 19, 30, 40, 53, 56, 77, 79 | Correct. |
| `test_cli_contract.py:1021-1040` | Correct. |
| `test_sweep_command.py:162-168` | **Slip.** F5 cites 162-168 with 523-532 as tests that "check that sentences are present". Lines 162-168 pin "no `src/superclaude/` path" and "no forbidden advice in the skill". Only 523-532 pin sentences. The citation is relevant (Task 4 acceptance repeats the no-path rule) but mischaracterised. |
| `source.md:26` as support for F1 | **Weak support** (point 6). |
| `COULD_NOT_JOIN` at `report.py:40`, `NOTE_NO_CONTRACT` at `classify.py:87` | Correct (87 reads `no contract read for this row; finished needs a parsed contract`). |
| `test_classify.py:645-673` | Correct. |

My card's recommended command line, `--run <id> --root ...`, keeps the `--run` part and loses the `--root` part.

## Sycophancy check

Both advocates started from the same model and converged on a list. I tested these.

1. **Source line 26 as a binding for the owner gate.** Both Round 1 statements and my own card cited it. It does not bind any Task (point 6). The finding holds on lines 11 and 13 and the analysis, not on line 26. This was a shared error.
2. **"Task 4's sentence is about the new group, so it is accurate"** (my claim, accepted by Variant 1 as "true by construction"). It is false for guard-refused rows (point 1). Both advocates accepted it. The code and `test_report.py:457-461` show it was wrong.
3. **"R4 has a built-in recovery path"** (Variant 1's withdrawal reason). The recovery is `E-HALT-QA` and an operator ruling (`retry.md:107`). I disagree with the withdrawal.
4. **Shared A-002 ("F3/F4 work around, Medium").** I re-tested. The "5 overridden" and "163 transcript rows" counts can be read from a sweep report with a read-only parser, which `analyze-sweep.md:27` itself used. The plan names no method, but a method exists. Medium holds.
5. **Anything rated Medium or Note that is really Blocking, by the consequence rule:**
   - C-009 (design doc still says `min(D, 50)`) is the nearest. The Goal (plan line 15) says "without obsolete numbers" and plan line 19 keeps `docs/` out of scope, so the Goal and the scope disagree. Correcting it narrows a Goal sentence. But Task 5 has its own self-contained acceptance, and nothing else rests on the design doc. Medium.
   - C-011 (Goal says "every worker it could not read a contract for") changes the Goal wording only. Task 2's body already matches the real rule. Medium.
   - C-006 (tests not run): Task 4 edits the text pinned by `tests/commands/test_sweep_command.py:155-168, 523-532`. A new sentence breaks none of the pins I read, but nothing runs them. Medium, low risk.
6. **Anything rated Blocking that is really Medium:** I tested R4 and C-001 in both directions and keep both Blocking. C-001 has the closest counter, that an owner who runs the plan has approved it. The plan's own "UNRESOLVED" label and the source's "rather than an assumption" make that reading unavailable without a text change.
7. **What I tested and found sound:** the baseline report is in the main checkout, as plan line 87 says (header line 4). The `COULD_NOT_JOIN` pattern and the helpers exist. `_could_not_determine` has one caller in `SECTIONS`. The 13 "claims found correct" in my card are unchanged except as noted in the citation table.

## New evidence

- `test_report.py:457-461, 1310-1313`: a guard-refused row with no contract is asserted `FINISHED` in the existing suite. This is the strongest proof that Task 4's sentence is false for a real population.
- `classify.py:342` is the only place the missing-contract note is set. A guard-refused row can never join the new group, so the code in Tasks 2 and 3 needs no change.
- `retry.md:72, 107`: a dispute against an AC ends in `E-HALT-QA`, an operator decision. This weakens the case for withdrawing R4.
- Baseline header (`20261117-065633-sweep.md:2, 4`): the baseline scanned 18 worktrees across several repositories and listed `/home/coder/workspaces/IronClaude` first. So the baseline root was the main checkout, and the root changes only one scanned path.
- No test in `tests/sweep/test_report.py` or `tests/sweep/test_cli_contract.py` uses the missing-contract note (grep of `tests/`). Moving rows into a second table breaks no existing test.

## Final grades

- C-001 (owner gate before Task 2): **Blocking**
- C-002 (Task 6 command has no `--run`; root undisclosed): **Blocking** (the `--run` omission alone; the root part is Note)
- C-003 (Constraints line 21 and Task 4 sentence vs the guard-refused branch): **Medium**
- C-004 (R4: blocked outcome vs acceptance bullet 2; F3/F4 stay Medium separately): **Blocking** (lower end; the F3/F4 part is Medium)
- C-005 (Task 3 "existing JSON test" not pinned to a row with the note): **Note**
- C-006 (tests not run for Task 4 and `tests/sweep`): **Medium**
- C-009 (design doc still says `min(D, 50)`, Goal says "without obsolete numbers"): **Medium**
- C-011 (Goal overstates what the group holds): **Medium**
- X-002 (the "not the original" label does not fix the missing `--run`): **Blocking**
- New point (Task 4 and Constraints claim is false for guard-refused `failed` rows): **Medium**
