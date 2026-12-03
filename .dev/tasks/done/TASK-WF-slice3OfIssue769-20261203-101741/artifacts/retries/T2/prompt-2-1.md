98e81cf181eeceed7d82da7bbc048515d3d42d68
Review one task for spec compliance.

Task brief: 
## Task 2: Add the skip-rule test matrix

Depends on: Task 1

In `tests/hooks/test_freshness_subagent_start_policy.py` keep the five existing tests and the helpers `_install_policy` and `_run_hook` as they are, and add tests that build a throwaway `HOME` (policy installed as today, plus an optional `~/.claude/CLAUDE.md` and optional agent files under `~/.claude/agents/`) and run the hook. A skip case asserts empty stdout, return code 0 and a counter of 1; a full-copy case asserts the `additionalContext` equals the policy text. Cases: general-purpose with the import line (skip); general-purpose with no `CLAUDE.md`, with a `CLAUDE.md` lacking the import and with the import word inside a sentence (full copy); a custom agent with an agent file and no `omitClaudeMd` line (skip); `omitClaudeMd: false` (skip); `omitClaudeMd: true`, `yes` and an empty value (full copy); the omit text only in the body (skip); a file with no frontmatter and one with unclosed frontmatter (full copy); a custom type with no agent file, `Explore` and `Plan` even with an agent file for them (full copy); odd types (empty string, null, number, list, `../CLAUDE`, `a/b`, `.hidden`, `plug:rev`, `a b`) and a missing `agent_type` (full copy); malformed or non-object input (`not json`, empty, `[]`, `null`, a string) with the counter under `unknown` (full copy); a missing policy file with the import present (empty stdout, counter still 1); the counter increments on every call, skip or not. Group the cases with `pytest.mark.parametrize` rather than one function per case.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/hooks/test_freshness_subagent_start_policy.py -q` passes and reports the five old tests plus at least 30 new cases.
- T2.AC2: A one-off check, logged under `./artifacts/` and not kept as a test, shows the matrix tells the two scripts apart: write `git show origin/integration:src/superclaude/hooks/scripts/freshness-subagent-start.sh` to a temporary file, run the matrix once with the test module's `HOOK` constant pointed at it (for example with `sed` on a temporary copy of the test file), and record that exactly the skip cases fail while every full-copy and counter case passes.
- T2.AC3: The matrix has no test that sleeps or depends on host load beyond the `timeout=2` of `_run_hook`; its lock-contention test is untouched.
Global constraints: 
- Edit only `src/superclaude/hooks/scripts/freshness-subagent-start.sh`, `tests/hooks/test_freshness_subagent_start_policy.py`, `src/superclaude/core/CLAUDE.md`, `tests/core/test_codegraph_guide.py` and `docs/user-guide/freshness-hooks.md`. Do not touch `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` (an older counter-only variant), `hooks.json` (the 1-second timeout stays; raising it is an open owner decision), the routing level table or any `.claude/` path.
- The hook stays fail-open and synchronous: it always exits 0, never blocks on a lock for more than the existing 0.2 seconds, and keeps counting every start in `~/.claude/state/bg-agents/<session>.txt` whatever it prints.
- Run Python only through `uv run`; no live model run. Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-hk3`, based on origin/integration.
Start sha: 98e81cf181eeceed7d82da7bbc048515d3d42d68
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T10:18:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b: the task appends helpers and tests to one test file; the existing helpers _install_policy and _run_hook are called, not changed).

diff --git a/tests/hooks/test_freshness_subagent_start_policy.py b/tests/hooks/test_freshness_subagent_start_policy.py
index 31e610beb..e17bd4b81 100644
--- a/tests/hooks/test_freshness_subagent_start_policy.py
+++ b/tests/hooks/test_freshness_subagent_start_policy.py
@@ -113,3 +113,181 @@ def test_subagent_start_registration_is_synchronous_without_bash_counter():
         "~/.claude/hooks/require-orca-worktree-agent.sh",
         "~/.claude/hooks/launch-job-identity.sh",
     }
