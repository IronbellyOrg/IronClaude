7b382414d50218d5b55565b2f555b95945b266a2
Review one task for spec compliance.

Task brief: ## Task 17: Refuse the handoff verbs for a bound governed session

Depends on: Task 5

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh`: in the TAMPER `case` at line 459 (comment block lines 445-458), add the patterns `*issue-pipeline*handoff-mark*` and `*issue-pipeline*handoff-create*` beside `*issue-pipeline*adopt-*` and `*issue-pipeline*record-*`, and extend the comment to say `handoff-show` stays allowed (read-only). (M-F2) Make the same edit in `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Add tests to `tests/hooks/test_launch_level_guard_worker.py` in the style of `test_a_bound_worker_may_still_run_plan_hash_and_check_approval` (line 333) and the existing refusal tests for `complete` and `advance`.

Acceptance criteria:
- A bound worker running `superclaude issue-pipeline handoff-mark ...` or `handoff-create ...` is refused; `handoff-show` is allowed; `plan-hash` and `check-approval` stay allowed.
- An unbound session (the claim agent, which the watcher launches without a nonce) can run `handoff-create`.
- (M-F2) `plugins/superclaude/hooks/scripts/launch-level-guard.sh` stays byte-identical to the `src/superclaude/hooks/scripts/launch-level-guard.sh` guard (`cmp` of the two files prints nothing), and the existing mirror checks in `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_guard_l2_tokens.py` pass without being edited.
- The existing refusal tests for `adopt-*`, `record-*`, `complete` and `advance` pass unchanged, and `make verify-sync` passes.

AC ids: T17.AC1, T17.AC2, T17.AC3, T17.AC4 (in the order of the Acceptance criteria bullets)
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
Start sha: 7b382414d50218d5b55565b2f555b95945b266a2
Diff against the start snapshot: diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index 7a1a4e2dd..bfac75881 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -455,8 +455,11 @@ if [ "$LL_BRANCH" = tool ]; then
             # coordinator's alone too and is matched like `complete` (the read-only `claim-status`
             # and `stage-status` are not). Accepted over-match: any governed command with
             # "issue_pipeline" before the word "advance" (a path, a grep) is refused.
+            # `issue-pipeline handoff-create` and `handoff-mark` write the handoff record the
+            # coordinator starts the work agent from; a bound worker must not run them (the
+            # unbound claim agent can). `handoff-show` is read-only and stays allowed.
             # Not matched: names built from strings (getattr, importlib with a split name).
-            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space:]]advance | *issue_pipeline*advance* | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
+            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue-pipeline*handoff-mark* | *issue-pipeline*handoff-create* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space:]]advance | *issue_pipeline*advance* | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
             LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
             LL_GLOB=0 # once per command: a glob character in the text
             case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 7a1a4e2dd..bfac75881 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -455,8 +455,11 @@ if [ "$LL_BRANCH" = tool ]; then
             # coordinator's alone too and is matched like `complete` (the read-only `claim-status`
             # and `stage-status` are not). Accepted over-match: any governed command with
             # "issue_pipeline" before the word "advance" (a path, a grep) is refused.
+            # `issue-pipeline handoff-create` and `handoff-mark` write the handoff record the
+            # coordinator starts the work agent from; a bound worker must not run them (the
+            # unbound claim agent can). `handoff-show` is read-only and stays allowed.
             # Not matched: names built from strings (getattr, importlib with a split name).
-            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space:]]advance | *issue_pipeline*advance* | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
+            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue-pipeline*handoff-mark* | *issue-pipeline*handoff-create* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space:]]advance | *issue_pipeline*advance* | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
             LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
             LL_GLOB=0 # once per command: a glob character in the text
             case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index e8ca72227..48d07e1f3 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -500,3 +500,34 @@ def test_stage_status_stays_unclassified_for_a_bound_worker(tmp_path):
             tmp_path,
         )
     )
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "superclaude issue-pipeline handoff-create .dev/issues/12/handoff",
+        "uv run superclaude issue-pipeline handoff-create .dev/issues/12/handoff",
+        "superclaude issue-pipeline handoff-mark .dev/issues/12/handoff --state settled",
+        "cd /tmp && superclaude issue-pipeline handoff-mark x",
+    ],
+)
+def test_a_bound_worker_cannot_run_the_handoff_write_verbs(tmp_path, command):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
+    )
+
+
+def test_a_bound_worker_may_still_run_handoff_show(tmp_path):
+    _bind_worker(tmp_path)
+    assert _allowed(
+        _run(
+            _bash("superclaude issue-pipeline handoff-show .dev/issues/12/handoff"),
+            tmp_path,
+        )
+    )
+
+
+def test_an_unbound_session_may_run_handoff_create(tmp_path):
+    command = "superclaude issue-pipeline handoff-create .dev/issues/12/handoff"
+    assert _allowed(_run(_bash(command), tmp_path))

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
