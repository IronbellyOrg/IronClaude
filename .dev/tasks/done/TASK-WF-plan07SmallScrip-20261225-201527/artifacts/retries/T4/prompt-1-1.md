767266913f860d47e7424abe5984b24f77145585
Review one task for spec compliance.

Task brief: ## Task 4: Skip the Python check for commands that cannot hold a question, then run the closing checks

Depends on: Task 3

File: `src/superclaude/hooks/scripts/ask-format-check.sh`. Finding C-0748 (FR-15).

- The condition at lines 269-277 changes. Today a Bash command goes on to the Python check when its parsed text holds `orchestration` and `ask`. After the change, a command that holds `orchestration` ends there (exit 0, no Python) only when all of these are true of the parsed text: it holds no single quote, no double quote and no backslash; it holds no `ask` except directly after the letter `t`; it holds no `--question`. In every other case it goes on to the Python check, also when it holds no `ask` (review finding M1). A command without `orchestration` ends there as today.
- An `ask` at the very start of the text, or after any character other than a lower-case `t`, counts as an `ask` and goes on to the check. A way of testing this that also sends a few harmless commands on to the check is acceptable; one that skips a command the rule above does not allow to skip is not.
- The raw test at lines 130-135 stays byte-identical. The comment at line 268 is brought in line with the new condition. Nothing else in the file changes.
- Then run `make sync-dev`, `make verify-sync` and `make lint`, saved as `./artifacts/t4-sync.log`.
- Then run the acceptance set and save the output as `./artifacts/t4-acceptance.log`: `uv run pytest tests/skills/test_sc_recommend_routing_contract.py tests/hooks/test_ask_format_check.py tests/hooks/test_ic_launcher_args.py tests/cli/test_ic_launcher.py tests/hooks/test_ask_format_check_registration.py tests/cli/test_install_hooks.py tests/unit/test_cli_install.py -v`.

Acceptance criteria:
- `uv run pytest tests/hooks/test_ask_format_check.py -v` passes in full: for `orca orchestration task-list --json` and `orca orchestration task-create --title x` the stand-in `superclaude` is not called; every test of the "must pass before and after" group and every test that existed before Task 1 passes with no edit.
- Every command that holds `orchestration ask` gets the same printed result as before the change: the `GOOD` and `BAD` tests for it pass in both `./artifacts/t1-red.log` and `./artifacts/t4-acceptance.log` (review finding M4).
- `git diff` of the file shows no changed line in the range 116-150.
- `./artifacts/t4-sync.log` shows `make sync-dev`, `make verify-sync` and `make lint` ending without an error; `./artifacts/t4-acceptance.log` shows every named test file passing with no failure and no error.
- `git status` shows no changed file under `plugins/`, and the changed files of the whole plan are exactly the six files named in the Constraints (plus this package).
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:130
Global constraints: ## Constraints

