8868186291d185558c574f7a5d1d931b9aade005
Review one task for spec compliance.

Task brief: (task id T2; AC ids T2.AC1.. in the order of the Acceptance criteria bullets)
## Task 2: Deny AskUserQuestion on the coordinator's launch command only

Depends on: Task 1

Source requirement R2 and acceptance A2. In `tests/paid/harness.py` add an optional parameter `disallowed_tools: tuple[str, ...] = ()` to `claude_command`; when it is not empty the command ends with ` --disallowedTools <names joined by a space>`, placed after the quoted prompt (the option is variadic, so a prompt typed after it could be read as a tool name). Add the same optional parameter to `Suite._claude` and pass it to `claude_command`; in `Suite.setup` the coordinator launch (`self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF, coordinator_terminal)`) passes `disallowed_tools=("AskUserQuestion",)`. `Suite.start_worker` and the sender and C4 launches do not pass it. Do not put a deny rule in `write_claude_config`: its `settings.json` is shared by every session and the case C2 needs `AskUserQuestion`.

Run `claude --help` (no model call), save the lines about `--disallowedTools` to `./artifacts/t2-claude-help.log`, and note there whether the installed flag name matches. Dependents that must keep working unchanged: `test_claude_command_is_one_line_and_quotes_the_prompt` in `tests/paid/test_harness.py` (both `claude_command` calls with four arguments, including the one that ends with `--session-id sid`), and `test_c4_dispatch_worker_ask` in `tests/paid/test_terminal_asks_real.py`, which calls `claude_command(suite.prefix(), "haiku", sid, "")`.

Acceptance criteria:
- `./artifacts/t2-claude-help.log` holds the `--disallowedTools` lines of `claude --help`.
- A new free test in `tests/paid/test_harness.py` shows that `claude_command("HOME=/h", "haiku", "sid", "say hi", ("AskUserQuestion",))` is one line that ends with ` --disallowedTools AskUserQuestion` and holds the quoted prompt before that flag, and that the call with four arguments is byte for byte what it was before the change.
- A new free test shows, by `inspect.getsource`, that `Suite.setup` passes `disallowed_tools=("AskUserQuestion",)` for the coordinator, that `Suite.start_worker` passes no `disallowed_tools`, and that `write_claude_config` writes no `deny` rule.
- `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is `tests/paid/` and this package. No file under `src/superclaude/` changes: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/` and `src/superclaude/core/WORKER-CONTRACT.md` stay as they are. No `.claude/` path is edited or staged.
- Tasks 1 to 4 are free: no model call, no spend. Task 5 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the caps in `tests/paid/budget.py` (25 USD, 600 calls) still apply.
- Task 5 runs C0 to C6 once. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- The work goes on branch `ironbelly/issue-1142-brief` (from `origin/integration`); the executor commits nothing and opens no pull request.
- The worker, sender and C2 sessions keep `AskUserQuestion`: the case C2 needs it, and the isolated HOME `settings.json` is shared by every session, so the deny goes on the coordinator's launch command only.
- UNVERIFIED until settled: whether the new brief wording alone is enough for every model run, and whether the deny flag parses as intended when it follows the prompt; the paid run in Task 5 settles both.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 8868186291d185558c574f7a5d1d931b9aade005
Diff against the start snapshot: diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 1db1dc599..64f3260b5 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -244,11 +244,24 @@ def parse_relay_summary(text: str) -> dict | None:
     return found
 
 
-def claude_command(prefix: str, model: str, session_id: str, prompt: str) -> str:
-    """One shell line that starts an interactive Claude session with its first prompt."""
+def claude_command(
+    prefix: str,
+    model: str,
+    session_id: str,
+    prompt: str,
+    disallowed_tools: tuple[str, ...] = (),
+) -> str:
+    """One shell line that starts an interactive Claude session with its first prompt.
+
+    ``--disallowedTools`` takes a variadic list, so it goes after the quoted prompt: a prompt
+    typed after it could be read as one more tool name.
+    """
     one_line = " ".join(prompt.split())
     quoted = f" {shlex.quote(one_line)}" if one_line else ""
-    return f"{prefix} claude --model {model} --session-id {session_id}{quoted}"
+    deny = (
+        f" --disallowedTools {' '.join(disallowed_tools)}" if disallowed_tools else ""
+    )
+    return f"{prefix} claude --model {model} --session-id {session_id}{quoted}{deny}"
 
 
 def write_claude_config(iso_home: Path, worktree: Path) -> None:
