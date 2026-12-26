# Refactoring Plan: merged verdict for the review of the plan of issue 1766, part 05

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 15 (3 blocking findings, 8 Medium, 4 Notes). Rejected: 8. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `merged-verdict.yaml` in this folder, in the shape of the merged verdict of the part 07 review: `.dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1/adversarial/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`; "source" means `.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`; "installer" means `src/superclaude/cli/install_mcp.py`; "Tavily tests" means `tests/cli/test_install_mcp_tavily.py`.
- Verdict of the merged list: FAIL (three blocking findings, eight Medium, four Notes). Convergence 1.00 on grades (13 of 13 diff points and 9 of 9 probe items with the same grade from both advocates).
- Nobody ran a test, the installer or the real Claude Code program: every pass and fail prediction in the fixes below comes from reading the code. All key values in the fixes are made up.
- Every plan line number below is a line of the reviewed plan as it is now. In a `recommended_fix`, text between `>>>` and `<<<` is the exact text to put into the plan.

## Planned Changes

### Change 1: keep base F1 (a completion check of Task 5 can never pass), merged with reviewer-2-card F1. Finding id B1

- Source: base F1 and reviewer-2-card F1 (the same finding).
- Grade after the debate: Blocking (Decision). Affected check: the acceptance criterion at plan line 166. `blocking_flag_correct: true`.
- Claim: "Plan line 166 requires a search for `prompt_for_api_key` over `src/` and `tests/` to print nothing, and plan line 137 requires a test under `tests/` that checks that the module has no attribute of that name, so the test file holds the name and a correct build cannot meet the criterion."
- Citations: plan 137; plan 166.
- Rationale: C-001 (97%), raised by both cards; blind calibration 0.90 and 0.80. Round 2, both advocates: the exact command below. The fault-finder checked that the narrower search lets no wrong build through (INV-011: a leftover test fake of the removed function raises an error).
- recommended_fix:
  - Plan line 166: replace the first clause "`grep -n "prompt_for_api_key" src/ tests/ -r` prints nothing" with >>>`grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing (the tests may name the removed function)<<<. The rest of the line stays.
- Risk: Low.

### Change 2: keep base F2 (the proof can pass on files left by its first run) as blocking. Finding id B2

- Source: base F2. Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Decision). Affected decision: the first line of `./artifacts/t1-proof.md`, which decides whether Task 5 and the key parts of Tasks 7 and 8 are built (plan line 22). `blocking_flag_correct: true`.
- Claim: "The stand-in servers of Task 1 write a file named after their first argument and nothing clears those files between the run with the variable set and the run with it unset, so the success rule of plan line 49 (`proof-b` was started in the second run) can be met by the file of the first run, and a `proof-a` that was not started in the second run looks as if it wrote the old value."
- Citations: plan 42-49; plan 22; source 52.
- Rationale: C-002 (93%), conceded by the Variant 2 advocate; blind calibration 0.96. Round 2, both advocates accept the bullet word for word.
- recommended_fix:
  - Between plan line 44 and plan line 45 add the bullet: >>>- Start each stand-in with its own name as the first argument. Before each of the two runs, delete the files `proof-a` and `proof-b` in the scratch folder. A file that does not exist after a run means that server was not started in that run.<<<
- Risk: Low.

### Change 3: add the probe's INV-001 (the proof can succeed although the installer's add would store the key) as blocking. Finding id B3

- Source: invariant probe INV-001. Raised by neither card; both Round 3 advocates accept it as Blocking (Decision).
- Grade after the debate: Blocking (Decision). Affected decision: the success rule of plan line 49 and with it the first line of `./artifacts/t1-proof.md`. `blocking_flag_correct: true`.
- Claim: "Task 1 registers its stand-in servers before `SC_PROOF_VALUE` is exported, while the installer of Task 5 runs its add only with the variable set (plan lines 148 and 151). The plan notes the stored text (plan line 44) but the success rule of plan line 49 does not use it. A Claude Code that fills in the variable when a server is added, and also fills in references when it starts a server, would still end `proof: succeeded`, and the installer would then store the key in the settings file while the source requires the text `NAME=${NAME}`, never the value."
- Citations: plan 43-49; plan 148-151; source 60.
- Rationale: INV-001, HIGH; both Round 3 advocates: ACCEPT, new finding. How the real program behaves is unknown, which is what the proof is for (source lines 50-56). Text: the first advocate's single sentence for plan line 43 (it holds the single quotes the second advocate added separately) and its sentence for plan line 49.
- recommended_fix:
  - Plan line 43: replace "Register it twice in the user's settings with the real program:" with >>>With `SC_PROOF_VALUE=made-up-proof-value` exported (the installer also adds with the variable set), register it twice in the user's settings with the real program, passing `${SC_PROOF_VALUE}` in single quotes so that the shell does not fill it in:<<<. The rest of the line stays.
  - Plan line 49 becomes: >>>The proof succeeded only when the stored value of `proof-a` in `config/.claude.json`, read right after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set and `proof-b` was started in the run with the variable unset.<<<
- Risk: Low for the review output. For the build: with this rule a real program that stores the value ends `proof: failed`, and the key change is then not built; that is the outcome the source asks for.

### Change 4: keep base F3 (the replaced-key message has no test and no read order), lowered to Medium, merged with base F4 (the message can be false), with probe items INV-002, INV-003 and INV-009 in the fix. Finding id M1

- Source: base F3 and base F4. Not raised by reviewer-2-card.
- Grade after the debate: Medium for both (F3 lowered from Blocking by both advocates: the message is stated at plan line 152, so nothing required is missing in substance). `blocking_flag_correct: false` for F3, `true` for F4.
- Claim: "Plan line 152 prints \"the stored key was replaced by a reference to `NAME`\" for any replaced older entry unless the user's old entry already held the reference, although the source limits it to an entry with a typed key (source line 68): an old entry may hold no key at all, or sit in project or local settings the installer cannot read. The plan does not say that the old entry is read before its removal, and no test checks the message."
- Citations: plan 152; plan 135-142; source 68; installer 702-706.
- Rationale: C-003 (90%) and C-004 (88%). One replacement of plan line 152 and one new test repair both, so they are one finding. The three-answer form is the Variant 2 advocate's (Round 2, repair 3), which keeps the source's words for an entry the installer cannot read. Round 3, both advocates: the definitions of the three answers as below (INV-009; the fault-finder's own rule is rejected, see R4), the typed-key case also rules out the conditional sentence (INV-002), and a third case reaches the "unknown" answer (INV-003, the second advocate's text). The base card's sentence that a read after the add "always" suppresses the message holds only for the default user scope and is narrowed.
- recommended_fix:
  - Plan line 152 becomes: >>>- After a successful add of a keyed server the step also prints "keep `NAME` exported wherever Claude Code starts". Before removing an older entry that `claude mcp get` reports in the user's settings, it reads that entry with `read_user_mcp_entry` and keeps only one of three answers: typed key (its `env` is an object whose value for `NAME` is non-empty text that does not start with `${`), no typed key (the entry was read and has no `env`, no `NAME`, an empty value or exactly `${NAME}`), or unknown (another or unrecognised scope, an entry that was not found or could not be read, an `env` that is not an object, a value that is not text, or any other value that starts with `${`). When an older entry was replaced and the add succeeded, it prints "the stored key was replaced by a reference to `NAME`" for a typed key, nothing about replacement for no typed key, and "if the older registration held a typed key, the stored key was replaced by a reference to `NAME`" for unknown. The old value is never printed or put into a command.<<<
  - After plan line 142 add the test: >>>- `test_replaced_typed_key_is_reported` (both servers), three cases, the variable set in each. Typed key: `claude mcp get` reports an older command in the user's settings, the entry in `.claude.json` holds `NAME` = `made-up-old-value` in its `env`, and the fake deletes that entry on `remove`; the result is `True`, the output holds "the stored key was replaced by a reference to" and "exported wherever Claude Code starts", and holds neither "if the older registration held" nor `made-up-old-value`. No key: same setup as the first case, but the old entry has no `NAME`; the result is `True` and the output does not hold "stored key was replaced". Unknown: `claude mcp get` reports the older command with `Scope: Project config` and the user's own entry of the same name holds `NAME` = `made-up-old-value`; the result is `True` and the output holds "if the older registration held a typed key" and not `made-up-old-value`.<<<
- Risk: Low. One limit stays and is stated: an old local or project entry with a typed key gets the conditional sentence, because the installer cannot read those entries.

### Change 5: keep base F5 (the proof covers one settings location) as Medium, with the repair changed. Finding id M2

- Source: base F5. Not raised by reviewer-2-card.
- Grade after the debate: Medium. `blocking_flag_correct: true`.
- Claim: "The proof of Task 1 covers a server registered in the user's settings only, while Task 5 sends the reference for every `--scope`; if Claude Code does not fill in the reference for a local or project registration, that server gets no working key while the installer reports success, and nothing says that this was not proven."
- Citations: plan 43-49; plan 31; source 54.
- Rationale: C-005 (85%). Round 2, both advocates: no third stand-in server (source line 54 chose the user's settings on purpose; see R1); the pull request says what was not proven, with project named too (the Variant 2 advocate's correction).
- recommended_fix:
  - Plan line 31: replace the closing words "and say what was not checked." with >>>and say what was not checked, including, with `proof: succeeded`, that the reference was proven only for a server in the user's settings, not for `--scope local` or `--scope project`.<<<
- Risk: Low.

### Change 6: add reviewer-2-card F2 (the folder-wide acceptance run has no task that records its result) as Medium, with probe item INV-008 in the fix. Finding id M3

- Source: reviewer-2-card F2. Not raised by the base card.
- Grade after the debate: Medium. `blocking_flag_correct: true`.
- Claim: "The source requires the folder-wide run `uv run pytest tests/cli -k \"mcp or gateway or codegraph\" -q` to pass (source line 128). Plan line 28 sends that command to the coordinator, but no task checks or records the returned result; the passing record of plan line 182 covers six named files."
- Citations: source 128; plan 28; plan 179-182; plan 31.
- Rationale: C-006 (88%), accepted by the Variant 1 advocate. Round 3 (INV-008), both advocates: the record is also named in the pull request list, with "not run" when no log arrived.
- recommended_fix:
  - After plan line 182 add the criterion: >>>- `./artifacts/t6-acceptance.md` quotes the coordinator's log of `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, run after Tasks 2 to 6 with `TAVILY_API_KEY=made-up-value-1`, and it passes. If the log has not arrived, the file says so and names the command that was sent.<<<
  - Plan line 31: after "the passing run `./artifacts/t6-passing.md`," insert >>>the folder-wide run `./artifacts/t6-acceptance.md` (write "not run" when no log has arrived),<<<
- Risk: Low.

### Change 7: add the debate's point C-008 (the dry-run cases and the count of failing tests), from the first-pass card's F1. Finding id M4

- Source: first-pass card F1 (`reflection-card.yaml`), refined in Rounds 1 and 2. Raised by neither reviewer card.
- Grade after the debate: Medium (both advocates). Plan line 27 already lets the executor report a "fails today" test that passes, so nothing is forced.
- Claim: "The fresh-install case of `test_dry_run_names_the_missing_variable` (plan line 140) checks only that the output names the variable, which today's dry run already does, so it never checks the new \"is not set\" text; and the dry-run cases of `test_key_from_the_environment_never_reaches_a_command` pass on today's code, so \"the others failing\" at plan line 164 holds only when each test is one function."
- Citations: plan 140-141; plan 164; installer 1188-1229; installer 1282-1292.
- Rationale: C-008 (85%). Round 2: the first advocate's text for plan line 140, the second advocate's corrected text for plan line 164. "Nine tests" counts the eight of plan lines 135-142 and the new test of Change 4; the cases added in Round 3 (Changes 4 and 10) are cases, not tests, and fail on today's code except the no-key case.
- recommended_fix:
  - Plan line 140: replace the end of the line, from "once with no entry and once with an older entry: exit code 0, the output names the variable, and no `add` and no `remove` was recorded." with >>>once with no entry and once with an older entry, both inside the one test: exit code 0, the output holds `TAVILY_API_KEY is not set`, and no `add` and no `remove` was recorded.<<<
  - Plan line 164 becomes: >>>- With `proof: succeeded`: `./artifacts/t5-failing.md` is the summary of one run of the nine tests above on the code before the fix. The only passes it shows are guards: `test_up_to_date_keyed_server_is_left_alone` and, where they are separate cases, the dry-run cases of `test_key_from_the_environment_never_reaches_a_command` and the no-key case of `test_replaced_typed_key_is_reported`. Every other case fails.<<<
- Risk: Low.

### Change 8: add the debate's point C-009 (the stored shape of a gateway entry is an unverified guess), from the first-pass card's F3, with probe items INV-004 and INV-005 in the fix. Finding id M5

- Source: first-pass card F3 (`reflection-card.yaml`), points C-009 and A-002. Raised by neither reviewer card.
- Grade after the debate: Medium (both advocates). A wrong guess makes a rerun that answers "already exists" report a failure; it fails loudly and loses nothing.
- Claim: "The comparison of Task 2 assumes that Claude Code stores a gateway registration with the keys `type` and `url` and reports a second add with \"already exists\" on the error output. No real entry was read (`artifacts/codegraph-grounding.md` line 71), and the planned tests write the same guess into `.claude.json`, so they cannot show it wrong."
- Citations: plan 66-72; `.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md` 71; installer 470.
- Rationale: C-009 (80%) and A-002. Round 2: Task 1 also records a real stored entry; no dependency line for Task 2 (see R2). Round 3: the two outputs are recorded apart (INV-004) and the record may say that no entry was stored (INV-005). The two extra commands use the scratch settings, install nothing and need no key; they belong to the question of plan line 23.
- recommended_fix:
  - After plan line 46 add the bullet: >>>- Then, in the same scratch user settings, run `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse` twice. Record the stored entry's keys and values, and the second call's exit code, standard output and error output, each kept apart. These two commands are named in the question to the coordinator (Constraints).<<<
  - Plan line 52: append >>>With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says why none was stored, and, when the second add ran, its exit code and its two outputs.<<<
  - Plan line 72: append >>>When `./artifacts/t1-proof.md` holds a stored entry with other keys or another "already exists" text, the comparison and the test entries use the recorded ones. The "already exists" text is looked for in the output that carried it, and the test fake puts it there. When it holds no stored entry, the task's notes and the pull request say that the stored form of the entry was not checked. This task ships whatever the record's first line says.<<<
- Risk: Low. Whether the coordinator allows the two extra commands is part of the answer the plan already waits for.

### Change 9: add the debate's point on a temporary home for the Tavily tests. Finding id M6

- Source: Round 1 (Variant 1 advocate), agreed as Medium by both advocates in Round 2. Raised by neither card.
- Grade after the debate: Medium.
- Claim: "After the key change the re-register tests of `tests/cli/test_install_mcp_tavily.py` reach the new read of the user's settings file, and that file has no fixture that sets a temporary home; the command prefix of plan line 25 covers runs on this machine only, while the source requires a temporary home in every test (source line 162)."
- Citations: plan 161; plan 25; source 162; Tavily tests 171-194.
- Rationale: both Round 2 advocates; two or three tests are affected (Tavily tests lines 197, 262 and, depending on the final wording, 321). The read changes nothing and the repaired message never prints a value, so it does not block.
- recommended_fix:
  - Plan line 161: append >>>`tests/cli/test_install_mcp_tavily.py` also gets an autouse fixture that sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under `tmp_path`.<<<
- Risk: Low.

### Change 10: add the probe's INV-006 (no test sets an empty variable). Finding id M7

- Source: invariant probe INV-006. Both Round 3 advocates: ACCEPT, Medium, new finding.
- Grade after the debate: Medium.
- Claim: "Plan line 148 and the source say a keyed server is ready only when the variable is set and not empty, but no planned test sets an empty value, so a build that only checks that the name exists passes and would remove a working entry and register a reference to nothing."
- Citations: plan 148; plan 135-136; source 60.
- Rationale: INV-006. Text: the second advocate's (it keeps the test count; the new case fails on today's code, because an empty value leads to the key prompt, installer lines 694-699, which the test forbids).
- recommended_fix:
  - Plan line 136: replace "(both servers)" with >>>(both servers; each with the variable unset and with it set to an empty string)<<<
- Risk: Low.

### Change 11: add the probe's INV-007 (the re-register line prints an older entry's command) as a named follow-up. Finding id M8

- Source: invariant probe INV-007. Both Round 3 advocates: QUALIFY, Medium, outside the source.
- Grade after the debate: Medium. Today's behaviour, not opened by this work; the source covers keys the installer puts into commands.
- Claim: "The re-register line prints an older entry's command and arguments, and for a web-address server its header values, so a key that someone typed into one of them by hand reaches the output, as it does today; the plan's list of what is not part of this work does not name it."
- Citations: installer 1183-1187; installer 1160-1171; plan 32.
- Rationale: INV-007. The fault-finder's code change (print only the name and the new command) is not taken: it clashes with "the existing preview lines are kept" (plan line 150) and misses the headers (see R5). The plan names the limit; the item goes on the follow-up list for the coordinator.
- recommended_fix:
  - Plan line 32: append >>>Also not part of this work: the re-register line prints an older entry's command, arguments or headers as it does today (`src/superclaude/cli/install_mcp.py:1184-1192`), so a key typed into one of them by hand would be printed. It stays a follow-up, and the pull request text says so.<<<
- Risk: Low.

### Change 12: Note on "without a shell". Finding id N1

- Source: Round 1 (Variant 2 advocate), both advocates in Round 2: Note.
- Claim: "The Goal (plan line 15) and the changelog text (plan line 205) say outside programs start without a shell on every system, while plan line 111 keeps `cmd /c` on Windows."
- Citations: plan 15; plan 111; plan 205.
- recommended_fix: Wording only, not repaired by the review route: in plan lines 15 and 205 the "without a shell" sentences gain "on macOS and Linux".

### Change 13: Note on "15 call sites". Finding id N2

- Source: Round 1 (Variant 2 advocate), both advocates in Round 2: Note.
- Claim: "Plan line 103 says `_run_command` has 15 call sites; after Task 3 removes the one in `check_mcp_server_installed` there are 14. No acceptance check uses the number."
- Citations: plan 103; installer 555.
- recommended_fix: Wording only: "It has 15 call sites today, 14 once Task 3 is done".

### Change 14: Note on the unused `pytest` import. Finding id N3

- Source: Round 2 (Variant 2 advocate, as Medium); the judge grades it a Note, the fault-finder (INV-013) says the wording "os and pytest" covers both paths only if this note is applied, and a Note is not repaired by the review route.
- Claim: "Task 6 removes the only use of `pytest` in `tests/cli/test_install_mcp_tavily.py` (line 371) and plan line 177 names only the import of `os`; when the fixture of M6 is not built (proof failed or not run), `import pytest` is left unused."
- Citations: plan 177; Tavily tests 371.
- recommended_fix: Wording only: plan line 177 removes the imports of `os` and `pytest` when nothing else in the file uses them.

### Change 15: Note from the first-pass card (leftover branch after Task 3). Finding id N4

- Source: first-pass card F4 (`reflection-card.yaml`); not disputed in the debate.
- Claim: "After Task 3 the installed check and the second lookup of `install_mcp_server` ask the same question, so the branch for \"substring matched but no exact registration\" (installer lines 1152-1158) runs only when the second lookup fails or times out after the first one succeeded; its comment (installer lines 1153-1155) still speaks of a substring match, and plan line 89 names only the comment at installer lines 1145-1149 for rewriting, while the criterion of plan line 94 covers the left-over comment."
- Citations: plan 89-94; installer 1150-1158.
- recommended_fix: None by the review route. The branch stays, because the second lookup returns nothing when `claude mcp get` fails or times out; the executor rewrites the branch's comment under the criterion of plan line 94.

## Changes Not Being Made

- R1: a third stand-in server registered with `--scope local` in the proof (base card's advocate, Round 1). Both advocates dropped it in Round 2: the source chose the user's settings on purpose, and a third server adds a decision branch the source did not ask for. M2 discloses the gap.
- R2: a line "Depends on: Task 1" for Task 2 (Variant 1 advocate, Round 2). Not taken: Task 1 already comes first, Task 2 sits under "Honest results that need no proof", and the line could hold Task 2 back against source line 56 ("The rest of this work still ships").
- R3: the neutral sentence "the older registration was replaced by one that refers to `NAME`" for an entry the installer cannot read (Variant 1 advocate, Round 2). Replaced by the conditional sentence of M1, which keeps the source's words.
- R4: the fault-finder's rule that a value starting with `${` is not a typed key (INV-009). Rejected by both Round 3 advocates: `${NAME:-x}` can carry a typed key as its fallback, so such a value counts as unknown.
- R5: the fault-finder's change to print only the server name and the new command for keyed servers (INV-007). Not taken: outside the source, clashes with plan line 150, misses the headers. Named as a follow-up in M8.
- R6: reviewer-2-card F3 (rows missing from the review's own coverage record) as a finding on the plan. Both advocates: the plan delivers both obligations; it concerns this review's record. Blind calibration 0.10.
- R7: a task for `tests/recommend/test_plugin_eval.py`, which reaches the changed installed check without a fake. Both advocates: the full run before the first commit covers it and it already starts the real program today.
- R8: the fault-finder's grade HIGH for INV-002. Both Round 3 advocates grade it Medium: the plan's required behaviour is right and only the new test was too loose; the one-line repair is in M1.

## Probe items

- INV-001: B3. INV-002, INV-003, INV-009: M1. INV-004, INV-005: M5. INV-006: M7. INV-007: M8. INV-008: M3.
- INV-010 to INV-014 were returned as ADDRESSED and need no change (INV-011 supports B1, INV-013 holds only if the note N3 is applied).

## Follow-up list for the coordinator (outside this plan)

- The re-register line prints an older entry's command, arguments or headers (M8).
- An old local or project entry with a typed key gets only the conditional sentence (limit of M1).
- `tests/recommend/test_plugin_eval.py` starts the real `claude` program when it is installed (R7).
