# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe) and one more round (Round 3) for the probe's unaddressed items
- Convergence achieved: 13 of 13 diff points resolved by agreement of both advocates on every grade (100%), and 9 of 9 probe items settled, status CONVERGED (no HIGH unaddressed item left)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). Every helper session's record shows claude-sonnet-5-6.
- Note: Rounds 2 and 3 used a fresh advocate session per side that read the earlier round files (a follow-up message to a helper session is refused by the launch-level guard). The variant copies keep the header lines that name persona and model, so the comparison was not strictly blind.
- Nobody ran a test, the installer or the real Claude Code program; every pass and fail prediction comes from reading the code.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1-card, sonnet)

#### Position summary

Variant 1 is the better card: it found the proof that can pass on leftover files, which variant 2 missed and which decides whether the key change is built at all. It over-grades its third finding (the unchecked "stored key was replaced" message), so the plan has two blocking defects, not variant 1's three or variant 2's one.

Files referred to below:
- **Plan:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- **Source:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- **Code:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

#### Steelman of variant 2

At its strongest, variant 2 says that only one thing in the plan makes correct work impossible: a text search that rejects the test the same task requires. Everything else is a gap in what gets recorded, so it should not fail the plan on its own or start a fix round.

It gets several things right:
- It states the search defect precisely (plan 137 against 166), and notes that a test cannot check that a function is gone without naming it.
- It caught a real gap that variant 1 missed: nobody owns the result of the source's folder-wide test run (source 128, plan 28 and 182).
- It is disciplined about grades: its two other findings are marked non-blocking.

#### Strengths claimed

1. **The proof can report success wrongly (variant 1, second finding).** Plan 42 has each stand-in server write a file named after itself. Plan 45-46 runs them twice, and no step clears the files. Plan 49 needs `proof-b` to be "started in the run with the variable unset", and the first run's file already exists. If Claude Code starts nothing in the second run, the record still looks like success. That is the exact thing source 52 asks to disprove ("an unset variable does not stop other servers from loading"). Plan 23 also allows the coordinator to run the commands and return a log, so the executor may never watch the run.
2. **The "stored key was replaced" message has no check.** Source 68 requires it. None of the eight tests (plan 135-142) and no acceptance criterion (164-168) mentions it.
3. **The same message can be false.** Today a user can register without a key (code 702-706). Plan 152 still says a stored key was replaced. It also says so when the old entry is in project or local settings, which `read_user_mcp_entry` (code 744-757) does not read.
4. **The `local` setting location is never proven.** The proof registers only in the user's settings (plan 43), while the one changed line (code 1238) serves every location.
5. **The search defect** is found with a one-line fix.

#### Weaknesses identified in variant 2

1. **It missed the leftover-file defect.** It says it checked "the proof-failure branch", but not whether the proof measures anything.
2. **It missed both message problems.** "All 18 source-listed tests have corresponding task instructions" is true, but the source also requires behaviour that none of those 18 tests covers (source 68).
3. **Its third finding is not a plan defect.** It says so itself: "a coverage-record defect, not missing implementation work". It belongs to the review's own records and should be dropped from the plan findings.
4. **Its search fix is loose.** "Definitions and calls in product code" is not a command anyone can run. The criterion needs an exact one.

#### Concessions

- **Variant 1's third finding is over-graded.** The behaviour is written at plan 152, so it is not absent in substance. "The user's own old entry" also implies reading it before removal, although it does not say so. It is a real gap in the checks: Medium.
- **Variant 1 missed the folder-wide run.** Variant 2 is right there.
- **Variant 1 did not raise the unverified stored shape of the gateway entry**, and said it did not check it.
- **Variant 1's fifth finding is narrower than it reads.** Source 80 says Claude Code's guide already describes these references for a project's `.mcp.json`. The real gap is `local` only.
- **Variant 1's labels are inconsistent.** It says "medium" in the text and `MINOR` in the findings block.

#### Per-point positions

