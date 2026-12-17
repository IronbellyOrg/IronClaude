sha256 of the file the reader was given: b165b494626b3f556a7d76efec6653070cc21d3c644caf2f2fc3c597f0051795 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-10.md

**Disagreements (A and O): none verified.**

I read the text against the code it names and found no sentence that states something wrong, and no complete-claiming sentence that omits a condition the code enforces.

**Notes (N, wording only)**

1. N: Will Do says "Print the result block last on every stop, except a usage stop, a start as a worker and a wait".
   - Only the `status` verb ever prints a block (`iterplan.py:2519-2523`, `iterplan.py:2548`; `_main` passes `block` through at `iterplan.py:416`).
   - A verb that stops prints only its ITERPLAN line, as the Return contract paragraph says.
   - So "every stop" holds only if the session runs `status --stop <code>`. The two statements agree only on that reading.
2. N: The opening paragraph lists "a review report" among what `iterplan-worker` agents fill, and also lists "one fresh reviewer on the shared review engine" as a separate fifth actor.
   - The reviewer is registered as an `iterplan-worker` (`iterplan.py:1966-1975`, `qa.py:1-8`).
   - What the shared review engine runs is only merge, ledger and fixcheck (`vocabulary.json:458-472`, `intake.py:287-325`).
3. N: The term row says the `apply --approved` line uses `run=` for "a count of rows".
   - `run=` is `len(keep)`, the rows not taken out by `without` or the config (`apply.py:1097`, `iterplan.py:2397`).
   - `rows=` is the total (`apply.py:1096`).
   - The wording does not say which count `run=` is.
4. N: Will Not Do says "Run an Orca command, a git write or a pull request command".
   - The gh wrapper accepts `gh pr list` and `gh pr view` as reads (`gh.py:137-144`).
   - `qa.py:516` reads `repos/<repo>/pulls/<n>`.
   - Only reads happen, so this affects no condition a reader would act on.
5. N: The sentence "fixes no other skill or command" leaves out two commands the code fixes.
   - It fixes the `superclaude` command for the engine check (`vocabulary.json:458-460`).
   - It fixes `gh` (`gh.py:67`).
   - It reads correctly if "command" means a slash command.
6. N: The file table maps `closeout.py` and `live.py` to waves 10 and 13 only.
   - `closeout.py` is also called by `status` at any wave and by `apply.py:1100`.
   - `live.py` is also used by `qa.py` (wave 9) and `apply.py` (wave 11).

**What held (compared and found equal)**

Wave list and counts; the 38 error codes and their exits; the file table against the folder in both directions; verb handling (five unbuilt verbs, `fmt_value` quoting); exit codes 0 to 5; `--session` fallback; run root and run dir; the project copy of the agent and the guard; replacement workers and the two stall tests; stub flipping; the `ruling approve` refusals and the naive `--at` failure; writes and the Approved guard (account, writer role, approval, then conditions (a) to (g), including the hard prerequisite, label time and clock known, and the stricter "settled" wording of edit 10); resume and the end checks of waves 0 to 11; the four waits; the nine block keys; the `apply` and `ready-check` files; the "no G4" remark; and the `iteration-plan.md` sentences on what the command does.

**Not read or not verified**

- Not verified: the worker guard hook refusing any path that starts with `~`. `src/superclaude/hooks/iterplan-worker-guard.sh` does not exist at that path, and it was not in the code list.
- Not verified: "a test compares this table with the folder", and "a test compares the two in both directions" (tests were excluded).
- Not verified: the claims that `refs/cards.md` lists every cause of the stall, and the Gate column labels as "the design's labels" (the design was excluded).
- Not read: `src/superclaude/cli/review/ledger.py`, so I did not confirm that `superclaude review merge` creates ledgers with cap 3.
- Read only through targeted greps, not whole: `snapshot.py`, `selection.py`, `assignment.py`, `cards.py`, `links.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py`, `live.py` (only `stale_reason`), `brief.py` (only lines 340-531), and `rulings.py` (only the first 260 lines).
- I checked wave 1, wave 5, wave 6 and wave 7 Ends when cells against `state.ends_*` and the verb results, not against every check inside `select`, `assign` or `check map`.

(The "what held" list is condensed in this saved copy; the disagreements and notes above are verbatim.)
