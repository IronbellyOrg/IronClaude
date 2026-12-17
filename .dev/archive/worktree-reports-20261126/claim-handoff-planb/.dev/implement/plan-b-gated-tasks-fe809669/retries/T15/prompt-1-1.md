12bf7afe14e13c1edc0754ea3e3f33507208f495
Review one task for spec compliance.

Task brief: ## Task 15: Bind a governed worker to the guard with the launch marker

Depends on: Task 7, Task 14

Add a `pending --level <word>` subcommand to `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` that exposes the existing `publish_pending` (defined at :1485 and called only inside `launch`, at :1747; the subcommands are `preflight`, `worktree`, `prompt` and `launch`, :1849-1866) and prints the nonce, so no package code re-implements the 0600 and 0700 pending-record logic (package code cannot import an installed skill script). The brief builder of Task 7 (`src/superclaude/cli/issue_pipeline/brief.py`, `templates/worker-brief.txt`, `tests/issue_pipeline/test_brief.py`) then carries one `[sc-launch:v1:<nonce>]` marker line for a governed worker only, so the guard's strict marker rule (`launch-level-guard.sh:318-330`, `:376-387`) binds the worker's session; the coordinator calls `pending` and passes the nonce to the builder. The brief for the one G1 test issue carries no marker. No plugin copy of `orca_worktree.py` exists (checked 2026-11-15: `plugins/superclaude/skills/` holds only `confidence-check`, `sc-implement-protocol`, `sc-recommend` and `sc-workflow-protocol`), so only the `src/` file changes; the executor repeats that `ls` and stops to ask if a copy has appeared.

Start condition: waits on Task 14 (the release route is chosen in Task 13; Q38 stands at its default until then).

