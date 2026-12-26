## Position summary

The plan has two blocking defects: the old-function search that can never come up empty (both cards) and the proof run that can read leftover files (card 1 only; my card missed it). The rest are Medium or notes, so card 1's count of three blockers is one too many and my card's count of one is one too few.

Files cited below:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `source.md` in the same folder
- "installer": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

## Steelman of variant 1

A plan review should find where following the plan exactly gives a wrong result that still passes its own checks. Card 1 found two such places that my card missed entirely:
- The proof that decides whether the key work is built can be satisfied by files left from the first run.
- A message the source requires has no test, and the order it depends on is only implied.

It also noticed that the message can be false (installer:699-706 lets a person register with no key), and that only one of the three settings locations is proven. All four observations are correct on the files.

## Strengths claimed

1. **The search check is a real blocker.** Plan:137 requires a test that names `prompt_for_api_key`, and plan:166 requires a search of `src/` and `tests/` for that name to print nothing.
2. **Only my card raised the folder-wide run among the two** (the first-pass card also had it). Source:128 makes it acceptance check 1. Plan:28 sends it to the coordinator, but no task criterion reads or saves the result. The last recorded passing run (plan:182) covers six named files.
3. **The grading is disciplined.** It marked blocking only the defect that stops an acceptance check from passing.
4. **The coverage gaps it reports are real.** No row in `inferred-requirements.md` covers "Read it with the existing `read_user_mcp_entry`" (source:38) or "All are in `tests/cli/test_mcp_honest_results.py`" (source:137).

## Weaknesses identified in variant 1

1. **The third blocker is over-graded.** The required message is in the plan (plan:152), so nothing required is absent. "The user's own old entry" can only be read before it is removed. The missing test is real, but the source's test table does not ask for one.
2. **"Read after the add... always suppresses the message" is overstated.** `read_user_mcp_entry` reads only the top-level user entry (installer:744-757). That claim holds for user scope, not for `--scope local` or `project`.
3. **No fix is given for the false message or the single-location proof.**
4. **The stored shape of the gateway entry is not examined.** Card 1 says it did not check it. My card did not either.
5. **The dry-run point is half checked.** It did not notice that the dry-run cases of the key test also pass on today's code, because today's output already masks the value (installer:1282-1292).

## Concessions

- My card missed the leftover-file defect, the untested message, the false message and the proof's single location.
- It raised neither the dry-run failure count nor the gateway entry shape.
- My third finding is about the review's own coverage record. It changes nothing in the plan and should be a note at most.
- Card 1's fix for the search (search `src/` only) is simpler and more exact than mine. It is enough, because `monkeypatch.setattr` on a missing attribute raises, so a stale test fake would fail anyway.
- Labelling non-blocking findings "MAJOR" in my findings block is confusing.

## Per-point positions

| Point | Winner | Grade of the finding | Reason |
|---|---|---|---|
| S-001 layout | Variant 2, slightly | Note | It opens with "In plain words". No effect on the plan. |
| C-001 search check | Both right; card 1's fix is better | Blocking (Decision) | Plan:137 and plan:166 cannot both hold. |
| C-002 proof leftovers | Variant 1 | Blocking (Decision) | Plan:49 needs "`proof-b` was started" in the unset run. A `proof-b` file left from the set run can satisfy that falsely, and nothing in plan:42-46 clears it. |
| C-003 message untested, order implied | Variant 1 raised it; grade wrong | Medium | The behaviour is stated at plan:152. A wrong call order would ship unnoticed. |
| C-004 false message | Variant 1 | Medium | Plan:152 prints it for any replaced entry without the reference. Source:68 limits it to "a typed key". |
| C-005 proof scope | Variant 1 | Medium | The source asks only for user settings (source:54). `local` is unproven, and a failure there means a non-working server reported as installed. |
| C-006 folder-wide run | Variant 2 | Medium | The command is sent, but nobody owns the result. |
| C-007 coverage record | Variant 2 is factually right | Note | The plan delivers both obligations. |
| C-008 dry-run case and failure count | Variant 1, incomplete | Medium | "Seven of eight fail" **holds** per test function. It does not hold per case if the tests are split into cases: the fresh dry run and the dry-run key cases pass today. Plan:27 tells the executor to report such a pass, so it cannot deadlock. |
| C-009 gateway entry shape | Neither | Medium | See below. |
| X-001 blocker count | Neither | n/a | Two blockers: C-001 and C-002. Both cards' FAIL verdict stands. |

**C-009 in detail.** The plan's own grounding file says the shape is "Not confirmed here... no real entry was read" (`artifacts/codegraph-grounding.md:71`). The tests in Task 2 write the same guessed `type` and `url` keys, so they cannot catch a wrong guess. If it is wrong, every re-run on a correctly registered gateway reports failure, and the plan's own advice is to run the command again. It fails loudly and loses nothing, and nothing shows the guess is wrong, so I grade it Medium. The plan should record the real shape in Task 1 at almost no cost. If the recording differs, Task 2's comparison must change.

