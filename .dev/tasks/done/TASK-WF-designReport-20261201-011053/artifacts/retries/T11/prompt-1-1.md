56f82a609f2f02d6dfa67068c77f3d2b7d99969f
Review one task for spec compliance.

Task brief: ## Task 11: Skip the handoff folder when the issue folder is copied into the worktree

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` change `copy_issue_dir` (line 450; its only caller is `finish`, line 538): the skip test at line 477, `rel.as_posix() in (RECORD_NAME, LAUNCH_RESULT_NAME)`, additionally skips any file whose first path part is `handoff`, so the worktree copy never holds a second copy of the record. Add tests to `tests/skills/test_issue_orca_worktree.py` next to `test_fo16_worktree_json_is_never_copied_and_keeps_its_launch_entry` (line 799) and `test_fo16_launch_result_file_is_never_copied_into_the_worktree` (line 818).

Acceptance criteria:
- A source folder holding `handoff/abc.json`, `handoff/lock` and `handoff/by-dispatch/x` copies none of them into `<worktree>/.dev/issues/<N>/`, while `issue-summary.md` and `next-steps.md` are still copied.
- A file named `handoff.md` at the top level of the source folder is still copied (only the `handoff` folder is skipped).
- The fo16 tests and the pr425 copy tests (lines 2321-2356) pass unchanged.

AC ids: T11.AC1, T11.AC2, T11.AC3 (in the order of the Acceptance criteria bullets)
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
Start sha: 56f82a609f2f02d6dfa67068c77f3d2b7d99969f
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index a24b66c98..03d3521aa 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -476,6 +476,8 @@ def copy_issue_dir(
             rel = src_file.relative_to(source)
             if rel.as_posix() in (RECORD_NAME, LAUNCH_RESULT_NAME):
                 continue
+            if rel.parts[0] == "handoff" and len(rel.parts) > 1:
+                continue
             dst_file = dest / rel
             bad = first_symlink(root, dst_file.parent)
             if bad is not None:
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index de4f12f85..d84bdf8a0 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -831,6 +831,29 @@ def test_fo16_launch_result_file_is_never_copied_into_the_worktree(
     assert not (dest / "launch-result.json.prev").exists()
 
 
+def test_handoff_folder_is_never_copied_into_the_worktree(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
+    (issue_dir / "worktree.json").write_text(
+        json.dumps({"path": str(wt), "status": "created"})
+    )
+    (issue_dir / "issue-summary.md").write_text("summary\n")
+    (issue_dir / "handoff.md").write_text("top-level file\n")
+    (issue_dir / "handoff/by-dispatch").mkdir(parents=True)
+    (issue_dir / "handoff/abc.json").write_text("{}\n")
+    (issue_dir / "handoff/lock").write_text("")
+    (issue_dir / "handoff/by-dispatch/x").write_text("abc\n")
+    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "reused"
+    dest = wt / ".dev/issues/302"
+    assert not (dest / "handoff").exists()
+    assert (dest / "issue-summary.md").read_text() == "summary\n"
+    assert (dest / "next-steps.md").exists()
+    assert (dest / "handoff.md").read_text() == "top-level file\n"
+
+
 def test_fo17_missing_base_ref_means_no_create(
     fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
 ) -> None:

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
