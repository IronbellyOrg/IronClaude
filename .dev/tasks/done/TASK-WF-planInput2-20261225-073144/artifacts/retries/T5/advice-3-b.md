model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path is verified on this install
outcome: ready

Short names: `review-2.md` and `attempt-2.diff` are in `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/retries/T5/`. `send.py` and `classify.py` are `/home/coder/workspaces/worktrees/IronClaude/issue-1264/src/superclaude/cli/coord_watch/send.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-1264/src/superclaude/cli/sweep/classify.py`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | The text says the watcher code "sends nothing to a session" (attempt-2.diff:25-26). The watcher sends a wake message to the coordinator's Run (send.py:3-4, send.py:43-61; review-2.md:6). The reviewer's suggested wording, "sends nothing to the stuck session", would also be too strong. A session in an Orca pane outside the scanned Runs has an unknown starter (classify.py:1136-1139), and its note is not among the notes that stop a wake (classify.py:148-159). So a stuck coordinator can be marked and be the one the message goes to. | Say what was not written (Escape or a resume prompt into a working session, and a limit on such attempts). Then state what does send. Narrow six other absence statements (attempt-2.diff:38, :45-47, :60, :67, :77, :79-81). |
| T5.AC2 | Not missed: met in review 2 (review-2.md:3). The sentence is at attempt-2.diff:17-18. | None. Keep it word for word. |
| T5.AC3 | Not missed: met in review 2 (review-2.md:4). | None. Edit only `artifacts/t5-not-built.md`. |

differs-by: Every "not built" sentence is limited to the exact thing the criterion asks for, and the code that does send is described as a positive fact. Earlier attempts made a general claim that the code sends nothing and then added exceptions.

steps:

1. Edit only `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md`. Keep everything not named in steps 2 to 8 word for word. That includes the opening, the pull request sentence, the three bold headings, each "The criterion asks" sentence and each "Reason:" sentence. Line wrapping is free.

2. In the REQ-1264002 paragraph, replace the text from "This is not built: the sweep and change watcher code" up to and including "never into a working session." with:

   > This is not built: this plan wrote no code that presses Escape or types a resume prompt in a working session, and no limit on such attempts per incident. The change watcher, which now also compares the mark, does send messages: when it confirms a change that wakes, it sends a wake message with `orca orchestration send` to the coordinator's Run (`src/superclaude/cli/coord_watch/send.py` lines 43 to 61). The coordinator is itself a session and can be the stuck one. The hang test program that Task 1 carried over (`tests/skills/api_retry_hang_harness.py`) does send Escape and type a resume prompt (lines 645 and 677), into a throwaway session it starts itself against its own scripted gateway.

3. In the REQ-1264004 paragraph, replace "are unchanged, and no contract test was added." with the text below. The old words are too broad because this plan did extend `tests/sweep/test_watch_contract.py`, which has "contract" in its name.

   > were not changed by this plan, and the contract regression test for such an exception was not written. The detector tests of this plan (`tests/sweep/test_api_retry.py`) check when a session is marked, not when a key may be sent.

   Before saving, run `git diff HEAD --stat -- src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-coordinator-protocol/SKILL.md src/superclaude/commands/coordinator.md tests/skills/test_worker_contract.py`. It must print nothing. If it prints a file, stop and report it, because the sentence would be false.

4. In the REQ-1264007 paragraph, replace the text from "This is not built: there is no sender to run" up to and including "not a real hang." with the text below. The old "there is no sender" clashes with the watcher's own function named `sender` (send.py:80).

   > This is not built: this plan wrote no program that presses Escape and sends the resume prompt in a working session, so it has none to run live or to switch on, and the supervised live run was not part of this plan. The hang test whose captures Task 1 carried over ran a real Claude Code session against a local scripted gateway, with no model called (`tests/skills/fixtures/api_retry_hang/PROVENANCE.md` line 9), so it is not the live run the criterion asks for.

5. In the "What one Escape did" bullet, replace "waited for a log record and Escape writes none" with "waited for a log record, and in that run Escape wrote none". Keep the `PROVENANCE.md` line 17 reference and the rest of the bullet.

6. In the "It wrote no log record" bullet, replace the last sentence ("In this run the session log therefore gave no sign of the Escape.") with the text below. The old sentence is too broad because the later log does show an effect: the old request text sits in front of the resume prompt.

   > So up to the moment that copy was saved, before the resume prompt was typed, the session log held no record of the Escape.

7. In the "What happened to the resume prompt" bullet, replace the last sentence ("Whether clearing the input box first avoids that was not tested.") with:

   > The test program types the resume prompt without clearing the input box first (`tests/skills/api_retry_hang_harness.py` lines 671 to 677), so this run does not show whether clearing it would avoid that.

8. Replace the whole closing "Limits of these facts" paragraph with:

   > Limits of these facts: they come from one run, with one client version and a scripted gateway. In the `error` scenario the client had already ended the turn before Escape was sent (`error-session.jsonl` line 23; `PROVENANCE.md` line 17), and the session was at a prompt (`error-3-after-escape.pty` lines 40 to 42), so that scenario is not evidence about Escape in a busy session.

9. Check the saved file:
   - `grep -n -i -e "sends nothing" -e "presses no key" -e "types into no terminal" -e "the only code" -e "no contract test" -e "there is no sender" -e "gave no sign" -e "was not tested" -e "Escape writes none" <file>` must find nothing.
   - `grep -c "This is not built:" <file>` must print 3.
   - The pull request sentence must still be there.
   - `git status --short` must show no change from this task outside the package's `artifacts/` folder.

Not checked: I had no shell, so I did not run the `git diff` in step 3 or the byte comparison of the two `silent` logs. The byte comparison rests on `PROVENANCE.md` line 20. I read the `silent` and `error` capture lines behind the Escape facts, and the line numbers in the kept bullets match them.
