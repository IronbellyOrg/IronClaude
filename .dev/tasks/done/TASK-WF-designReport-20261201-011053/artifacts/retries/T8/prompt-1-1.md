0f1b52d69252e3d8922331fde2183a7170c5f1bf
Review one task for spec compliance.

Task brief: ## Task 8: Add the level slot and governed validation to the brief builder

Depends on: Task 7

In `src/superclaude/cli/issue_pipeline/brief.py` change `build(issue, stage, route=None, nonce=None)` (line 52) to `build(issue, stage, route=None, nonce=None, level="none")`. Add `LEVELS = ("none", "worktree", "full", "full-submit")` (the words `pending --level` takes, `orca_worktree.py:1936-1943`) and `GOVERNED_STAGES = (*STAGES, "implement")` (`STAGES` at line 19 stays unchanged). An unknown level raises `BriefRefused("bad-level")`. Level `none` takes the existing path unchanged (stage in `STAGES`, the route rules, optional nonce) so its output is byte-identical. A governed level requires stage in `GOVERNED_STAGES` (else `bad-stage`), a `route` of `None` (else `bad-route`, because the spec route is already inside `launch-prompt.md`), and a nonce that matches `_NONCE` (line 49; a missing nonce raises `BriefRefused("no-nonce")`, a malformed one `bad-nonce`); it assembles `[*sections["head"], *sections["marker"], *sections["launch"]]` (the section added in Task 7) and substitutes `{N}`, `{STAGE}` and `{NONCE}` as lines 79-80 do. Update the module docstring (lines 1-10, which says the brief is used only at level none) to describe the governed `launch` row. Do not add a `{LEVEL}` placeholder. In the same task rewrite `test_the_brief_has_no_level_slot` in `tests/issue_pipeline/test_brief.py` (lines 228-239), because the signature change makes it fail: it asserts the parameter list `["issue", "stage", "route", "nonce", "level"]`, that the default of `level` is `"none"`, that `"{LEVEL}" not in TEMPLATE.read_text()` and that `"--pipeline" not in brief.build(452, "plan")`.

Acceptance criteria:
- `brief.build(452, "plan")` and every row of `ROWS` in `tests/issue_pipeline/test_brief.py` produce the same text as before the change (AC-8).
- `build(9, "implement", None, nonce, "full")` returns a brief with the head lines, exactly one marker line holding the nonce, the two launch lines and no line that starts with `Command:`; without the nonce it raises `BriefRefused` with reason `no-nonce`.
- `build(9, "implement")` at the default level raises `bad-stage`; `build(9, "plan", "design", nonce, "worktree")` raises `bad-route`; level `"auto"` raises `bad-level`.
- `uv run pytest tests/issue_pipeline/test_brief.py -v` passes at the end of this task with the rewritten signature test, and `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` (`tests/hooks/test_launch_level_guard_worker.py:338`) passes without change.

AC ids: T8.AC1, T8.AC2, T8.AC3, T8.AC4 (in the order of the Acceptance criteria bullets)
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
Start sha: 0f1b52d69252e3d8922331fde2183a7170c5f1bf
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/brief.py b/src/superclaude/cli/issue_pipeline/brief.py
index 722cea680..fbaca61e9 100644
--- a/src/superclaude/cli/issue_pipeline/brief.py
+++ b/src/superclaude/cli/issue_pipeline/brief.py
@@ -1,8 +1,10 @@
 """Build the coordinator's worker brief from a fixed template (plan Tasks 7 and 11).
 
 The output is the Task spec the coordinator passes to ``worker-start --spec``, in the brief
-layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. It is used only at launch
-level ``none``. The inputs are the issue number (a validated integer), the stage word of the
+layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. At launch level ``none`` it
+holds the Command: rows below. At a governed level (worktree, full, full-submit) it holds the
+head, the launch marker and the ``launch`` row, which points the worker at the rendered
+``launch-prompt.md`` and has no Command: line. The inputs are the issue number (a validated integer), the stage word of the
 issue's Status (research, spec, plan or debug) and, for the spec stage, the route read from the
 ``spec-route:`` line of the claim's ``issue-summary.md`` (design or brainstorm), each checked
 against a closed set. No issue text can reach the brief: the template holds every other
@@ -18,6 +20,8 @@ from superclaude.cli.issue_watch.predicates import valid_issue_number
 
 STAGES = ("research", "spec", "plan", "debug")
 ROUTES = ("design", "brainstorm")
+LEVELS = ("none", "worktree", "full", "full-submit")
+GOVERNED_STAGES = (*STAGES, "implement")
 
 
 class BriefRefused(Exception):
@@ -49,18 +53,45 @@ def _sections() -> dict[str, list[str]]:
 _NONCE = re.compile(r"[0-9a-f]{32}")
 
 
+def _governed(issue: object, stage: object, route: object, nonce: object) -> str:
+    """The brief of a governed level: head, marker and the two launch lines (no Command: line)."""
+    if stage not in GOVERNED_STAGES:
+        raise BriefRefused("bad-stage")
+    if route is not None:  # the spec route is already inside launch-prompt.md
+        raise BriefRefused("bad-route")
+    if nonce is None:
+        raise BriefRefused("no-nonce")
+    if not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
+        raise BriefRefused("bad-nonce")
+    sections = _sections()
+    lines = [*sections["head"], *sections["marker"], *sections["launch"]]
+    text = "\n".join(lines).replace("{N}", str(issue)).replace("{STAGE}", str(stage))
+    return text.replace("{NONCE}", nonce) + "\n"
+
+
 def build(
-    issue: object, stage: object, route: object = None, nonce: object = None
+    issue: object,
+    stage: object,
+    route: object = None,
+    nonce: object = None,
+    level: object = "none",
 ) -> str:
     """Return the brief for one Status of an issue, or raise ``BriefRefused`` with a closed reason.
 
+    ``level`` is the launch level (``none`` by default). A governed level (worktree, full,
+    full-submit) needs a stage of ``GOVERNED_STAGES``, no route and a nonce.
+
     ``route`` is required for the spec stage and refused for every other stage. ``nonce`` is
     the launch nonce a governed worker is bound with (the coordinator gets it from
     ``orca_worktree.py pending``); only then does the brief carry the one
     ``[sc-launch:v1:<nonce>]`` marker line. The brief of the one G1 test issue has none.
     """
+    if level not in LEVELS:
+        raise BriefRefused("bad-level")
     if not valid_issue_number(issue):
         raise BriefRefused("bad-issue")
+    if level != "none":
+        return _governed(issue, stage, route, nonce)
     if stage not in STAGES:
         raise BriefRefused("bad-stage")
     if stage == "spec":
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index d56f19ff8..0f353ec98 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -225,16 +225,14 @@ def test_no_row_runs_implement_commit_push_or_submit_and_every_command_is_unatte
                 assert "--handoff none" in line
 
 
-def test_the_brief_has_no_level_slot() -> None:
-    """The brief is used only at level none: it names no level and offers no level argument."""
+def test_the_brief_has_a_level_argument_that_defaults_to_none_and_no_level_placeholder() -> (
+    None
+):
     import inspect
 
-    assert list(inspect.signature(brief.build).parameters) == [
-        "issue",
-        "stage",
-        "route",
-        "nonce",
-    ]
+    params = inspect.signature(brief.build).parameters
+    assert list(params) == ["issue", "stage", "route", "nonce", "level"]
+    assert params["level"].default == "none"
     assert "{LEVEL}" not in TEMPLATE.read_text()
     assert "--pipeline" not in brief.build(452, "plan")
 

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
