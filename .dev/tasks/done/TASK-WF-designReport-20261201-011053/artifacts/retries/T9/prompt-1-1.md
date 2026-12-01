b7760d9b126754a3eaa6050671b8f687f1b295b2
Review one task for spec compliance.

Task brief: ## Task 9: Extend the brief and guard-binding tests

Depends on: Task 7, Task 8

Edit `tests/issue_pipeline/test_brief.py`: leave `test_no_row_runs_implement_commit_push_or_submit_and_every_command_is_unattended` (lines 209-223) iterating level `none`. Add tests for the governed rows: for each level in `worktree`, `full`, `full-submit` and each stage in `GOVERNED_STAGES`, a 32-hex nonce gives one marker line, no `Command:` line, the path `.dev/issues/452/launch-prompt.md`, and none of `/sc:implement`, `/task`, `git commit`, `git push`, `/sc:pr-submit` (they live in the prompt, not the brief); and the refusals `no-nonce`, `bad-route`, `bad-level`, `bad-stage`. Extend `tests/hooks/test_launch_level_guard_worker.py` after line 366 with a test, built from the helpers of `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` (lines 338-366), that `pending --level full` and `pending --level full-submit` plus `brief.build(9, "implement", None, nonce, level)` bind the worker session at that level.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_brief.py tests/hooks/test_launch_level_guard_worker.py -v` passes.
- The governed-row test fails when a `Command:` line is added to the `[launch]` section, and fails when a stage outside `GOVERNED_STAGES` is accepted.
- The binding test asserts the bound level word equals the level passed to `pending`.

AC ids: T9.AC1, T9.AC2, T9.AC3 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: b7760d9b126754a3eaa6050671b8f687f1b295b2
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index deea398c7..e8ca72227 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -366,6 +366,36 @@ def test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_doe
     assert not (_store(other / "home") / "sessions" / SID).exists()
 
 
+@pytest.mark.parametrize("level", ["full", "full-submit"])
+def test_a_governed_implement_brief_binds_the_worker_at_the_pending_level(
+    tmp_path, level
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
+        [sys.executable, str(SCRIPT), "pending", "--level", level],
+        capture_output=True,
+        text=True,
+        env=env,
+        check=True,
+    ).stdout
+    nonce = json.loads(out)["nonce"]
+    governed = brief.build(9, "implement", None, nonce, level)
+    assert _allowed(_run(_prompt(governed), tmp_path))
+    bound = (_store(home) / "sessions" / SID).read_text()
+    assert bound == level
+    _assert_bound(tmp_path, SID, level)
+
+
 # --- plan Task 13: `issue-pipeline complete` is the coordinator's alone ----------
 
 COMPLETE_PY = "src/superclaude/cli/issue_pipeline/complete.py"
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index 0f353ec98..d5666ae9d 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -237,6 +237,68 @@ def test_the_brief_has_a_level_argument_that_defaults_to_none_and_no_level_place
     assert "--pipeline" not in brief.build(452, "plan")
 
 
+GOVERNED_LEVELS = ("worktree", "full", "full-submit")
+LAUNCH_PATH = ".dev/issues/452/launch-prompt.md"
+
+
+@pytest.mark.parametrize("level", GOVERNED_LEVELS)
+@pytest.mark.parametrize("stage", brief.GOVERNED_STAGES)
+def test_a_governed_row_points_at_the_launch_prompt_and_runs_nothing(
+    level: str, stage: str
+) -> None:
+    text = brief.build(452, stage, None, NONCE, level)
+    lines = text.splitlines()
+    assert [ln for ln in lines if MARKER_RE.search(ln)] == [
+        f"Launch marker: [sc-launch:v1:{NONCE}]"
+    ]
+    assert len(MARKER_RE.findall(text)) == 1
+    assert not [ln for ln in lines if ln.startswith("Command:")]
+    assert LAUNCH_PATH in text
+    for token in ("/sc:implement", "/task", "git commit", "git push", "/sc:pr-submit"):
+        assert token not in text, (level, stage, token)
+
+
+def test_the_governed_stages_are_the_four_stages_plus_implement() -> None:
+    assert brief.GOVERNED_STAGES == (*brief.STAGES, "implement")
+
+
+@pytest.mark.parametrize("level", GOVERNED_LEVELS)
+def test_a_governed_brief_without_a_nonce_is_refused(level: str) -> None:
+    with pytest.raises(brief.BriefRefused) as err:
+        brief.build(452, "implement", None, None, level)
+    assert err.value.reason == "no-nonce"
+
+
+@pytest.mark.parametrize("level", GOVERNED_LEVELS)
+def test_a_governed_brief_refuses_a_route(level: str) -> None:
+    with pytest.raises(brief.BriefRefused) as err:
+        brief.build(452, "spec", "design", NONCE, level)
+    assert err.value.reason == "bad-route"
+
+
+@pytest.mark.parametrize("level", ["auto", "", "FULL", "full ", None, 5])
+def test_an_unknown_level_is_refused(level: object) -> None:
+    with pytest.raises(brief.BriefRefused) as err:
+        brief.build(452, "plan", None, NONCE, level)
+    assert err.value.reason == "bad-level"
+
+
+@pytest.mark.parametrize("level", GOVERNED_LEVELS)
+@pytest.mark.parametrize("stage", ["ready", "PLAN", "", None, "plan; x"])
+def test_a_governed_brief_refuses_a_stage_outside_the_governed_set(
+    level: str, stage: object
+) -> None:
+    with pytest.raises(brief.BriefRefused) as err:
+        brief.build(452, stage, None, NONCE, level)
+    assert err.value.reason == "bad-stage"
+
+
+def test_level_none_still_refuses_implement() -> None:
+    with pytest.raises(brief.BriefRefused) as err:
+        brief.build(452, "implement", None, NONCE)
+    assert err.value.reason == "bad-stage"
+
+
 def test_the_brief_says_a_relaunch_needs_the_status_moved_back() -> None:
     lines = brief.build(452, "plan").splitlines()
     relaunch = [line for line in lines if line.startswith("Relaunch:")]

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
