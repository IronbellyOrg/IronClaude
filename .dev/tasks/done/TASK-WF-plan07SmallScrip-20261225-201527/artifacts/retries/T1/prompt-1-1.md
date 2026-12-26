0be05d42ca13f605b142268aee41b8d7c6156def
Review one task for spec compliance.

Task brief: ## Task 1: Write the new tests for the three scripts and save one failing run

Files: `tests/skills/test_sc_recommend_routing_contract.py` (tests added), `tests/hooks/test_ask_format_check.py` (tests added), a new `tests/hooks/test_ic_launcher_args.py`. No script is changed in this task.

Tests of new behaviour (each must fail today):

- Reminder as JSON, added to `tests/skills/test_sc_recommend_routing_contract.py` with the skip rule and command of the test at lines 394-425, but with an environment that holds only a temporary `HOME` and the program search path (review finding M2). For the payload `{"tool_name": "Skill", "tool_input": {"skill": "sc-recommend"}}`: the whole standard output parses as one JSON object; `hookSpecificOutput.hookEventName` is `PreToolUse`; `hookSpecificOutput.additionalContext` holds `<sc-recommend-phase0-reminder` and `</sc-recommend-phase0-reminder>`; the standard output is shorter than 10,000 characters; the exit status is 0.
- No Python for plain task commands, added to `tests/hooks/test_ask_format_check.py` with its `run` and `tool_payload` helpers. For each of the Bash commands `orca orchestration task-list --json` and `orca orchestration task-create --title x`, with the stand-in `superclaude` on the path and the reply `BAD`: the stand-in is not called, nothing is printed and the log is empty.
- Changed verdict (review finding M1), same file and helpers: for the Bash command `orca orchestration check --question x` with the `description` `list tasks` in the tool input, the stand-in `superclaude` is called.
- Safe form in `ic`, in the new `tests/hooks/test_ic_launcher_args.py`. A text test reads `src/superclaude/scripts/ic`: there are exactly two lines that hold `exec claude`, each of them holds `${claude_args[@]+"${claude_args[@]}"}`, and no line of the file expands the array as a bare `"${claude_args[@]}"` outside that form.

Tests that must pass before and after (each must pass today):

- Ask check, added to `tests/hooks/test_ask_format_check.py`. The stand-in `superclaude` is called for a Bash command in which `ask` follows a space (`orca orchestration ask`), a tab and a line break; these three commands hold no quote, no backslash and no `--question`, so only the `ask` rule can start the checker for them. It is called when `ask` follows a quote (`orca orchestration 'ask' --question x`). It is called for a command that holds `--question` and no `orchestration ask` (`orca orchestration task-show --question x`). It is called for `orca orchestration task-show --ques"tion" 'x'`. It is called for `orca orchestration task-show --ques\tion x` (the backslash is a real character, not a tab); it holds no quote, so only the backslash rule can start the checker for it (review finding M3). For a command that holds `orchestration ask`, with the reply `GOOD` nothing is printed and with the reply `BAD` the printed context holds `ask-format:`, the same as the existing test at lines 446-450 expects; add the same pair for one more spelling, with the ask after another command on a second line.
- `ic` with a stand-in `claude`, in `tests/hooks/test_ic_launcher_args.py`, built like `run_ic` in `tests/cli/test_ic_launcher.py:34-68` (a stand-in `claude` first on a test-only program search path, a temporary `HOME`, `AIENV` pointing at an empty temporary file). The stand-in prints one line per argument it received. With no arguments the stand-in receives exactly `--dangerously-skip-permissions`; with `--no-yolo` it receives no argument; with `-- one "two words"` it receives exactly `--dangerously-skip-permissions`, `one`, `two words`; with `--no-yolo -- one "two words"` it receives exactly `one`, `two words`.

Then run `uv run pytest tests/skills/test_sc_recommend_routing_contract.py tests/hooks/test_ask_format_check.py tests/hooks/test_ic_launcher_args.py -v` once, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of new tests that pass today.

Acceptance criteria:
- The three test files hold a test for every bullet above; `uv run ruff check` on the three files passes.
- `./artifacts/t1-red.log` shows failing tests for exactly: the reminder as JSON, the two plain task commands, the changed-verdict test (review finding M1), and the text test of `ic`. A test of new behaviour that passes today is a reason to stop and ask.
- Every test of the "must pass before and after" group and every test that existed before this task passes in `./artifacts/t1-red.log`. One of them failing today is a reason to stop and ask.
- The diff of this task holds only added lines in the two existing test files and the new test file; no file under `src/` or `plugins/` is changed.
- Each new test that runs a script (review finding M2) uses a temporary `HOME`; none reads or writes the real home folder.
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
Start sha: 0be05d42ca13f605b142268aee41b8d7c6156def
Diff against the start snapshot: diff --git a/tests/hooks/test_ask_format_check.py b/tests/hooks/test_ask_format_check.py
index 95975fc66..3d7ffa327 100644
--- a/tests/hooks/test_ask_format_check.py
+++ b/tests/hooks/test_ask_format_check.py
@@ -718,3 +718,57 @@ def test_a_symlinked_log_is_never_written(tmp_path):
     (state / "log.jsonl").symlink_to(target)
     done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
     assert target.read_text() == "" and done.out != ""