@@ -383,8 +396,11 @@ class Suite:
         # The relay shell is not bound to the Run (run-use would take the Run from the coordinator
         # session); `superclaude asks relay --run <id>` names the Run instead.
         self._shell(f"export {self.prefix()}; cd {shlex.quote(str(self.worktree))}")
+        # The coordinator never asks a person: the tool is denied on its launch command only. The
+        # isolated HOME settings.json is shared by every session and the case C2 needs the tool.
         self.coordinator = self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF,
-                                        coordinator_terminal)  # fmt: skip
+                                        coordinator_terminal,
+                                        disallowed_tools=("AskUserQuestion",))  # fmt: skip
         threading.Thread(target=self._ticker, daemon=True).start()
 
     def _terminal(self, name: str) -> str:
@@ -401,11 +417,16 @@ class Suite:
     # --- sessions ----------------------------------------------------------------------------
 
     def _claude(
-        self, name: str, model: str, prompt: str, handle: str | None = None
+        self,
+        name: str,
+        model: str,
+        prompt: str,
+        handle: str | None = None,
+        disallowed_tools: tuple[str, ...] = (),
     ) -> Session:
         sid = str(uuid.uuid4())
         session = Session(name, model, sid, handle or self._terminal(name))
-        command = claude_command(self.prefix(), model, sid, prompt)
+        command = claude_command(self.prefix(), model, sid, prompt, disallowed_tools)
         self.sessions.append(session)
         for attempt in range(3):
             self.orca.call(
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 49245759d..46566dd4e 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -115,6 +115,37 @@ def test_claude_command_is_one_line_and_quotes_the_prompt():
     )
 
 
+def test_claude_command_denies_tools_after_the_quoted_prompt():
+    """Issue 1142: the deny flag is variadic, so it follows the prompt; no deny changes nothing."""
+    cmd = harness.claude_command(
+        "HOME=/h", "haiku", "sid", "say hi", ("AskUserQuestion",)
+    )
+    assert "\n" not in cmd
+    assert cmd.endswith(" --disallowedTools AskUserQuestion")
+    assert cmd.index("'say hi'") < cmd.index("--disallowedTools")
+    # the call with four arguments is what it was before the parameter existed
+    plain = "HOME=/h claude --model haiku --session-id sid"
+    assert (
+        harness.claude_command("HOME=/h", "haiku", "sid", "say hi")
+        == f"{plain} 'say hi'"
+    )
+    assert harness.claude_command("HOME=/h", "haiku", "sid", "") == plain
+    assert "--disallowedTools" not in harness.claude_command(
+        "HOME=/h", "haiku", "sid", "x", ()
+    )
+
+
+def test_only_the_coordinator_launch_denies_ask_user_question():
+    """Issue 1142: the C2 case needs the tool and settings.json is shared, so only one launch denies it."""
+    coordinator_launch = inspect.getsource(harness.Suite.setup).split(
+        'self._claude("coordinator"'
+    )[1]
+    assert 'disallowed_tools=("AskUserQuestion",)' in coordinator_launch
+    assert "disallowed_tools" not in inspect.getsource(harness.Suite.start_worker)
+    config = inspect.getsource(harness.write_claude_config).lower()
+    assert "deny" not in config and "disallow" not in config
+
+
 def test_claude_config_trusts_the_worktree_and_allows_orca(tmp_path):
     harness.write_claude_config(tmp_path, Path("/wt"))
     state = json.loads((tmp_path / ".claude.json").read_text())

Codegraph context
index_state: fresh
checked_at: 2026-12-08T16:02:58Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbols not in the touched set: claude_command is called by test_c4_dispatch_worker_ask at tests/paid/test_terminal_asks_real.py:469 with four arguments (Read: claude_command(suite.prefix(), "haiku", sid, ""), unchanged behaviour); other callers are in the touched files (Suite._claude, the two tests of tests/paid/test_harness.py). Suite._claude is called by Suite.setup and Suite.start_worker (both in harness.py) and by test_every_literal_relay_command_lives_in_a_function_that_runs_under_the_prefix (tests/paid/test_harness.py, touched file).
Evidence files of this task (untracked, in the package): .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926/artifacts/t2-claude-help.log (claude --help lines about --disallowedTools and the note on the flag name), artifacts/t2-test.log (uv run pytest tests/paid -q: 150 passed, 8 skipped), artifacts/t2-lint.log (ruff check and format check pass).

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