- No change may make a guard refuse less. If one seems needed, stop and ask the coordinator.
- Why the ask check change refuses nothing less: for a Bash command the Python check can only report something when the command holds `--question` after shell parsing, or when the command cannot be parsed (`src/superclaude/cli/sweep/ask_format.py:423-445` and `:495-500`). A command with no quote and no backslash always parses and holds `--question` only if those letters are in the text. So for every command the new condition skips, today's result is already "valid, nothing found, nothing printed, nothing logged", except the `unavailable` log row written today when the `superclaude` program is missing or its run fails (review finding M5). Changed verdicts, all stricter (review finding M1): commands that hold `orchestration` and a quote, a backslash or `--question`, with no `ask` in the command, in a hook input that passes the quick test at `ask-format-check.sh:122-137` (through `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"`; review finding N1), end early today and will now be checked. One that cannot be split gets the `unparsed` note; one with `--question` gets the question check, which can refuse it in the owner's blocking mode.
- Change only these files: `src/superclaude/hooks/scripts/sc-recommend-phase0.sh`, `src/superclaude/scripts/ic`, `src/superclaude/hooks/scripts/ask-format-check.sh`, `tests/skills/test_sc_recommend_routing_contract.py`, `tests/hooks/test_ask_format_check.py` and one new file `tests/hooks/test_ic_launcher_args.py`. A further file needs the coordinator's yes first, written into the sub-issue text under "Extra files"; stop and ask, naming the file.
- None of the three scripts has a plugin copy; no file under `plugins/` changes. `src/superclaude/hooks/hooks.json` and `src/superclaude/cli/ic.py` do not change.
- In `ask-format-check.sh` the raw test at lines 130-135 (the `*ask*` test at line 132) stays byte-identical.
- In the two existing test files, tests are only added. No existing test is edited, deleted, loosened or skipped, and no existing expected verdict changes. `tests/cli/test_ic_launcher.py` is not edited.
- All new tests are written in Task 1, before any script changes, and their failing run is saved there. Tasks 2 to 4 add no new test expectation; if a Task 1 test turns out to be wrong, stop and ask.
- Tests start the scripts only with a temporary home folder and made-up input. Never edit, disable, move or reinstall an installed hook, never change a real settings file, and never run `superclaude install` on this machine.
- Every exit status of the two hooks stays 0, as today.
- Written limits, to be repeated in the pull request text: the `ic` fault shows only on bash older than 4.4, so it was not run on old bash and is checked by a text test plus runs on current bash; a command with `--question` in a hook input that holds none of `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"` (review findings M1, N1) is stopped by the unchanged raw test at line 132 today and stays so; whether Claude Code shows the reminder to the model was not seen in a live session, the output uses the same JSON form the ask check already prints at `ask-format-check.sh:393`.
- While building, run only the test files a task names. After Task 4 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log` (a log over 1000 lines is kept out of git and listed with its sha256 in `./artifacts/raw-records.md`). Failures in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` are rerun alone with the session's own environment variables unset before they count.
- The worker never merges and never rebases. After the commit and before the push the worker reports to the coordinator, who brings `origin/integration` in; then the worker runs `make sync-dev`, `make verify-sync` and `make test` again. A failed repeated run means no push.
- Only the coordinator writes to an issue. The source says "Tell issue 1697 first, because it also names the reminder script": the worker asks the coordinator to do that in the plan approval ask and does not write there.
- The three low findings of the second review of pull request 1899 (short warning text, memory description that starts with a blank line, temporary file after a killed trim) concern the freshness scripts. None of those files is in this plan; they do not belong to sub-issue 1822.
- Handoff to the pull request: one outcome each for findings C-0703, C-0709 and C-0748; the tests run with before and after results (from `./artifacts/t1-red.log` and `./artifacts/t4-acceptance.log`); the changed verdicts named in the second constraint (review finding M1); the written limits; the lines "Refs IronbellyOrg/IronClaude#1822" and "Refs IronbellyOrg/IronClaude#1775". A governed worker writes this text to a file and passes the file.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings folder is staged.
Start sha: 767266913f860d47e7424abe5984b24f77145585
Diff against the start snapshot: diff --git a/src/superclaude/hooks/scripts/ask-format-check.sh b/src/superclaude/hooks/scripts/ask-format-check.sh
index 911f78ab2..2706a88d7 100755
--- a/src/superclaude/hooks/scripts/ask-format-check.sh
+++ b/src/superclaude/hooks/scripts/ask-format-check.sh
@@ -265,11 +265,14 @@ case $ASK_EVENT in
 pre-tool)
     case $ASK_TOOL in
     Bash)
-        # Only an Orca ask is checked (FR-021): any other Bash call ends here.
+        # Only an Orca ask is checked (FR-021). A command with "orchestration" ends here, before
+        # any Python, only when it cannot hold a question: no quote, no backslash, no --question
+        # and no "ask" except right after the letter t (task-list, task-create). Every other
+        # Bash call without "orchestration" ends here too.
         case $ASK_TEXT in
         *orchestration*)
             case $ASK_TEXT in
-            *ask*) ;;
+            *\'* | *\"* | *\\* | *--question* | ask* | *[!t]ask*) ;;
             *) exit 0 ;;
             esac
             ;;
diff --git a/.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t4-run-note.md b/.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t4-run-note.md
new file mode 100644
index 000000000..318a70eb3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t4-run-note.md
@@ -0,0 +1,5 @@
+# Task 4: who ran which command
+
+- `./artifacts/t4-ask-tests.log`: run by the worker after the script change, `uv run pytest tests/hooks/test_ask_format_check.py -v`, 92 passed.
+- `./artifacts/t4-sync.log`: run by the worker, `make sync-dev`, `make verify-sync` and `make lint`, each followed by its exit status line (`exit=0` at lines 10, 260 and 462).
+- `./artifacts/t4-acceptance.log`: run by the coordinator, not the worker, at 20:39 UTC on 2026-12-25 in this checkout, exactly as written in the plan (the seven test files, `-v`); 334 passed (coordinator message msg_8b2696f46085). Reason: the worker's launch guard refuses every shell command that holds the name of the test file `tests/cli/test_install_hooks.py`, and the worker does not respell a refused command. The exact command is command 2 in `.dev/issues/1775/worker-spec/handoff/blocked-commands-1822.md`.
New untracked files (saved command output; read them at these paths): .dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t4-ask-tests.log, .dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t4-sync.log and .dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t4-acceptance.log. The Task 1 log is .dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t1-red.log.
git status --porcelain of src/ plugins/ tests/ at review time (all entries except ask-format-check.sh are work of Tasks 1 to 3, present in the start snapshot):
 M src/superclaude/hooks/scripts/ask-format-check.sh
 M src/superclaude/hooks/scripts/sc-recommend-phase0.sh
 M src/superclaude/scripts/ic
 M tests/hooks/test_ask_format_check.py
 M tests/skills/test_sc_recommend_routing_contract.py
?? tests/hooks/test_ic_launcher_args.py
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