+
+
+# --- which Bash commands reach the checker (issue 1822) ----------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "command",
+    ["orca orchestration task-list --json", "orca orchestration task-create --title x"],
+)
+def test_a_plain_task_command_starts_no_checker(tmp_path, command):
+    payload = tool_payload("Bash", {"command": command})
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert not done.called and done.out == "" and done.log == []
+
+
+def test_a_question_flag_without_the_word_ask_in_the_command_is_checked(tmp_path):
+    payload = tool_payload(
+        "Bash",
+        {
+            "command": "orca orchestration check --question x",
+            "description": "list tasks",
+        },
+    )
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert done.called
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        # no quote, no backslash and no --question: only the word ask can start the checker
+        "orca orchestration ask",
+        "orca orchestration\task",
+        "orca orchestration\nask",
+        "orca orchestration 'ask' --question x",
+        "orca orchestration task-show --question x",
+        "orca orchestration task-show --ques\"tion\" 'x'",
+        # a real backslash and no quote: only the backslash can start the checker
+        "orca orchestration task-show --ques\\tion x",
+    ],
+)
+def test_a_command_that_may_hold_a_question_reaches_the_checker(tmp_path, command):
+    payload = tool_payload("Bash", {"command": command})
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert done.called
+
+
+@pytest.mark.parametrize("command", [ORCA_ASK, "echo start\n" + ORCA_ASK])
+def test_an_orchestration_ask_keeps_its_printed_result(tmp_path, command):
+    payload = tool_payload("Bash", {"command": command})
+    good = run(tmp_path / "g", "pre-tool", payload, reply=GOOD)
+    assert good.called and good.out == ""
+    bad = run(tmp_path / "b", "pre-tool", payload, reply=BAD)
+    assert "ask-format:" in bad.json["hookSpecificOutput"]["additionalContext"]
diff --git a/tests/skills/test_sc_recommend_routing_contract.py b/tests/skills/test_sc_recommend_routing_contract.py
index 4a28ad0f7..1abc1cbec 100644
--- a/tests/skills/test_sc_recommend_routing_contract.py
+++ b/tests/skills/test_sc_recommend_routing_contract.py
@@ -11,6 +11,7 @@ silently.
 from __future__ import annotations
 
 import json
+import os
 import shutil
 import subprocess
 from pathlib import Path
@@ -423,3 +424,27 @@ def test_hook_is_fail_open_and_matches_only_recommend(payload, reminds):
     assert ("<sc-recommend-phase0-reminder" in result.stdout) is reminds
     if not reminds:
         assert result.stdout == ""