+
+
+# --- skip rule (issue 769): no second policy copy when CLAUDE.md already carries it ---
+
+_IMPORT = "@BASH_INSPECTION_POLICY.md\n"
+_MISSING = object()
+_PLAIN_AGENT = "---\nname: my-agent\ndescription: x\n---\n\nbody\n"
+
+
+def _home(tmp_path, *, claude_md=_IMPORT, agents=None, policy=True):
+    claude_dir = tmp_path / ".claude"
+    claude_dir.mkdir(parents=True, exist_ok=True)
+    if policy:
+        _install_policy(tmp_path)
+    if claude_md is not None:
+        (claude_dir / "CLAUDE.md").write_text(claude_md)
+    for name, text in (agents or {}).items():
+        (claude_dir / "agents").mkdir(parents=True, exist_ok=True)
+        (claude_dir / "agents" / f"{name}.md").write_text(text)
+    return tmp_path
+
+
+def _payload(agent_type, session="s"):
+    data = {"session_id": session}
+    if agent_type is not _MISSING:
+        data["agent_type"] = agent_type
+    return json.dumps(data)
+
+
+def _assert_outcome(result, home, *, full, session="s"):
+    assert result.returncode == 0
+    if full:
+        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
+        assert context == POLICY.read_text(encoding="utf-8")
+    else:
+        assert result.stdout == ""
+    assert (home / f".claude/state/bg-agents/{session}.txt").read_text().strip() == "1"
+
+
+def _agent_with(line):
+    return f"---\nname: my-agent\n{line}\n---\n\nbody\n"
+
+
+_SKIP_CASES = [
+    pytest.param("general-purpose", _IMPORT, {}, id="general-purpose-with-import"),
+    pytest.param("my-agent", _IMPORT, {"my-agent": _PLAIN_AGENT}, id="custom-no-omit"),
+    pytest.param(
+        "my-agent",
+        _IMPORT,
+        {"my-agent": _agent_with("omitClaudeMd: false")},
+        id="custom-omit-false",
+    ),
+    pytest.param(
+        "my-agent",
+        _IMPORT,
+        {"my-agent": "---\nname: my-agent\n---\n\nomitClaudeMd: true\n"},
+        id="omit-text-only-in-body",
+    ),
+]
+
+_FULL_COPY_CASES = [
+    pytest.param("general-purpose", None, {}, id="gp-no-claude-md"),
+    pytest.param("general-purpose", "# notes\n", {}, id="gp-claude-md-without-import"),
+    pytest.param(
+        "general-purpose",
+        "see @BASH_INSPECTION_POLICY.md for details\n",
+        {},
+        id="gp-import-inside-sentence",
+    ),
+    pytest.param(
+        "my-agent",
+        _IMPORT,
+        {"my-agent": _agent_with("omitClaudeMd: true")},
+        id="custom-omit-true",
+    ),
+    pytest.param(
+        "my-agent",
+        _IMPORT,
+        {"my-agent": _agent_with("omitClaudeMd: yes")},
+        id="custom-omit-yes",
+    ),
+    pytest.param(
+        "my-agent",
+        _IMPORT,
+        {"my-agent": _agent_with("omitClaudeMd:")},
+        id="custom-omit-empty",
+    ),
+    pytest.param(
+        "general-purpose",
+        _IMPORT,
+        {"general-purpose": _agent_with("omitClaudeMd: true")},
+        id="gp-agent-file-omits",
+    ),
+    pytest.param(
+        "my-agent", _IMPORT, {"my-agent": "body only\n"}, id="custom-no-frontmatter"
+    ),
+    pytest.param(
+        "my-agent",
+        _IMPORT,
+        {"my-agent": "---\nname: my-agent\nbody\n"},
+        id="custom-unclosed-frontmatter",
+    ),
+    pytest.param("my-agent", _IMPORT, {}, id="custom-without-agent-file"),
+    pytest.param("Explore", _IMPORT, {"Explore": _PLAIN_AGENT}, id="explore"),
+    pytest.param("Plan", _IMPORT, {"Plan": _PLAIN_AGENT}, id="plan"),
+]
+
+
+@pytest.mark.parametrize(("agent_type", "claude_md", "agents"), _SKIP_CASES)
+def test_policy_copy_is_skipped_when_claude_md_carries_it(
+    tmp_path, agent_type, claude_md, agents
+):
+    home = _home(tmp_path, claude_md=claude_md, agents=agents)
+    _assert_outcome(_run_hook(home, _payload(agent_type)), home, full=False)
+
+
+@pytest.mark.parametrize(("agent_type", "claude_md", "agents"), _FULL_COPY_CASES)
+def test_policy_copy_is_kept_when_the_skip_rule_does_not_hold(
+    tmp_path, agent_type, claude_md, agents
+):
+    home = _home(tmp_path, claude_md=claude_md, agents=agents)
+    _assert_outcome(_run_hook(home, _payload(agent_type)), home, full=True)
+
+
+@pytest.mark.parametrize(
+    "agent_type",
+    [
+        "",
+        None,
+        5,
+        ["general-purpose"],
+        "../CLAUDE",
+        "a/b",
+        ".hidden",
+        "plug:rev",
+        "a b",
+        _MISSING,
+    ],
+    ids=[
+        "empty",
+        "null",
+        "number",
+        "list",
+        "dotdot-path",
+        "slash",
+        "leading-dot",
+        "colon",
+        "space",
+        "missing-key",
+    ],
+)
+def test_odd_agent_type_keeps_the_policy_copy(tmp_path, agent_type):
+    home = _home(tmp_path)
+    _assert_outcome(_run_hook(home, _payload(agent_type)), home, full=True)
+
+
+@pytest.mark.parametrize(
+    "raw",
+    ["not json", "", "[]", "null", '"general-purpose"'],
+    ids=["not-json", "empty", "array", "null", "string"],
+)
+def test_malformed_input_keeps_the_policy_copy_and_counts_as_unknown(tmp_path, raw):
+    home = _home(tmp_path)
+    _assert_outcome(_run_hook(home, raw), home, full=True, session="unknown")
+
+
+def test_missing_policy_file_prints_nothing_but_still_counts(tmp_path):
+    home = _home(tmp_path, policy=False)
+    _assert_outcome(_run_hook(home, _payload("general-purpose")), home, full=False)
+
+
+def test_counter_increments_on_every_call_whatever_the_hook_prints(tmp_path):
+    # Counts only: it must hold for the skip and the full-copy path alike.
+    home = _home(tmp_path)
+    counter = home / ".claude/state/bg-agents/s.txt"
+    for expected, agent_type in enumerate(["general-purpose", "Explore", "Plan"], 1):
+        assert _run_hook(home, _payload(agent_type)).returncode == 0
+        assert counter.read_text().strip() == str(expected)

