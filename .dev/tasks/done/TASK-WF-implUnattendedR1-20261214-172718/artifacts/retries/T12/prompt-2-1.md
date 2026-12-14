f04c4d8301fccc5deafd45473e306a87f0ba2ab5
Review one task for spec compliance.

Task brief: ## Task 12: Refresh the development copies and run the whole verification

Depends on: Task 11

Run `make sync-dev` to regenerate the untracked `.claude/` development copies from `src/superclaude/`, then the full verification. Requirement UI-34. Nothing is copied by hand in this task: every plugin copy was made in the task that changed its source (the Mirror rule in the Constraints).

Acceptance criteria:
T12.AC1: `diff -r -x __pycache__ src/superclaude/skills/sc-implement-protocol plugins/superclaude/skills/sc-implement-protocol` and `cmp src/superclaude/commands/implement.md plugins/superclaude/commands/implement.md` and `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` print nothing.
T12.AC2: `make verify-sync` exits 0, `make lint` exits 0 and `uv run pytest tests/skills tests/commands tests/core tests/cli -q` passes, including `tests/skills/test_implement_unattended.py`, `tests/skills/test_implement_unattended_report.py`, `tests/skills/test_worker_contract.py` and `tests/skills/test_confirmation_channels.py`.
T12.AC3: `git status --porcelain` shows no path under `.claude/` staged, and no file outside `src/`, `plugins/`, `tests/`, `docs/user-guide/orchestrator-mode.md` and `.dev/tasks` is modified.
Global constraints: - Python and tests run through uv only: `uv run pytest ...`, `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`. No `python -m`, no bare `pip`.
- Edit `src/superclaude/` (source of truth). The `.claude/` copies come only from `make sync-dev`; nothing under `.claude/` is ever staged, and `git add -f` is never used.
- Mirror rule (the existing tests compare source and plugin copies byte for byte at every task, for example `tests/skills/test_implement_commit_option.py` lines 136 to 138 and `tests/skills/test_implement_saved_prompt_rule.py` lines 91 to 93): every task that creates or edits a file that has a counterpart under `plugins/superclaude/` copies that file to the same relative path under `plugins/superclaude/` in the same task. The files are `commands/implement.md`, `skills/sc-implement-protocol/SKILL.md`, `skills/sc-implement-protocol/refs/unattended.md`, `skills/sc-implement-protocol/scripts/unattended_report.py` and `skills/sc-recommend/refs/HOW-WE-WORK.md`. `WORKER-CONTRACT.md` has no plugin copy.
- The mode never commits, pushes, merges, opens a pull request, writes to GitHub, stages anything, writes a `Ruling:` line, clears an archive marker or calls Orca. The session that builds this plan also commits nothing and pushes nothing; the coordinator does every commit, push and pull request and stages `.dev/tasks`.
- Text added to installed primitives (the `## Unattended mode` section, `SKILL.md`, `refs/unattended.md`, `WORKER-CONTRACT.md`) names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path, and names no Orca command (`orca worktree`, `orca terminal`, `orca agent`, `orca orchestration`). It contains no `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`, no line pointer (MF-7: `SKILL.md`, `qa.md`, `ledger.md`, `retry.md` or `managed-workspace.md` followed by `:NN`), and no git or gh write verb phrase (write "stage nothing" and "the coordinator stages").
- Budget and classification rules found in the existing tests: `SKILL.md` stays at or under 230 lines (`SKILL_LINE_CAP`, today 221 lines), so all detail of the unattended run lives in the new on-demand reference `refs/unattended.md` and `SKILL.md` grows by at most 9 lines; no line of `SKILL.md`, `refs/ledger.md`, `refs/managed-workspace.md`, `refs/qa.md` or `refs/retry.md` that this plan adds contains the words `halt`, `halted`, `halting`, `E-HALT-QA`, `E-ARCHIVE-BLOCKED` or `Ruling` (`tests/skills/test_implement_severity_static.py`, `_SITE` at line 296, requires every such line to have a classification entry); `refs/qa.md`, `refs/ledger.md` and `refs/managed-workspace.md` are not edited; `refs/unattended.md` does not mention `/sc:git` or `sc:git-protocol` (`tests/skills/test_implement_commit_rules.py` lines 216 to 253).
- Attended behaviour stays byte-identical: add paragraphs, clauses and one reference file, do not reword existing lines. Three audited lines stay byte-identical: the `SKILL.md` Q2 paragraph line that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md`, and line 36 of `refs/managed-workspace.md`; `tests/skills/test_worker_contract.py` keys its write-verb audit (`deferred:P4` entries) on their exact text.
- Out of scope, do not touch: `src/superclaude/commands/spec-panel-stoprule.md` and `stoprule.py` (issue 734 owns the stoprule unattended mode), the launch-level guard, `src/superclaude/cli/issue_watch/` (including `implement_level_none`), the pipeline worker brief, the retry ladder, severity model, ledger grammar, `archive_workspace.py` and `RETRY_BUDGET`, `/sc:workflow --handoff implement` behaviour, and the documents that still say implement has no unattended mode (`docs/designs/*`, `docs/architecture/*`).
- Verified facts that differ from the issue text: the verifier `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` exists in source and in `plugins/superclaude/`; `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is `True` now (the issue says `False`), so no text added by this plan may claim governed launches are blocked; `UNATTENDED_EXPECT` has 23 entries today.
- Plan decisions taken as defaults and listed for the owner's confirmation in the review report, not as questions to the builder: the resume `Command:` line of a relayed or written Ruling carries `--unattended` (Task 9); the `gate` output keys, check order and the mapping of `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` to `failed` stated in Tasks 2 and 4, the `--exclude-json` input (Task 3) and the helper-only stop token `index-locked` (Task 4) (OD-2).
- Confirmed by the owner on 2026-12-14 (OD-1, OD-2): the owner's decision of 2026-11-23 on issue 733 (a review-panel report with verdict PASS and no blocker replaces a person's plan approval; at most 3 reviews, then the owner decides; the owner's approval authorizes `--unattended` on `/sc:implement` briefs) stands (OD-1; Task 9); the gate runs `stoprule.py check --report <report>` without `--spec` and binds the report to the plan by the helper's own hash test (OD-2; Task 2). The owner also confirmed on 2026-12-14 that a waiver of the review-panel gate exists and that the flag `--waive-plan-review` ships as written in this plan (OD-3; C-1); the waiver text is carried by Tasks 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 and 11 (N6).
- Owner-confirmation list for the debate verdict on pre-plan refusals (OD-4, items 1 to 7, ONE package; the owner ordered the winning verdict used as written, so `--force` gives `blocked`, and on 2026-12-14 confirmed it with "keep the debate's narrower YES"; C-1): the plan departs from `source.md`, which is not edited, in four places: the freeze exemption of `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` (Task 9), `plan_path` and `mode` allowing null before a plan is read, with a null `plan_sha256` and `tasks_total` 0 (UI-07; Tasks 3, 4 and 7), the fixed `--force` question (it departs from UI-10; Task 4), and the refusal of an inline prompt under `--unattended`, which moved from `parse` (the issue acceptance item at `source.md` line 173 said `parse` refuses it) to the clause that `refs/unattended.md` substitutes for the inline-prompt bullet of Wave 0 step 3 (Tasks 1, 4, 7 and 11; N1). Stated limits (OD-4 items 4 and 7): a missing, duplicate or unusable report directory, the flags `--report-dir`, `--plan-review`, `--plan-only` or `--waive-plan-review` without `--unattended`, and a line the scanner cannot finish stay chat-only, so the sweep still sees a silent worker for them and the record does not remove that problem everywhere; the sweep (`src/superclaude/cli/sweep/classify.py`, lines 184 to 190 and 533 to 539) still marks the new `failed` and `blocked` rows as frozen. The coordinator files a follow-up issue for the sweep gap before the pull request merges; the plan builder files nothing, edits no sweep file and writes to GitHub nowhere; there is no Task 9b.
- The issue's live check (a real worker run in a throwaway repository, recorded in the pull request) needs a model run and a coordinator brief. It is not a task of this plan and is run by the coordinator or owner after the build. Until it runs, the model-run acceptance lines (tasks in source order without batches, no review started on a halted plan, `E-NO-AC` before any `start` line) are proved only by text pins and helper fixtures.
Start sha: f04c4d8301fccc5deafd45473e306a87f0ba2ab5
Diff against the start snapshot: diff --git aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index c981715eb..2c1873b3a 100644
--- aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -72,9 +72,7 @@ NO_RULING_TEXT = (
     "--force is refused: the protocol never continues past a non-compliant "
     "verdict without a recorded Ruling"
 )
-WAIVER_CONFLICT_TEXT = (
-    "--waive-plan-review and --plan-review cannot be given together"
-)
+WAIVER_CONFLICT_TEXT = "--waive-plan-review and --plan-review cannot be given together"
 DUP_REVIEW_TEXT = "--plan-review may be given only once"
 
 BANNED = ("--type", "--framework", "--safe", "--with-tests")
@@ -228,9 +226,7 @@ def parse_line(raw: str) -> tuple[dict, int]:
         code, text, reason = st["stop"]
         return refuse(text, code, reason)
     if st["waive"] and reviews:
-        return refuse(
-            WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict"
-        )
+        return refuse(WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict")
     if len(dirs) != 1 or dirs[0] is None:
         return refuse(WC4_TEXT)
     if len(reviews) > 1:
@@ -416,7 +412,9 @@ def gate(report, plan, stoprule_script=None, waive=False, home=None, cwd=None) -
     if script is None:
         return refuse("failed", "verifier-missing", **seen)
     if confirmed != 0:
-        return refuse("failed", "tampered", **seen)  # PASS with a blocker: contradicts the ledger
+        return refuse(
+            "failed", "tampered", **seen
+        )  # PASS with a blocker: contradicts the ledger
     # No --spec: with it, the verifier re-reads every file the report cites, so a
     # resume after the build edited one would fail; the spec hash above binds the plan.
     argv = [sys.executable, str(script), "check", "--report", str(report)]
@@ -555,7 +553,9 @@ def ledger_facts(records) -> dict:
     order: list[str] = []
     tasks: dict[str, list] = {}
     files: list[str] = []
-    latest: dict[str, tuple[str, str]] = {}  # task -> (status, verdict) of its latest line
+    latest: dict[
+        str, tuple[str, str]
+    ] = {}  # task -> (status, verdict) of its latest line
     final = None  # the token of the latest FINAL line (pass, issues, ...)
     for kind, m in records:
         if kind in ("start", "verdict", "ruling", "retry", "halt"):
@@ -739,14 +739,22 @@ def check_finished(a, total, facts) -> None:
     (pass or issues), the skip flag, or a single task (the per-task review is the pass)."""
     if a.mode == "managed":
         if a.archive not in ("archived", "already-archived"):
-            raise Refuse("a finished managed run needs --archive archived or already-archived")
+            raise Refuse(
+                "a finished managed run needs --archive archived or already-archived"
+            )
         if a.final_review == "issues":
-            raise Refuse("a managed run whose final review found issues is E-ARCHIVE-BLOCKED")
+            raise Refuse(
+                "a managed run whose final review found issues is E-ARCHIVE-BLOCKED"
+            )
     elif a.final_review in ("pass", "issues"):
         if facts["final"] != a.final_review:
-            raise Refuse(f"--final-review {a.final_review} does not match the FINAL line of the ledger")
+            raise Refuse(
+                f"--final-review {a.final_review} does not match the FINAL line of the ledger"
+            )
     elif a.final_review != "skipped" and total > 1:
-        raise Refuse("a legacy run of 2 or more tasks needs --final-review pass, issues or skipped")
+        raise Refuse(
+            "a legacy run of 2 or more tasks needs --final-review pass, issues or skipped"
+        )
 
 
 def read_input(path, what) -> str:
@@ -776,8 +784,14 @@ def _str_list(v) -> bool:
 
 def clean_followups(data) -> dict:
     data = {} if data is None else data
-    if not isinstance(data, dict) or set(data) - {"notes_files", "minor_count", "safety_scan"}:
-        raise Refuse("--followups-json must be an object with notes_files, minor_count, safety_scan")
+    if not isinstance(data, dict) or set(data) - {
+        "notes_files",
+        "minor_count",
+        "safety_scan",
+    }:
+        raise Refuse(
+            "--followups-json must be an object with notes_files, minor_count, safety_scan"
+        )
     out = {
         "notes_files": data.get("notes_files", []),
         "minor_count": data.get("minor_count", 0),
@@ -800,7 +814,9 @@ def clean_plan_review(data):
         "report": lambda v: v is None or isinstance(v, str),
         "review": lambda v: v is None or (_is_int(v) and 1 <= v <= REVIEW_CAP),
         "verdict": lambda v: v in (None, "PASS", "FAIL"),
-        "spec12": lambda v: v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v)),
+        "spec12": lambda v: (
+            v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v))
+        ),
         "check_exit": lambda v: v is None or _is_int(v),
         "waived": lambda v: isinstance(v, bool),
     }
@@ -863,7 +879,9 @@ def build_contract(a) -> dict:
     stop, reason = a.stop, a.reason
     if not re.fullmatch(r"none|[A-Za-z][A-Za-z0-9-]*", stop):
         raise Refuse("--stop must be a stop code or none")
-    if reason is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason):
+    if reason is not None and not re.fullmatch(
+        r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason
+    ):
         raise Refuse("--reason must be one short token")
     if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
         raise Refuse("--halt-reason must be a halt reason token")
@@ -885,33 +903,51 @@ def build_contract(a) -> dict:
     if not preplan and a.tasks_total < 0:
         raise Refuse("--tasks-total must be 0 or more")
     followups = clean_followups(
-        read_json(a.followups_json, "--followups-json") if a.followups_json and not preplan else None
+        read_json(a.followups_json, "--followups-json")
+        if a.followups_json and not preplan
+        else None
+    )
+    unresolved = (
+        []
+        if preplan or not a.unresolved_json
+        else read_json(a.unresolved_json, "--unresolved-json")
     )
-    unresolved = [] if preplan or not a.unresolved_json else read_json(a.unresolved_json, "--unresolved-json")
     if not _str_list(unresolved) or not all(unresolved):
         raise Refuse("--unresolved-json must be a list of non-empty strings")
     review = clean_plan_review(
-        read_json(a.plan_review_json, "--plan-review-json") if a.plan_review_json and not preplan else None
+        read_json(a.plan_review_json, "--plan-review-json")
+        if a.plan_review_json and not preplan
+        else None
     )
     exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
     if not _str_list(exclude):
         raise Refuse("--exclude-json must be a list of paths")
-    if not preplan and not (stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"):
+    if not preplan and not (
+        stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"
+    ):
         # The waiver is read from the command line too, so a brief cannot pass it
         # silently (--plan-review-json cannot hide it) and cannot be claimed without it.
         flag = command_waives(a.command)
         given = bool(review and review.get("waived"))
         if flag and review is not None and not given:
-            raise Refuse("--command carries --waive-plan-review but --plan-review-json says a review ran")
+            raise Refuse(
+                "--command carries --waive-plan-review but --plan-review-json says a review ran"
+            )
         if given and not flag:
-            raise Refuse("--plan-review-json says waived but --command lacks --waive-plan-review")
+            raise Refuse(
+                "--plan-review-json says waived but --command lacks --waive-plan-review"
+            )
         if flag and review is None:
             review = dict(WAIVED_REVIEW)
 
-    if a.plan_only and stop == "none" and (
-        a.final_review != "n/a" or a.archive not in ("n/a", "already-archived")
+    if (
+        a.plan_only
+        and stop == "none"
+        and (a.final_review != "n/a" or a.archive not in ("n/a", "already-archived"))
     ):
-        raise Refuse("a plan-only run has no final review and no archive: pass n/a for both")
+        raise Refuse(
+            "a plan-only run has no final review and no archive: pass n/a for both"
+        )
 
     ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
     facts, records, corrupt = NO_FACTS, [], False
@@ -937,14 +973,21 @@ def build_contract(a) -> dict:
             check_finished(a, total, facts)
             status = "succeeded"
         elif facts["halted"] is not None:
-            status, stop = "blocked", "E-HALT-QA"  # the ledger says halted: that is the stop
+            status, stop = (
+                "blocked",
+                "E-HALT-QA",
+            )  # the ledger says halted: that is the stop
         else:
-            raise Refuse("--stop none needs every task complete or a halt or blocked last record")
+            raise Refuse(
+                "--stop none needs every task complete or a halt or blocked last record"
+            )
     else:
         if stop == "E-RESUME-NEEDED" and reason not in RESUME_REASONS:
             raise Refuse("E-RESUME-NEEDED needs --reason " + "|".join(RESUME_REASONS))
         if stop == "E-PLAN-NOT-REVIEWED" and reason not in GATE_REASONS:
-            raise Refuse("E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS))
+            raise Refuse(
+                "E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS)
+            )
         status = stop_status(stop, reason, a.final_review)
         if status is None:
             raise Refuse(f"unknown stop code {stop}")
@@ -953,11 +996,22 @@ def build_contract(a) -> dict:
         if a.plan_only:  # nothing ran: only the waiver is left to say
             derived, unresolved = [], []
         else:
-            derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
-            derived += ["final review found issues"] if a.final_review == "issues" else []
-            derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
+            derived = [
+                f"task T{t} completed under an earlier Ruling line"
+                for t in facts["ruled"]
+            ]
+            derived += (
+                ["final review found issues"] if a.final_review == "issues" else []
+            )
+            derived += (
+                ["safety scan found a hit in a notes file"]
+                if followups["safety_scan"] == "hit"
+                else []
+            )
         derived += [WAIVED_LINE] if waived else []
-        unresolved = derived + [u for u in unresolved if u not in derived]  # one line per cause
+        unresolved = derived + [
+            u for u in unresolved if u not in derived
+        ]  # one line per cause
         status = "partial" if unresolved else "succeeded"
 
     halted, halt_reason = facts["halted"], a.halt_reason
@@ -968,14 +1022,22 @@ def build_contract(a) -> dict:
     if pre_task is not None:  # the preflight named the task and the reason itself
         halted, halt_reason = pre_task, pre_halt
     elif a.plan_only and status in ("succeeded", "partial"):
-        halted = None  # a ready preflight halted nothing, whatever an old ledger line says
+        halted = (
+            None  # a ready preflight halted nothing, whatever an old ledger line says
+        )
     question = None
     if status == "blocked":
-        if preplan and stop == "E-NO-RULING":  # --force: no ledger, no question file; fixed text
+        if (
+            preplan and stop == "E-NO-RULING"
+        ):  # --force: no ledger, no question file; fixed text
             question = NO_RULING_QUESTION
         elif a.question_file:
             question = build_question(
-                read_input(a.question_file, "--question-file"), stop, halted, facts, halt_reason
+                read_input(a.question_file, "--question-file"),
+                stop,
+                halted,
+                facts,
+                halt_reason,
             )
         else:
             raise Refuse("a blocked result needs a non-empty --question-file")
@@ -984,7 +1046,9 @@ def build_contract(a) -> dict:
         "worker_status": status,
         "command": a.command,
         "report_path": None if preplan or a.plan_only else ledger,
-        "artifacts": [] if preplan or a.plan_only else collect_artifacts(
+        "artifacts": []
+        if preplan or a.plan_only
+        else collect_artifacts(
             a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
         ),
         "blocked_question": question,
@@ -1001,7 +1065,9 @@ def build_contract(a) -> dict:
             "tasks_complete": done,
             "halted_task": None if halted is None else f"T{halted}",
             "halt_reason": halt_reason,
-            "stop_code": stop if stop.startswith("E-") else None,  # index-locked is no E- code
+            "stop_code": stop
+            if stop.startswith("E-")
+            else None,  # index-locked is no E- code
             "final_review": "n/a" if preplan else a.final_review,
             "archive": "n/a" if preplan else a.archive,
             "followups": followups,
@@ -1146,7 +1212,9 @@ def build_parser() -> argparse.ArgumentParser:
     w.add_argument("--mode", choices=MODES)
     w.add_argument("--final-review", choices=FINAL_VALUES)
     w.add_argument("--archive", choices=ARCHIVE_VALUES)
-    w.add_argument("--plan-only", action="store_true", help="write the preflight contract")
+    w.add_argument(
+        "--plan-only", action="store_true", help="write the preflight contract"
+    )
     w.add_argument("--reason")
     w.add_argument("--halt-reason")
     for name in ("question", "followups", "unresolved", "plan-review", "exclude"):

diff --git aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index c981715eb..2c1873b3a 100644
--- aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -72,9 +72,7 @@ NO_RULING_TEXT = (
     "--force is refused: the protocol never continues past a non-compliant "
     "verdict without a recorded Ruling"
 )
-WAIVER_CONFLICT_TEXT = (
-    "--waive-plan-review and --plan-review cannot be given together"
-)
+WAIVER_CONFLICT_TEXT = "--waive-plan-review and --plan-review cannot be given together"
 DUP_REVIEW_TEXT = "--plan-review may be given only once"
 
 BANNED = ("--type", "--framework", "--safe", "--with-tests")
@@ -228,9 +226,7 @@ def parse_line(raw: str) -> tuple[dict, int]:
         code, text, reason = st["stop"]
         return refuse(text, code, reason)
     if st["waive"] and reviews:
-        return refuse(
-            WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict"
-        )
+        return refuse(WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict")
     if len(dirs) != 1 or dirs[0] is None:
         return refuse(WC4_TEXT)
     if len(reviews) > 1:
@@ -416,7 +412,9 @@ def gate(report, plan, stoprule_script=None, waive=False, home=None, cwd=None) -
     if script is None:
         return refuse("failed", "verifier-missing", **seen)
     if confirmed != 0:
-        return refuse("failed", "tampered", **seen)  # PASS with a blocker: contradicts the ledger
+        return refuse(
+            "failed", "tampered", **seen
+        )  # PASS with a blocker: contradicts the ledger
     # No --spec: with it, the verifier re-reads every file the report cites, so a
     # resume after the build edited one would fail; the spec hash above binds the plan.
     argv = [sys.executable, str(script), "check", "--report", str(report)]
@@ -555,7 +553,9 @@ def ledger_facts(records) -> dict:
     order: list[str] = []
     tasks: dict[str, list] = {}
     files: list[str] = []
-    latest: dict[str, tuple[str, str]] = {}  # task -> (status, verdict) of its latest line
+    latest: dict[
+        str, tuple[str, str]
+    ] = {}  # task -> (status, verdict) of its latest line
     final = None  # the token of the latest FINAL line (pass, issues, ...)
     for kind, m in records:
         if kind in ("start", "verdict", "ruling", "retry", "halt"):
@@ -739,14 +739,22 @@ def check_finished(a, total, facts) -> None:
     (pass or issues), the skip flag, or a single task (the per-task review is the pass)."""
     if a.mode == "managed":
         if a.archive not in ("archived", "already-archived"):
-            raise Refuse("a finished managed run needs --archive archived or already-archived")
+            raise Refuse(
+                "a finished managed run needs --archive archived or already-archived"
+            )
         if a.final_review == "issues":
-            raise Refuse("a managed run whose final review found issues is E-ARCHIVE-BLOCKED")
+            raise Refuse(
+                "a managed run whose final review found issues is E-ARCHIVE-BLOCKED"
+            )
     elif a.final_review in ("pass", "issues"):
         if facts["final"] != a.final_review:
-            raise Refuse(f"--final-review {a.final_review} does not match the FINAL line of the ledger")
+            raise Refuse(
+                f"--final-review {a.final_review} does not match the FINAL line of the ledger"
+            )
     elif a.final_review != "skipped" and total > 1:
-        raise Refuse("a legacy run of 2 or more tasks needs --final-review pass, issues or skipped")
+        raise Refuse(
+            "a legacy run of 2 or more tasks needs --final-review pass, issues or skipped"
+        )
 
 
 def read_input(path, what) -> str:
@@ -776,8 +784,14 @@ def _str_list(v) -> bool:
 
 def clean_followups(data) -> dict:
     data = {} if data is None else data
-    if not isinstance(data, dict) or set(data) - {"notes_files", "minor_count", "safety_scan"}:
-        raise Refuse("--followups-json must be an object with notes_files, minor_count, safety_scan")
+    if not isinstance(data, dict) or set(data) - {
+        "notes_files",
+        "minor_count",
+        "safety_scan",
+    }:
+        raise Refuse(
+            "--followups-json must be an object with notes_files, minor_count, safety_scan"
+        )
     out = {
         "notes_files": data.get("notes_files", []),
         "minor_count": data.get("minor_count", 0),
@@ -800,7 +814,9 @@ def clean_plan_review(data):
         "report": lambda v: v is None or isinstance(v, str),
         "review": lambda v: v is None or (_is_int(v) and 1 <= v <= REVIEW_CAP),
         "verdict": lambda v: v in (None, "PASS", "FAIL"),
-        "spec12": lambda v: v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v)),
+        "spec12": lambda v: (
+            v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v))
+        ),
         "check_exit": lambda v: v is None or _is_int(v),
         "waived": lambda v: isinstance(v, bool),
     }
@@ -863,7 +879,9 @@ def build_contract(a) -> dict:
     stop, reason = a.stop, a.reason
     if not re.fullmatch(r"none|[A-Za-z][A-Za-z0-9-]*", stop):
         raise Refuse("--stop must be a stop code or none")
-    if reason is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason):
+    if reason is not None and not re.fullmatch(
+        r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason
+    ):
         raise Refuse("--reason must be one short token")
     if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
         raise Refuse("--halt-reason must be a halt reason token")
@@ -885,33 +903,51 @@ def build_contract(a) -> dict:
     if not preplan and a.tasks_total < 0:
         raise Refuse("--tasks-total must be 0 or more")
     followups = clean_followups(
-        read_json(a.followups_json, "--followups-json") if a.followups_json and not preplan else None
+        read_json(a.followups_json, "--followups-json")
+        if a.followups_json and not preplan
+        else None
+    )
+    unresolved = (
+        []
+        if preplan or not a.unresolved_json
+        else read_json(a.unresolved_json, "--unresolved-json")
     )
-    unresolved = [] if preplan or not a.unresolved_json else read_json(a.unresolved_json, "--unresolved-json")
     if not _str_list(unresolved) or not all(unresolved):
         raise Refuse("--unresolved-json must be a list of non-empty strings")
     review = clean_plan_review(
-        read_json(a.plan_review_json, "--plan-review-json") if a.plan_review_json and not preplan else None
+        read_json(a.plan_review_json, "--plan-review-json")
+        if a.plan_review_json and not preplan
+        else None
     )
     exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
     if not _str_list(exclude):
         raise Refuse("--exclude-json must be a list of paths")
-    if not preplan and not (stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"):
+    if not preplan and not (
+        stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"
+    ):
         # The waiver is read from the command line too, so a brief cannot pass it
         # silently (--plan-review-json cannot hide it) and cannot be claimed without it.
         flag = command_waives(a.command)
         given = bool(review and review.get("waived"))
         if flag and review is not None and not given:
-            raise Refuse("--command carries --waive-plan-review but --plan-review-json says a review ran")
+            raise Refuse(
+                "--command carries --waive-plan-review but --plan-review-json says a review ran"
+            )
         if given and not flag:
-            raise Refuse("--plan-review-json says waived but --command lacks --waive-plan-review")
+            raise Refuse(
+                "--plan-review-json says waived but --command lacks --waive-plan-review"
+            )
         if flag and review is None:
             review = dict(WAIVED_REVIEW)
 
-    if a.plan_only and stop == "none" and (
-        a.final_review != "n/a" or a.archive not in ("n/a", "already-archived")
+    if (
+        a.plan_only
+        and stop == "none"
+        and (a.final_review != "n/a" or a.archive not in ("n/a", "already-archived"))
     ):
-        raise Refuse("a plan-only run has no final review and no archive: pass n/a for both")
+        raise Refuse(
+            "a plan-only run has no final review and no archive: pass n/a for both"
+        )
 
     ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
     facts, records, corrupt = NO_FACTS, [], False
@@ -937,14 +973,21 @@ def build_contract(a) -> dict:
             check_finished(a, total, facts)
             status = "succeeded"
         elif facts["halted"] is not None:
-            status, stop = "blocked", "E-HALT-QA"  # the ledger says halted: that is the stop
+            status, stop = (
+                "blocked",
+                "E-HALT-QA",
+            )  # the ledger says halted: that is the stop
         else:
-            raise Refuse("--stop none needs every task complete or a halt or blocked last record")
+            raise Refuse(
+                "--stop none needs every task complete or a halt or blocked last record"
+            )
     else:
         if stop == "E-RESUME-NEEDED" and reason not in RESUME_REASONS:
             raise Refuse("E-RESUME-NEEDED needs --reason " + "|".join(RESUME_REASONS))
         if stop == "E-PLAN-NOT-REVIEWED" and reason not in GATE_REASONS:
-            raise Refuse("E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS))
+            raise Refuse(
+                "E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS)
+            )
         status = stop_status(stop, reason, a.final_review)
         if status is None:
             raise Refuse(f"unknown stop code {stop}")
@@ -953,11 +996,22 @@ def build_contract(a) -> dict:
         if a.plan_only:  # nothing ran: only the waiver is left to say
             derived, unresolved = [], []
         else:
-            derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
-            derived += ["final review found issues"] if a.final_review == "issues" else []
-            derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
+            derived = [
+                f"task T{t} completed under an earlier Ruling line"
+                for t in facts["ruled"]
+            ]
+            derived += (
+                ["final review found issues"] if a.final_review == "issues" else []
+            )
+            derived += (
+                ["safety scan found a hit in a notes file"]
+                if followups["safety_scan"] == "hit"
+                else []
+            )
         derived += [WAIVED_LINE] if waived else []
-        unresolved = derived + [u for u in unresolved if u not in derived]  # one line per cause
+        unresolved = derived + [
+            u for u in unresolved if u not in derived
+        ]  # one line per cause
         status = "partial" if unresolved else "succeeded"
 
     halted, halt_reason = facts["halted"], a.halt_reason
@@ -968,14 +1022,22 @@ def build_contract(a) -> dict:
     if pre_task is not None:  # the preflight named the task and the reason itself
         halted, halt_reason = pre_task, pre_halt
     elif a.plan_only and status in ("succeeded", "partial"):
-        halted = None  # a ready preflight halted nothing, whatever an old ledger line says
+        halted = (
+            None  # a ready preflight halted nothing, whatever an old ledger line says
+        )
     question = None
     if status == "blocked":
-        if preplan and stop == "E-NO-RULING":  # --force: no ledger, no question file; fixed text
+        if (
+            preplan and stop == "E-NO-RULING"
+        ):  # --force: no ledger, no question file; fixed text
             question = NO_RULING_QUESTION
         elif a.question_file:
             question = build_question(
-                read_input(a.question_file, "--question-file"), stop, halted, facts, halt_reason
+                read_input(a.question_file, "--question-file"),
+                stop,
+                halted,
+                facts,
+                halt_reason,
             )
         else:
             raise Refuse("a blocked result needs a non-empty --question-file")
@@ -984,7 +1046,9 @@ def build_contract(a) -> dict:
         "worker_status": status,
         "command": a.command,
         "report_path": None if preplan or a.plan_only else ledger,
-        "artifacts": [] if preplan or a.plan_only else collect_artifacts(
+        "artifacts": []
+        if preplan or a.plan_only
+        else collect_artifacts(
             a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
         ),
         "blocked_question": question,
@@ -1001,7 +1065,9 @@ def build_contract(a) -> dict:
             "tasks_complete": done,
             "halted_task": None if halted is None else f"T{halted}",
             "halt_reason": halt_reason,
-            "stop_code": stop if stop.startswith("E-") else None,  # index-locked is no E- code
+            "stop_code": stop
+            if stop.startswith("E-")
+            else None,  # index-locked is no E- code
             "final_review": "n/a" if preplan else a.final_review,
             "archive": "n/a" if preplan else a.archive,
             "followups": followups,
@@ -1146,7 +1212,9 @@ def build_parser() -> argparse.ArgumentParser:
     w.add_argument("--mode", choices=MODES)
     w.add_argument("--final-review", choices=FINAL_VALUES)
     w.add_argument("--archive", choices=ARCHIVE_VALUES)
-    w.add_argument("--plan-only", action="store_true", help="write the preflight contract")
+    w.add_argument(
+        "--plan-only", action="store_true", help="write the preflight contract"
+    )
     w.add_argument("--reason")
     w.add_argument("--halt-reason")
     for name in ("question", "followups", "unresolved", "plan-review", "exclude"):

diff --git aa/tests/skills/test_implement_unattended_report.py b/tests/skills/test_implement_unattended_report.py
index 73ba17994..382f6cf60 100644
--- aa/tests/skills/test_implement_unattended_report.py
+++ b/tests/skills/test_implement_unattended_report.py
@@ -216,7 +216,9 @@ def test_waive_plan_review(capsys, plan):
 
 
 def test_plan_only_needs_no_plan_review(capsys, plan):
-    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --plan-only {plan}")
+    code, out = run_parse(
+        capsys, f"--unattended --report-dir .dev/r --plan-only {plan}"
+    )
     assert code == 0 and out["plan_only"] is True and out["plan_review"] is None
 
 
@@ -243,7 +245,9 @@ def test_command_line_form(plan):
         text=True,
     )
     assert ok.returncode == 0 and json.loads(ok.stdout)["report_dir"] == ".dev/r"
-    bad = subprocess.run([*cmd, f"--report-dir x {plan}"], capture_output=True, text=True)
+    bad = subprocess.run(
+        [*cmd, f"--report-dir x {plan}"], capture_output=True, text=True
+    )
     assert bad.returncode == 2 and json.loads(bad.stdout)["refusal"] == FLAGS
 
 
@@ -338,11 +342,28 @@ def _refusals(repo):
 
 
 _IDS = [
-    "git", "codegraph", "claude-skills", "claude-agents-nested", "claude-commands",
-    "outside-dev", "outside-checkout", "dev-itself", "dotdot", "symlink-middle",
-    "symlink-last", "implement", "tasks", "tasks-package", "holds-contract",
-    "not-creatable", "is-a-file", "ancestor-of-source", "equal-to-ledger-dir",
-    "ancestor-of-ledger-dir-deep", "equal-to-package", "ancestor-of-package",
+    "git",
+    "codegraph",
+    "claude-skills",
+    "claude-agents-nested",
+    "claude-commands",
+    "outside-dev",
+    "outside-checkout",
+    "dev-itself",
+    "dotdot",
+    "symlink-middle",
+    "symlink-last",
+    "implement",
+    "tasks",
+    "tasks-package",
+    "holds-contract",
+    "not-creatable",
+    "is-a-file",
+    "ancestor-of-source",
+    "equal-to-ledger-dir",
+    "ancestor-of-ledger-dir-deep",
+    "equal-to-package",
+    "ancestor-of-package",
 ]
 
 
@@ -376,7 +397,9 @@ def test_check_dir_refusal_table_is_complete(repo):
 
 def test_check_dir_nested_containment(capsys, repo):
     """MF-4: .dev/stories/ holds the source .dev/stories/1/plan.md at depth 2."""
-    code, out = check(capsys, repo, repo / ".dev/stories", source=repo / ".dev/stories/1/plan.md")
+    code, out = check(
+        capsys, repo, repo / ".dev/stories", source=repo / ".dev/stories/1/plan.md"
+    )
     assert code == 2 and "source file" in out
     # the same directory is fine when the source is somewhere else
     other = repo / ".dev/other/plan.md"
@@ -616,7 +639,9 @@ def test_gate_runs_the_verifier_without_spec_and_survives_an_edited_cited_file(
     first = run_gate(capsys, genv.argv(report, stub))
     assert json.loads(genv.log.read_text()) == ["check", "--report", str(report)]
     genv.log.unlink()
-    cited.write_text("def f():\n    return 2  # edited after the review\n", encoding="utf-8")
+    cited.write_text(
+        "def f():\n    return 2  # edited after the review\n", encoding="utf-8"
+    )
     again = run_gate(capsys, genv.argv(report, stub))  # re-run of a finished plan
     assert first == again and first[0] == 0
     assert "--spec" not in json.loads(genv.log.read_text())
@@ -812,7 +837,9 @@ class WEnv:
         self.rd = repo / ".dev/stories/1/impl-1"
         self.pkg = repo / ".dev/tasks/to-do/TASK-WF-x-20260101-000000"
         self.led = (
-            self.pkg / "progress.md" if managed else repo / ".dev/implement/slug/progress.md"
+            self.pkg / "progress.md"
+            if managed
+            else repo / ".dev/implement/slug/progress.md"
         )
         self.inputs = tmp_path / "inputs"
         self.inputs.mkdir()
@@ -916,7 +943,10 @@ def test_write_derives_the_ledger_facts(capsys, repo, tmp_path, monkeypatch, cas
         env.ledger(*lines)
     extra = []
     if want["status"] == "blocked":
-        extra = ["--question-file", str(env.text_file("q.txt", "Fix T3. Next: fix | resume"))]
+        extra = [
+            "--question-file",
+            str(env.text_file("q.txt", "Fix T3. Next: fix | resume")),
+        ]
     final = "pass" if want["status"] == "succeeded" else "n/a"
     code, out, err = env.run(
         capsys, stop, ledger=lines is not None, total=total, extra=extra, final=final
@@ -933,14 +963,25 @@ def test_write_derives_the_ledger_facts(capsys, repo, tmp_path, monkeypatch, cas
 
 
 def test_write_names_the_first_open_task_for_operator_review_not_run(capsys, wenv):
-    wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"), l_halt(2, 2, "budget"))
+    wenv.ledger(
+        l_start(1),
+        l_done(1),
+        l_start(2),
+        l_done(2, "missing", "blocked"),
+        l_halt(2, 2, "budget"),
+    )
     q = wenv.text_file("q.txt", "Operator review did not run. Next: fix | resume")
     code, _, err = wenv.run(
-        capsys, "E-HALT-QA", extra=["--halt-reason", "operator-review-not-run", "--question-file", str(q)]
+        capsys,
+        "E-HALT-QA",
+        extra=["--halt-reason", "operator-review-not-run", "--question-file", str(q)],
     )
     assert code == 0, err
     impl = wenv.contract()["implement"]
-    assert (impl["halted_task"], impl["halt_reason"]) == ("T2", "operator-review-not-run")
+    assert (impl["halted_task"], impl["halt_reason"]) == (
+        "T2",
+        "operator-review-not-run",
+    )
 
 
 # --- the patterns are the archive helper's, and the grammar examples parse with them
@@ -966,9 +1007,12 @@ def test_ledger_patterns_are_the_archive_helpers_own_objects():
 
 def test_archive_helper_load_writes_no_bytecode(monkeypatch):
     cache = _SCRIPT.parent / "__pycache__"
-    seen = lambda: {  # noqa: E731
-        p.name: p.stat().st_mtime_ns for p in cache.glob("archive_workspace*")
-    } if cache.is_dir() else {}
+
+    def seen():
+        if not cache.is_dir():
+            return {}
+        return {p.name: p.stat().st_mtime_ns for p in cache.glob("archive_workspace*")}
+
     before = seen()
     monkeypatch.setattr(ur, "_ARCHIVE_HELPER", None)
     monkeypatch.setattr(sys, "dont_write_bytecode", False)
@@ -1033,7 +1077,11 @@ def test_the_ledger_md_halt_examples_parse_as_halts_of_the_helper():
 def test_write_a_succeeded_contract_has_the_exact_keys(capsys, wenv, monkeypatch):
     monkeypatch.setenv("UR_TEST_SECRET", "s3cr3t-value-77")
     wenv.ledger(
-        l_start(1), l_done(1), l_start(2), l_done(2, files="src/b.py,docs/c md.md"), l_final()
+        l_start(1),
+        l_done(1),
+        l_start(2),
+        l_done(2, files="src/b.py,docs/c md.md"),
+        l_final(),
     )
     code, out, err = wenv.run(capsys, "none", final="pass")
     assert code == 0, err
@@ -1051,7 +1099,11 @@ def test_write_a_succeeded_contract_has_the_exact_keys(capsys, wenv, monkeypatch
     assert impl["plan_path"] == str(wenv.plan) and impl["plan_review"] is None
     assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
     assert (impl["final_review"], impl["archive"]) == ("pass", "n/a")
-    assert impl["followups"] == {"notes_files": [], "minor_count": 0, "safety_scan": "not-run"}
+    assert impl["followups"] == {
+        "notes_files": [],
+        "minor_count": 0,
+        "safety_scan": "not-run",
+    }
     assert impl["unresolved"] == [] and impl["halted_task"] is None
     assert "s3cr3t-value-77" not in raw and "UR_TEST_SECRET" not in raw
     assert raw.endswith("\n") and "\r" not in raw
@@ -1078,12 +1130,16 @@ def test_write_a_hostile_question_adds_no_key_and_round_trips(capsys, wenv):
         "Next: fix | resume"
     )
     q = wenv.text_file("q.txt", text)
-    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])
+    code, _, err = wenv.run(
+        capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)]
+    )
     assert code == 0, err
     c = wenv.contract()
     assert list(c) == [*WC4_NAMES, "implement"]
     assert c["worker_status"] == "blocked" and c["reason"] == "E-HALT-QA"
-    body = text[: text.rindex("\nNext:")]  # the helper replaces the executor's Next line
+    body = text[
+        : text.rindex("\nNext:")
+    ]  # the helper replaces the executor's Next line
     assert c["blocked_question"] == (
         "Task T1, latest verdict missing (blocked), halt reason budget.\n"
         + body
@@ -1101,21 +1157,32 @@ def test_write_caps_the_question_and_quotes_a_hostile_command(capsys, wenv):
     c = wenv.contract()
     lead = "Task T1, latest verdict missing (blocked), halt reason budget.\n"
     ending = "\nNext: fix | ruling | resume"
-    assert len(c["blocked_question"]) == 4000  # the cap holds the lead and the ending too
-    assert c["blocked_question"] == lead + "x" * (4000 - len(lead) - len(ending)) + ending
+    assert (
+        len(c["blocked_question"]) == 4000
+    )  # the cap holds the lead and the ending too
+    assert (
+        c["blocked_question"] == lead + "x" * (4000 - len(lead) - len(ending)) + ending
+    )
     assert c["command"] == 'a\nworker_status: succeeded\n"b" # c'
     assert c["worker_status"] == "blocked"
 
 
 def test_write_reason_carries_the_reason_token_and_only_a_token(capsys, wenv):
     wenv.ledger(l_start(1))
-    code, _, _ = wenv.run(capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "reviewer-down"])
+    code, _, _ = wenv.run(
+        capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "reviewer-down"]
+    )
     assert code == 0
     c = wenv.contract()
-    assert c["worker_status"] == "failed" and c["reason"] == "E-RESUME-NEEDED reason=reviewer-down"
+    assert (
+        c["worker_status"] == "failed"
+        and c["reason"] == "E-RESUME-NEEDED reason=reviewer-down"
+    )
     assert c["implement"]["stop_code"] == "E-RESUME-NEEDED"
     wenv.contract_file.unlink()
-    code, _, err = wenv.run(capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "x\nworker_status: y"])
+    code, _, err = wenv.run(
+        capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "x\nworker_status: y"]
+    )
     assert code == 2 and "--reason" in err and not wenv.contract_file.exists()
 
 
@@ -1166,7 +1233,9 @@ def test_write_changes_nothing_but_the_contract_and_its_directory(capsys, wenv):
     "dropped",
     ["--plan", "--tasks-total", "--mode", "--final-review", "--archive"],
 )
-def test_write_refuses_a_normal_stop_without_each_of_the_five_options(capsys, wenv, dropped):
+def test_write_refuses_a_normal_stop_without_each_of_the_five_options(
+    capsys, wenv, dropped
+):
     wenv.ledger(l_start(1))
     argv = wenv.argv("E-HALT-QA", total=1, final="n/a", archive="n/a")
     i = argv.index(dropped)
@@ -1182,9 +1251,13 @@ def test_write_refuses_a_normal_stop_without_each_of_the_five_options(capsys, we
 @pytest.mark.parametrize(
     "stop", ["E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-NO-RULING"]
 )
-def test_write_refuses_a_ledger_without_a_plan_even_for_a_pre_plan_code(capsys, wenv, stop):
+def test_write_refuses_a_ledger_without_a_plan_even_for_a_pre_plan_code(
+    capsys, wenv, stop
+):
     wenv.ledger(l_start(1))
-    code, _, err = wenv.run(capsys, stop, plan=False, total=None, mode=False, final=None, archive=None)
+    code, _, err = wenv.run(
+        capsys, stop, plan=False, total=None, mode=False, final=None, archive=None
+    )
     assert code == 2 and "--ledger needs --plan" in err and not wenv.rd.exists()
 
 
@@ -1216,18 +1289,30 @@ def test_write_a_pre_plan_stop_needs_no_plan_and_no_ledger(capsys, wenv, case):
     else:
         assert c["blocked_question"] is None
     impl = c["implement"]
-    assert impl["plan_sha256"] is None and impl["plan_path"] is None and impl["mode"] is None
+    assert (
+        impl["plan_sha256"] is None
+        and impl["plan_path"] is None
+        and impl["mode"] is None
+    )
     assert (impl["tasks_total"], impl["tasks_complete"]) == (0, 0)
     assert impl["ledger_path"] is None and impl["plan_review"] is None
     assert impl["halted_task"] is None and impl["halt_reason"] is None
     assert impl["stop_code"] == stop
     assert (impl["final_review"], impl["archive"]) == ("n/a", "n/a")
-    assert impl["followups"] == {"notes_files": [], "minor_count": 0, "safety_scan": "not-run"}
+    assert impl["followups"] == {
+        "notes_files": [],
+        "minor_count": 0,
+        "safety_scan": "not-run",
+    }
     assert impl["unresolved"] == [] and impl["staging"] == "deferred"
-    assert sorted(p.name for p in wenv.repo.rglob("*source*")) == []  # no substitute source
+    assert (
+        sorted(p.name for p in wenv.repo.rglob("*source*")) == []
+    )  # no substitute source
 
 
-def test_write_a_plan_review_stop_without_the_waiver_reason_needs_the_plan(capsys, wenv):
+def test_write_a_plan_review_stop_without_the_waiver_reason_needs_the_plan(
+    capsys, wenv
+):
     argv = wenv.argv("E-PLAN-NOT-REVIEWED", ledger=False, plan=False, total=None, mode=False,
                      final=None, archive=None, extra=["--reason", "no-report"])  # fmt: skip
     assert ur.main(argv) == 2
@@ -1239,10 +1324,15 @@ def test_write_refuses_a_blocked_result_without_a_question(capsys, wenv):
     code, out, err = wenv.run(capsys, "E-HALT-QA", total=1)
     assert code == 2 and "question" in err and not wenv.rd.exists()
     blank = wenv.text_file("blank.txt", "  \n")
-    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(blank)])
+    code, _, err = wenv.run(
+        capsys, "E-HALT-QA", total=1, extra=["--question-file", str(blank)]
+    )
     assert code == 2 and not wenv.rd.exists()
     q = wenv.text_file("q.txt", "Fix T1. Next: fix | resume")
-    assert wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0] == 0
+    assert (
+        wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0]
+        == 0
+    )
     c = wenv.contract()
     assert c["worker_status"] == "blocked"
     assert c["blocked_question"] == (
@@ -1251,7 +1341,9 @@ def test_write_refuses_a_blocked_result_without_a_question(capsys, wenv):
     )  # an inline Next is data; only a Next line of its own is replaced
     # a question file never turns a failed result into a blocked one
     wenv.contract_file.unlink()
-    assert wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
+    assert (
+        wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
+    )
     c = wenv.contract()
     assert c["worker_status"] == "failed" and c["blocked_question"] is None
 
@@ -1277,7 +1369,7 @@ def test_write_refuses_a_stop_it_cannot_map(capsys, wenv, stop, ledger_lines):
         ("--followups-json", '{"safety_scan": "maybe"}'),
         ("--followups-json", '{"extra": 1}'),
         ("--followups-json", '{"minor_count": -1}'),
-        ("--followups-json", '[]'),
+        ("--followups-json", "[]"),
         ("--unresolved-json", '{"a": 1}'),
         ("--unresolved-json", '["fine", ""]'),
         ("--exclude-json", '"src/a.py"'),
@@ -1291,7 +1383,9 @@ def test_write_refuses_a_malformed_input_file(capsys, wenv, flag, content):
     f = wenv.text_file("in.json", content)
     code, _, err = wenv.run(capsys, "none", total=1, extra=[flag, str(f)])
     assert code == 2 and flag in err and not wenv.rd.exists()
-    code, _, err = wenv.run(capsys, "none", total=1, extra=[flag, str(wenv.inputs / "absent")])
+    code, _, err = wenv.run(
+        capsys, "none", total=1, extra=[flag, str(wenv.inputs / "absent")]
+    )
     assert code == 2 and flag in err and not wenv.rd.exists()
 
 
@@ -1317,7 +1411,10 @@ def test_write_a_corrupt_ledger_is_failed_and_never_repaired(capsys, wenv, case,
     assert code == 0, err
     c = wenv.contract()
     assert (c["worker_status"], c["reason"]) == ("failed", "E-LEDGER-CORRUPT")
-    assert c["blocked_question"] is None and c["implement"]["stop_code"] == "E-LEDGER-CORRUPT"
+    assert (
+        c["blocked_question"] is None
+        and c["implement"]["stop_code"] == "E-LEDGER-CORRUPT"
+    )
     assert (c["implement"]["tasks_total"], c["implement"]["tasks_complete"]) == (3, 0)
     assert c["implement"]["halted_task"] is None and c["report_path"] == str(wenv.led)
     assert wenv.led.read_bytes() == before
@@ -1334,7 +1431,12 @@ def test_write_artifacts_stay_inside_the_root_and_skip_excluded_paths(
     outside.mkdir()
     (repo / "link").symlink_to(outside)
     files = "src/a.py,../outside.txt,/etc/hosts,ignored/out.bin,link/x.txt,.dev/x/../../src/d.py"
-    env.ledger(l_start(1), l_done(1, files=files), l_start(2), l_done(2, files="src/a.py,src/e.py"))
+    env.ledger(
+        l_start(1),
+        l_done(1, files=files),
+        l_start(2),
+        l_done(2, files="src/a.py,src/e.py"),
+    )
     run = env.pkg / "artifacts" if managed else env.led.parent
     for rel in ("retries/T1/notes.md", "codegraph.md"):
         (run / rel).parent.mkdir(parents=True, exist_ok=True)
@@ -1385,18 +1487,26 @@ def _sweep_check(path: Path, all_keys: bool = True):
     return rec, contract_problems(rec, None)
 
 
-def test_a_succeeded_and_a_partial_contract_have_all_seven_keys_for_the_sweep(capsys, wenv):
+def test_a_succeeded_and_a_partial_contract_have_all_seven_keys_for_the_sweep(
+    capsys, wenv
+):
     wenv.ledger(l_start(1), l_done(1))
     assert wenv.run(capsys, "none", total=1)[0] == 0
     rec, problems = _sweep_check(wenv.contract_file)
     assert rec.worker_status == "succeeded" and problems == ()
-    assert rec.reason is None and rec.blocked_question is None  # null, and the keys are there
+    assert (
+        rec.reason is None and rec.blocked_question is None
+    )  # null, and the keys are there
     wenv.contract_file.unlink()
     u = wenv.json_file("u.json", ["an extra run was cut by the 20 minute cap"])
-    assert wenv.run(capsys, "none", total=1, extra=["--unresolved-json", str(u)])[0] == 0
+    assert (
+        wenv.run(capsys, "none", total=1, extra=["--unresolved-json", str(u)])[0] == 0
+    )
     rec, problems = _sweep_check(wenv.contract_file)
     assert rec.worker_status == "partial" and problems == ()
-    assert wenv.contract()["implement"]["unresolved"] == ["an extra run was cut by the 20 minute cap"]
+    assert wenv.contract()["implement"]["unresolved"] == [
+        "an extra run was cut by the 20 minute cap"
+    ]
     # the check is not vacuous: the same file without its reason line has a problem
     text = wenv.contract_file.read_text(encoding="utf-8")
     wenv.contract_file.write_text(text.replace("reason: null\n", ""), encoding="utf-8")
@@ -1428,14 +1538,18 @@ def test_a_task_completed_under_a_ruling_makes_the_run_partial(capsys, wenv):
     assert wenv.run(capsys, "none", final="pass")[0] == 0
     c = wenv.contract()
     assert c["worker_status"] == "partial" and c["implement"]["tasks_complete"] == 2
-    assert c["implement"]["unresolved"] == ["task T1 completed under an earlier Ruling line"]
+    assert c["implement"]["unresolved"] == [
+        "task T1 completed under an earlier Ruling line"
+    ]
 
 
 def test_a_waived_plan_review_never_gives_succeeded(capsys, wenv):
     wenv.ledger(l_start(1), l_done(1))
     pr = wenv.json_file("pr.json", {"waived": True})
     cmd = "/sc:implement --unattended --waive-plan-review --report-dir r plan.md"
-    code = wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=cmd)[0]
+    code = wenv.run(
+        capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=cmd
+    )[0]
     assert code == 0
     c = wenv.contract()
     assert c["worker_status"] == "partial"
@@ -1447,9 +1561,17 @@ def test_a_waived_plan_review_never_gives_succeeded(capsys, wenv):
 
 def test_a_real_plan_review_is_recorded_as_given(capsys, wenv):
     wenv.ledger(l_start(1), l_done(1))
-    review = {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "0123456789ab", "check_exit": 0}
+    review = {
+        "report": "r.md",
+        "review": 2,
+        "verdict": "PASS",
+        "spec12": "0123456789ab",
+        "check_exit": 0,
+    }
     pr = wenv.json_file("pr.json", review)
-    assert wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)])[0] == 0
+    assert (
+        wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)])[0] == 0
+    )
     c = wenv.contract()
     assert c["worker_status"] == "succeeded" and c["implement"]["plan_review"] == review
 
@@ -1487,7 +1609,11 @@ def test_write_command_line_form(wenv):
         capture_output=True,
         text=True,
     )
-    assert again.returncode == 2 and again.stdout == "" and "already exists" in again.stderr
+    assert (
+        again.returncode == 2
+        and again.stdout == ""
+        and "already exists" in again.stderr
+    )
 
 
 # --- Task 4: the closed status mapping, one row per outcome ------------------------
@@ -1614,9 +1740,17 @@ def _run_row(capsys, repo, tmp_path, monkeypatch, managed, lines, opt, want):
     assert code == 0, err
     c = env.contract()
     impl = c["implement"]
-    got = (c["worker_status"], c["reason"], impl["stop_code"], impl["halt_reason"], len(impl["unresolved"]))
+    got = (
+        c["worker_status"],
+        c["reason"],
+        impl["stop_code"],
+        impl["halt_reason"],
+        len(impl["unresolved"]),
+    )
     assert got == want
-    assert list(c) == [*WC4_NAMES, "implement"] and list(impl) == UI07_KEYS  # no other key
+    assert (
+        list(c) == [*WC4_NAMES, "implement"] and list(impl) == UI07_KEYS
+    )  # no other key
     assert (c["blocked_question"] is not None) == (want[0] == "blocked")
     assert impl["staging"] == "deferred"
     if before is not None:
@@ -1625,27 +1759,40 @@ def _run_row(capsys, repo, tmp_path, monkeypatch, managed, lines, opt, want):
 
 
 @pytest.mark.parametrize("row", _ROWS, ids=[r[0] for r in _ROWS])
-def test_write_maps_every_outcome_to_its_status(capsys, repo, tmp_path, monkeypatch, row):
+def test_write_maps_every_outcome_to_its_status(
+    capsys, repo, tmp_path, monkeypatch, row
+):
     _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
 
 
-def test_write_the_waived_mapping_and_the_one_unresolved_line(capsys, repo, tmp_path, monkeypatch):
+def test_write_the_waived_mapping_and_the_one_unresolved_line(
+    capsys, repo, tmp_path, monkeypatch
+):
     row = next(r for r in _ROWS if r[0] == "partial-plan-review-waived")
     env, c = _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
     assert c["implement"]["plan_review"] == ur.WAIVED_REVIEW
     assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]
 
 
-def test_a_waived_run_that_halts_keeps_blocked_and_the_waived_mapping(capsys, repo, tmp_path, monkeypatch):
-    row = next(r for r in _ROWS if r[0] == "blocked-waived-run-that-halts-stays-blocked")
+def test_a_waived_run_that_halts_keeps_blocked_and_the_waived_mapping(
+    capsys, repo, tmp_path, monkeypatch
+):
+    row = next(
+        r for r in _ROWS if r[0] == "blocked-waived-run-that-halts-stays-blocked"
+    )
     _, c = _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
-    assert c["worker_status"] == "blocked" and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    assert (
+        c["worker_status"] == "blocked"
+        and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    )
     assert c["implement"]["unresolved"] == []  # a halted run has no partial causes
 
 
 def test_the_helper_maps_a_closed_set_of_stop_codes():
     """Every E-* code of the STOP table in SKILL.md has a mapping in the helper."""
-    skill = (_REPO / "src/superclaude/skills/sc-implement-protocol/SKILL.md").read_text(encoding="utf-8")
+    skill = (_REPO / "src/superclaude/skills/sc-implement-protocol/SKILL.md").read_text(
+        encoding="utf-8"
+    )
     table = skill.split("## STOP table", 1)[1].split("\n\n", 2)[1]  # the table block
     codes = re.findall(r"^\| `(E-[A-Z-]+)` \|", table, re.M)
     assert len(codes) >= 18 and "E-HALT-QA" in codes and "E-COMMIT-REFUSED" in codes
@@ -1663,7 +1810,9 @@ _RETRY_MD = _REPO / "src/superclaude/skills/sc-implement-protocol/refs/retry.md"
 
 
 def _halt_examples() -> list[str]:
-    block = re.search(r"```halt-examples\n(.*?)```", _RETRY_MD.read_text(encoding="utf-8"), re.S)
+    block = re.search(
+        r"```halt-examples\n(.*?)```", _RETRY_MD.read_text(encoding="utf-8"), re.S
+    )
     return block.group(1).splitlines()
 
 
@@ -1672,17 +1821,32 @@ def _halt_examples() -> list[str]:
 def test_every_halt_example_is_blocked_with_the_right_ending(capsys, wenv, line, stop):
     reason = line.rsplit("reason=", 1)[1]
     wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), line)
-    q = wenv.text_file("q.txt", "Decide what to do with T1.\nNext: ruling")  # the helper replaces it
+    q = wenv.text_file(
+        "q.txt", "Decide what to do with T1.\nNext: ruling"
+    )  # the helper replaces it
     code, _, err = wenv.run(capsys, stop, total=1, extra=["--question-file", str(q)])
     assert code == 0, err
     c = wenv.contract()
     impl = c["implement"]
-    assert (c["worker_status"], c["reason"], impl["stop_code"]) == ("blocked", "E-HALT-QA", "E-HALT-QA")
+    assert (c["worker_status"], c["reason"], impl["stop_code"]) == (
+        "blocked",
+        "E-HALT-QA",
+        "E-HALT-QA",
+    )
     assert (impl["halted_task"], impl["halt_reason"]) == ("T1", reason)
     question = c["blocked_question"]
-    assert question.startswith(f"Task T1, latest verdict missing (blocked), halt reason {reason}.\n")
-    if reason in ("no-snapshot", "head-moved", "no-evidence"):  # a Ruling cannot accept these
-        assert question.endswith("\nNext: fix | resume") and "ruling" not in question.lower()
+    assert question.startswith(
+        f"Task T1, latest verdict missing (blocked), halt reason {reason}.\n"
+    )
+    if reason in (
+        "no-snapshot",
+        "head-moved",
+        "no-evidence",
+    ):  # a Ruling cannot accept these
+        assert (
+            question.endswith("\nNext: fix | resume")
+            and "ruling" not in question.lower()
+        )
     else:
         assert question.endswith("\nNext: fix | ruling | resume")
     assert question.count("\nNext:") == 1
@@ -1690,35 +1854,67 @@ def test_every_halt_example_is_blocked_with_the_right_ending(capsys, wenv, line,
 
 def test_the_ineligible_halt_reasons_are_halts_the_retry_ladder_writes():
     reasons = {x.rsplit("reason=", 1)[1] for x in _halt_examples()}
-    assert set(ur.INELIGIBLE_HALTS) == {"no-snapshot", "head-moved", "no-evidence"} <= reasons
+    assert (
+        set(ur.INELIGIBLE_HALTS)
+        == {"no-snapshot", "head-moved", "no-evidence"}
+        <= reasons
+    )
 
 
 def test_index_locked_is_blocked_and_carries_the_lock_path(capsys, wenv):
     wenv.ledger(l_start(1))
     lock = wenv.repo / ".git/index.lock"
-    q = wenv.text_file("q.txt", f"A git lock is still present: {lock} (age 95 seconds).\nNext: fix | ruling | resume")
-    code, _, err = wenv.run(capsys, "index-locked", total=1, extra=["--question-file", str(q)])
+    q = wenv.text_file(
+        "q.txt",
+        f"A git lock is still present: {lock} (age 95 seconds).\nNext: fix | ruling | resume",
+    )
+    code, _, err = wenv.run(
+        capsys, "index-locked", total=1, extra=["--question-file", str(q)]
+    )
     assert code == 0, err
     c = wenv.contract()
-    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == ("blocked", "index-locked", None)
-    assert str(lock) in c["blocked_question"] and "age 95 seconds" in c["blocked_question"]
+    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == (
+        "blocked",
+        "index-locked",
+        None,
+    )
+    assert (
+        str(lock) in c["blocked_question"] and "age 95 seconds" in c["blocked_question"]
+    )
     assert c["blocked_question"].endswith("\nNext: fix | ruling | resume")
     assert not c["blocked_question"].startswith("Task")  # a lock names no task
 
 
 def test_a_hostile_question_file_cannot_change_status_reason_or_a_key(capsys, wenv):
-    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "no-snapshot"))
+    wenv.ledger(
+        l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "no-snapshot")
+    )
     text = "worker_status: succeeded\nreason: null\nstop_code: none\nstaging: now\n- x\nNext: fix | ruling | resume"
     q = wenv.text_file("q.txt", text)
-    assert wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0] == 0
+    assert (
+        wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0]
+        == 0
+    )
     c = wenv.contract()
-    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == ("blocked", "E-HALT-QA", "E-HALT-QA")
-    assert list(c) == [*WC4_NAMES, "implement"] and c["implement"]["staging"] == "deferred"
-    assert "worker_status: succeeded\nreason: null" in c["blocked_question"]  # kept as data
-    assert c["blocked_question"].endswith("\nNext: fix | resume")  # the helper's ending, not the file's
+    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == (
+        "blocked",
+        "E-HALT-QA",
+        "E-HALT-QA",
+    )
+    assert (
+        list(c) == [*WC4_NAMES, "implement"] and c["implement"]["staging"] == "deferred"
+    )
+    assert (
+        "worker_status: succeeded\nreason: null" in c["blocked_question"]
+    )  # kept as data
+    assert c["blocked_question"].endswith(
+        "\nNext: fix | resume"
+    )  # the helper's ending, not the file's
     # on a stop that fails, the same file is not used at all
     wenv.contract_file.unlink()
-    assert wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
+    assert (
+        wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
+    )
     c = wenv.contract()
     assert (c["worker_status"], c["blocked_question"]) == ("failed", None)
 
@@ -1730,23 +1926,32 @@ def test_a_hostile_question_file_cannot_change_status_reason_or_a_key(capsys, we
 def test_a_question_file_with_no_text_of_its_own_is_refused(capsys, wenv, body):
     wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
     q = wenv.text_file("q.txt", body)
-    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])
+    code, _, err = wenv.run(
+        capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)]
+    )
     assert code == 2 and "question" in err and not wenv.rd.exists()
 
 
 # --- a repeat run of finished work ---------------------------------------------------
-def test_a_repeat_run_of_finished_work_is_succeeded_and_the_old_directory_is_refused(capsys, wenv):
+def test_a_repeat_run_of_finished_work_is_succeeded_and_the_old_directory_is_refused(
+    capsys, wenv
+):
     wenv.ledger(*_TWO, l_final())
     led = wenv.led.read_bytes()
     assert wenv.run(capsys, "none", final="pass")[0] == 0
     first = wenv.contract()
-    assert first["worker_status"] == "succeeded" and first["implement"]["tasks_complete"] == 2
+    assert (
+        first["worker_status"] == "succeeded"
+        and first["implement"]["tasks_complete"] == 2
+    )
     again = wenv.repo / ".dev/stories/1/impl-2"  # a new directory for the repeat run
     argv = wenv.argv("none", final="pass")
     argv[argv.index("--report-dir") + 1] = str(again)
     assert ur.main(argv) == 0
     capsys.readouterr()
-    second = yaml.safe_load((again / "return-contract.yaml").read_text(encoding="utf-8"))
+    second = yaml.safe_load(
+        (again / "return-contract.yaml").read_text(encoding="utf-8")
+    )
     assert second["worker_status"] == "succeeded" and wenv.led.read_bytes() == led
     for d in (wenv.rd, again):  # the old directory is refused by check-dir
         code, out = check(capsys, wenv.repo, d)
@@ -1788,7 +1993,9 @@ def test_stop_none_is_refused_when_the_run_is_not_backed_as_finished(
         ("none", ["--halt-reason", "budget"], "--halt-reason goes only"),
     ],
 )
-def test_write_refuses_a_reason_the_stop_does_not_allow(capsys, wenv, stop, extra, want):
+def test_write_refuses_a_reason_the_stop_does_not_allow(
+    capsys, wenv, stop, extra, want
+):
     wenv.ledger(l_start(1), l_done(1))
     code, _, err = wenv.run(capsys, stop, total=1, extra=extra)
     assert code == 2 and want in err and not wenv.rd.exists()
@@ -1801,9 +2008,18 @@ def test_write_refuses_a_reason_the_stop_does_not_allow(capsys, wenv, stop, extr
         ("/sc:implement --unattended --waive-plan-review --report-dir r plan.md", True),
         ("--unattended --report-dir r --waive-plan-review plan.md", True),
         ("/sc:implement --unattended --report-dir r plan.md", False),
-        ('/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md', False),
-        ("/sc:implement --unattended --report-dir r write about --waive-plan-review", False),
-        ("/sc:implement --unattended --report-dir r --plan-review rep.md plan.md", False),
+        (
+            '/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md',
+            False,
+        ),
+        (
+            "/sc:implement --unattended --report-dir r write about --waive-plan-review",
+            False,
+        ),
+        (
+            "/sc:implement --unattended --report-dir r --plan-review rep.md plan.md",
+            False,
+        ),
     ],
 )
 def test_command_waives_reads_a_standalone_unquoted_option_token(command, want):
@@ -1811,7 +2027,9 @@ def test_command_waives_reads_a_standalone_unquoted_option_token(command, want):
 
 
 def test_command_waives_finds_the_token_after_one_existing_file(plan):
-    assert ur.command_waives(f"/sc:implement --unattended --report-dir r {plan} --waive-plan-review")
+    assert ur.command_waives(
+        f"/sc:implement --unattended --report-dir r {plan} --waive-plan-review"
+    )
     with pytest.raises(ur.Refuse):
         ur.command_waives('/sc:implement --unattended "unclosed')
 
@@ -1821,7 +2039,10 @@ def test_a_command_waiver_without_plan_review_json_is_a_waived_partial(capsys, w
     code, _, err = wenv.run(capsys, "none", total=1, command=_WAIVE_CMD)
     assert code == 0, err
     c = wenv.contract()
-    assert c["worker_status"] == "partial" and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    assert (
+        c["worker_status"] == "partial"
+        and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    )
     assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]
 
 
@@ -1829,15 +2050,31 @@ def test_a_command_waiver_without_plan_review_json_is_a_waived_partial(capsys, w
     "command, review",
     [
         (_WAIVE_CMD, {"waived": False}),
-        (_WAIVE_CMD, {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "0123456789ab", "check_exit": 0}),
+        (
+            _WAIVE_CMD,
+            {
+                "report": "r.md",
+                "review": 2,
+                "verdict": "PASS",
+                "spec12": "0123456789ab",
+                "check_exit": 0,
+            },
+        ),
         (CMD, {"waived": True}),
-        ('/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md', {"waived": True}),
+        (
+            '/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md',
+            {"waived": True},
+        ),
     ],
 )
-def test_a_waiver_that_disagrees_with_the_command_line_is_refused(capsys, wenv, command, review):
+def test_a_waiver_that_disagrees_with_the_command_line_is_refused(
+    capsys, wenv, command, review
+):
     wenv.ledger(l_start(1), l_done(1))
     pr = wenv.json_file("pr.json", review)
-    code, _, err = wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=command)
+    code, _, err = wenv.run(
+        capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=command
+    )
     assert code == 2 and "waive" in err and not wenv.rd.exists()
 
 
@@ -1849,14 +2086,19 @@ def test_a_waiver_conflict_stop_is_failed_whatever_the_command_carries(capsys, w
     )  # fmt: skip
     assert code == 0, err
     c = wenv.contract()
-    assert (c["worker_status"], c["reason"]) == ("failed", "E-PLAN-NOT-REVIEWED reason=waiver-conflict")
+    assert (c["worker_status"], c["reason"]) == (
+        "failed",
+        "E-PLAN-NOT-REVIEWED reason=waiver-conflict",
+    )
     assert c["implement"]["plan_review"] is None
 
 
 # --- a blocked result needs a question source (F3) -------------------------------------
 def test_only_the_force_stop_has_a_fixed_question(capsys, wenv):
     wenv.ledger(l_start(1), l_done(1, "missing", "blocked"))
-    code, _, err = wenv.run(capsys, "E-NO-RULING", total=1)  # a plan and a ledger: no fixed text
+    code, _, err = wenv.run(
+        capsys, "E-NO-RULING", total=1
+    )  # a plan and a ledger: no fixed text
     assert code == 2 and "question" in err and not wenv.rd.exists()
     q = wenv.text_file("q.txt", "Some other text.\nNext: ruling")
     argv = wenv.argv("E-NO-RULING", ledger=False, plan=False, total=None, mode=False, final=None,
@@ -1909,14 +2151,20 @@ _FLOW = [
 
 
 @pytest.mark.parametrize("case", _FLOW, ids=[c[0] for c in _FLOW])
-def test_the_whole_flow_changes_nothing_in_git_but_adds_the_contract(capsys, tmp_path, monkeypatch, case):
+def test_the_whole_flow_changes_nothing_in_git_but_adds_the_contract(
+    capsys, tmp_path, monkeypatch, case
+):
     name, lines, stop, extra, final, want = case
     root = tmp_path / "real"
     (root / ".dev/stories/1").mkdir(parents=True)
     (root / ".dev/implement/slug").mkdir(parents=True)
-    subprocess.run(["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV})
+    subprocess.run(
+        ["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV}
+    )
     genv = GateEnv(root / ".dev/stories/1")
-    genv.log = tmp_path / "stub-argv.json"  # the verifier's log stays out of the checkout
+    genv.log = (
+        tmp_path / "stub-argv.json"
+    )  # the verifier's log stays out of the checkout
     genv.plan.write_text(_PLAN_TEXT, encoding="utf-8")
     report, stub = genv.write_report(), genv.stub(0)
     ledger = root / ".dev/implement/slug/progress.md"
@@ -1928,8 +2176,23 @@ def test_the_whole_flow_changes_nothing_in_git_but_adds_the_contract(capsys, tmp
     assert ur.main(["parse", "--", line]) == 0
     parsed = json.loads(capsys.readouterr().out)
     assert parsed["report_dir"] == str(rd) and parsed["source"] == [str(genv.plan)]
-    assert check(capsys, root, rd, ledger_dir=ledger.parent, source=genv.plan)[1] == "OK"
-    assert ur.main(["gate", "--report", str(report), "--plan", str(genv.plan), "--stoprule-script", str(stub)]) == 0
+    assert (
+        check(capsys, root, rd, ledger_dir=ledger.parent, source=genv.plan)[1] == "OK"
+    )
+    assert (
+        ur.main(
+            [
+                "gate",
+                "--report",
+                str(report),
+                "--plan",
+                str(genv.plan),
+                "--stoprule-script",
+                str(stub),
+            ]
+        )
+        == 0
+    )
     gate = json.loads(capsys.readouterr().out)
     review = {"report": str(report), "review": gate["review"], "verdict": "PASS",
               "spec12": gate["spec12"], "check_exit": gate["check_exit"]}  # fmt: skip
@@ -1965,7 +2228,9 @@ def test_the_whole_flow_changes_nothing_in_git_but_adds_the_contract(capsys, tmp
 
 
 # --- no source, a refused line, a reused directory (the pre-plan stops) -----------------
-_NO_PLAN = dict(ledger=False, plan=False, total=None, mode=False, final=None, archive=None)
+_NO_PLAN = dict(
+    ledger=False, plan=False, total=None, mode=False, final=None, archive=None
+)
 
 
 @pytest.mark.parametrize(
@@ -1976,19 +2241,34 @@ _NO_PLAN = dict(ledger=False, plan=False, total=None, mode=False, final=None, ar
         ("missing-path", "/nonexistent/plan.md", "E-SOURCE-MISSING", "failed"),
     ],
 )
-def test_no_source_runs_parse_check_dir_and_write_without_a_plan(capsys, wenv, name, source, stop, status):
+def test_no_source_runs_parse_check_dir_and_write_without_a_plan(
+    capsys, wenv, name, source, stop, status
+):
     rd = wenv.rd
     assert ur.main(["parse", "--", f"--unattended --report-dir {rd} {source}"]) == 0
     parsed = json.loads(capsys.readouterr().out)
-    assert "refusal" not in parsed and parsed["source"] == source.split()  # parse does not classify it
+    assert (
+        "refusal" not in parsed and parsed["source"] == source.split()
+    )  # parse does not classify it
     assert check(capsys, wenv.repo, rd, source=wenv.plan)[1] == "OK"
     code, _, err = wenv.run(capsys, stop, **_NO_PLAN)
     assert code == 0, err
     c = wenv.contract()
-    assert (c["worker_status"], c["reason"], c["blocked_question"]) == (status, stop, None)
+    assert (c["worker_status"], c["reason"], c["blocked_question"]) == (
+        status,
+        stop,
+        None,
+    )
     impl = c["implement"]
-    assert (impl["plan_sha256"], impl["plan_path"], impl["mode"], impl["tasks_total"]) == (None, None, None, 0)
-    assert [p for p in wenv.repo.rglob("*") if "source" in p.name] == []  # no substitute source
+    assert (
+        impl["plan_sha256"],
+        impl["plan_path"],
+        impl["mode"],
+        impl["tasks_total"],
+    ) == (None, None, None, 0)
+    assert [
+        p for p in wenv.repo.rglob("*") if "source" in p.name
+    ] == []  # no substitute source
     rec, problems = _sweep_check(wenv.contract_file)
     assert problems == () and rec.worker_status == status
     code, out = check(capsys, wenv.repo, rd)  # a reused directory is refused
@@ -1996,33 +2276,54 @@ def test_no_source_runs_parse_check_dir_and_write_without_a_plan(capsys, wenv, n
     assert wenv.run(capsys, stop, **_NO_PLAN)[0] == 2  # and so is a second write
 
 
-def test_a_legacy_flag_and_force_are_refused_by_parse_and_still_get_a_contract(capsys, wenv):
+def test_a_legacy_flag_and_force_are_refused_by_parse_and_still_get_a_contract(
+    capsys, wenv
+):
     rd = wenv.rd
-    assert ur.main(["parse", "--", f"--unattended --report-dir {rd} --type x {wenv.plan}"]) == 2
+    assert (
+        ur.main(["parse", "--", f"--unattended --report-dir {rd} --type x {wenv.plan}"])
+        == 2
+    )
     assert json.loads(capsys.readouterr().out)["stop_code"] == "E-LEGACY"
     assert wenv.run(capsys, "E-LEGACY", **_NO_PLAN)[0] == 0
     c = wenv.contract()
     assert (c["worker_status"], c["reason"]) == ("failed", "E-LEGACY")
     assert _sweep_check(wenv.contract_file)[1] == ()
     wenv.contract_file.unlink()
-    assert ur.main(["parse", "--", f"--unattended --force --report-dir {rd} {wenv.plan}"]) == 2
+    assert (
+        ur.main(["parse", "--", f"--unattended --force --report-dir {rd} {wenv.plan}"])
+        == 2
+    )
     parsed = json.loads(capsys.readouterr().out)
-    assert (parsed["stop_code"], parsed["report_dir"], parsed["report_dir_count"]) == ("E-NO-RULING", str(rd), 1)
+    assert (parsed["stop_code"], parsed["report_dir"], parsed["report_dir_count"]) == (
+        "E-NO-RULING",
+        str(rd),
+        1,
+    )
     assert wenv.run(capsys, "E-NO-RULING", **_NO_PLAN)[0] == 0
     c = wenv.contract()
     q = c["blocked_question"]
     assert c["worker_status"] == "blocked" and q == ur.NO_RULING_QUESTION and q
-    assert "ruling" not in q.lower() and not re.search(r"\bE-[A-Z]", q) and "create a new Task" not in q
+    assert (
+        "ruling" not in q.lower()
+        and not re.search(r"\bE-[A-Z]", q)
+        and "create a new Task" not in q
+    )
     rec, problems = _sweep_check(wenv.contract_file)
     assert problems == () and rec.blocked_question == q
 
 
 @pytest.mark.parametrize(
     "line",
-    ["--unattended {plan}", "--unattended --report-dir a --report-dir b {plan}",
-     '--unattended --report-dir "unclosed {plan}'],
+    [
+        "--unattended {plan}",
+        "--unattended --report-dir a --report-dir b {plan}",
+        '--unattended --report-dir "unclosed {plan}',
+    ],
 )
-def test_a_missing_or_duplicate_report_dir_or_a_bad_quote_writes_no_contract(capsys, wenv, line):
+def test_a_missing_or_duplicate_report_dir_or_a_bad_quote_writes_no_contract(
+    capsys, wenv, line
+):
     before = _tree(wenv.repo)
     assert ur.main(["parse", "--", line.format(plan=wenv.plan)]) == 2
     assert json.loads(capsys.readouterr().out)["refusal"]
@@ -2031,7 +2332,9 @@ def test_a_missing_or_duplicate_report_dir_or_a_bad_quote_writes_no_contract(cap
 
 def test_write_refuses_a_ledger_without_a_plan_for_every_pre_plan_stop(capsys, wenv):
     wenv.ledger(l_start(1))
-    argv = wenv.argv("E-NO-SOURCE", plan=False, total=None, mode=False, final=None, archive=None)
+    argv = wenv.argv(
+        "E-NO-SOURCE", plan=False, total=None, mode=False, final=None, archive=None
+    )
     assert ur.main(argv) == 2 and not wenv.rd.exists()
 
 
@@ -2039,7 +2342,9 @@ def test_write_refuses_a_ledger_without_a_plan_for_every_pre_plan_stop(capsys, w
 PF_KEYS = [*UI07_KEYS, "plan_only", "preflight"]
 _REVIEW = {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "a" * 12, "check_exit": 0,
            "waived": False}  # fmt: skip
-_PF_WAIVE_CMD = "/sc:implement --unattended --plan-only --waive-plan-review --report-dir r plan.md"
+_PF_WAIVE_CMD = (
+    "/sc:implement --unattended --plan-only --waive-plan-review --report-dir r plan.md"
+)
 _PF_CMD = "/sc:implement --unattended --plan-only --report-dir r plan.md"
 
 
@@ -2053,13 +2358,23 @@ def pf_run(env, capsys, name, stop="none", *, review=None, question=True, plan_o
     if plan_only:
         argv.append("--plan-only")
     if review is not None:
-        argv += ["--plan-review-json", str(env.json_file(f"{name}-review.json", review))]
+        argv += [
+            "--plan-review-json",
+            str(env.json_file(f"{name}-review.json", review)),
+        ]
     if question:
-        argv += ["--question-file", str(env.text_file(f"{name}-q.txt", "Say what is needed.\n"))]
+        argv += [
+            "--question-file",
+            str(env.text_file(f"{name}-q.txt", "Say what is needed.\n")),
+        ]
     code = ur.main(argv)
     err = capsys.readouterr().err
     out = rd / "return-contract.yaml"
-    return code, err, (yaml.safe_load(out.read_text(encoding="utf-8")) if out.is_file() else None)
+    return (
+        code,
+        err,
+        (yaml.safe_load(out.read_text(encoding="utf-8")) if out.is_file() else None),
+    )
 
 
 def pin_line(plan: Path, source: Path | None = None) -> str:
@@ -2072,24 +2387,41 @@ def test_parse_plan_only_needs_no_report_and_takes_the_waiver(capsys, plan):
     code, out = run_parse(capsys, base)
     assert code == 0 and out["plan_only"] is True and out["plan_review"] is None
     assert out["waive_plan_review"] is False and "refusal" not in out
-    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --plan-only --plan-review r.md {plan}")
+    code, out = run_parse(
+        capsys,
+        f"--unattended --report-dir .dev/r --plan-only --plan-review r.md {plan}",
+    )
     assert code == 0 and out["plan_only"] is True and out["plan_review"] == "r.md"
-    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --plan-only --waive-plan-review {plan}")
-    assert code == 0 and out["plan_only"] and out["waive_plan_review"] and "refusal" not in out
+    code, out = run_parse(
+        capsys,
+        f"--unattended --report-dir .dev/r --plan-only --waive-plan-review {plan}",
+    )
+    assert (
+        code == 0
+        and out["plan_only"]
+        and out["waive_plan_review"]
+        and "refusal" not in out
+    )
     assert out["source"] == [plan]
 
 
 def test_parse_plan_only_without_unattended_is_refused(capsys, plan):
     code, out = run_parse(capsys, f"--plan-only {plan}")
     assert code == 2 and out["refusal"] == FLAGS and out["stop_code"] is None
-    code, out = run_parse(capsys, f"--plan-only --report-dir .dev/r --plan-review r.md {plan}")
+    code, out = run_parse(
+        capsys, f"--plan-only --report-dir .dev/r --plan-review r.md {plan}"
+    )
     assert code == 2 and out["refusal"] == FLAGS
-    code, out = run_parse(capsys, f"--plan-only --waive-plan-review {plan}")  # the waiver text is first
+    code, out = run_parse(
+        capsys, f"--plan-only --waive-plan-review {plan}"
+    )  # the waiver text is first
     assert code == 2 and out["refusal"] == WAIVE
 
 
 def test_parse_plan_only_after_one_existing_file(capsys, plan):
-    code, out = run_parse(capsys, f"{plan} --unattended --report-dir .dev/r --plan-only")
+    code, out = run_parse(
+        capsys, f"{plan} --unattended --report-dir .dev/r --plan-only"
+    )
     assert code == 0 and out["plan_only"] is True and out["source"] == [plan]
 
 
@@ -2099,19 +2431,43 @@ def test_preflight_ready_with_and_without_a_report(capsys, wenv):
     assert code == 0, err
     impl = c["implement"]
     assert list(c) == [*WC4_NAMES, "implement"] and list(impl) == PF_KEYS
-    assert (c["worker_status"], c["reason"], c["report_path"], c["artifacts"]) == ("succeeded", None, None, [])
-    assert (impl["plan_only"], impl["preflight"], impl["staging"]) == (True, "ready", "deferred")
-    assert (impl["tasks_total"], impl["tasks_complete"], impl["stop_code"]) == (2, 0, None)
+    assert (c["worker_status"], c["reason"], c["report_path"], c["artifacts"]) == (
+        "succeeded",
+        None,
+        None,
+        [],
+    )
+    assert (impl["plan_only"], impl["preflight"], impl["staging"]) == (
+        True,
+        "ready",
+        "deferred",
+    )
+    assert (impl["tasks_total"], impl["tasks_complete"], impl["stop_code"]) == (
+        2,
+        0,
+        None,
+    )
     assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
-    assert impl["plan_review"] == _REVIEW and impl["unresolved"] == [] and c["blocked_question"] is None
+    assert (
+        impl["plan_review"] == _REVIEW
+        and impl["unresolved"] == []
+        and c["blocked_question"] is None
+    )
     code, err, c = pf_run(wenv, capsys, "pf-none", ledger=False)
     assert code == 0, err
     impl = c["implement"]
-    assert c["worker_status"] == "succeeded" and impl["preflight"] == "ready-gate-not-checked"
+    assert (
+        c["worker_status"] == "succeeded"
+        and impl["preflight"] == "ready-gate-not-checked"
+    )
     assert impl["plan_review"] is None and c["report_path"] is None
     assert list(impl) == [*PF_KEYS, "preflight_note"]
     note = impl["preflight_note"]
-    assert "not permission to build" in note and "--plan-review" in note and "--waive-plan-review" in note
+    assert (
+        "not permission to build" in note
+        and "--plan-review" in note
+        and "--waive-plan-review" in note
+    )
     # nothing but the two report directories and their contracts: no ledger, ref or folder
     assert _tree(wenv.repo) - before == {
         ".dev/stories/1/pf-rep", ".dev/stories/1/pf-rep/return-contract.yaml",
@@ -2124,8 +2480,17 @@ def test_preflight_waived_is_partial_with_the_one_waiver_line(capsys, wenv):
     code, err, c = pf_run(wenv, capsys, "pf-w", ledger=False, command=_PF_WAIVE_CMD)
     assert code == 0, err
     impl = c["implement"]
-    assert c["worker_status"] == "partial" and c["reason"] is None and impl["preflight"] == "ready-gate-waived"
-    assert impl["plan_review"] == {"waived": True, "report": None, "spec12": None, "review": None}
+    assert (
+        c["worker_status"] == "partial"
+        and c["reason"] is None
+        and impl["preflight"] == "ready-gate-waived"
+    )
+    assert impl["plan_review"] == {
+        "waived": True,
+        "report": None,
+        "spec12": None,
+        "review": None,
+    }
     assert impl["unresolved"] == [ur.WAIVED_LINE] and "preflight_note" not in impl
     assert list(impl) == PF_KEYS and c["report_path"] is None
 
@@ -2137,15 +2502,25 @@ def test_preflight_reads_a_ledger_without_changing_it(capsys, wenv):
     code, err, c = pf_run(wenv, capsys, "pf-led")
     assert code == 0, err
     impl = c["implement"]
-    assert (c["worker_status"], impl["tasks_complete"], impl["preflight"]) == ("succeeded", 1, "ready-gate-not-checked")
+    assert (c["worker_status"], impl["tasks_complete"], impl["preflight"]) == (
+        "succeeded",
+        1,
+        "ready-gate-not-checked",
+    )
     assert (c["report_path"], c["artifacts"]) == (None, [])  # nothing is produced
     assert impl["ledger_path"] == str(wenv.led)  # the ledger it read
     assert wenv.led.read_bytes() == raw
-    assert _tree(wenv.repo) - before == {".dev/stories/1/pf-led", ".dev/stories/1/pf-led/return-contract.yaml"}
+    assert _tree(wenv.repo) - before == {
+        ".dev/stories/1/pf-led",
+        ".dev/stories/1/pf-led/return-contract.yaml",
+    }
 
 
 def test_preflight_ignores_executor_extras_for_a_ready_plan(capsys, wenv):
-    extra = ["--unresolved-json", str(wenv.json_file("u.json", ["something the executor invented"]))]
+    extra = [
+        "--unresolved-json",
+        str(wenv.json_file("u.json", ["something the executor invented"])),
+    ]
     code, err, c = pf_run(wenv, capsys, "pf-x", ledger=False, extra=extra)
     assert code == 0, err
     assert c["worker_status"] == "succeeded" and c["implement"]["unresolved"] == []
@@ -2163,7 +2538,13 @@ _SAME = [
     ("no-ac", "E-NO-AC", [], False, "failed"),
     ("no-tasks", "E-NO-TASKS", [], False, "failed"),
     ("skip-final", "E-ARCHIVE-BLOCKED", [], False, "failed"),
-    ("plan-changed-gate", "E-PLAN-NOT-REVIEWED", ["--reason", "plan-changed"], False, "failed"),
+    (
+        "plan-changed-gate",
+        "E-PLAN-NOT-REVIEWED",
+        ["--reason", "plan-changed"],
+        False,
+        "failed",
+    ),
     ("tampered", "E-PLAN-NOT-REVIEWED", ["--reason", "tampered"], False, "failed"),
     ("fail-1", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-1"], True, "blocked"),
     ("fail-3", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-3"], True, "blocked"),
@@ -2175,8 +2556,19 @@ _SAME = [
 @pytest.mark.parametrize("case", _SAME, ids=[c[0] for c in _SAME])
 def test_preflight_refusals_equal_the_real_runs(capsys, wenv, case):
     name, stop, extra, ask, status = case
-    real = pf_run(wenv, capsys, f"real-{name}", stop, plan_only=False, extra=extra, question=ask, ledger=False)
-    pre = pf_run(wenv, capsys, f"pre-{name}", stop, extra=extra, question=ask, ledger=False)
+    real = pf_run(
+        wenv,
+        capsys,
+        f"real-{name}",
+        stop,
+        plan_only=False,
+        extra=extra,
+        question=ask,
+        ledger=False,
+    )
+    pre = pf_run(
+        wenv, capsys, f"pre-{name}", stop, extra=extra, question=ask, ledger=False
+    )
     assert real[0] == pre[0] == 0, (real[1], pre[1])
     r, p = real[2], pre[2]
     assert p["worker_status"] == r["worker_status"] == status
@@ -2194,7 +2586,9 @@ def test_preflight_an_unusable_report_directory_is_the_check_dirs_refusal(capsys
     code, _, c = pf_run(wenv, capsys, "pf-1", ledger=False)
     assert code == 0 and c is not None
     code, out = check(capsys, wenv.repo, wenv.repo / ".dev/stories/1/pf-1")
-    assert code == 2 and "return-contract.yaml" in out  # the same refusal as for a real run
+    assert (
+        code == 2 and "return-contract.yaml" in out
+    )  # the same refusal as for a real run
     again = wenv.repo / ".dev/stories/1/pf-1/return-contract.yaml"
     raw = again.read_bytes()
     code, err, _ = pf_run(wenv, capsys, "pf-1", ledger=False)
@@ -2203,17 +2597,35 @@ def test_preflight_an_unusable_report_directory_is_the_check_dirs_refusal(capsys
 
 @pytest.mark.parametrize(
     "name, stop, status",
-    [("force", "E-NO-RULING", "blocked"), ("legacy", "E-LEGACY", "failed"), ("nosrc", "E-NO-SOURCE", "failed")],
+    [
+        ("force", "E-NO-RULING", "blocked"),
+        ("legacy", "E-LEGACY", "failed"),
+        ("nosrc", "E-NO-SOURCE", "failed"),
+    ],
 )
-def test_preflight_a_pre_plan_refusal_writes_the_real_runs_record(capsys, wenv, name, stop, status):
-    kw = dict(ledger=False, plan=False, total=None, mode=False, final=None, archive=None, question=False)
+def test_preflight_a_pre_plan_refusal_writes_the_real_runs_record(
+    capsys, wenv, name, stop, status
+):
+    kw = dict(
+        ledger=False,
+        plan=False,
+        total=None,
+        mode=False,
+        final=None,
+        archive=None,
+        question=False,
+    )
     real = pf_run(wenv, capsys, f"real-{name}", stop, plan_only=False, **kw)
     pre = pf_run(wenv, capsys, f"pre-{name}", stop, **kw)
     assert real[0] == pre[0] == 0, (real[1], pre[1])
     r, p = real[2], pre[2]
     assert p["worker_status"] == status
-    assert {k: v for k, v in p.items() if k != "implement"} == {k: v for k, v in r.items() if k != "implement"}
-    assert {k: v for k, v in p["implement"].items() if k not in ("plan_only", "preflight")} == r["implement"]
+    assert {k: v for k, v in p.items() if k != "implement"} == {
+        k: v for k, v in r.items() if k != "implement"
+    }
+    assert {
+        k: v for k, v in p["implement"].items() if k not in ("plan_only", "preflight")
+    } == r["implement"]
     assert list(p["implement"]) == PF_KEYS and list(r["implement"]) == UI07_KEYS
     assert (p["implement"]["plan_only"], p["implement"]["preflight"]) == (True, None)
     assert (p["implement"]["plan_path"], p["implement"]["tasks_total"]) == (None, 0)
@@ -2221,7 +2633,10 @@ def test_preflight_a_pre_plan_refusal_writes_the_real_runs_record(capsys, wenv,
 
 # rows P and H of the resume table, row B at k = 5 and a ladder that goes on (F5, MF-3)
 _ROW_P = [l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked")]
-_RETRY5 = [f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=5 step=review"]
+_RETRY5 = [
+    f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown",
+    "T2: retry n=5 step=review",
+]
 _BLOCKED2 = l_done(2, "missing", "blocked")
 _OP_REVIEW = "operator-review-not-run"
 _PF_BLOCKED = [
@@ -2245,11 +2660,24 @@ def test_preflight_blocked_kinds_need_a_question_and_name_the_task(capsys, wenv,
     code, err, c = pf_run(wenv, capsys, f"pf-{name}")
     assert code == 0, err
     impl = c["implement"]
-    assert (c["worker_status"], c["reason"], impl["stop_code"]) == ("blocked", "E-HALT-QA", "E-HALT-QA")
-    assert (impl["halt_reason"], impl["halted_task"], impl["preflight"]) == (halt, "T2", None)
+    assert (c["worker_status"], c["reason"], impl["stop_code"]) == (
+        "blocked",
+        "E-HALT-QA",
+        "E-HALT-QA",
+    )
+    assert (impl["halt_reason"], impl["halted_task"], impl["preflight"]) == (
+        halt,
+        "T2",
+        None,
+    )
     assert impl["plan_only"] is True and list(impl) == PF_KEYS
-    assert c["blocked_question"].startswith("Task T2") and c["blocked_question"].endswith("Next: fix | ruling | resume")
-    assert (c["report_path"], c["artifacts"]) == (None, []) and wenv.led.read_bytes() == raw
+    assert c["blocked_question"].startswith("Task T2") and c[
+        "blocked_question"
+    ].endswith("Next: fix | ruling | resume")
+    assert (c["report_path"], c["artifacts"]) == (
+        None,
+        [],
+    ) and wenv.led.read_bytes() == raw
     _, problems = _sweep_check(wenv.rd.parent / f"pf-{name}" / "return-contract.yaml")
     assert problems == ()
 
@@ -2262,8 +2690,13 @@ def test_preflight_a_blocked_line_after_a_retry_below_five_is_ready(capsys, wenv
     )  # fmt: skip
     code, err, c = pf_run(wenv, capsys, "pf-b", question=False)
     assert code == 0, err
-    assert c["worker_status"] == "succeeded" and c["implement"]["preflight"] == "ready-gate-not-checked"
-    assert c["implement"]["halt_reason"] is None and c["implement"]["halted_task"] is None
+    assert (
+        c["worker_status"] == "succeeded"
+        and c["implement"]["preflight"] == "ready-gate-not-checked"
+    )
+    assert (
+        c["implement"]["halt_reason"] is None and c["implement"]["halted_task"] is None
+    )
 
 
 _RULING = "T2: Ruling: accept the gap — AC1 only — low"
@@ -2284,11 +2717,16 @@ def test_preflight_cases_the_real_run_goes_on_with_are_ready(capsys, wenv, case)
     wenv.ledger(*case[1])
     code, err, c = pf_run(wenv, capsys, "pf-r", question=False)
     assert code == 0, err
-    assert c["worker_status"] == "succeeded" and c["implement"]["preflight"] == "ready-gate-not-checked"
+    assert (
+        c["worker_status"] == "succeeded"
+        and c["implement"]["preflight"] == "ready-gate-not-checked"
+    )
     assert c["implement"]["halt_reason"] is None and c["blocked_question"] is None
 
 
-def test_preflight_an_eligible_ruling_keeps_a_ready_result_not_operator_review(capsys, wenv):
+def test_preflight_an_eligible_ruling_keeps_a_ready_result_not_operator_review(
+    capsys, wenv
+):
     wenv.ledger(*_ROW_P)  # row P without a Ruling is the blocked result
     assert pf_run(wenv, capsys, "pf-no", question=False)[0] == 2
     wenv.ledger(*_ROW_P, _RULING)
@@ -2307,7 +2745,9 @@ def _managed(repo, tmp_path, *lines, source=False):
     return env, src
 
 
-def test_preflight_a_changed_plan_after_the_first_start_is_e_plan_changed(capsys, repo, tmp_path, monkeypatch):
+def test_preflight_a_changed_plan_after_the_first_start_is_e_plan_changed(
+    capsys, repo, tmp_path, monkeypatch
+):
     monkeypatch.chdir(tmp_path)
     env, _ = _managed(repo, tmp_path, l_start(1))
     env.plan.write_text("an edited plan\n", encoding="utf-8")
@@ -2315,31 +2755,49 @@ def test_preflight_a_changed_plan_after_the_first_start_is_e_plan_changed(capsys
     code, err, c = pf_run(env, capsys, "pf-ch", question=False)
     assert code == 0, err
     impl = c["implement"]
-    assert (c["worker_status"], c["reason"], impl["stop_code"]) == ("failed", "E-PLAN-CHANGED", "E-PLAN-CHANGED")
-    assert impl["preflight"] is None and impl["plan_only"] is True and env.led.read_bytes() == raw
+    assert (c["worker_status"], c["reason"], impl["stop_code"]) == (
+        "failed",
+        "E-PLAN-CHANGED",
+        "E-PLAN-CHANGED",
+    )
+    assert (
+        impl["preflight"] is None
+        and impl["plan_only"] is True
+        and env.led.read_bytes() == raw
+    )
     assert c["blocked_question"] is None and c["report_path"] is None
 
 
-def test_preflight_a_changed_source_after_the_first_start_is_e_plan_changed(capsys, repo, tmp_path, monkeypatch):
+def test_preflight_a_changed_source_after_the_first_start_is_e_plan_changed(
+    capsys, repo, tmp_path, monkeypatch
+):
     monkeypatch.chdir(tmp_path)
     env, src = _managed(repo, tmp_path, l_start(1), source=True)
     code, err, c = pf_run(env, capsys, "pf-same", question=False)
-    assert code == 0 and c["worker_status"] == "succeeded", err  # same hashes: nothing stops
+    assert code == 0 and c["worker_status"] == "succeeded", (
+        err
+    )  # same hashes: nothing stops
     src.write_text("a changed source\n", encoding="utf-8")
     code, err, c = pf_run(env, capsys, "pf-src", question=False)
-    assert code == 0 and c["reason"] == "E-PLAN-CHANGED" and c["worker_status"] == "failed", err
+    assert (
+        code == 0 and c["reason"] == "E-PLAN-CHANGED" and c["worker_status"] == "failed"
+    ), err
 
 
 def test_preflight_the_latest_pin_counts(capsys, repo, tmp_path, monkeypatch):
     monkeypatch.chdir(tmp_path)
     env = WEnv(repo, tmp_path, managed=True)
     env.plan.write_text("an edited plan\n", encoding="utf-8")
-    env.ledger(PLAN_LINE, pin_line(env.plan), l_start(1))  # re-pinned before the first start
+    env.ledger(
+        PLAN_LINE, pin_line(env.plan), l_start(1)
+    )  # re-pinned before the first start
     code, err, c = pf_run(env, capsys, "pf-lp", question=False)
     assert code == 0 and c["worker_status"] == "succeeded", err
 
 
-def test_preflight_a_differing_pin_before_the_first_start_stops_nothing(capsys, repo, tmp_path, monkeypatch):
+def test_preflight_a_differing_pin_before_the_first_start_stops_nothing(
+    capsys, repo, tmp_path, monkeypatch
+):
     monkeypatch.chdir(tmp_path)
     env = WEnv(repo, tmp_path, managed=True)
     env.ledger()  # header and the PLAN line of other hashes, no start line
@@ -2356,7 +2814,9 @@ def test_preflight_a_legacy_ledger_has_no_pin_to_break(capsys, wenv):
     assert code == 0 and c["worker_status"] == "succeeded", err
 
 
-def test_preflight_a_corrupt_ledger_is_e_ledger_corrupt_and_stays_unrepaired(capsys, wenv):
+def test_preflight_a_corrupt_ledger_is_e_ledger_corrupt_and_stays_unrepaired(
+    capsys, wenv
+):
     wenv.ledger(raw=ledger_text(l_start(1), l_done(1))[:-9])  # the last line is cut
     raw = wenv.led.read_bytes()
     code, err, c = pf_run(wenv, capsys, "pf-cor", question=False)
@@ -2366,24 +2826,42 @@ def test_preflight_a_corrupt_ledger_is_e_ledger_corrupt_and_stays_unrepaired(cap
     assert wenv.led.read_bytes() == raw
 
 
-def test_preflight_an_archived_plan_is_succeeded_whatever_the_old_ledger_says(capsys, repo, tmp_path, monkeypatch):
+def test_preflight_an_archived_plan_is_succeeded_whatever_the_old_ledger_says(
+    capsys, repo, tmp_path, monkeypatch
+):
     monkeypatch.chdir(tmp_path)
     env, _ = _managed(repo, tmp_path, *_TWO, l_final(), "ARCHIVE: start x")
-    env.plan.write_text("edited after the archive\n", encoding="utf-8")  # no E-PLAN-CHANGED
+    env.plan.write_text(
+        "edited after the archive\n", encoding="utf-8"
+    )  # no E-PLAN-CHANGED
     code, err, c = pf_run(env, capsys, "pf-arc", archive="already-archived", question=False,
                           review=_REVIEW)  # fmt: skip
     assert code == 0, err
     impl = c["implement"]
-    assert (c["worker_status"], impl["archive"], impl["preflight"]) == ("succeeded", "already-archived", "ready")
-    assert impl["tasks_total"] == 2 and impl["tasks_complete"] == 2 and c["report_path"] is None
+    assert (c["worker_status"], impl["archive"], impl["preflight"]) == (
+        "succeeded",
+        "already-archived",
+        "ready",
+    )
+    assert (
+        impl["tasks_total"] == 2
+        and impl["tasks_complete"] == 2
+        and c["report_path"] is None
+    )
     # the same ledger with a halt is still not asked about once the archive helper has answered
     env.ledger(pin_line(env.plan), *_HALTED)
-    code, err, c = pf_run(env, capsys, "pf-arc2", archive="already-archived", question=False)
+    code, err, c = pf_run(
+        env, capsys, "pf-arc2", archive="already-archived", question=False
+    )
     assert code == 0 and c["worker_status"] == "succeeded", err
 
 
-def test_preflight_a_waiver_with_a_report_json_is_refused_like_the_real_run(capsys, wenv):
-    code, err, c = pf_run(wenv, capsys, "pf-wr", ledger=False, command=_PF_WAIVE_CMD, review=_REVIEW)
+def test_preflight_a_waiver_with_a_report_json_is_refused_like_the_real_run(
+    capsys, wenv
+):
+    code, err, c = pf_run(
+        wenv, capsys, "pf-wr", ledger=False, command=_PF_WAIVE_CMD, review=_REVIEW
+    )
     assert code == 2 and "waive" in err and c is None
 
 
@@ -2392,7 +2870,10 @@ def test_preflight_a_waiver_conflict_is_failed_like_the_real_run(capsys, wenv):
     code, err, c = pf_run(wenv, capsys, "pf-wc", "E-PLAN-NOT-REVIEWED", ledger=False, command=cmd,
                           extra=["--reason", "waiver-conflict"], question=False)  # fmt: skip
     assert code == 0, err
-    assert (c["worker_status"], c["reason"]) == ("failed", "E-PLAN-NOT-REVIEWED reason=waiver-conflict")
+    assert (c["worker_status"], c["reason"]) == (
+        "failed",
+        "E-PLAN-NOT-REVIEWED reason=waiver-conflict",
+    )
     assert c["implement"]["preflight"] is None and c["implement"]["plan_only"] is True
 
 
@@ -2402,10 +2883,14 @@ def test_a_real_contract_has_no_preflight_key(capsys, wenv):
     assert list(wenv.contract()["implement"]) == UI07_KEYS  # MF-8
 
 
-def test_preflight_write_changes_no_ledger_ref_or_folder_in_a_repository(capsys, tmp_path, monkeypatch):
+def test_preflight_write_changes_no_ledger_ref_or_folder_in_a_repository(
+    capsys, tmp_path, monkeypatch
+):
     root = tmp_path / "real"
     (root / ".dev/stories/1").mkdir(parents=True)
-    subprocess.run(["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV})
+    subprocess.run(
+        ["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV}
+    )
     plan_file = root / ".dev/stories/1/plan.md"
     plan_file.write_text(_PLAN_TEXT, encoding="utf-8")
     monkeypatch.chdir(root)
@@ -2421,7 +2906,9 @@ def test_preflight_write_changes_no_ledger_ref_or_folder_in_a_repository(capsys,
     ]  # fmt: skip
     assert ur.main(argv) == 0, capsys.readouterr().err
     capsys.readouterr()
-    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "for-each-ref") == refs
+    assert (
+        _git(root, "rev-parse", "HEAD") == head and _git(root, "for-each-ref") == refs
+    )
     assert _git(root, "diff", "--cached", "--name-only") == ""
     assert set(_git(root, "status", "--porcelain", "-uall").splitlines()) - before == {
         "?? .dev/stories/1/impl-pf/return-contract.yaml"
@@ -2468,7 +2955,9 @@ def test_script_has_no_git_or_gh_call_and_no_write_verb_phrase():
 
 def test_script_docstring_lists_subcommands_and_the_run_form():
     doc = ast.get_docstring(ast.parse(_SCRIPT.read_text(encoding="utf-8")))
-    assert 'uv run --no-project python "<skill base>/scripts/unattended_report.py"' in doc
+    assert (
+        'uv run --no-project python "<skill base>/scripts/unattended_report.py"' in doc
+    )
     for name in ("parse", "check-dir", "gate", "write"):
         assert f"  {name} " in doc or f"  {name}\n" in doc
     assert "exit" in doc.lower()


diff --git aa/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index bd4f93faf..6aa21d1d7 100644
--- aa/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1251,7 +1251,12 @@ UNATTENDED_EXPECT: dict = {
         "nested": ["adversarial", "workflow", "impact"],
     },
     "implement": {
-        "flags": ["--report-dir", "--plan-review", "--plan-only", "--waive-plan-review"],
+        "flags": [
+            "--report-dir",
+            "--plan-review",
+            "--plan-only",
+            "--waive-plan-review",
+        ],
         "phrases": ["nested/impact-", "staging", "E-PLAN-NOT-REVIEWED"],
         "nested": ["impact"],
     },
@@ -1508,7 +1513,9 @@ _IMPLEMENT_ROW_TOKENS = (
 
 def _implement_row(text: str) -> str:
     rows = [ln for ln in text.splitlines() if ln.startswith(_IMPLEMENT_ROW_START)]
-    assert len(rows) == 1, f"expected one /sc:implement brief-table row, found {len(rows)}"
+    assert len(rows) == 1, (
+        f"expected one /sc:implement brief-table row, found {len(rows)}"
+    )
     return rows[0]
 
 
@@ -1518,8 +1525,10 @@ def _check_implement_row(text: str) -> None:
         assert re.search(rf"(?<![\w-]){re.escape(tok)}(?![\w-])", row), (
             f"the /sc:implement row lacks {tok}"
         )
-    assert row.index("--unattended") < row.index("--report-dir") < row.index(
-        "--plan-review "
+    assert (
+        row.index("--unattended")
+        < row.index("--report-dir")
+        < row.index("--plan-review ")
     ), "the /sc:implement row does not list the flags in order"
     assert "placed before the plan path (flags first)" in row
     assert "the waiver rule" in row
@@ -6331,8 +6340,14 @@ _IMPL_SCOPES = {
 
 IMPLEMENT_PINS = (
     # phase sentence and the owner's rule (OD-1)
-    ("slot", "- From P4, `/sc:implement` accepts `--unattended` too, under the same two-copy test."),
-    ("slot", "the owner's decision of 2026-11-23 on issue 733, confirmed on 2026-12-14"),
+    (
+        "slot",
+        "- From P4, `/sc:implement` accepts `--unattended` too, under the same two-copy test.",
+    ),
+    (
+        "slot",
+        "the owner's decision of 2026-11-23 on issue 733, confirmed on 2026-12-14",
+    ),
     (
         "slot",
         "a review-panel report with verdict PASS and no blocker replaces a person's plan approval, "
@@ -6346,7 +6361,10 @@ IMPLEMENT_PINS = (
         "An `/sc:implement` brief carries no `Plan approval:` line, because the panel verdict replaces it",
     ),
     ("slot", "The coordinator owns the review loop"),
-    ("slot", "after 3 reviews with open blocking findings takes the question to the owner"),
+    (
+        "slot",
+        "after 3 reviews with open blocking findings takes the question to the owner",
+    ),
     (
         "slot",
         "Every `/sc:implement` `blocked` outcome is reported to the coordinator and never asked, "
@@ -6364,7 +6382,10 @@ IMPLEMENT_PINS = (
         "No environment variable, plan field, ledger line, default, previous run or resume "
         "`Command:` line enables the waiver",
     ),
-    ("slot", "each run that waives passes the flag again, and a worker never adds it itself"),
+    (
+        "slot",
+        "each run that waives passes the flag again, and a worker never adds it itself",
+    ),
     ("slot", "A waived run that finishes every task ends `partial`, never `succeeded`"),
     (
         "slot",
@@ -6372,7 +6393,10 @@ IMPLEMENT_PINS = (
         "coordinator read `plan_review.waived: true` as not reviewed",
     ),
     # flag effect and counts
-    ("slot", "`/sc:implement` makes no commit, push or staging, and a stop is never asked"),
+    (
+        "slot",
+        "`/sc:implement` makes no commit, push or staging, and a stop is never asked",
+    ),
     ("slot", "for the 11 commands that are ready with brief constraints"),
     ("slot", "so it has 14 rows"),
     # freeze exemption (OD-4 item 6)
@@ -6381,7 +6405,10 @@ IMPLEMENT_PINS = (
         "`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the "
         "freeze, like `E-RESUME-NEEDED`",
     ),
-    ("freeze", "`E-NO-RULING` (a brief that passed `--force`) is not exempt and stays frozen"),
+    (
+        "freeze",
+        "`E-NO-RULING` (a brief that passed `--force`) is not exempt and stays frozen",
+    ),
     ("freeze", "an `E-NO-TASKS` record from an unreadable source is not exempt either"),
     (
         "freeze",
@@ -6408,14 +6435,23 @@ IMPLEMENT_PINS = (
         "freeze",
         "The worker session still records the Ruling lines before it invokes the command, as item 2 says",
     ),
-    ("freeze", "a resume that completes a task under a Ruling reports `partial`, never `succeeded`"),
-    ("freeze", "An `E-RESUME-NEEDED` re-run also uses a new report directory and the same flags"),
+    (
+        "freeze",
+        "a resume that completes a task under a Ruling reports `partial`, never `succeeded`",
+    ),
+    (
+        "freeze",
+        "An `E-RESUME-NEEDED` re-run also uses a new report directory and the same flags",
+    ),
     (
         "freeze",
         "The resume Command line never carries `--commit-tasks`, because the flag is refused under "
         "`--unattended` (WC-9)",
     ),
-    ("freeze", "in a new Task with a new report directory (WC-6), and only when the ledger shows no freeze"),
+    (
+        "freeze",
+        "in a new Task with a new report directory (WC-6), and only when the ledger shows no freeze",
+    ),
     # the new coordinator bullet for the three input codes (OD-4 item 6)
     (
         "result",
@@ -6449,7 +6485,9 @@ IMPLEMENT_ABSENT = (
 
 def _impl_region(text: str, scope: str) -> tuple:
     start_marker, end_marker = _IMPL_SCOPES[scope]
-    assert text.count(start_marker) == 1, f"{scope}: start marker not found exactly once"
+    assert text.count(start_marker) == 1, (
+        f"{scope}: start marker not found exactly once"
+    )
     start = text.index(start_marker)
     end = len(text) if end_marker is None else text.index(end_marker, start)
     return start, end
@@ -6472,7 +6510,9 @@ def _check_implement_not_never_as_worker(text: str) -> None:
     assert "/sc:implement" not in NEVER_AS_WORKER
     lines = [ln for ln in text.splitlines() if "**Never-as-worker list**" in ln]
     assert len(lines) == 1
-    assert "`/sc:implement`" not in lines[0], "/sc:implement is on the never-as-worker list"
+    assert "`/sc:implement`" not in lines[0], (
+        "/sc:implement is on the never-as-worker list"
+    )
 
 
 def _check_implement_worker(text: str) -> None:
@@ -6492,24 +6532,35 @@ def test_contract_states_the_implement_worker_rules():
 
 def test_the_implement_row_comes_with_the_listed_flags_first():
     row = _implement_row(_contract())
-    assert row.startswith("| `/sc:implement` | `--unattended --report-dir <dir> --plan-review ")
+    assert row.startswith(
+        "| `/sc:implement` | `--unattended --report-dir <dir> --plan-review "
+    )
     assert "plus `--plan-only` for a preflight Task" in row
-    assert "never `--ledger`, `--force`, or `--skip-final-review` on a managed plan" in row
-    assert "`--waive-plan-review` instead of `--plan-review` only under the waiver rule" in row
+    assert (
+        "never `--ledger`, `--force`, or `--skip-final-review` on a managed plan" in row
+    )
+    assert (
+        "`--waive-plan-review` instead of `--plan-review` only under the waiver rule"
+        in row
+    )
 
 
 def test_implement_is_not_on_the_never_as_worker_list():
     _check_implement_not_never_as_worker(_contract())
     text = _contract()
     line = next(ln for ln in text.splitlines() if "**Never-as-worker list**" in ln)
-    broken = text.replace(line, line.replace("`/sc:worktrees`", "`/sc:worktrees`, `/sc:implement`"))
+    broken = text.replace(
+        line, line.replace("`/sc:worktrees`", "`/sc:worktrees`, `/sc:implement`")
+    )
     assert broken != text
     with pytest.raises(AssertionError):
         _check_implement_not_never_as_worker(broken)
 
 
 @pytest.mark.parametrize(
-    ("scope", "phrase"), IMPLEMENT_PINS, ids=[f"{s}:{p[:48]}" for s, p in IMPLEMENT_PINS]
+    ("scope", "phrase"),
+    IMPLEMENT_PINS,
+    ids=[f"{s}:{p[:48]}" for s, p in IMPLEMENT_PINS],
 )
 def test_implement_check_fails_when_a_phrase_is_removed(scope, phrase):
     text = _contract()
@@ -6543,7 +6594,9 @@ def test_implement_row_check_fails_when_the_row_is_missing_or_has_plan_approval(
     with pytest.raises(AssertionError):
         _check_implement_row(text.replace(row + "\n", ""))
     with pytest.raises(AssertionError):
-        _check_implement_row(text.replace(row, row[:-2] + "; the brief has a `Plan approval:` line |"))
+        _check_implement_row(
+            text.replace(row, row[:-2] + "; the brief has a `Plan approval:` line |")
+        )
     with pytest.raises(AssertionError):
         _check_p2_brief(text.replace(row + "\n", ""))
 
@@ -6551,7 +6604,9 @@ def test_implement_row_check_fails_when_the_row_is_missing_or_has_plan_approval(
 def test_implement_row_check_fails_when_the_flags_come_out_of_order():
     text = _contract()
     row = _implement_row(text)
-    swapped = row.replace("--unattended --report-dir <dir>", "--report-dir <dir> --unattended")
+    swapped = row.replace(
+        "--unattended --report-dir <dir>", "--report-dir <dir> --unattended"
+    )
     assert swapped != row
     with pytest.raises(AssertionError):
         _check_implement_row(text.replace(row, swapped))
@@ -6562,9 +6617,13 @@ def test_the_stated_row_count_equals_the_table():
     assert len(_implement_table_rows(text)) == 14
     _check_implement_row_count(text)
     with pytest.raises(AssertionError):
-        _check_implement_row_count(text.replace("so it has 14 rows", "so it has 13 rows"))
+        _check_implement_row_count(
+            text.replace("so it has 14 rows", "so it has 13 rows")
+        )
     with pytest.raises(AssertionError):
-        _check_implement_row_count(text.replace("so it has 14 rows", "so it has some rows"))
+        _check_implement_row_count(
+            text.replace("so it has 14 rows", "so it has some rows")
+        )
 
 
 def test_the_implement_text_names_no_checkout_path_and_no_orca_command():


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: Evidence logs, relative to the repository root, all under .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-172718/artifacts/: t12-pytest-rerun.log (the exact AC command uv run pytest tests/skills tests/commands tests/core tests/cli -q after the fix: 9456 passed, rc=0, summary at line 433 and rc at line 434), t12-verify-sync-rerun.log, t12-lint-rerun.log, t12-mirror-rerun.log (the three mirror checks: no diff output, rc=0), t12-sync-dev-rerun.log; the first run's logs t12-*.log without 'rerun' are the earlier failing evidence. The orchestrator's git state: nothing staged, no path under .claude/ in git status, modified files only under src/, plugins/, tests/ and docs/user-guide/orchestrator-mode.md.

Delta diff from the previous reviewed tree (empty on the first review): The fix pass changed no repository logic. It (1) installed the pinned dev dependency ruff==0.15.20 from pyproject.toml into the project venv with uv pip install (environment only), (2) ran ruff format with that version over the four new or edited Python files, which only reflowed code (the Diff slot shows these format changes against the Q0 snapshot), (3) replaced one multi-line lambda in tests/skills/test_implement_unattended_report.py by an equivalent def (a format side effect had made ruff E731 fire), (4) re-copied the script to its plugin copy, re-ran make sync-dev, and re-ran make verify-sync, make lint, the three mirror checks and the exact command uv run pytest tests/skills tests/commands tests/core tests/cli -q.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T12.AC2 at=.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-172718/artifacts/t12-pytest.log:449 anchor="`uv run pytest tests/skills tests/commands tests/core tests/cli -q` passes" chk=y,n,n,n family=full-suite-not-green fix=install the dev extra ruff into the project venv (pyproject.toml lists ruff==0.15.20) and rerun the exact AC command, logging rc=0; otherwise the owner accepts the environment-only failure explicitly covers="uv run pytest tests/skills tests/commands tests/core tests/cli -q passes" first=start origin=new: the full run as written ended 2 failed, 9454 passed with rc=1; both failures are tests/cli/eval/test_claude_process_adapter.py tests that run sys.executable -m ruff and the venv has no ruff module; the cause is the environment, not the diff.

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
