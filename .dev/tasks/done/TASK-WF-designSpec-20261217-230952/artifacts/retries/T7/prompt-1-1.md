cadde3ea6b8459e4f3f49750a80dfe9805947843
Review one task for spec compliance.

Task brief: ## Task 7: Add the `superclaude asks check` subcommand and its import entry

Depends on: Task 5

In `src/superclaude/cli/asks/commands.py` add a `check` subcommand to `asks_group` (`commands.py:72`) as in design section 3.4: `superclaude asks check --stdin --source {stop|subagent-stop|bash|ask-user|write|edit}`. Input is raw text for `stop`, `subagent-stop` and `bash`, the tool input JSON for `ask-user`, `{"file_path","content"}` for `write`, and `{"file_path","old_string","new_string"}` for `edit`; for `edit` it reads the target file read-only (at most 1 MiB, no symlink) and applies the edit only when `old_string` occurs exactly once, otherwise the result is `unavailable`. Output is one JSON line `{"result","findings":[{"id","hard","text"}],"first_line","blocks","refusal"}`; exit 0 whenever the check completed, exit 2 on a usage error; any exception, bad input, unreadable file or timeout prints `{"result":"unavailable",...}` and exits 0. Import `superclaude.cli.sweep.ask_format` in `commands.py` and add the name `superclaude.cli.sweep.ask_format` to `ASKS_MAY_IMPORT` in `tests/engine/test_import_boundaries.py:27-41` with a one-line comment. Build no argv list literal that starts with an Orca verb or `git`, so `tests/engine/test_callsite_static.py` needs no policy entry. Add command tests to `tests/asks/test_asks.py` using `click.testing.CliRunner` (the file already does this for `retire-net`).

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py tests/engine/ -v` passes, including new tests for a valid block, an invalid block (finding ids and a refusal text starting `ask-format:`), a non-JSON input for `write` (result `unavailable`, exit 0), an `edit` with a unique `old_string` (checked) and an ambiguous one (`unavailable`), and a file over 1 MiB or a symlink (`unavailable`).
- Callers and dependents checked: `src/superclaude/cli/asks/__init__.py` still exports `asks_group` unchanged, and `tests/engine/test_cli.py` and `tests/engine/test_zero_invocation.py` (they import `commands`) pass.

AC ids (source order):
T7.AC1: `uv run pytest tests/asks/test_asks.py tests/engine/ -v` passes, including new tests for a valid block, an invalid block (finding ids and a refusal text starting `ask-format:`), a non-JSON input for `write` (result `unavailable`, exit 0), an `edit` with a unique `old_string` (checked) and an ambiguous one (`unavailable`), and a file over 1 MiB or a symlink (`unavailable`).
T7.AC2: Callers and dependents checked: `src/superclaude/cli/asks/__init__.py` still exports `asks_group` unchanged, and `tests/engine/test_cli.py` and `tests/engine/test_zero_invocation.py` (they import `commands`) pass.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: cadde3ea6b8459e4f3f49750a80dfe9805947843
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index a339a0e58..2d85c5042 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -7,13 +7,14 @@ import json
 import sys
 import time
 from datetime import datetime, timezone
+from pathlib import Path
 
 import click
 
 from superclaude.cli.engine.orca import orca_runner
 from superclaude.cli.engine.state import LockTimeout
+from superclaude.cli.sweep import ask_format, probes
 from superclaude.cli.sweep import ledger as run_ledger
-from superclaude.cli.sweep import probes
 
 from . import module as ask_module
 from . import net, relay, store
@@ -166,3 +167,111 @@ def net_status_command() -> None:
         listed == "absent" or (listed == "present" and result["enabled"] is False)
     ) and result["lapsed"] is False
     sys.exit(0 if healthy else 1)
+
+
+# What `check` reads: stdin and a target file are each cut off at this size (design section 3.4).
+CHECK_MAX_BYTES = 1024 * 1024
+CHECK_SOURCES = ("stop", "subagent-stop", "bash", "ask-user", "write", "edit")
+# `check` source name -> the `source` of `ask_format.check` (a Stop and a SubagentStop message are chat text)
+_CHECK_KIND = {
+    "stop": "chat",
+    "subagent-stop": "chat",
+    "bash": "bash",
+    "ask-user": "ask-user",
+    "write": "write",
+    "edit": "edit",
+}
+
+
+def _text_to_check(source: str, raw: str) -> str | None:
+    """The text ``ask_format.check`` reads for this source, or None when the input cannot be used.
+
+    ``write`` is the file content; ``edit`` is the target file with the one edit applied, read-only,
+    at most 1 MiB, never through a symlink, and only when ``old_string`` occurs exactly once.
+    """
+    if source not in ("write", "edit"):
+        return raw
+    data = json.loads(raw)
+    if not isinstance(data, dict):
+        return None
+    if source == "write":
+        content = data.get("content")
+        return content if isinstance(content, str) else None
+    path_text, old, new = (
+        data.get("file_path"),
+        data.get("old_string"),
+        data.get("new_string"),
+    )
+    if (
+        not (
+            isinstance(path_text, str) and isinstance(old, str) and isinstance(new, str)
+        )
+        or not old
+    ):
+        return None
+    path = Path(path_text)
+    if path.is_symlink() or not path.is_file() or path.stat().st_size > CHECK_MAX_BYTES:
+        return None
+    current = path.read_text(encoding="utf-8")
+    return current.replace(old, new, 1) if current.count(old) == 1 else None
+
+
+def _unavailable() -> dict:
+    return {
+        "result": "unavailable",
+        "findings": [],
+        "first_line": "",
+        "blocks": 0,
+        "refusal": "",
+    }
+
+
+def _check_result(source: str, raw: str) -> dict:
+    try:
+        text = _text_to_check(source, raw)
+        if text is None:
+            return _unavailable()
+        found = ask_format.check(text, source=_CHECK_KIND[source])
+    except (
+        Exception
+    ):  # bad input, an unreadable file or an internal fault: the check could not run
+        return _unavailable()
+    return {
+        "result": found.result,
+        "findings": [
+            {"id": f.id, "hard": f.hard, "text": f.text} for f in found.findings
+        ],
+        "first_line": found.first_line,
+        "blocks": found.blocks,
+        "refusal": ask_format.refusal_text(found.findings)
+        if found.result == "invalid"
+        else "",
+    }
+
+
+@asks_group.command("check")
+@click.option(
+    "--stdin",
+    "use_stdin",
+    is_flag=True,
+    required=True,
+    help="Read the text to check from stdin.",
+)
+@click.option(
+    "--source",
+    type=click.Choice(CHECK_SOURCES),
+    required=True,
+    help="What stdin holds: raw text (stop, subagent-stop, bash) or the tool input JSON (ask-user, write, edit).",
+)
+def check_command(use_stdin: bool, source: str) -> None:
+    """Check the ask block(s) in a message, a Bash command, a question call or a file write.
+
+    Prints one JSON line {result, findings, first_line, blocks, refusal}. Exit 0 whenever the check
+    completed or could not run (result "unavailable"); exit 2 on a usage error.
+    """
+    try:
+        raw = sys.stdin.read(CHECK_MAX_BYTES + 1)
+    except Exception:  # unreadable stdin: the check could not run
+        raw = None
+    unusable = raw is None or len(raw) > CHECK_MAX_BYTES
+    click.echo(json.dumps(_unavailable() if unusable else _check_result(source, raw)))
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 63fd07a96..275d12fe3 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -744,20 +744,181 @@ def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
     assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"
 
 
-def test_the_asks_group_has_the_relay_retire_and_status_commands_only():
-    assert set(commands.asks_group.commands) == {"relay", "retire-net", "net-status"}
+def test_the_asks_group_has_the_relay_retire_status_and_check_commands_only():
+    assert set(commands.asks_group.commands) == {
+        "relay",
+        "retire-net",
+        "net-status",
+        "check",
+    }
 
 
 def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names():
-    """Issue 1399: `superclaude asks --help` (through the real main group) lists the three commands the
-    user guides name, and no `install-net`."""
+    """Issue 1399: `superclaude asks --help` (through the real main group) lists the commands the
+    user guides name (issue 1298 adds `check`), and no `install-net`."""
     from superclaude.cli.main import main
 
     result = CliRunner().invoke(main, ["asks", "--help"])
     assert result.exit_code == 0, result.output
     block = result.output.split("Commands:", 1)[1]
     names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
-    assert names == ["net-status", "relay", "retire-net"]
+    assert names == ["check", "net-status", "relay", "retire-net"]
+
+
+# --- `asks check` (issue 1298) -------------------------------------------------------------------
+
+VALID_FACT = (
+    "DECISION NEEDED: Confirm the rollout order for the release train\n"
+    "Category: fact\n"
+    "Context: The order was agreed in the planning thread and nothing has changed since then.\n"
+    "Evidence: src/superclaude/cli/sweep/ask_format.py\n"
+)
+OPEN_NO_RECOMMEND = (
+    "DECISION NEEDED: Pick the rollout order for the release train\n"
+    "Category: open-decision\n"
+    "Context: Two orders are possible and the team has not chosen one yet.\n"
+    "Options:\n"
+    "- First: ship the sweep part before the hook part\n"
+    "- Second: ship the hook part before the sweep part\n"
+    "Evidence: src/superclaude/cli/sweep/ask_format.py\n"
+)
+
+
+def _run_check(source: str, text: str):
+    result = CliRunner().invoke(
+        commands.asks_group, ["check", "--stdin", "--source", source], input=text
+    )
+    return result, json.loads(result.output.strip().splitlines()[-1])
+
+
+def test_check_accepts_a_valid_block_from_a_stop_message():
+    result, out = _run_check("stop", "Some text first.\n\n" + VALID_FACT)
+    assert result.exit_code == 0
+    assert out["result"] == "valid" and out["blocks"] == 1
+    assert out["first_line"].startswith("DECISION NEEDED:") and out["refusal"] == ""
+    assert not [f for f in out["findings"] if f["hard"]]
+
+
+def test_check_reports_an_invalid_block_with_finding_ids_and_a_refusal():
+    result, out = _run_check("subagent-stop", OPEN_NO_RECOMMEND)
+    assert result.exit_code == 0
+    assert out["result"] == "invalid"
+    assert "T2" in {f["id"] for f in out["findings"] if f["hard"]}
+    assert out["refusal"].startswith("ask-format:")
+
+
+def test_check_reads_the_question_argument_of_a_bash_command():
+    command = "orca orchestration ask --question 'Confirm the rollout order for the release train today'"
+    result, out = _run_check("bash", command)
+    assert result.exit_code == 0 and out["result"] == "valid" and out["blocks"] == 1
+
+
+def test_check_reads_a_question_call_as_json():
+    payload = json.dumps(
+        {
+            "questions": [
+                {
+                    "question": "Which rollout order should we use for the release train?",
+                    "options": [
+                        {
+                            "label": "Sweep first (Recommended)",
+                            "description": "ship the sweep part first",
+                        },
+                        {
+                            "label": "Hook first",
+                            "description": "ship the hook part first",
+                        },
+                    ],
+                }
+            ]
+        }
+    )
+    result, out = _run_check("ask-user", payload)
+    assert result.exit_code == 0 and out["result"] == "valid" and out["blocks"] == 1
+
+
+def test_check_of_a_write_with_input_that_is_not_json_is_unavailable_with_exit_0():
+    result, out = _run_check("write", "this is not json")
+    assert result.exit_code == 0 and out["result"] == "unavailable"
+
+
+def test_check_of_a_write_reads_the_content():
+    payload = json.dumps({"file_path": "x.md", "content": OPEN_NO_RECOMMEND})
+    result, out = _run_check("write", payload)
+    assert result.exit_code == 0 and out["result"] == "invalid"
+
+
+def test_check_of_an_edit_with_a_unique_old_string_checks_the_edited_file(tmp_path):
+    target = tmp_path / "hold.md"
+    target.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
+    payload = json.dumps(
+        {
+            "file_path": str(target),
+            "old_string": "PLACEHOLDER",
+            "new_string": VALID_FACT,
+        }
+    )
+    result, out = _run_check("edit", payload)
+    assert result.exit_code == 0 and out["result"] == "valid" and out["blocks"] == 1
+    assert "PLACEHOLDER" in target.read_text(encoding="utf-8")  # the command only reads
+
+
+def test_check_of_an_edit_with_an_ambiguous_old_string_is_unavailable(tmp_path):
+    target = tmp_path / "hold.md"
+    target.write_text("same\nsame\n", encoding="utf-8")
+    payload = json.dumps(
+        {"file_path": str(target), "old_string": "same", "new_string": VALID_FACT}
+    )
+    result, out = _run_check("edit", payload)
+    assert result.exit_code == 0 and out["result"] == "unavailable"
+
+
+def test_check_of_an_edit_of_a_missing_file_is_unavailable(tmp_path):
+    payload = json.dumps(
+        {"file_path": str(tmp_path / "none.md"), "old_string": "a", "new_string": "b"}
+    )
+    result, out = _run_check("edit", payload)
+    assert result.exit_code == 0 and out["result"] == "unavailable"
+
+
+def test_check_of_an_edit_of_a_file_over_1_mib_is_unavailable(tmp_path):
+    target = tmp_path / "big.md"
+    target.write_text("A" + "x" * commands.CHECK_MAX_BYTES, encoding="utf-8")
+    payload = json.dumps(
+        {"file_path": str(target), "old_string": "A", "new_string": "B"}
+    )
+    result, out = _run_check("edit", payload)
+    assert result.exit_code == 0 and out["result"] == "unavailable"
+
+
+def test_check_of_an_edit_through_a_symlink_is_unavailable(tmp_path):
+    real = tmp_path / "real.md"
+    real.write_text("Intro line.\nPLACEHOLDER\n", encoding="utf-8")
+    link = tmp_path / "link.md"
+    link.symlink_to(real)
+    payload = json.dumps(
+        {"file_path": str(link), "old_string": "PLACEHOLDER", "new_string": VALID_FACT}
+    )
+    result, out = _run_check("edit", payload)
+    assert result.exit_code == 0 and out["result"] == "unavailable"
+
+
+def test_check_with_input_over_1_mib_is_unavailable():
+    result, out = _run_check("stop", "x" * (commands.CHECK_MAX_BYTES + 1))
+    assert result.exit_code == 0 and out["result"] == "unavailable"
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["check", "--stdin"],
+        ["check", "--source", "stop"],
+        ["check", "--stdin", "--source", "nonsense"],
+    ],
+)
+def test_check_exits_2_on_a_usage_error(args):
+    result = CliRunner().invoke(commands.asks_group, args, input="x")
+    assert result.exit_code == 2
 
 
 def test_net_status_reports_a_leftover_job_and_a_lapsed_scan():
diff --git a/tests/engine/test_import_boundaries.py b/tests/engine/test_import_boundaries.py
index a2342cd66..1525860fc 100644
--- a/tests/engine/test_import_boundaries.py
+++ b/tests/engine/test_import_boundaries.py
@@ -34,6 +34,7 @@ ASKS_MAY_IMPORT = {
     "superclaude.cli.engine.orca",
     "superclaude.cli.engine.state",
     "superclaude.cli.issue_watch.launch",
+    "superclaude.cli.sweep.ask_format",  # asks/commands.py `check` subcommand (issue 1298); the pure ask definition
     "superclaude.cli.sweep.contract",
     "superclaude.cli.sweep.ledger",
     "superclaude.cli.sweep.probes",


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds one command (`check`) to the existing group `asks_group` in src/superclaude/cli/asks/commands.py and changes no existing symbol's name or signature. Dependents of `asks_group`: src/superclaude/cli/asks/__init__.py (re-export, unchanged, diff empty) and src/superclaude/cli/main.py:593-595 (registers the group, unchanged). Two existing tests that pinned the exact command set of the group (tests/asks/test_asks.py, the set test and the `--help` test) were updated for the new command. Extras: `uv run ruff check` passes on the three touched files, and `uv run pytest tests/asks/test_asks.py tests/engine/ tests/sweep -q` gives 1851 passed. The touched set is src/superclaude/cli/asks/commands.py, tests/asks/test_asks.py and tests/engine/test_import_boundaries.py; the new module src/superclaude/cli/sweep/ask_format.py is unchanged in this task.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