## Shared assumptions

- **A-001: QUALIFY.** The Task 5 findings only bite if the proof succeeds. They must still be fixed in the plan now, because no further plan review is scheduled between the proof and Task 5. The proof, folder-wide run and gateway findings apply in every case.
- **A-002: QUALIFY.** `type` = `sse` plus `url` is a reasonable working guess, not a fact. Nothing in the repository shows it. The `"type": "sse"` at `tests/cli/test_install_retired_mcp.py:162` is a made-up entry. I did not check Claude Code's documentation.

## Extra points

- **E-1 (key exposure): no new finding.** The add command carries the reference (plan:151). The "old to new" line shows only command and arguments, not stored variables (installer:1183-1187). Echoing `claude`'s error text (installer:1206-1213, 1305-1306) is existing behaviour. Any repair that reads the old entry must never print the value.
- **E-2 (losing a working entry): no new finding.** The readiness gate sits before the removal (plan:148). A failed add after removal does lose the entry, which the source accepts and requires a message for (source:69).
- **E-3 (proof failed or not run): consistent.** Plan:22, 129, 168, 192 and 205 agree.
- **E-4 (Windows): note.** Windows keeps `cmd /c` (installer:136-139, plan:111), so "without a shell" at plan:15 and plan:205 is untrue there. The test workflow runs on Ubuntu only.
- **E-5 (other callers and tests): notes.**
  - `tests/recommend/test_plugin_eval.py:24-36` calls the changed installed-server check without a fake. It still passes, and no task runs it.
  - Plan:103 says 15 call sites; after Task 3 there are 14.
  - The two Tavily test helpers do not isolate `CLAUDE_CONFIG_DIR`, although the new entry read will look there. The plan's test command sets a throwaway home, so this is a note.

## Repair texts

**C-001 (blocking), plan:166.** Replace the first clause with:
> With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing (the tests may name the removed function)

Keep the rest of the line. The file filter is my addition, to avoid matches in compiled cache files; I did not see any such files.

**C-002 (blocking), plan:45-46.** Add a bullet before them:
> Start each stand-in with its own name as the first argument. Before each of the two runs, delete the files `proof-a` and `proof-b` in the scratch folder. A file that does not exist after a run means that server was not started in that run.

**C-003 and C-004 (Medium), plan:152.** Replace the second sentence with:
> Before removing an older entry of scope `user`, read it with `read_user_mcp_entry` and keep only a yes or no: does its `env` hold a non-empty value for `NAME` other than the text `${NAME}`? After a successful add, print "the stored key was replaced by a reference to `NAME`" only on yes. For an older entry of another scope, print "the older registration was replaced by one that refers to `NAME`". The old value is never printed or put into a command.

Add after plan:142:
> - `test_replaced_typed_key_is_reported` (both servers): the variable is set, the older entry is in user scope with `env` `NAME` = `made-up-old-value`, and the fake deletes that entry from `.claude.json` on `remove`. The result is `True`, the output holds "the stored key was replaced" and not `made-up-old-value`. A second case whose old entry has no `NAME` does not print that text (this case passes before and after).

Change "eight tests" at plan:164 to "nine tests".

**C-005 (Medium), plan:43.** Append:
> Also register `proof-c` with the same pair and `--scope local` from a scratch project folder, and record what it received in each run. If it did not receive the made-up value in the set run, ask the coordinator how Task 5 should treat `--scope local` before building it.

**C-006 (Medium), after plan:182.** Add:
> - `./artifacts/t6-acceptance.md` quotes the coordinator's log of `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, run after Task 6 with `TAVILY_API_KEY=made-up-value-1`, and it passes. If the log has not arrived, the file says so and names the command that was sent.

**C-008 (Medium).**
- Plan:140, after "the output names the variable", add: `and holds "TAVILY_API_KEY is not set" in both cases`.
- Plan:164, append: `The dry-run cases of test_key_from_the_environment_never_reaches_a_command are guards and pass before and after.`

**C-009 (Medium), after plan:44.** Add:
> - In the same scratch user settings, run `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse` twice. Record the stored entry's keys and values, and the second call's exit code and error text.

Add to plan:72:
> If Task 1 recorded other keys or another "already exists" text, use the recorded ones. If Task 1 did not run, the task's notes and the pull request say that the stored form of the entry was not checked.

**E-4 (note), plan:15 and plan:205.** Add "on macOS and Linux" after "without a shell".

I ran no commands or tests and did not check real Claude Code behaviour; the proof-run repairs assume `claude mcp add` only writes settings and does not contact the server.