Task-owned evidence: after the edit `uv run pytest tests/hooks/test_freshness_subagent_start_policy.py -q` gave 38 passed (5 old tests plus 33 new cases). One-off check on the pre-slice script is logged in .dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t2-old-script-check.log (second run, after the counter test fix): 4 failed, 34 passed; the four failures are exactly the four skip cases; every full-copy, malformed, odd-type, missing-policy and counter case passes on the old script.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/hooks/test_freshness_subagent_start_policy.py b/tests/hooks/test_freshness_subagent_start_policy.py
index a1a50b1c1..e17bd4b81 100644
--- a/tests/hooks/test_freshness_subagent_start_policy.py
+++ b/tests/hooks/test_freshness_subagent_start_policy.py
@@ -284,11 +284,10 @@ def test_missing_policy_file_prints_nothing_but_still_counts(tmp_path):
     _assert_outcome(_run_hook(home, _payload("general-purpose")), home, full=False)
 
 
-def test_counter_increments_on_skip_and_on_full_copy(tmp_path):
+def test_counter_increments_on_every_call_whatever_the_hook_prints(tmp_path):
+    # Counts only: it must hold for the skip and the full-copy path alike.
     home = _home(tmp_path)
-    skipped = _run_hook(home, _payload("general-purpose"))
-    kept = _run_hook(home, _payload("Explore"))
-    assert skipped.stdout == ""
-    assert "additionalContext" in kept.stdout
     counter = home / ".claude/state/bg-agents/s.txt"
-    assert counter.read_text().strip() == "2"
+    for expected, agent_type in enumerate(["general-purpose", "Explore", "Plan"], 1):
+        assert _run_hook(home, _payload(agent_type)).returncode == 0
+        assert counter.read_text().strip() == str(expected)
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T2.AC2 at=tests/hooks/test_freshness_subagent_start_policy.py:287 anchor="exactly the skip cases fail while every full-copy and counter case passes" chk=y,n,n,n family=ac2-counter-split fix=make the counter test assert only the counter value so it passes on the old script too first=start origin=new: the counter test asserts stdout, so it fails on the old script
Saved-probe re-check hit locations (may be empty): 
44:    output = json.loads(result.stdout)
56:    assert result.stdout == ""
66:    output = json.loads(result.stdout)
87:    output = json.loads(result.stdout)
148:        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
151:        assert result.stdout == ""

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