+
+
+@pytest.mark.skipif(
+    not (shutil.which("bash") and shutil.which("jq")),
+    reason="hook behavior check needs bash and jq on PATH",
+)
+def test_hook_prints_the_reminder_as_json_the_model_receives(tmp_path):
+    payload = {"tool_name": "Skill", "tool_input": {"skill": "sc-recommend"}}
+    result = subprocess.run(
+        ["bash", str(_HOOK)],
+        input=json.dumps(payload),
+        capture_output=True,
+        text=True,
+        timeout=10,
+        check=False,
+        env={"HOME": str(tmp_path), "PATH": os.environ["PATH"]},
+    )
+    assert result.returncode == 0
+    assert len(result.stdout) < 10_000
+    out = json.loads(result.stdout)
+    assert out["hookSpecificOutput"]["hookEventName"] == "PreToolUse"
+    context = out["hookSpecificOutput"]["additionalContext"]
+    assert "<sc-recommend-phase0-reminder" in context
+    assert "</sc-recommend-phase0-reminder>" in context
diff --git a/tests/hooks/test_ic_launcher_args.py b/tests/hooks/test_ic_launcher_args.py
new file mode 100644
index 000000000..6c134ecc6
--- /dev/null
+++ b/tests/hooks/test_ic_launcher_args.py
@@ -0,0 +1,68 @@
+"""Tests for how the `ic` launcher hands its arguments to `claude` (issue 1822).
+
+Bash older than 4.4 stops with "unbound variable" when an empty array is expanded as
+`"${arr[@]}"` under `set -u`. That fault cannot be shown on current bash, so a text test pins
+the safe form and the run tests pin the arguments a stand-in `claude` receives.
+"""
+
+from __future__ import annotations
+
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+IC_SCRIPT = Path(__file__).resolve().parents[2] / "src/superclaude/scripts/ic"
+BARE = '"${claude_args[@]}"'
+SAFE = "${claude_args[@]+" + BARE + "}"
+
+# The stand-in prints one line per argument it received.
+_STUB_CLAUDE = '#!/bin/sh\nfor a in "$@"; do echo "ARG=$a"; done\n'
+
+
+def test_both_start_lines_expand_the_argument_array_in_the_safe_form():
+    lines = IC_SCRIPT.read_text(encoding="utf-8").splitlines()
+    starts = [line for line in lines if "exec claude" in line]
+    assert len(starts) == 2
+    assert all(SAFE in line for line in starts)
+    assert not [line for line in lines if BARE in line.replace(SAFE, "")]
+
+
+@pytest.mark.skipif(shutil.which("bash") is None, reason="the ic launcher needs bash")
+@pytest.mark.parametrize(
+    ("args", "received"),
+    [
+        ([], ["--dangerously-skip-permissions"]),
+        (["--no-yolo"], []),
+        (
+            ["--", "one", "two words"],
+            ["--dangerously-skip-permissions", "one", "two words"],
+        ),
+        (["--no-yolo", "--", "one", "two words"], ["one", "two words"]),
+    ],
+)
+def test_the_stand_in_claude_receives_exactly_these_arguments(tmp_path, args, received):
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    stub = bin_dir / "claude"
+    stub.write_text(_STUB_CLAUDE)
+    stub.chmod(0o755)
+    home = tmp_path / "home"
+    home.mkdir()
+    aienv = tmp_path / "aienv"
+    aienv.write_text("")
+    proc = subprocess.run(
+        ["bash", str(IC_SCRIPT), *args],
+        env={
+            "PATH": f"{bin_dir}:/usr/bin:/bin",
+            "HOME": str(home),
+            "AIENV": str(aienv),
+        },
+        capture_output=True,
+        text=True,
+        timeout=30,
+        check=False,
+    )
+    assert proc.returncode == 0, proc.stderr
+    assert proc.stdout.splitlines() == [f"ARG={value}" for value in received]
diff --git a/.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t1-red.md b/.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t1-red.md
new file mode 100644
index 000000000..12b725bd6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t1-red.md
@@ -0,0 +1,22 @@
+# Task 1: the failing run before any script change
+
+Run: `uv run pytest tests/skills/test_sc_recommend_routing_contract.py tests/hooks/test_ask_format_check.py tests/hooks/test_ic_launcher_args.py -v`
+Saved as `./artifacts/t1-red.log` (182 lines). Result line (`./artifacts/t1-red.log:182`): 5 failed, 120 passed.
+
+## Failing tests (new behaviour) and their cause in today's scripts
+
+- `tests/skills/test_sc_recommend_routing_contract.py::test_hook_prints_the_reminder_as_json_the_model_receives` (`./artifacts/t1-red.log:37`): the script prints the reminder as plain text with `cat <<'EOF'`, `src/superclaude/hooks/scripts/sc-recommend-phase0.sh:38`, so the output is not JSON.
+- `tests/hooks/test_ask_format_check.py::test_a_plain_task_command_starts_no_checker[orca orchestration task-list --json]` (`./artifacts/t1-red.log:118`): the condition `*ask*` at `src/superclaude/hooks/scripts/ask-format-check.sh:272` matches the letters `ask` inside `task-list`, so the Python check starts.
+- `tests/hooks/test_ask_format_check.py::test_a_plain_task_command_starts_no_checker[orca orchestration task-create --title x]` (`./artifacts/t1-red.log:119`): the same line 272 matches `ask` inside `task-create`.
+- `tests/hooks/test_ask_format_check.py::test_a_question_flag_without_the_word_ask_in_the_command_is_checked` (`./artifacts/t1-red.log:120`): the command holds no `ask`, so `src/superclaude/hooks/scripts/ask-format-check.sh:273` ends the script before the check. (The word `tasks` in the description lets the input pass the raw test at line 132.)
+- `tests/hooks/test_ic_launcher_args.py::test_both_start_lines_expand_the_argument_array_in_the_safe_form` (`./artifacts/t1-red.log:130`): `src/superclaude/scripts/ic:128` and `:130` expand the array as a bare `"${claude_args[@]}"`.
+
+## New tests that pass today (must pass before and after)
+
+- `test_a_command_that_may_hold_a_question_reaches_the_checker`, seven commands (`./artifacts/t1-red.log:121-127`): `ask` after a space, a tab and a line break; `ask` after a quote; `task-show --question x`; `task-show --ques"tion" 'x'`; `task-show --ques\tion x` with a real backslash.
+- `test_an_orchestration_ask_keeps_its_printed_result`, two commands (`./artifacts/t1-red.log:128-129`): the plain ask and the ask after another command on a second line, each with the replies `GOOD` and `BAD`.
+- `test_the_stand_in_claude_receives_exactly_these_arguments`, four argument cases (`./artifacts/t1-red.log:131-134`).
+
+## Tests that existed before this task
+
+All pass: the 120 passed tests are the 13 new passing cases above plus 107 earlier ones; the 5 failures are all new tests. The earlier `test_bash_orchestration_ask_good_and_bad` passes at `./artifacts/t1-red.log:90`.
New untracked file .dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/t1-red.log (182 lines, the saved pytest output; read it at that path).
git status --porcelain of src/ plugins/ tests/ at review time:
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