Acceptance criteria:
- T15.AC1: A test in `tests/skills/test_issue_orca_worktree.py` shows `orca_worktree.py pending --level worktree` writes one 0600 record under `~/.claude/state/launch-level/pending/` (in a temporary HOME) and prints its nonce, and that a second call prints a different nonce.
- T15.AC2: A brief built for a governed worker carries exactly one marker line and a brief for the G1 test issue carries none; a hook test shows a worker whose prompt holds the marker becomes bound (a `sessions/<id>` file appears) and one without it does not.
- T15.AC3: `uv run pytest tests/skills/test_issue_orca_worktree.py tests/issue_pipeline/test_brief.py tests/hooks/ -k "launch_level or orca_worktree or brief" -v` passes.
Global constraints: 
- Plan only. This is Plan B of two; Plan A (package `TASK-WF-planDecision6BFo-20261114-174909`) holds Tasks 16, 1, 2, 8, 3 to 7 and 19. The owner decisions are answered in Plan A Task 19; what stays open are facts the first live test must measure (Plan A Task 8). Task numbers are stable across both plans, so they are not contiguous here.
- File order is the gate. `/sc:implement` runs items in file order and ignores `Depends on` and `Start condition` text, so Task 20 (the owner-run gate: the first live test run and recorded in docs/designs/issue-pipeline-fu1.md) comes first and no later item runs before the owner has recorded it. This file has no managed-plan front matter on purpose, so `/sc:implement` cannot run it as a managed plan; run it only on the owner's separate go (it is already in its own package, so Plan A's archive does not touch it). A `Depends on` line names only a task earlier in this file or a task of Plan A. No push, PR, GitHub write or Orca write verb is authorized by this plan.
- Rebase first. This plan was written on base 0406ef5b0. origin/master is now d4d1662a8 and already holds PR #539 (sweep) and PR #548 (the D2 "claim-only" superseded note in docs/designs/issue-watcher.md). Every task below starts from a worktree based on current origin/master.
- Evidence for every factual claim is in ./artifacts/validation.md (read-only measurements, file and line citations, and what is UNVERIFIED). Real code locations are in ./artifacts/codegraph-grounding.md.
- Chosen claim-side change: B1b, the watcher claims with `--pipeline none` and the coordinator runs the existing `orca_worktree.py worktree` step, then `worker-start --worktree path:<that worktree>`. The owner confirmed it on 2026-11-14 and again on 2026-11-15 (Q35 = B1b; the first reply wrote "Q53 b1b" next to "2. Approved", read as Q35). B2, a new claim level, is not built.
- Owner answers: see Plan A Task 19.
- Owner decision Q34 (2026-11-14): the plan-writing worker runs without the launch-level guard (G1) for ONE test issue only. The written acceptance must cover the loss of the guard itself (no block on commit, push, merge, GitHub writes or /sc:implement), the owner writes that issue's text, and it is not stretched from the Decision 1 acceptance of permission checks off. Before any other issue runs through this flow, the guard is changed (G2, Tasks 13 to 15 of this file).
- Accepted earlier and carried here: only the coordinator tells the worker to proceed; one person-opened coordinator owns all watcher-claimed issues on this host with a lock per issue; nothing starts while the coordinator is down; one grant row per pipeline issue; one GitHub login on this host means an agent could apply the approval label or post the approval comment (Decision 4, accepted).
- New code goes in a new package `src/superclaude/cli/issue_pipeline/` and tests in `tests/issue_pipeline/`. The tests in tests/issue_watch/test_module_boundaries.py pin what each issue_watch module may import, and tests/issue_watch/test_no_text.py forbids a gh call that asks for comment text, so issue_pipeline imports from issue_watch and never the reverse.
- Never edit `.claude/` mirrors; edit `src/superclaude/` and run `make sync-dev`. Always stage `.dev/tasks` and the `src/` changes, never `.claude/`; commit only when the owner asks.
- The merged requirements file in the brainstorm folder is not edited by any task; Plan A Task 19 writes the change list for it inside this package.
- Every command is run with `uv run`.
Start sha: 12bf7afe14e13c1edc0754ea3e3f33507208f495
Diff against the start snapshot (git diff 12bf7afe14e13c1edc0754ea3e3f33507208f495 45bc3f54244eb6b52e26bc4647ea29a569ceb664, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents of orca_worktree.py subcommands: the claim skill files that name them (unchanged, the new subcommand is additive) and tests/skills/test_issue_orca_worktree.py; dependents of brief.build: tests/issue_pipeline/test_brief.py (both in the diff). Extras run: the AC command (328 passed), the neighbour tests (1212 passed); ls plugins/superclaude/skills shows no sc-issue-protocol copy (confirmed, not a stop).
diff --git a/src/superclaude/cli/issue_pipeline/brief.py b/src/superclaude/cli/issue_pipeline/brief.py
index 387940847..c0eb39a47 100644
--- a/src/superclaude/cli/issue_pipeline/brief.py
+++ b/src/superclaude/cli/issue_pipeline/brief.py
@@ -10,6 +10,7 @@ The rows stop before ``/sc:implement`` and ``/task``.
 
 from __future__ import annotations
 
+import re
 from importlib import resources
 
 from superclaude.cli.issue_watch.predicates import valid_issue_number
@@ -44,8 +45,18 @@ def _sections() -> dict[str, list[str]]:
     return sections
 
 
-def build(issue: object, type_: object, complexity: object) -> str:
-    """Return the brief for a Feature issue, or raise ``BriefRefused`` with a closed reason."""
+_NONCE = re.compile(r"[0-9a-f]{32}")
+
+
+def build(
+    issue: object, type_: object, complexity: object, nonce: object = None
+) -> str:
+    """Return the brief for a Feature issue, or raise ``BriefRefused`` with a closed reason.
+
+    ``nonce`` is the launch nonce a governed worker is bound with (the coordinator gets
+    it from ``orca_worktree.py pending``); only then does the brief carry the one
+    ``[sc-launch:v1:<nonce>]`` marker line. The brief of the one G1 test issue has none.
+    """
     if not valid_issue_number(issue):
         raise BriefRefused("bad-issue")
     if type_ not in TYPES:
@@ -54,6 +65,10 @@ def build(issue: object, type_: object, complexity: object) -> str:
         raise BriefRefused("type-not-supported")
     if complexity not in COMPLEXITIES:
         raise BriefRefused("bad-complexity")
+    if nonce is not None and not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
+        raise BriefRefused("bad-nonce")
     sections = _sections()
-    lines = [*sections["head"], *sections[str(complexity)]]
-    return "\n".join(lines).replace("{N}", str(issue)) + "\n"
+    marker = sections["marker"] if nonce is not None else []
+    lines = [*sections["head"], *marker, *sections[str(complexity)]]
+    text = "\n".join(lines).replace("{N}", str(issue))
+    return text.replace("{NONCE}", str(nonce)) + "\n"
diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index e731a6a6e..2d92fa671 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -12,6 +12,8 @@ Local commit: not authorized
 Report directory: .dev/issues/{N}/worker-plan
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
+[marker]
+Launch marker: [sc-launch:v1:{NONCE}]
 [simple]
 Command: /sc:brainstorm "issue {N} @.dev/issues/{N}/issue-summary.md" --depth quick --unattended --output .dev/issues/{N}/worker-plan/brainstorm
 Command: /sc:workflow .dev/issues/{N}/worker-plan/brainstorm/merged-requirements.md --depth quick --handoff none --unattended --report-dir .dev/issues/{N}/worker-plan/workflow
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 255d60844..0f93d6f57 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -3,7 +3,10 @@
 
 Standard library only. Called by the claim flow as
 ``orca_worktree.py <subcommand> ...`` (subcommands ``preflight``, ``worktree``,
-``prompt``, ``launch``); the skill reads the one JSON object printed on stdout.
+``prompt``, ``launch``, ``pending``); the skill reads the one JSON object printed
+on stdout. ``pending --level worktree|full|full-submit`` writes one launch record
+(``publish_pending``) and prints ``{"ok": true, "nonce": "<32 hex>", "level": ...}``
+so a coordinator can bind the worker it starts to the launch-level guard.
 
 Every runtime outcome exits 0 with a JSON object; exit code 2 is reserved for
 bad command-line arguments (argparse). Every subprocess runs without a shell,
