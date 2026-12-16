1dea413402bd8fd277fa3b673762307fbfe6ae3a
Review one task for spec compliance.

Task brief: ## Task 11: Make the ask-net job reuse its session and let `create_args` build a disabled job

In `src/superclaude/cli/asks/net.py` change `create_args` (:31) so the argument at :44 is `"--reuse-session"` instead of `"--fresh-session"`, so later automation runs go to the previous live session of the job and no new coordinator-worktree session is started each run. Give `create_args` a second parameter `enabled` (default true, so the default argv keeps `"--enabled"` at :52 exactly as today); when `enabled` is false the argv has no `--enabled` token and instead carries the option that creates a job switched off (read `orca automations create --help` once to find it, for example an explicit disabled option, and use exactly that; do not invent one). Update every pin that names the old flag or the enabled token in the same change: `tests/asks/test_asks.py` (:573, which asserts `--fresh-session` and `--enabled`), `tests/asks/test_sentinel_pins.py` (:155, asserts `--enabled` in the create argv) and `tests/engine/test_allowlist_asks.py` (:106-108, which asserts exactly one create template built from `net.create_args("<workspace>")`, and :119-122, the malformed-workspace case). `src/superclaude/cli/asks/policy.py` builds `ASK_CONTROL` from `net.create_args` (:29); with the default parameter no policy edit is needed in this task. Confirm that `tests/engine/test_callsite_inventory.py` (`test_the_net_calls_fit_the_control_policy` at :336) and `tests/paid/harness.py` (it builds its argv from `create_args`) still work. The job stays `enabled: false` where it is today; this task does not switch any job on.

Covers: REQ-1399004

Acceptance criteria:
- `uv run pytest tests/asks/ tests/engine/ -v` passes with the argv pin on `--reuse-session`.
- `create_args("path:/x")` contains `--reuse-session` and `--enabled` and does not contain `--fresh-session`; `create_args("path:/x", enabled=False)` contains `--reuse-session`, does not contain `--enabled` and carries the disabled option found in the help; `ASK_CONTROL` still admits the default argv (checked by the existing allowlist test).
- The string `--fresh-session` does not appear in `src/superclaude/cli/asks/net.py` and appears in `tests/asks/test_asks.py` only as the negative assertion; the check is scoped to those files and the tests listed above, because other files (history, docs, the Orca option list) may name the flag for other reasons.
- The argv pins in `tests/asks/test_sentinel_pins.py` and `tests/engine/test_allowlist_asks.py` name `--reuse-session` where they named the old flag and still pass.

AC ids (source order): T11.AC1, T11.AC2, T11.AC3, T11.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 1dea413402bd8fd277fa3b673762307fbfe6ae3a
Diff against the start snapshot: --- a/src/superclaude/cli/asks/net.py
+++ b/src/superclaude/cli/asks/net.py
@@ -18,7 +18,6 @@
 TRIGGER = "*/5 * * * *"
 PRECHECK = "superclaude asks relay --check"
 PRECHECK_TIMEOUT_S = 120
-MODEL_ARGS = "--model sonnet"
 PROMPT = (
     "Run: superclaude asks relay --send. Report its output. Change nothing else: never "
     "answer, type into, restart or close a worker."
@@ -28,8 +27,20 @@
 Runner = Callable[[list[str]], tuple[int, str]]
 
 
-def create_args(workspace: str) -> list[str]:
-    """The ``orca automations create`` argv; ``workspace`` is the coordinator's worktree selector."""
+def create_args(workspace: str, enabled: bool = True) -> list[str]:
+    """The ``orca automations create`` argv; ``workspace`` is the coordinator's worktree selector.
+
+    ``--reuse-session`` sends each later run to the job's previous live session, so the job never starts a
+    new session in the coordinator worktree per run (issue 1399). Orca's documentation says extra agent
+    arguments (the old ``--model sonnet``) need a fresh session for every run and cannot be combined with
+    ``--reuse-session``, so the argv carries none and the session uses the agent's default arguments.
+    ``enabled=False`` makes the job with ``--disabled`` in place of ``--enabled``; the job then stays off
+    until a person switches it on.
+    """
+    if not enabled:
+        argv = create_args(workspace)
+        argv[argv.index("--enabled")] = "--disabled"
+        return argv
     return [
         "automations",
         "create",
@@ -41,8 +52,7 @@
         "claude",
         "--workspace",
         workspace,
-        "--fresh-session",
-        f"--extra-agent-args={MODEL_ARGS}",
+        "--reuse-session",
         "--precheck",
         PRECHECK,
         "--precheck-timeout",

--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -570,10 +570,26 @@
     assert argv[argv.index("--trigger") + 1] == "*/5 * * * *"
     assert argv[argv.index("--precheck") + 1] == "superclaude asks relay --check"
     assert argv[argv.index("--workspace") + 1] == "path:/x/coordinator"
-    assert "--fresh-session" in argv and "--enabled" in argv and argv[-1] == "--json"
+    assert "--reuse-session" in argv and "--enabled" in argv and argv[-1] == "--json"
+    assert (
+        "--fresh-session" not in argv
+    )  # issue 1399: later runs reuse the job's own session
+    assert not [
+        a for a in argv if a.startswith("--extra-agent-args")
+    ]  # Orca refuses them with it
     assert "opus" not in " ".join(argv)
 
 
+def test_create_args_default_and_disabled_variants():
+    on = net.create_args("path:/x")
+    off = net.create_args("path:/x", enabled=False)
+    assert "--reuse-session" in on and "--enabled" in on and "--disabled" not in on
+    assert "--reuse-session" in off and "--disabled" in off and "--enabled" not in off
+    assert "--fresh-session" not in on and "--fresh-session" not in off
+    swapped = [("--disabled" if a == "--enabled" else a) for a in on]
+    assert off == swapped  # the two argv differ in that one word only
+
+
 def test_a_deleted_job_is_defined_again_for_the_next_run():
     """Simulated lapse: the job disappears from Orca; the installer defines a new one (M2)."""
     orca = FakeOrca([])

--- a/tests/asks/test_sentinel_pins.py
+++ b/tests/asks/test_sentinel_pins.py
@@ -153,6 +153,7 @@
     assert create[:2] == ("automations", "create") and create[-1] == "--json"
     assert create.count("<arg>") == 4  # workspace, name, precheck, prompt
     assert "--enabled" in create and net.TRIGGER in create
+    assert "--reuse-session" in create and "--fresh-session" not in create
 
 
 @pytest.mark.parametrize(

--- a/tests/engine/test_allowlist_asks.py
+++ b/tests/engine/test_allowlist_asks.py
@@ -106,6 +106,14 @@
 def test_the_create_template_is_built_from_net_create_args():
     created = [t for t in CONTROL.templates if t[1] == "create"]
     assert created == [tuple(net.create_args("<workspace>"))]
+    assert "--reuse-session" in created[0] and "--fresh-session" not in created[0]
+
+
+def test_the_old_fresh_session_create_is_refused():
+    argv = net.create_args("id:abc")
+    argv[argv.index("--reuse-session")] = "--fresh-session"
+    with pytest.raises(ArgvRejected):
+        check(CONTROL, argv)
 
 
 @pytest.mark.parametrize(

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
