134d833376b930f4834b68ac932aa72bf169f801
Review one task for spec compliance.

Task brief:
## Task 4: Update the pinned dimension shapes and the watcher path pin

Depends on: Task 2

Update every test that pins the four dimension keys: `DETAIL_DIMENSION_KEYS` and the two expected dicts near `test_report.py` lines 2105 to 2136 in `tests/sweep/test_report.py` (and any pull request or inbox row expectation there), and the `dimensions` schema in `tests/sweep/test_cli_contract.py`. In `tests/sweep/test_watch_contract.py`, add the path `rows[].detail.dimensions.progress` next to `LIFECYCLE`: a presence check for every row of the payload, a value check (`advancing`, `quiet`, `unknown` or `None`), and the rename case, written the way the `LIFECYCLE` tests are, with a comment that the path is not in `WATCH_CONSUMED_FIELDS` because `contract.py` is outside this change (issue 1443 precedent) and that `tests/sweep/test_quiet_publication.py::test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair` already shows a quiet tick hands the watcher the fresh scan. Leave the `TYPES` table of that file alone (it must keep the keys of `WATCH_CONSUMED_FIELDS`).

Covers: REQ-1599002

Acceptance criteria:
- T4.AC1: `tests/sweep/` passes as a whole with the five-key dimensions.
- T4.AC2: The progress-path tests in `tests/sweep/test_watch_contract.py` fail when `progress` is removed from the dimensions dict in `report.py` and pass with it.
- T4.AC3: `src/superclaude/cli/sweep/contract.py` is unchanged and `test_every_watched_field_has_a_reader_type` still passes.

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: 134d833376b930f4834b68ac932aa72bf169f801
Diff against the start snapshot:
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index f95270a6b..abad8898c 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -1888,7 +1888,8 @@ def test_ten_dimensions_are_sessions_columns_and_not_json_keys(ctx):
 # Issue 706 (owner ruling Q3 = yes, recorded in the design task's owner-answers.md): a row gains
 # the additive key ``detail``, and four dimension keys may appear, only under
 # ``rows[].detail.dimensions``. Everything else in DIMENSION_KEYS stays out of the JSON.
-DETAIL_DIMENSION_KEYS = {"lifecycle", "health", "result", "freshness"}
+# Issue 1599 adds the fifth key ``progress``.
+DETAIL_DIMENSION_KEYS = {"lifecycle", "health", "result", "freshness", "progress"}
 
 
 def dimension_guard_violations(payload: dict) -> list[str]:
@@ -2107,6 +2108,7 @@ def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
             "health": "ok",
             "result": "unknown",
             "freshness": "unknown",
+            "progress": "unknown",
         },
         "summary": "working: liveness_verdict live",
         "recommendation": report.NEXT_INSPECTION["working"],
@@ -2134,6 +2136,7 @@ def test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue(ctx):
         "health": "ok",
         "result": "unknown",
         "freshness": "unknown",
+        "progress": "unknown",
     }
     assert detail["summary"] == "working: liveness_verdict live"
     # the recommendation does not depend on a worktree
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 9fdc5c0a8..a6a1cc80d 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -981,6 +981,8 @@ _ROW = {
             "health": str,
             "result": str,
             "freshness": str,
+            # Issue 1599, additive: advancing, quiet or unknown (null on a pull request or inbox row).
+            "progress": (str, type(None)),
         },
         "summary": (str, type(None)),
         # Issue 706, stage 2, additive: the report's own "Next inspection" sentence.
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
index 54c81b5a2..3952ba7c5 100644
--- a/tests/sweep/test_watch_contract.py
+++ b/tests/sweep/test_watch_contract.py
@@ -172,6 +172,27 @@ def test_a_renamed_lifecycle_path_is_reported_by_the_presence_check(payload):
     assert missing_fields(rename(payload, LIFECYCLE), (LIFECYCLE,)) == [LIFECYCLE]
 
 
+# The change watcher reads ``rows[].detail.dimensions.progress`` too (issue 1599): ``quiet`` is one of the
+# compared fields, so a running worker that goes quiet sends one wake. Like ``lifecycle`` above, the path is
+# not in ``WATCH_CONSUMED_FIELDS`` (``contract.py`` is outside this change), so this file pins it alone. A quiet
+# publication tick still hands the watcher the fresh scan, so the watcher sees a change on that tick too
+# (see ``test_quiet_publication.py::test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair``).
+PROGRESS = "rows[].detail.dimensions.progress"
+
+
+def test_every_row_carries_a_progress_the_watcher_can_read(payload):
+    found = locations(payload, PROGRESS)
+
+    assert missing_fields(payload, (PROGRESS,)) == []
+    assert payload["rows"] and len(found) == len(payload["rows"])
+    for node, key in found:
+        assert node[key] in {"advancing", "quiet", "unknown", None}, node[key]
+
+
+def test_a_renamed_progress_path_is_reported_by_the_presence_check(payload):
+    assert missing_fields(rename(payload, PROGRESS), (PROGRESS,)) == [PROGRESS]
+
+
 def test_the_quiet_list_is_the_watch_list_without_observed_at_or_a_subset_of_it():
     watch = set(contract.WATCH_CONSUMED_FIELDS)
     quiet = set(contract.QUIET_FINGERPRINT_FIELDS)
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): src/superclaude/cli/sweep/contract.py is unchanged (verified with a diff); tests/sweep/test_quiet_publication.py::test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair exists at that name; the whole of tests/sweep passes (1572 passed). With the progress key removed from the dimensions dict of src/superclaude/cli/sweep/report.py for one run, test_every_row_carries_a_progress_the_watcher_can_read failed and the rename test passed (a path that is already absent is reported by the presence check either way), then the key was restored.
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
