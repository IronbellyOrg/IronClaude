04e1202ea60dd4e0aed44bd35c623c5b08db17c3
Review one task for spec compliance.

Task brief:
## Task 2: Publish `progress` in the sweep JSON

Depends on: Task 1

Edit `src/superclaude/cli/sweep/report.py`: add `"progress": r.row.progress` to the `dimensions` dict written by `_row_detail`, and `"progress": None` to the `dimensions` dicts of `pull_request_row` and `inbox_row`, so every row type carries the same five keys. Update the module docstring sentence that lists the dimension keys (`lifecycle`, `health`, `result`, `freshness`) to add `progress`. Do not add a column to the Sessions table and do not change any other report text: the markdown report stays as it is, and the wake text shows the value (Task 5).

Covers: REQ-1599001

Acceptance criteria:
- T2.AC1: `to_json` rows of every kind (worker, transcript, pull request, inbox message) hold `detail.dimensions.progress`; for worker rows it is one of `advancing`, `quiet`, `unknown`, and it is `null` for pull request and inbox rows.
- T2.AC2: The Sessions table, the class counts and the printed report text for an existing fixture are byte-for-byte unchanged.
- T2.AC3: When the branch holds the issue 1614 fix (check with `git log` on `src/superclaude/cli/sweep/probes.py`: the row reader `_list_row_path` reads the top-level `workspace` field), running the shipped `superclaude sweep run` for this checkout, with the Orca identity variables unset and the output in a folder that command accepts, lists the coordinator Run on the `Scope:` line and classes running workers as Orca rows; the `Scope:` line and the command are copied into `./artifacts/t2-scope.md` whose first line is `result: works`. When the fix is absent the file's first line is `result: not run` and its second line says issue 1614 is not on the branch.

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

Start sha: 04e1202ea60dd4e0aed44bd35c623c5b08db17c3
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 4e21f6786..45b5c72c7 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -33,7 +33,8 @@ transcript sources). The ask relay reads it instead of the report text.
 
 JSON v1 key ``rows[].detail`` (issue 706, additive): ``worktree_path``, ``branch``, ``origin_repo``,
 ``links`` (``issue`` read from the branch name, ``pull_request`` always null), ``dimensions``
-(``lifecycle``, ``health``, ``result``, ``freshness``), ``summary``, ``recommendation`` (the
+(``lifecycle``, ``health``, ``result``, ``freshness``, ``progress``: issue 1599, ``advancing``,
+``quiet`` or ``unknown`` for a worker row, null for a pull request or inbox row), ``summary``, ``recommendation`` (the
 report's own "Next inspection" sentence for the row's rule, tagged ``derived``) and
 ``source``; each ``worktrees[]`` entry also gains ``branch`` and ``origin_repo``.
 """
@@ -927,6 +928,7 @@ def _row_detail(
             "health": r.row.health,
             "result": r.row.result,
             "freshness": r.row.freshness,
+            "progress": r.row.progress,
         },
         "summary": sanitize(
             f"{r.classification.class_name}: {r.classification.evidence}"
@@ -966,6 +968,7 @@ def pull_request_row(pr: PullRequest) -> dict[str, object]:
                 "health": None,
                 "result": None,
                 "freshness": None,
+                "progress": None,
             },
             "summary": sanitize(f"{PR_ROW_CLASS}: #{pr.number} {pr.title}"),
         },
@@ -999,6 +1002,7 @@ def inbox_row(msg: InboxMessage) -> dict[str, object]:
                 "health": None,
                 "result": None,
                 "freshness": None,
+                "progress": None,
             },
             "summary": sanitize(f"{INBOX_ROW_CLASS}: {msg.line}"),
         },
diff --git a/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t2-scope.md b/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t2-scope.md
new file mode 100644
index 000000000..e430fd9cb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t2-scope.md
@@ -0,0 +1,3 @@
+result: not run
+issue 1614 is not on this branch: src/superclaude/cli/sweep/probes.py still reads only the worker-list fields resource.worktreeId and projection.workspace.id (probes.py:653-657), and origin/integration at f7c196369 (fetched 2026-12-22T18:53Z) holds no change to that file, so the live check would still show "Scope: Runs none" for a current Orca worker row.
+command that was not run: superclaude sweep run --root <this checkout> with the Orca identity variables unset, then grep for the Scope line of its report.
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): the three dimensions dicts of report.py are the only writers of detail.dimensions (to_json calls _row_detail; pull_request_row and inbox_row build their own); readers: src/superclaude/cli/coord_watch/observation.py:202 and src/superclaude/cli/observe/sweepfile.py:219 read named keys only. Five existing tests pin the four-key shape and fail now by design (tests/sweep/test_cli_contract.py::test_golden_v1_keys_and_types_at_every_level and four in tests/sweep/test_report.py); the plan assigns exactly those pins to Task 4, which comes after this task.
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