| Point | Winner | Grade on the plan | Reason |
|---|---|---|---|
| S-001 card layout | Variant 1, slightly | Note | A "Fix" line per finding helps a reviser. No plan effect. |
| C-001 search check against the test | Both (variant 1's fix is closer) | **Blocking (Decision)** | The acceptance check at 166 cannot pass with the test at 137. |
| C-002 proof reuses output files | Variant 1 | **Blocking (Decision)** | The first line of the proof record decides whether the key change is built. |
| C-003 replaced-key message unchecked | Variant 1 for raising it | Medium | Behaviour is in the plan; test and read order are not. |
| C-004 message can be false | Variant 1 | Medium | Contradicts source 68 ("with a typed key"). No later step rests on it. |
| C-005 proof covers one setting location | Variant 1 | Medium | Only `local` is neither proven nor documented. |
| C-006 folder-wide run has no owner | Variant 2 | Medium | The command is sent (28), but no criterion or pull-request list (31) takes its result. |
| C-007 coverage record rows | Variant 1 (silent) | Not a plan finding | The plan delivers both obligations. |
| C-008 "seven of eight fail" | Variant 1 | Medium (for the weak assertion only) | The count holds. See below. |
| C-009 stored shape of the gateway entry | Neither | Medium | Unverified. Record it in Task 1. See below. |
| X-001 count of blocking findings | Neither | Two blocking | Both verdicts of FAIL are right. The count is 2. |

**C-008: the plan's count holds.** `test_dry_run_names_the_missing_variable` is one test with two cases. The older-entry case fails today because code 1188-1193 returns without naming the variable, so the test fails. The other six non-guard tests also fail on today's code. The count would break only if someone split the two cases into separate test cases, because today's fresh-install preview already names the variable (code 1226-1229). The real weakness is that the fresh-install case never checks the new "is not set" text.

**C-009: what the plan should do.**
- The comparison on `type` and `url` (plan 66, 72) is unconfirmed. The plan's own grounding file says so (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md:71`: "no real entry was read"), and the plan text does not.
- Task 1 already runs the real program in a throwaway profile, so one more command there records the shape.
- Medium, not blocking: the assumption may well be right, and nothing is lost if it is wrong.
- The first-pass card overstates the effect. A first install succeeds on the add's exit code without reading the entry (plan 72). Only a rerun that answers "already exists" would report a false failure.

#### Shared assumptions

- **A-001 (findings on the key change matter only if the proof succeeds): QUALIFY.** The findings apply only when Task 5 is built (plan 129). The plan is reviewed before the proof runs, so they keep their grades now. The leftover-file finding is not conditional, because it affects the proof itself. The search check is conditional (plan 166, "With `proof: succeeded`").
- **A-002 (the stored gateway entry has `type` = `sse` and `url`): QUALIFY.** It is plausible and unverified. The only `"type": "sse"` sample in the tests (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_retired_mcp.py:162`) holds a `command`, not a `url`, so it proves nothing. The guard test writes the assumed shape and cannot catch a wrong one.

#### Extra points

- **E-1 (can a key leak):** I found no leak with a successful proof. The command holds `NAME=${NAME}` (plan 151), the value is never read into it, and the re-register line prints only command and arguments (code 1184-1186). With a failed proof the key stays on the command line, which the plan states as open (22).
- **E-2 (can a working entry be deleted):** An unset variable deletes nothing, because the readiness check comes before removal (148). A failed add after removal does lose the old entry. The source accepts that (69) and the plan reports it (153). No finding.
- **E-3 (failed or unrun proof):** Consistent (22, 129, 168, 192, 197, 205). Task 8's dependency on Task 5 is met by the "not built" note. No finding.
- **E-4 (Windows):** `cmd /c` stays (111). The workflows in the repository run only on Ubuntu. Two Task 4 tests expect exit codes 127 and 126 with no Windows skip. Note; not run on Windows.
- **E-5 (other callers of the command runner):** All 15 callers are inside the installer file and read the exit code. The `except FileNotFoundError` lines (158, 170, 188) become unused but harmless. No finding.
- **One more, small:** plan 152 adds a read of the user's settings for a replaced entry. The re-register tests in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_mcp_tavily.py` (197-344) set no temporary home, so outside the plan's test prefix they would read the developer's real `~/.claude.json`. Source 162 requires a temporary home for every test. Medium.

#### Repair texts

**1. Search check (Blocking). Replace the first clause of plan 166:**
> With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing, and no line of `src/superclaude/cli/install_mcp.py` puts the value of a key variable into a command or an echoed line.

The `--include` also keeps compiled cache files from matching.

**2. Leftover files (Blocking). Insert between plan 45 and 46:**
> - Before the second run, delete every file the stand-ins wrote in the first run, so that a file present after the second run was written by the second run.

**3. Replaced-key message (both Medium findings). Replace plan 152:**
> - For a keyed server, the old entry is read with `read_user_mcp_entry` before any removal. After a successful add the step prints "keep `NAME` exported wherever Claude Code starts". When an older entry was replaced: if `claude mcp get` reported the user's settings and the entry read before the removal held a value for `NAME` that is not empty and not the reference text, it also prints "the stored key was replaced by a reference to `NAME`"; if that entry held no value or the reference text, it prints neither sentence about replacement; if the old entry was in another location or could not be read, it prints "the older registration was replaced by one with a reference to `NAME`". The old value is never printed.

**Add after plan 138, and change "eight" to "nine" on line 164:**
> - `test_replaced_typed_key_is_reported`: the variable is set, the user's entry in `.claude.json` holds `made-up-value-2` for it, the removal and the add succeed, and the fake add rewrites the entry to hold the reference text. The result is `True`; the output holds "the stored key was replaced by a reference to" and "exported wherever Claude Code starts", and not `made-up-value-2`. With an old entry that holds no value for the variable, the output does not hold "stored key was replaced".

**4. Local setting location. Insert after plan 43:**
> - Register a third stand-in, `proof-c`, with `--scope local` from the scratch folder and the same environment pair, and record what it wrote in the run with the variable set. This does not change the first line. If it did not receive the value, ask the coordinator before Task 5 is built.

**5. Folder-wide run. Add to Task 6's acceptance criteria after plan 182, and add the file to the pull-request list on plan 31:**
> - `./artifacts/t6-folder-run.md` holds the coordinator's log of `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, run after Tasks 2 to 6 with `TAVILY_API_KEY=made-up-value-1`; every selected test passes and none is named `live`. If the log has not arrived, the file says so and names the command that was sent.

**6. Dry-run assertion. Replace the end of plan 140:**
> once with no entry and once with an older entry, both inside the one test: exit code 0, the output holds `TAVILY_API_KEY is not set`, and no `add` and no `remove` was recorded.

**7. Gateway entry shape. Insert after plan 43:**
> - In the same scratch profile, run `claude mcp add --scope user --transport sse airis-mcp-gateway http://localhost:9400/sse` (nothing needs to listen there) and copy the stored entry into `./artifacts/t1-proof.md` under the heading `sse entry`. This does not change the first line.

**Add `Depends on: Task 1` to Task 2, and append to plan 72:**
> The keys `type` and `url` are an assumed stored shape that no file of the repository shows. When `./artifacts/t1-proof.md` records another shape, the comparison and the test entries use the recorded one. When it records none, the pull request lists the shape as not checked.

**8. Test home. Append to plan 161:**
> `_patch_already_installed` also sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under `tmp_path`.

**Not checked:** I ran no tests or commands, did not observe how the real Claude Code program stores or starts servers, and did not open the source's coverage record behind variant 2's third finding.

### Variant 2 Advocate (reviewer-2-card, sonnet)

#### Position summary

The plan has two blocking defects: the old-function search that can never come up empty (both cards) and the proof run that can read leftover files (card 1 only; my card missed it). The rest are Medium or notes, so card 1's count of three blockers is one too many and my card's count of one is one too few.

Files cited below:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `source.md` in the same folder
- "installer": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

#### Steelman of variant 1

A plan review should find where following the plan exactly gives a wrong result that still passes its own checks. Card 1 found two such places that my card missed entirely:
- The proof that decides whether the key work is built can be satisfied by files left from the first run.
- A message the source requires has no test, and the order it depends on is only implied.

It also noticed that the message can be false (installer:699-706 lets a person register with no key), and that only one of the three settings locations is proven. All four observations are correct on the files.

#### Strengths claimed

1. **The search check is a real blocker.** Plan:137 requires a test that names `prompt_for_api_key`, and plan:166 requires a search of `src/` and `tests/` for that name to print nothing.
2. **Only my card raised the folder-wide run among the two** (the first-pass card also had it). Source:128 makes it acceptance check 1. Plan:28 sends it to the coordinator, but no task criterion reads or saves the result. The last recorded passing run (plan:182) covers six named files.
3. **The grading is disciplined.** It marked blocking only the defect that stops an acceptance check from passing.
4. **The coverage gaps it reports are real.** No row in `inferred-requirements.md` covers "Read it with the existing `read_user_mcp_entry`" (source:38) or "All are in `tests/cli/test_mcp_honest_results.py`" (source:137).

#### Weaknesses identified in variant 1

1. **The third blocker is over-graded.** The required message is in the plan (plan:152), so nothing required is absent. "The user's own old entry" can only be read before it is removed. The missing test is real, but the source's test table does not ask for one.
2. **"Read after the add... always suppresses the message" is overstated.** `read_user_mcp_entry` reads only the top-level user entry (installer:744-757). That claim holds for user scope, not for `--scope local` or `project`.
3. **No fix is given for the false message or the single-location proof.**
4. **The stored shape of the gateway entry is not examined.** Card 1 says it did not check it. My card did not either.
5. **The dry-run point is half checked.** It did not notice that the dry-run cases of the key test also pass on today's code, because today's output already masks the value (installer:1282-1292).

#### Concessions

- My card missed the leftover-file defect, the untested message, the false message and the proof's single location.
- It raised neither the dry-run failure count nor the gateway entry shape.
- My third finding is about the review's own coverage record. It changes nothing in the plan and should be a note at most.
- Card 1's fix for the search (search `src/` only) is simpler and more exact than mine. It is enough, because `monkeypatch.setattr` on a missing attribute raises, so a stale test fake would fail anyway.
- Labelling non-blocking findings "MAJOR" in my findings block is confusing.

#### Per-point positions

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

#### Shared assumptions

- **A-001: QUALIFY.** The Task 5 findings only bite if the proof succeeds. They must still be fixed in the plan now, because no further plan review is scheduled between the proof and Task 5. The proof, folder-wide run and gateway findings apply in every case.
- **A-002: QUALIFY.** `type` = `sse` plus `url` is a reasonable working guess, not a fact. Nothing in the repository shows it. The `"type": "sse"` at `tests/cli/test_install_retired_mcp.py:162` is a made-up entry. I did not check Claude Code's documentation.

#### Extra points

- **E-1 (key exposure): no new finding.** The add command carries the reference (plan:151). The "old to new" line shows only command and arguments, not stored variables (installer:1183-1187). Echoing `claude`'s error text (installer:1206-1213, 1305-1306) is existing behaviour. Any repair that reads the old entry must never print the value.
- **E-2 (losing a working entry): no new finding.** The readiness gate sits before the removal (plan:148). A failed add after removal does lose the entry, which the source accepts and requires a message for (source:69).
- **E-3 (proof failed or not run): consistent.** Plan:22, 129, 168, 192 and 205 agree.
- **E-4 (Windows): note.** Windows keeps `cmd /c` (installer:136-139, plan:111), so "without a shell" at plan:15 and plan:205 is untrue there. The test workflow runs on Ubuntu only.
- **E-5 (other callers and tests): notes.**
  - `tests/recommend/test_plugin_eval.py:24-36` calls the changed installed-server check without a fake. It still passes, and no task runs it.
  - Plan:103 says 15 call sites; after Task 3 there are 14.
  - The two Tavily test helpers do not isolate `CLAUDE_CONFIG_DIR`, although the new entry read will look there. The plan's test command sets a throwaway home, so this is a note.

#### Repair texts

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

## Round 2: Rebuttals

### Variant 1 Rebuttal (fresh advocate, sonnet)

#### Response to criticisms

Files used (short names below):
- **plan:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- **source:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- **installer:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

1. **"The third blocker is over-graded." Conceded: Medium.** The message about the replaced key is stated at plan:152, so nothing required is missing. None of the source's listed tests (source:141-158) checks it.
2. **"'Read after the add always suppresses the message' is overstated." Partly conceded.** It holds when the new entry is written to the user's settings, which is the default (`src/superclaude/cli/main.py:322`, installer:1111). With `--scope local` or `project`, a read of the user's entry does not see the new one. The defect stays: the plan never says to read before the removal.
3. **"No fix for the false message or the single settings location." Conceded.** Repairs are below.
4. **"The stored shape of the gateway entry was not examined." Conceded.** The card said so. The plan's grounding file (`artifacts/codegraph-grounding.md:71`) says no real entry was read.
5. **"The dry-run point is half checked." Conceded.** My Round 1 line "the count holds" was also incomplete: it checked only one of the two dry-run tests.

#### Checks of the other side's new claims

**(a) The dry-run cases of the key-leak test pass on today's code: right.** In a dry run the value is masked to `***` (installer:1282-1292) and no add is run. The older-entry dry run returns even earlier (installer:1188-1193). If the test is split into cases, plan:164 ("the others failing") is literally false for those cases. Plan:27 gives the executor a way to report that, so it is Medium.

**(b) `tests/recommend/test_plugin_eval.py` calls the changed check without a fake: right, but minor.** Lines 24-36 reach `check_mcp_server_installed` through `plugin_eval.py:49`, with no fake. No task runs that file, but the full run before the first commit does (plan:28). It already starts the real `claude` today, and it should still pass. No plan finding.

**(c) 15 call sites become 14 after Task 3: right.** I counted 15 calls of `_run_command`. Task 3 removes the one at installer:554. No acceptance check uses the number, so it is a Note.

**(d) "Without a shell" is untrue on Windows: right.** Plan:111 keeps `cmd /c` there, and `cmd` is a shell. Plan:15 and the changelog sentence at plan:205 say otherwise. It is a Note (wording).

**(e) The two Tavily test helpers do not isolate the settings folder: partly right.** Neither does (test file lines 60-74 and 171-194). Only the second reaches the new read, because the first reports no older entry.

**My own side's claim about the real settings file: true only outside the plan's prefix.** The prefix at plan:25 removes `CLAUDE_CONFIG_DIR` and sets a throwaway `HOME`, so it already prevents this for runs on this machine that use it. Plain runs by another contributor would still read their file. Three tests are affected (lines 197, 262, 321), not the whole 197-344 range. The read changes nothing and the repaired message never prints the value.

#### Updated per-point positions

| Point | Final grade | Agree with other side | Reason |
|---|---|---|---|
| S-001 card layout | Not a plan finding | Yes on effect | It is about the cards. |
| C-001 search check against the required test | **Blocking (Decision)** | Yes | Plan:137 and plan:166 cannot both hold. |
| C-002 proof can read leftover files | **Blocking (Decision)** | Yes | Plan:49 needs `proof-b` started in the second run, and the first run's file can fake that. This decides whether Task 5 is built. |
| C-003 replaced-key message unchecked, read order unstated | Medium | Yes | The behaviour is stated; the order and the test are not. |
| C-004 the message can be false | Medium | Yes | Source:68 limits it to an entry with a typed key. |
| C-005 `local` settings location unproven | Medium | Yes on grade, no on repair | Source:54 chose the user's settings on purpose, so disclose the gap instead of widening the proof. |
| C-006 folder-wide test run has no owner | Medium | Yes | Source:128 requires it, and no task records its result. |
| C-007 rows missing from the review's coverage record | Not a plan finding | Yes in substance | The plan delivers both obligations. |
| C-008 dry-run cases and failure count | Medium | Yes | See (a). The fresh dry run also never checks "is not set". |
| C-009 stored shape of the gateway entry | Medium | Yes | Unverified, and the tests write the same guess. A wrong guess fails loudly and loses nothing. |
| X-001 number of blocking findings | Two (C-001, C-002) | Yes | Both FAIL verdicts stand. |
| A-001 key-change findings depend on the proof succeeding | Not a separate finding | Yes (qualify) | Fix the plan now. The proof, test-run and gateway findings apply either way. |
| A-002 gateway entry has `type` and `url` | Covered by C-009 | Yes (qualify) | A working guess, not a fact. |
| Extra: test settings folder | Medium | No (they say Note) | Source:162 asks for a temporary home in every test, and this is test behaviour, not wording. |

#### Final repair texts

**C-001, replace the first clause of plan:166.** Both sides have the same command; I take theirs with its short reason.
> With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing (the tests may name the removed function)

Keep the rest of the line.

**C-002, add a bullet between plan:44 and plan:45.** I take theirs: it also says what a missing file means.
> - Start each stand-in with its own name as the first argument. Before each of the two runs, delete the files `proof-a` and `proof-b` in the scratch folder. A file that does not exist after a run means that server was not started in that run.

**C-003 and C-004, replace plan:152.** Theirs, plus the case where the read fails.
> - After a successful add of a keyed server the step also prints "keep `NAME` exported wherever Claude Code starts". Before removing an older entry that `claude mcp get` reports in the user's settings, it reads that entry with `read_user_mcp_entry` and keeps only a yes or no: does its `env` hold a non-empty value for `NAME` other than the text `${NAME}`? After a successful add it prints "the stored key was replaced by a reference to `NAME`" only on yes. For an older entry of another or unrecognised scope, or when the read failed, it prints "the older registration was replaced by one that refers to `NAME`". The old value is never printed or put into a command.

**Add after plan:142.** Their fake is better than mine: deleting the entry on `remove` catches any late read. This is the only added test; without it the read order has no check.
> - `test_replaced_typed_key_is_reported` (both servers): the variable is set, `claude mcp get` reports an older command in the user's settings, the entry in `.claude.json` holds `NAME` = `made-up-old-value` in its `env`, and the fake deletes that entry on `remove`. The result is `True`; the output holds "the stored key was replaced by a reference to" and "exported wherever Claude Code starts", and not `made-up-old-value`. A second case whose old entry has no `NAME` does not print "stored key was replaced".

**C-008, replace the end of plan:140** (from "once with no entry"). I take mine: it keeps both cases in one test.
> once with no entry and once with an older entry, both inside the one test: exit code 0, the output holds `TAVILY_API_KEY is not set`, and no `add` and no `remove` was recorded.

**Replace plan:164** (merged with the new test).
> - With `proof: succeeded`: `./artifacts/t5-failing.md` is the summary of one run of the nine tests above on the code before the fix. `test_up_to_date_keyed_server_is_left_alone`, the dry-run cases of `test_key_from_the_environment_never_reaches_a_command` and the no-key case of `test_replaced_typed_key_is_reported` are guards and pass; the others fail.

**C-005, in plan:31 replace "and say what was not checked".** Smaller than either side's third stand-in server, and adds no work the source did not ask for.
> and say what was not checked, including, with `proof: succeeded`, that the reference was proven only for the user's settings and not for `--scope local`

**C-006, add after plan:182.** Theirs, with the task range matching plan:182.
> - `./artifacts/t6-acceptance.md` quotes the coordinator's log of `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, run after Tasks 2 to 6 with `TAVILY_API_KEY=made-up-value-1`, and it passes. If the log has not arrived, the file says so and names the command that was sent.

**C-009, add after plan:46.** Theirs, moved after the two proof runs so that a server with nothing listening cannot disturb them. It stays because it checks an assumption a required behaviour rests on.
> - Then, in the same scratch user settings, run `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse` twice. Record the stored entry's keys and values, and the second call's exit code and error text.

**Add "Depends on: Task 1" to Task 2, and append to plan:72:**
> If Task 1 recorded other keys or another "already exists" text, use the recorded ones. If Task 1 did not run, the task's notes and the pull request say that the stored form of the entry was not checked.

**Test settings folder, append to plan:161.** One fixture instead of changing helper signatures.
> `tests/cli/test_install_mcp_tavily.py` also gets an autouse fixture that sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under `tmp_path`.

**Notes (optional wording):**
- plan:15 and plan:205: add "on macOS and Linux" to the "without a shell" sentences.
- plan:103: "It has 15 call sites today, 14 once Task 3 is done".

#### Remaining disagreements

- **Test settings folder:** I grade it Medium with a one-fixture repair; they grade it a Note with no repair.
- **`--scope local` repair:** they (and my own Round 1) add a third stand-in server. I now prefer one disclosure sentence. The risk left open: if Claude Code does not fill in the reference for `local`, that server gets no working key while the installer reports success.
- **Card layout and coverage record:** label differences only, with no effect on the plan.
- **No disagreement** on the two blocking defects or the FAIL verdict.

One limit of the repaired message: an old `local` or `project` entry with a typed key gets the neutral sentence, not the source's wording, because the installer cannot read those entries. I ran no tests or commands and did not check how the real Claude Code program stores, expands or starts servers.

### Variant 2 Rebuttal (fresh advocate, sonnet)

| Status | Result |
|---|---|
| DONE | Answered the other side's criticisms, checked each of their repair texts against the plan, source and code, and settled both open disagreements. |
| NEXT | Apply the repair texts, using the corrected versions below where I did not accept theirs. |

Files cited:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `source.md` in the same folder
- "installer": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

#### Response to criticisms

1. **My card missed that the proof can read files left from the first run.** Conceded. Nothing in plan:42-46 clears them, and plan:49 can be satisfied by them.
2. **My card missed both problems with the "stored key was replaced" message.** Conceded. The 18 listed tests do not cover the message source:68 requires.
3. **My third finding (rows missing from the review's own coverage record) is not a plan defect.** Conceded.
4. **My fix for the old-function search was too loose.** Conceded. I accept the exact command.

Their new checks from round 2 hold, with one correction. Under their own new wording of plan:152, only two Tavily tests reach the new settings read, not three. The third (`tests/cli/test_install_mcp_tavily.py:321-344`) has a project-level entry. The grade does not change.

#### Review of the final repair texts

**1. Old-function search, plan:166.** ACCEPT word for word. Test leftovers would still be caught, because replacing a missing function in a test raises an error.

**2. Delete the proof files before each run, between plan:44 and plan:45.** ACCEPT word for word.

**3. Replaced-key message, plan:152.** CORRECTED. Their text drops the source's sentence for an old project or local entry that holds a typed key, and source:68 requires it. A conditional form keeps the required words and is never false.

> - After a successful add of a keyed server the step also prints "keep `NAME` exported wherever Claude Code starts". Before removing an older entry that `claude mcp get` reports in the user's settings, it reads that entry with `read_user_mcp_entry` and keeps only one of three answers: typed key (its `env` holds a non-empty value for `NAME` other than the text `${NAME}`), no typed key (the entry was read and holds no such value), or unknown (another or unrecognised scope, or the entry was not found or could not be read). When an older entry was replaced and the add succeeded, it prints "the stored key was replaced by a reference to `NAME`" for a typed key, nothing about replacement for no typed key, and "if the older registration held a typed key, the stored key was replaced by a reference to `NAME`" for unknown. The old value is never printed or put into a command.

**4. New test after plan:142.** ACCEPT word for word. It fits the fix order: the read happens after the readiness check (plan:148) and before removal, and a late read fails because the fake has already deleted the entry. It matches the typed-key row at source:68 and still passes with my text in repair 3. It uses made-up values only.

**5. Dry-run assertion, plan:140.** ACCEPT word for word. Both cases now fail on today's code, and the planned message holds the asserted words.

**6. Failing-first criterion, plan:164.** CORRECTED. "Nine tests" is right: there are eight today (plan:135-142) plus one. The guard list names the right passes. But the plan never says the dry-run runs or the no-key case are separate test cases. If the executor writes each test as one function, they cannot "pass", and the criterion cannot be met.

> - With `proof: succeeded`: `./artifacts/t5-failing.md` is the summary of one run of the nine tests above on the code before the fix. The only passes it shows are guards: `test_up_to_date_keyed_server_is_left_alone` and, where they are separate cases, the dry-run cases of `test_key_from_the_environment_never_reaches_a_command` and the no-key case of `test_replaced_typed_key_is_reported`. Every other case fails.

**7. Disclosure in the pull request text, plan:31.** CORRECTED. Project-level registration is not proven either.

> and say what was not checked, including, with `proof: succeeded`, that the reference was proven only for a server in the user's settings, not for `--scope local` or `--scope project`

**8. Folder-wide test run, after plan:182.** ACCEPT word for word. The command already goes to the coordinator (plan:28), so this adds no new run.

**9. Record the stored gateway-type entry, after plan:46.** ACCEPT the bullet word for word. Running `claude mcp add` twice stays within plan:23: the coordinator is asked before Task 1 starts the real program, so these commands are part of that question and should be named in it. They use the scratch profile, install nothing and need no key. Their results need an owner in the criteria, so also append to plan:52:

> With `succeeded` or `failed` it also holds the stored `proof-sse` entry and the second add's exit code and error text.

**10. "Depends on: Task 1" for Task 2, and the addition to plan:72.** CORRECTED: do not add the dependency line.
- Task 1 already comes first in the plan.
- The line sits badly under the heading "Honest results that need no proof" (plan:56).
- If Task 1 ended unfinished, the line could hold Task 2 back, against source:56: "The rest of this work still ships."
- I found no rule in the implement skill that says how such a line is enforced.

Their sentence "If Task 1 did not run" is also off, because Task 1 always writes a record. Append to plan:72 instead:

> When `./artifacts/t1-proof.md` holds a stored entry with other keys or another "already exists" text, the comparison and the test entries use the recorded ones. When it holds no stored entry, the task's notes and the pull request say that the stored form of the entry was not checked. This task ships whatever the record's first line says.

**11. Temporary home for the Tavily tests, after plan:161.** ACCEPT word for word. All outside programs in that file are faked, and a missing settings folder reads as empty.

**12. Wording notes, plan:15, plan:103 and plan:205.** ACCEPT.

No repair puts a real key anywhere or adds a command that runs on the shared machine without the coordinator being asked.

#### Remaining disagreements settled

- **Temporary home for the Tavily tests: I now agree, Medium with their one fixture.** Source:162 requires a temporary home in every test, and the key change makes some of these tests read the settings file. Nothing is changed or printed, so it does not block.
- **Unproven local setting: I now agree with one disclosure sentence, with project added (repair 7).** Source:54 chose the user's settings for the proof on purpose. A third stand-in server adds a new decision branch the source did not ask for. The remaining risk: a local or project server could get no working key while the installer reports success.

#### Final per-point positions

| Point | Final grade | Agree with other side | Reason |
|---|---|---|---|
| Card layout (S-001) | Not a plan finding | Yes | About the cards only. |
| Search check against the required test (C-001) | Blocking (Decision) | Yes | Plan:137 and plan:166 cannot both hold. |
| Proof can read leftover files (C-002) | Blocking (Decision) | Yes | The result decides whether the key change is built. |
| Replaced-key message has no test or read order (C-003) | Medium | Yes | The behaviour is in the plan; the check and order are not. |
| Message can be false (C-004) | Medium | Yes on grade, not on wording | See repair 3. |
| Local setting not proven (C-005) | Medium | Yes | Disclose it, including project. |
| Folder-wide run has no owner (C-006) | Medium | Yes | Source:128 requires it and no task records it. |
| Coverage record rows (C-007) | Not a plan finding | Yes | The plan delivers both obligations. |
| Dry-run cases and failure count (C-008) | Medium | Yes | Criterion wording corrected in repair 6. |
| Stored gateway entry unverified (C-009) | Medium | Yes | A wrong guess fails loudly and loses nothing. |
| Number of blocking findings (X-001) | Two | Yes | Both FAIL verdicts stand. |
| Key findings depend on the proof succeeding (A-001) | Not a separate finding | Yes | Fix the plan now. |
| Gateway entry assumption (A-002) | Covered by C-009 | Yes | A guess, not a fact. |
| Temporary home for Tavily tests | Medium | Yes | See above. |

#### Still open

- No grade is in dispute.
- The other side has not seen my corrections to repairs 3, 6, 7, 9 and 10.
- **One new item, outside the debated points (Medium).** Task 6 removes the only use of `pytest` in `tests/cli/test_install_mcp_tavily.py` (line 371), but plan:177 only mentions removing `os`. If the new fixture from repair 11 is not built, `import pytest` is left unused and the lint check would flag it. Fix: have plan:177 remove `os` and `pytest` when nothing else uses them.

I ran no tests or commands and did not check how the real Claude Code program stores, expands or starts servers.

## Round 2.5: Invariant Probe

14 items probed: 9 UNADDRESSED (2 HIGH, 6 MEDIUM, 1 LOW) and 5 ADDRESSED as the fault-finder returned them. Table in invariant-probe.md.

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-002
These invariant violations must be resolved before convergence can be declared.
Action taken: a further debate round (Round 3) on the nine unaddressed items.

## Round 3: The probe's unaddressed items

### Variant 1 Advocate (fresh advocate, sonnet)

| Status | Result |
|---|---|
| DONE | Checked all nine open items against the plan, the source, the installer and the tests. One is blocking: the proof could pass even if the real key ends up stored. |
| NEXT | The team lead merges the repairs below with the ones already agreed. |

Short names used below:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `source.md` in the same folder
- "installer": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

#### Round 3 positions

##### INV-001: ACCEPT, Blocking (Decision)
**Reason:** A Claude Code that fills in the variable while adding the server, and also fills in references at start, would still end "proof: succeeded". The proof adds the servers before it exports the variable (plan:43, then plan:45), while the installer adds with it set (plan:148, plan:151). The plan notes and records the stored text (plan:44, plan:52), but the success rule ignores it (plan:49), against source:60 ("registers the text `NAME=${NAME}`, never the value"). My card missed this.

**Goes into:** a new finding about the proof's success rule.

**Repair:** at plan:43, replace "Register it twice in the user's settings with the real program:" with:
> With `SC_PROOF_VALUE=made-up-proof-value` exported (the installer also adds with the variable set), register it twice in the user's settings with the real program, passing `${SC_PROOF_VALUE}` in single quotes so that the shell does not fill it in:

Replace plan:49 with:
> The proof succeeded only when the stored value of `proof-a` in `config/.claude.json`, read right after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set and `proof-b` was started in the run with the variable unset.

The single quotes matter: once the variable is exported first, an unquoted form would store the value and fail the proof wrongly.

##### INV-002: QUALIFY, Medium
**Reason:** The claim is right: the agreed fallback sentence ("if the older registration held a typed key, the stored key was replaced by a reference to `NAME`") contains the words the new test looks for. The plan's required behaviour is still correct and only the test is too loose, so it ranks with the other gaps in that test (source:68, agreed repairs 3 and 4).

**Goes into:** the repair of the replaced-key message (C-003/C-004).

**Repair:** in the new test added after plan:142, replace "and not `made-up-old-value`" with:
> and holds neither "if the older registration held" nor `made-up-old-value`

##### INV-003: ACCEPT, Medium
**Reason:** Neither test case reaches the "unknown" answer. The existing project-scope test (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_mcp_tavily.py:321-344`) checks only which scope is removed, not the message.

**Goes into:** the repair of the replaced-key message (C-003/C-004).

**Repair:** append to the same new test:
> A third case, where `claude mcp get` reports the older command with `Scope: Project config` and `.claude.json` holds no user entry: the result is `True` and the output holds "if the older registration held a typed key".

The test count stays nine, and this case fails on today's code like the typed-key case.

##### INV-004: QUALIFY, Medium
**Reason:** The installer looks for "already exists" only in the error output (installer:470). "Error text" in the agreed proof step already means that, but a returned log can merge the two output streams, so the record should say which one carried the text.

**Goes into:** the repair of the stored gateway entry (C-009).

**Repair:** in the agreed bullet after plan:46, replace "and the second call's exit code and error text." with:
> and the second call's exit code, its error text, and whether that text came on standard output or standard error (save the two to separate files in the scratch folder).

Append to the agreed addition at plan:72:
> If the record shows the "already exists" text on standard output, the code reads that stream and the test fake answers on it.

##### INV-005: ACCEPT, Medium
**Reason:** The agreed addition to plan:52 demands a stored entry, while the agreed addition to plan:72 allows there to be none. If the add is refused, the plan:52 check cannot be met.

**Goes into:** the repair of the stored gateway entry (C-009).

**Repair:** replace the agreed addition to plan:52 with:
> With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says that none was stored and why, and the second add's exit code and error text when it ran.

##### INV-006: ACCEPT, Medium
**Reason:** Plan:148 and source:60 both say "set and not empty", but no test sets an empty value (plan:135-142). A build that only checks that the name exists would pass and could replace a working entry with a reference to nothing. The plan states the right behaviour, so this is a missing test case.

**Goes into:** a small new finding.

**Repair:** at plan:136, replace "the variable is not set and `claude mcp get` shows an older command." with:
> the variable is not set (first case) or set to an empty string (second case), and `claude mcp get` shows an older command.

Both cases fail on today's code, so the failing-first rule at plan:164 still holds.

##### INV-007: QUALIFY, Medium, separate follow-up (outside this source)
**Reason:** The fact is right: the "old to new" line prints the old command and arguments (installer:1184-1187, built at :596-621), and for HTTP servers the header values too (:1160-1171), which the fault-finder missed. The installer's own key goes in an environment setting (:1238), which that line never reads, and I found no key-in-URL registration form in the repository outside `.dev`. The source covers keys the installer puts into commands (source:25-26, source:60-81) and says nothing about printing a hand-made entry. The "no key in any log line" rule (source:200, plan:24) is about how this work is carried out.

**Goes into:** a follow-up note, with no behaviour change. The fault-finder's fix would clash with "the existing preview lines are kept" (plan:150) and would miss the HTTP headers.

**Repair:** append to plan:32:
> Also not part of this work, and a follow-up: the re-register line prints an older entry's command, arguments and, for an HTTP server, header values, so a key typed there by hand reaches the output, as it does today. The pull request text says so.

##### INV-008: QUALIFY, Medium
**Reason:** The pull request list omits the folder-wide test record (plan:31). "Stays unproven without anyone seeing it" is overstated, because plan:31 already requires "say what was not checked" and source:128 is a named acceptance check.

**Goes into:** the repair of the folder-wide run (C-006).

**Repair:** at plan:31, after "the passing run `./artifacts/t6-passing.md`," insert:
> the folder-wide run `./artifacts/t6-acceptance.md` (saying "not run" when no log arrived),

##### INV-009: QUALIFY, Medium
**Reason:** Both edge cases are real: the entry check stops at "is it an object" (installer:757), and the caller does not catch the error a non-object `env` would raise (:1442), although that happens before any removal. The proposed rule "anything starting with `${` is not a typed key" is wrong for `${NAME:-made-up-old-value}`, which holds a typed key as its default, so such values should count as unknown.

**Goes into:** the repair of the replaced-key message (C-004).

**Repair:** in the agreed replacement for plan:152, replace the bracketed definitions of the three answers with:
> typed key (its `env` holds for `NAME` a non-empty text that does not start with `${`), no typed key (the entry was read and `NAME` is absent, empty or exactly `${NAME}`), or unknown (another or unrecognised scope, the entry was not found or could not be read, its `env` is not an object, or the value starts with `${` and is not exactly `${NAME}`)

#### Items where I expect disagreement
- **Loose test wording (INV-002):** the fault-finder rates it HIGH. I rate it Medium, the same as the earlier finding that there was no test at all.
- **Printing an old hand-typed key (INV-007):** the other side may call it blocking because a secret can reach the screen. I say following the plan exposes nothing that today's code does not, so it is a follow-up.
- **The proof's success rule (INV-001):** someone may argue the behaviour is unlikely. The proof exists to check this rather than assume it, and the fix is two sentences.

#### Not checked
I ran no commands or tests and did not observe how the real Claude Code stores, fills in or reports registrations, including which output stream carries "already exists". I did not read the registry tests (`tests/cli/test_install_mcp_registry.py`) or the retired-server tests (`tests/cli/test_install_retired_mcp.py`), because none of these nine items depends on them.

### Variant 2 Advocate (fresh advocate, sonnet)

| Status | Result |
|---|---|
| DONE | Checked the fault-finder's nine open items against the plan, the source, the installer and the tests: six accepted, three qualified, none rejected. One new blocking finding. |
| NEXT | Apply the repair texts below on top of the agreed Round 2 repairs. |

Short names used below:
- **plan**: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- **source**: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- **installer**: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

#### Round 3 positions

##### INV-001: ACCEPT, Blocking (Decision)
Reason: Yes, the proof can end `proof: succeeded` while the installer's real add stores the key. The plan registers the test servers (plan:43) before the variable is exported (plan:45), but the installer only adds while the variable is set (plan:148, :151) and `claude` inherits it (installer:147). The plan records the stored text (plan:44, :52), but the success rule at plan:49 never uses it.

If Claude Code fills the variable in at add time, the key lands in the settings file while the guide and the message say it did not (plan:190, source:60, :68). How it really behaves is unknown, which is why the proof exists (source:50-56).

Goes into: new finding.

Repair: at plan:43, replace "Register it twice in the user's settings with the real program:" with:
> With `SC_PROOF_VALUE=made-up-proof-value` exported, as it is when the installer runs its add, register it twice in the user's settings with the real program:

In the same bullet, after "given as literal text", add:
> (in single quotes, so that the shell does not fill it in)

Replace plan:49 with:
> The proof succeeded only when the stored value of `proof-a`, read after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set, and `proof-b` was started in the run with the variable unset.

Both changes are needed. Checking the stored text alone proves nothing if the variable was unset when the server was added.

##### INV-002: QUALIFY, Medium
Reason: The gap is real. The agreed hedged sentence ("if the older registration held a typed key, the stored key was replaced by...") contains the words the new test looks for, so a build that hedges for a known typed key passes. It is not high: plan:152 as repaired states which sentence goes where, and a weak check cannot outrank the missing check we graded Medium.

Goes into: repair of C-003/C-004 (the replaced-key message).

Repair: in the new test added after plan:142, in the typed-key case, after "and not `made-up-old-value`", add:
> The output does not hold "if the older registration held".

##### INV-003: ACCEPT, Medium
Reason: Neither case of the new test reaches the "unknown" answer. The one existing project-settings test (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_mcp_tavily.py:321-344`) checks only which settings the removal targets, so a build that prints the definite sentence for a project entry passes.

Goes into: repair of C-003/C-004.

Repair: add to the same test:
> A third case, where `claude mcp get` reports `Scope: Project config` and the user's own entry of the same name holds `NAME` = `made-up-old-value`, prints "if the older registration held a typed key" and not `made-up-old-value`.

The user entry matters. Without it, a build that ignores the reported settings location would find no entry, hedge by accident and pass.

##### INV-004: ACCEPT, Medium
Reason: The installer looks for "already exists" only in the error output (installer:470), and plan:72 keeps that. The agreed record says "error text", which a merged log satisfies without showing which output carried it. A wrong guess makes every rerun report failure, loudly and with nothing lost.

Goes into: repair of C-009 (the stored gateway entry).

Repair: in the bullet after plan:46, replace "and the second call's exit code and error text" with:
> and the second call's exit code, standard output and error output, each kept apart

Append to the agreed addition at plan:72:
> The "already exists" text is looked for in the output that carried it, and the test fake puts it there.

##### INV-005: ACCEPT, Medium
Reason: The agreed addition to plan:52 demands a stored `proof-sse` entry, while the agreed addition to plan:72 allows that there is none. If the add is refused, the criterion cannot be met.

Goes into: repair of C-009.

Repair: replace the agreed sentence appended to plan:52 with:
> With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says why none was stored, and, when the second add ran, its exit code and its two outputs.

##### INV-006: ACCEPT, Medium
Reason: "Set and not empty" is stated at plan:148 and source:60, but no case at plan:135-142 sets an empty value. A build that only checks that the name exists would pass, then remove a working entry and register a reference to nothing.

Goes into: new finding (same kind as C-003: behaviour stated, check missing).

Repair: at plan:136, replace "(both servers)" with:
> (both servers; each with the variable unset and with it set to an empty string)

No new test, so the count of nine holds. The new case fails on today's code because an empty value leads to the key prompt (installer:694-699), which the test forbids.

##### INV-007: QUALIFY, Medium, separate follow-up
Reason: The re-register line does print the old command and its arguments (installer:1184-1192). Stored environment values are not part of it (installer:606-621), so a key shows only if someone typed it into an argument by hand.

The behaviour is unchanged by this work and matches none of the source's audit statements (source:19-24). The source's aim is keys out of every command (source:15), so this is outside this part.

The proposed fix is also incomplete: web-address servers print their header values on the same line (installer:1160-1171).

Goes into: follow-up, recorded in the plan only. No code change and no new issue.

Repair: append to plan:32:
> Also not part of this work: the re-register line prints an older entry's command, arguments or headers as it does today (`src/superclaude/cli/install_mcp.py:1184-1192`), so a key typed into one of them by hand would be printed. It stays a follow-up.

##### INV-008: ACCEPT, Medium
Reason: The agreed record file can be satisfied by saying the log has not arrived, and plan:31 does not list that file for the pull request. The folder-wide run required at source:128 could stay unrun without a reader seeing it.

Goes into: repair of C-006 (the folder-wide run).

Repair: in plan:31, after "the passing run `./artifacts/t6-passing.md`,", insert:
> the folder-wide run `./artifacts/t6-acceptance.md` (write "not run" when no log has arrived),

##### INV-009: QUALIFY, Medium
Reason: Both faults are real. A value that points at another variable would be called a typed key, and an `env` that is not an object would crash before the removal (installer:756-757, :1442). The proposed rule is wrong for one case: `${NAME:-x}` carries a fallback value that can itself be a typed key, so calling it "no typed key" can hide a real replacement. Treating it as unknown is never false.

Goes into: repair of C-003/C-004.

Repair: in the corrected plan:152 text, replace the three answer definitions with:
> typed key (its `env` is an object whose value for `NAME` is non-empty text that does not start with `${`), no typed key (the entry was read and has no `env`, no `NAME`, an empty value or exactly `${NAME}`), or unknown (another or unrecognised scope, an entry that was not found or could not be read, an `env` that is not an object, a value that is not text, or any other value that starts with `${`)

#### Items where I expect disagreement
- **INV-001:** someone may call it unlikely that Claude Code fills the variable in at add time. Nobody has observed it either way, and the proof is there to settle exactly that. With it, there are three blocking findings, not two.
- **INV-002:** the fault-finder rates it high; I rate it Medium. The one-line repair is the same either way.
- **INV-007:** a strict reader could apply the coordinator's "no key or token value in any ... log line" (source:200) to this output. I read it as a rule for this work's commands, tests and records, as plan:24 does. If it covers product output, the fix must handle headers too.
- **INV-009:** I reject the proposed "anything starting with `${` is not a typed key".

#### Not checked
I ran no commands or tests and changed no file. I did not observe how the real Claude Code program fills in, stores or reports a registration. I did not look at Windows. All grades that depend on Claude Code's behaviour are from reading the plan and code only.

### Result of Round 3

Both advocates give the same grade to all nine items; none is rejected. INV-001 is a new blocking finding (Blocking, Decision): the proof's success rule. INV-002, INV-003 and INV-009 go into the repair of the replaced-key message, INV-004 and INV-005 into the repair of the stored gateway entry, INV-008 into the repair of the folder-wide run, INV-006 is a new Medium finding (the empty variable), and INV-007 is a Medium finding outside the source that the plan names as a follow-up. Where the two repair texts differed in wording, the judge uses the stricter one (for INV-003 and INV-009 the second advocate's, for INV-001 the first advocate's single sentence with the single quotes). After Round 3: 0 UNADDRESSED (0 HIGH). No HIGH-severity UNADDRESSED invariant: convergence is not blocked.

## Scoring Matrix

"Plan" means `.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`; "source" means `source.md` beside it; "installer" means `src/superclaude/cli/install_mcp.py`.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 2 (layout), no finding | 75% | Variant 1 has no card header and no "In plain words" section. Both advocates: about the cards only, no finding on the plan. |
| C-001 | L2 | Both (same finding) | 97% | Blocking (Decision). Plan line 166 requires a search for `prompt_for_api_key` over `src/` and `tests/` to print nothing, and plan line 137 requires a test under `tests/` that names it. Raised by both cards; blind calibration 0.90 and 0.80. Repair: search `src/` only. |
| C-002 | L3 | Variant 1 | 93% | Blocking (Decision). The stand-in servers of Task 1 write a file named after themselves (plan line 42) and nothing clears the files between the two runs, so plan line 49 can be satisfied by files of the first run; the result decides whether Task 5 is built (plan line 22). Only Variant 1; conceded by the Variant 2 advocate; blind calibration 0.96. |
| C-003 | L3 | Variant 1, grade lowered | 90% | Medium, lowered from Blocking by both advocates: the message "the stored key was replaced by a reference to `NAME`" is stated at plan line 152, so nothing required is missing; no test checks it and the plan does not say to read the old entry before the removal. |
| C-004 | L3 | Variant 1 | 88% | Medium. Plan line 152 prints the message for any replaced entry; source line 68 limits it to an entry with a typed key. An old entry may hold no key (installer lines 702-706) or sit in project or local settings. Wording of the repair: the Variant 2 advocate's three-answer form (typed key, no typed key, unknown), which the Variant 1 advocate has not seen; the judge takes it because it keeps the source's words for an entry the installer cannot read. |
| C-005 | L3 | Variant 1, repair changed | 85% | Medium. The proof covers a server in the user's settings only (plan lines 43-49) while Task 5 sends the reference for every `--scope`. Both advocates in Round 2: no third stand-in server (source line 54 chose the user's settings on purpose); the pull request says what was not proven. |
| C-006 | L2 | Variant 2 | 88% | Medium. Source line 128 requires the folder-wide run `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` to pass; plan line 28 sends it to the coordinator and no task records its result. Only Variant 2; accepted by the Variant 1 advocate. |
| C-007 | L1 | No finding | 90% | Variant 2's F3 concerns rows of this review's own coverage record; the plan carries both obligations. Conceded by the Variant 2 advocate. Blind calibration 0.10. |
| C-008 | L2 | Neither card (first-pass card, refined in the debate) | 85% | Medium. The fresh-install dry run of plan line 140 never checks the new "is not set" text, and the dry-run cases of the key-leak test pass on today's code (installer lines 1188-1193 and 1282-1292), so "the others failing" at plan line 164 holds only per test function. |
| C-009 | L3 | Neither card (first-pass card) | 80% | Medium. The gateway comparison of Task 2 assumes a stored entry with `type: sse` and `url`; no real entry was read (`artifacts/codegraph-grounding.md` line 71) and the planned tests write the same guess. A wrong guess fails loudly on a rerun and loses nothing. Repair: Task 1 also records a stored entry. |
| X-001 | L1 | Variant 1 on the count of defects, corrected | 92% | Two blocking findings after the debate (C-001, C-002), not three (Variant 1) and not one (Variant 2). Both FAIL verdicts stand. |
| A-001 | L2 | QUALIFY (both) | 88% | The findings on Task 5 matter only when the proof succeeds; the plan is repaired now, and the proof, test-run and gateway findings apply either way. |
| A-002 | L3 | QUALIFY (both) | 85% | The stored shape of a gateway entry is a working guess, not a fact: same as C-009. |

Points outside the diff list, raised in the debate and agreed by both advocates in Round 2:

| Point | Level | Grade | Evidence Summary |
|-------|-------|-------|------------------|
| Temporary home for `tests/cli/test_install_mcp_tavily.py` | L3 | Medium | Source line 162 requires a temporary home in every test. After the key change two or three re-register tests (test file lines 197, 262, 321) read the user's settings file; the prefix of plan line 25 covers runs on this machine only. Repair: one autouse fixture. |
| "Without a shell" | L1 | Note | Plan lines 15 and 205 say it for every system; plan line 111 keeps `cmd /c` on Windows. |
| "15 call sites" | L1 | Note | Plan line 103: 15 today, 14 once Task 3 is done; no acceptance check uses the number. |
| Unused `import pytest` | L1 | Note (judge) | Plan line 177 removes only `os`. Raised by the Variant 2 advocate as Medium; with the fixture of the first row built, `pytest` stays in use, so the judge grades it a Note and folds it into the wording of plan line 177. |
| `tests/recommend/test_plugin_eval.py` | L2 | No finding | It reaches the changed check without a fake (test file lines 24-36), already starts the real program today, and the full run before the commit covers it. |

## Convergence Assessment

- Points resolved: 13 of 13 by agreement of both advocates on every grade
- Alignment: 100% on grades (13 of 13). Five repair texts (for C-004, C-005, C-008, C-009 and the Task 2 dependency line) were corrected by the Variant 2 advocate after the Variant 1 advocate's last turn; the judge takes the corrected texts
- Threshold: 80%
- Taxonomy coverage: L1 3 points, L2 4 points, L3 6 points, all covered
- Status after Round 2: agreement reached, but BLOCKED_BY_INVARIANTS: the probe of Round 2.5 found 2 HIGH unaddressed items (INV-001, INV-002)
- Round 3 (the nine unaddressed probe items, one fresh advocate per side): all nine settled with the same grade from both sides
- Status: CONVERGED (13 of 13 diff points, 9 of 9 probe items settled, no HIGH unaddressed item left)
- Unresolved points: none