@@ -1509,6 +1512,17 @@ def publish_pending(word: str) -> tuple[str, Path]:
     return nonce, base / nonce
 
 
+def cmd_pending(args: argparse.Namespace) -> int:
+    """Write one ``pending/<nonce>`` record for a coordinator-started worker (G2)."""
+    try:
+        nonce, _path = publish_pending(args.level)
+    except OSError as exc:
+        return emit(
+            {"ok": False, "detail": f"could not write the launch record: {exc}"}
+        )
+    return emit({"ok": True, "nonce": nonce, "level": args.level})
+
+
 def find_handle(node: object) -> str | None:
     """First string value under a key named ``handle``, by a recursive walk."""
     if isinstance(node, dict):
@@ -1869,6 +1883,14 @@ def build_parser() -> argparse.ArgumentParser:
     la.add_argument("--level", required=True, choices=["worktree", "full"])
     la.add_argument("--submit", action="store_true")
     la.set_defaults(func=cmd_launch)
+    pe = sub.add_parser(
+        "pending",
+        help="write one launch record and print its nonce (coordinator-started worker)",
+    )
+    pe.add_argument(
+        "--level", required=True, choices=["worktree", "full", "full-submit"]
+    )
+    pe.set_defaults(func=cmd_pending)
     return parser
 
 
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 387fe361f..aa2b290d4 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -258,3 +258,34 @@ def test_a_forged_release_from_the_workers_own_session_is_blocked_as_tampering(
         _run(_bash(forged), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
     )
     _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
+
+
+def test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not(
+    tmp_path,
+):
+    import json
+    import os
+    import subprocess
+    import sys
+
+    from superclaude.cli.issue_pipeline import brief
+    from tests.skills.test_issue_orca_worktree import SCRIPT
+
+    home = tmp_path / "home"
+    home.mkdir()
+    env = dict(os.environ, HOME=str(home))
+    out = subprocess.run(
+        [sys.executable, str(SCRIPT), "pending", "--level", "worktree"],
+        capture_output=True,
+        text=True,
+        env=env,
+        check=True,
+    ).stdout
+    nonce = json.loads(out)["nonce"]
+    governed = brief.build(9, "feature", "simple", nonce)
+    assert _allowed(_run(_prompt(governed), tmp_path))
+    _assert_bound(tmp_path, SID, "worktree")
+    other = tmp_path / "other"
+    other.mkdir()
+    assert _allowed(_run(_prompt(brief.build(9, "feature", "simple")), other))
+    assert not (_store(other / "home") / "sessions" / SID).exists()
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index 5abd4f064..35b947458 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -189,3 +189,36 @@ def test_brief_points_at_the_plan_approval_rule_of_the_contract() -> None:
         assert lines.index(pointer[0]) < next(
             i for i, line in enumerate(lines) if line.startswith("Command:")
         )
+
+
+NONCE = "0123456789abcdef0123456789abcdef"
+MARKER_RE = re.compile(r"\[sc-launch:v1:[0-9a-f]{32}\]")
+
+
+@pytest.mark.parametrize("complexity", ["simple", "medium", "complex"])
+def test_a_governed_brief_carries_exactly_one_marker_line(complexity: str) -> None:
+    text = brief.build(452, "feature", complexity, NONCE)
+    lines = text.splitlines()
+    marked = [line for line in lines if MARKER_RE.search(line)]
+    assert marked == [f"Launch marker: [sc-launch:v1:{NONCE}]"]
+    assert len(MARKER_RE.findall(text)) == 1
+    # it sits in the head, before the first command, and the rest is the plain brief
+    assert lines.index(marked[0]) < next(
+        i for i, line in enumerate(lines) if line.startswith("Command:")
+    )
+    assert text.replace(marked[0] + "\n", "") == brief.build(452, "feature", complexity)
+
+
+@pytest.mark.parametrize("complexity", ["simple", "medium", "complex"])
+def test_the_g1_test_issue_brief_carries_no_marker(complexity: str) -> None:
+    assert "sc-launch" not in brief.build(452, "feature", complexity)
+
+
+@pytest.mark.parametrize(
+    "nonce",
+    ["", "abc", "A" * 32, "0" * 31, "0" * 33, "g" * 32, 5, [NONCE], NONCE + "\n"],
+)
+def test_a_nonce_outside_the_guard_form_is_refused(nonce: object) -> None:
+    with pytest.raises(brief.BriefRefused) as err:
+        brief.build(452, "feature", "simple", nonce)
+    assert err.value.reason == "bad-nonce"
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 22706d1f7..8025e9873 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2460,3 +2460,42 @@ def test_pr425_round3_a_symlinked_prompt_blocks_the_launch(
     data = run_launch(fake_orca, git_repo, issue_dir)
     assert data["status"] == "failed" and "symlink" in data["detail"]
     assert no_launch_happened(fake_orca, issue_dir)
+
+
+# --- pending: the launch record of a coordinator-started worker (Plan B Task 15) ---
+
+
+def _pending_dir(home: Path) -> Path:
+    return home / ".claude" / "state" / "launch-level" / "pending"
+
+
+def test_pending_writes_one_private_record_and_prints_its_nonce(home: Path) -> None:
+    env = dict(os.environ, HOME=str(home))
+    env.pop("CLAUDE_CONFIG_DIR", None)
+    data = run_json("pending", "--level", "worktree", env=env)
+    nonce = data["nonce"]
+    assert data == {"ok": True, "nonce": nonce, "level": "worktree"}
+    assert re.fullmatch(r"[0-9a-f]{32}", nonce)
+    record = _pending_dir(home) / nonce
+    assert record.read_text() == "worktree"
+    assert stat.S_IMODE(record.stat().st_mode) == 0o600
+    assert stat.S_IMODE(_pending_dir(home).stat().st_mode) == 0o700
+    assert [p.name for p in _pending_dir(home).iterdir()] == [nonce]
+
+
+def test_a_second_pending_call_prints_a_different_nonce(home: Path) -> None:
+    env = dict(os.environ, HOME=str(home))
+    first = run_json("pending", "--level", "worktree", env=env)["nonce"]
+    second = run_json("pending", "--level", "full", env=env)["nonce"]
+    assert first != second
+    assert sorted(p.name for p in _pending_dir(home).iterdir()) == sorted(
+        [first, second]
+    )
+
+
+def test_pending_refuses_a_level_outside_the_guard_words(home: Path) -> None:
+    proc = run_script(
+        "pending", "--level", "approved", env=dict(os.environ, HOME=str(home))
+    )
+    assert proc.returncode == 2
+    assert not _pending_dir(home).exists()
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
