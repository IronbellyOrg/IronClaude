3d5d87cdbba6621d041e2fdd7a27fc7761528f12
Review one task for spec compliance.

Task brief: ## Task 5: Add the plan-only preflight to parse and write

Depends on: Task 4

Extend `unattended_report.py`, its test file and the plugin copy. Requirements UI-36 and UI-37 (helper side). `parse` already reports `plan_only`; here `parse` makes `--plan-review` optional when `--plan-only` is present (still refusing `--plan-only` without `--unattended`), accepts `--waive-plan-review` together with `--plan-only` (OD-3), and `write --plan-only` produces the preflight contract.

`write --plan-only` writes only the contract: no ledger (not even the header), no `start` line, no ref, no `codegraph.md`, no product file and no `.dev/implement/` folder; the helper creates nothing but `<report-dir>/return-contract.yaml` and the report directory itself. The preflight reads an existing ledger of the plan read-only and returns the status and reason that a real run would give for: the resume rows that start an operator review, stated as `refs/ledger.md` gives them (MF-3): row P, the first non-complete task's latest verdict is `blocked` and the task has no `retry` and no `halt` record; row H, a `halt` record exists; either row with no eligible Ruling (`refs/retry.md`, Ruling eligibility rule) gives blocked with `halt_reason: operator-review-not-run`, while a `blocked` line after a `retry` record is row B of the resume table in `refs/ledger.md`, which is not `operator-review-not-run`: at k = 5 (the n of the latest `retry`) the real run appends the halt and stops, so the preflight returns `blocked` with `halt_reason: ladder-end` and `stop_code: E-HALT-QA`, and below k = 5 the real run continues the ladder, so the preflight runs as today (ready) (F5); `E-PLAN-CHANGED` as the PLAN pin rule of `refs/managed-workspace.md` gives it (MF-3): a differing plan or `source_sha256` hash before the first `start` line is re-pinned and stops nothing, and only a differing hash after the first `start` line gives `E-PLAN-CHANGED`; `E-LEDGER-CORRUPT` and a plan that is already archived (`already-archived`, succeeded). Every refusal keeps the status and reason the real run would give (the Task 2 and Task 4 mappings). Each preflight `blocked` result (rows P and H with `operator-review-not-run`, and `ladder-end`) needs a question file (N3): the executor writes it into its private `mktemp -d` directory (task id, the unmet criterion or the reason, a proposed next step, ending `Next: fix | ruling | resume` or the ineligible-reason variants) and passes `--question-file`; the `write --plan-only` call without one is refused (exit 2, nothing written). When every check passed it writes `worker_status: succeeded` (`partial` for `ready-gate-waived`, because a waived run is never `succeeded`), `implement.plan_only: true`, `implement.preflight: ready` (gate evaluated and passed), `ready-gate-not-checked` (neither `--plan-review` nor `--waive-plan-review` given) or `ready-gate-waived` (the waiver flag given; the gate ran with the waiver, `plan_review` is the waived mapping and the one waiver `unresolved` line of Task 4 is written; OD-3, confirmed; C-1), `plan_sha256`, `tasks_total` and `report_path: null`; `ready-gate-not-checked` is documented in the contract, in the key `implement.preflight_note`, as not permission to build (a real run still needs a passing `--plan-review`, or the waiver of OD-3). A preflight contract has three keys beyond the UI-07 set (MF-8): `implement.plan_only`, `implement.preflight` and, for `ready-gate-not-checked` only, `implement.preflight_note`.

Acceptance criteria:
T5.AC1: A test on a fixture repository runs `write --plan-only` for a good plan with and without a report and asserts the exact fields above, `report_path: null`, and that the directory tree afterwards differs from before only by `return-contract.yaml` and the report directory (no `.dev/implement/`, no ledger, no ref).
T5.AC2: Tests show a plan whose task lacks acceptance criteria, an unusable report directory and a failing panel report each return the same `worker_status` and `reason` as the real run, a plan with a halted ledger (row H) or a task whose latest verdict is `blocked` with no `retry` and no `halt` record (row P) returns blocked with `operator-review-not-run`, a plan whose pinned hash differs after the first `start` line returns `E-PLAN-CHANGED`, and `--plan-only` without `--unattended` is refused by `parse`.
T5.AC3: (MF-3) Two fixtures: a `blocked` line after a `retry` record (retry 3 or 4, no `halt`), and a header-only ledger whose pinned hash differs from the plan; neither returns blocked or `E-PLAN-CHANGED`. The fixture with an eligible `Ruling:` line keeps its result and does not return `operator-review-not-run`. (F5) A third fixture, a `blocked` line after a `retry n=5` record, returns `blocked` with `halt_reason: ladder-end` and `stop_code: E-HALT-QA`; the retry 3 or 4 fixture still returns ready.
T5.AC4: (OD-4, OD-3) `write --plan-only` with a pre-plan refusal (for example `--force`) writes the same record as the real run would, and `--plan-only` with `--waive-plan-review` and a readable plan gives `ready-gate-waived` with status `partial`.
T5.AC5: (N3) One test per blocked kind (row P, row H, `ladder-end`): `write --plan-only` without `--question-file` is refused and writes nothing; with one it writes the blocked preflight contract.
T5.AC6: A test proves `ready-gate-not-checked` output carries `implement.preflight_note` (MF-8) stating a real run still needs a passing `--plan-review` or the coordinator's waiver (OD-3).
T5.AC7: The plugin copy of the script is byte-identical to the source script.

## Phase 2: Command section and protocol reference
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
Start sha: 3d5d87cdbba6621d041e2fdd7a27fc7761528f12
Diff against the start snapshot: diff --git aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index 3b6d27992..c981715eb 100644
--- aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -29,12 +29,16 @@ Subcommands (stdout and exit codes):
   write --report-dir <d> --stop <code|none> --command <line> [--root <d>] [--ledger <f>]
         [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
         [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
-        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]
+        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>] [--plan-only]
       Read the ledger, derive the facts and the worker status from it (the closed STOP
       mapping, ``stop_status``), and write ``<report-dir>/return-contract.yaml`` once,
       atomically. A blocked result needs ``--question-file``: the contract question is
       the ledger-derived task lead, that text as data, and the ``Next:`` ending the
-      helper decides. The waiver is read from ``--command`` too. Prints one JSON object
+      helper decides. The waiver is read from ``--command`` too. ``--plan-only`` writes
+      the preflight contract: with ``--stop none`` the ledger is read-only checked as a
+      real run would meet it (``preflight_stop``), ``report_path`` is null, ``artifacts``
+      is empty and ``implement`` gains ``plan_only``, ``preflight`` and, for
+      ``ready-gate-not-checked``, ``preflight_note``. Prints one JSON object
       (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
       and exits 0, or prints the refusal on stderr, writes nothing and exits 2.
 
@@ -594,6 +598,84 @@ def ledger_facts(records) -> dict:
 
 NO_FACTS = ledger_facts([])  # the facts of no ledger, and of a corrupt one
 
+TASK_KINDS = ("start", "verdict", "ruling", "retry", "halt")
+PREFLIGHT_NOTE = (
+    "ready-gate-not-checked is not permission to build: a real run still needs a passing "
+    "--plan-review, or the coordinator's --waive-plan-review"
+)
+
+
+def task_records(records, tid):
+    """The task's records after its latest start line (the definitions of the per-task
+    resume table in refs/ledger.md)."""
+    mine = [(k, m) for k, m in records if k in TASK_KINDS and m.group(1) == tid]
+    cut = max((i for i, (k, _) in enumerate(mine) if k == "start"), default=-1)
+    return mine[cut + 1 :]
+
+
+def _verdict(rec, status=None) -> bool:
+    return rec[0] == "verdict" and (status is None or rec[1].group(2) == status)
+
+
+def eligible_rulings(rs) -> list[int]:
+    """Indexes in ``rs`` of the Ruling lines that are eligible (refs/retry.md, Ruling
+    eligibility rule): (a) a halt follows the latest blocked line, the Ruling follows that
+    halt, and no verdict lies between them; or (b) the task has no retry and no halt, the
+    Ruling follows its latest blocked line, and no verdict lies between them."""
+    blocked = [i for i, r in enumerate(rs) if _verdict(r, "blocked")]
+    if not blocked:
+        return []
+    last = blocked[-1]
+    halts = [i for i, r in enumerate(rs) if r[0] == "halt"]
+    plain = not halts and not any(r[0] == "retry" for r in rs)
+    out = []
+    for i, r in enumerate(rs):
+        if r[0] != "ruling":
+            continue
+        anchors = [last] if plain else [h for h in halts if h > last]
+        if any(a < i and not any(_verdict(x) for x in rs[a + 1 : i]) for a in anchors):
+            out.append(i)
+    return out
+
+
+def preflight_stop(plan, mode, archive, records, facts):
+    """What a real run would stop on, found from the ledger alone and read-only, for a
+    plan-only run whose executor saw no refusal: (stop, reason, halt_reason, task).
+    ``stop`` is ``none`` when the run would go on. Order of the real run: the PLAN pin
+    rule (refs/managed-workspace.md), then the first non-complete task through the
+    per-task resume table (refs/ledger.md): row R, rows P and H, row B."""
+    go = ("none", None, None, None)
+    if mode == "managed" and archive == "already-archived":
+        return go  # the archive helper answers already-archived and no task runs
+    pins = [m for k, m in records if k == "plan"]
+    if mode == "managed" and pins and any(k == "start" for k, _ in records):
+        # Before the first start line a differing hash is re-pinned and stops nothing.
+        now, source = plan_sha256(plan), Path(plan).parent / "source.md"
+        pinned_plan, pinned_source = pins[-1].group(1), pins[-1].group(2)
+        if now is not None and (
+            pinned_plan != now
+            or (source.is_file() and pinned_source != plan_sha256(source))
+        ):
+            return ("E-PLAN-CHANGED", None, None, None)
+    tid = facts["first_open"]
+    if tid is None:
+        return go
+    rs = task_records(records, tid)
+    good = eligible_rulings(rs)
+    if any(not any(_verdict(x, "complete") for x in rs[i + 1 :]) for i in good):
+        return go  # row R: the eligible Ruling is turned into the complete line
+    has_halt = any(r[0] == "halt" for r in rs)
+    has_retry = any(r[0] == "retry" for r in rs)
+    verdicts = [r for r in rs if _verdict(r)]
+    if has_halt or (verdicts and _verdict(verdicts[-1], "blocked") and not has_retry):
+        return ("E-HALT-QA", None, "operator-review-not-run", tid)  # rows H and P
+    live = [r for i, r in enumerate(rs) if r[0] != "ruling" or i in good]
+    if has_retry and live and _verdict(live[-1], "blocked"):  # row B
+        n = int([m for k, m in rs if k == "retry"][-1].group(2))
+        if n == 5:
+            return ("E-HALT-QA", None, "ladder-end", tid)
+    return go
+
 
 def stop_status(stop, reason, final_review):
     """failed or blocked for a stop code, None for a code the helper does not know.
@@ -826,19 +908,32 @@ def build_contract(a) -> dict:
         if flag and review is None:
             review = dict(WAIVED_REVIEW)
 
+    if a.plan_only and stop == "none" and (
+        a.final_review != "n/a" or a.archive not in ("n/a", "already-archived")
+    ):
+        raise Refuse("a plan-only run has no final review and no archive: pass n/a for both")
+
     ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
-    facts, corrupt = NO_FACTS, False
+    facts, records, corrupt = NO_FACTS, [], False
     if ledger is not None:
         try:
-            facts = ledger_facts(read_ledger(ledger))
+            records = read_ledger(ledger)
+            facts = ledger_facts(records)
         except LedgerCorrupt:
             corrupt = True
     if corrupt:  # the ledger is the proof, so it overrides what the executor passed
         stop, reason = "E-LEDGER-CORRUPT", None
     total = 0 if preplan else a.tasks_total
     done = len(facts["complete"])
+    pre_halt = pre_task = None  # what a preflight found in the ledger
+    if a.plan_only and stop == "none":
+        stop, reason, pre_halt, pre_task = preflight_stop(
+            a.plan, a.mode, a.archive, records, facts
+        )
     if stop == "none":
-        if total > 0 and done == total:
+        if a.plan_only:
+            status = "succeeded"  # nothing runs: the checks all passed
+        elif total > 0 and done == total:
             check_finished(a, total, facts)
             status = "succeeded"
         elif facts["halted"] is not None:
@@ -855,9 +950,12 @@ def build_contract(a) -> dict:
             raise Refuse(f"unknown stop code {stop}")
     waived = bool(review and review.get("waived"))
     if status == "succeeded":
-        derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
-        derived += ["final review found issues"] if a.final_review == "issues" else []
-        derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
+        if a.plan_only:  # nothing ran: only the waiver is left to say
+            derived, unresolved = [], []
+        else:
+            derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
+            derived += ["final review found issues"] if a.final_review == "issues" else []
+            derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
         derived += [WAIVED_LINE] if waived else []
         unresolved = derived + [u for u in unresolved if u not in derived]  # one line per cause
         status = "partial" if unresolved else "succeeded"
@@ -867,6 +965,10 @@ def build_contract(a) -> dict:
         halt_reason = facts["halt_reason"]
     if halt_reason == "operator-review-not-run":
         halted = facts["first_open"]
+    if pre_task is not None:  # the preflight named the task and the reason itself
+        halted, halt_reason = pre_task, pre_halt
+    elif a.plan_only and status in ("succeeded", "partial"):
+        halted = None  # a ready preflight halted nothing, whatever an old ledger line says
     question = None
     if status == "blocked":
         if preplan and stop == "E-NO-RULING":  # --force: no ledger, no question file; fixed text
@@ -877,12 +979,12 @@ def build_contract(a) -> dict:
             )
         else:
             raise Refuse("a blocked result needs a non-empty --question-file")
-    return {
+    contract = {
         "worker_contract_version": "1",
         "worker_status": status,
         "command": a.command,
-        "report_path": None if preplan else ledger,
-        "artifacts": [] if preplan else collect_artifacts(
+        "report_path": None if preplan or a.plan_only else ledger,
+        "artifacts": [] if preplan or a.plan_only else collect_artifacts(
             a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
         ),
         "blocked_question": question,
@@ -907,6 +1009,20 @@ def build_contract(a) -> dict:
             "staging": "deferred",
         },
     }
+    if a.plan_only:  # the three keys a preflight adds to the UI-07 set
+        if status in ("succeeded", "partial"):
+            how = (
+                "ready-gate-waived" if waived
+                else "ready" if review is not None
+                else "ready-gate-not-checked"
+            )  # fmt: skip
+        else:
+            how = None  # a refusal: status and reason are the real run's, nothing is ready
+        contract["implement"]["plan_only"] = True
+        contract["implement"]["preflight"] = how
+        if how == "ready-gate-not-checked":
+            contract["implement"]["preflight_note"] = PREFLIGHT_NOTE
+    return contract
 
 
 def plan_sha256(plan):
@@ -1030,6 +1146,7 @@ def build_parser() -> argparse.ArgumentParser:
     w.add_argument("--mode", choices=MODES)
     w.add_argument("--final-review", choices=FINAL_VALUES)
     w.add_argument("--archive", choices=ARCHIVE_VALUES)
+    w.add_argument("--plan-only", action="store_true", help="write the preflight contract")
     w.add_argument("--reason")
     w.add_argument("--halt-reason")
     for name in ("question", "followups", "unresolved", "plan-review", "exclude"):

diff --git aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index 3b6d27992..c981715eb 100644
--- aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -29,12 +29,16 @@ Subcommands (stdout and exit codes):
   write --report-dir <d> --stop <code|none> --command <line> [--root <d>] [--ledger <f>]
         [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
         [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
-        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]
+        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>] [--plan-only]
       Read the ledger, derive the facts and the worker status from it (the closed STOP
       mapping, ``stop_status``), and write ``<report-dir>/return-contract.yaml`` once,
       atomically. A blocked result needs ``--question-file``: the contract question is
       the ledger-derived task lead, that text as data, and the ``Next:`` ending the
-      helper decides. The waiver is read from ``--command`` too. Prints one JSON object
+      helper decides. The waiver is read from ``--command`` too. ``--plan-only`` writes
+      the preflight contract: with ``--stop none`` the ledger is read-only checked as a
+      real run would meet it (``preflight_stop``), ``report_path`` is null, ``artifacts``
+      is empty and ``implement`` gains ``plan_only``, ``preflight`` and, for
+      ``ready-gate-not-checked``, ``preflight_note``. Prints one JSON object
       (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
       and exits 0, or prints the refusal on stderr, writes nothing and exits 2.
 
@@ -594,6 +598,84 @@ def ledger_facts(records) -> dict:
 
 NO_FACTS = ledger_facts([])  # the facts of no ledger, and of a corrupt one
 
+TASK_KINDS = ("start", "verdict", "ruling", "retry", "halt")
+PREFLIGHT_NOTE = (
+    "ready-gate-not-checked is not permission to build: a real run still needs a passing "
+    "--plan-review, or the coordinator's --waive-plan-review"
+)
+
+
+def task_records(records, tid):
+    """The task's records after its latest start line (the definitions of the per-task
+    resume table in refs/ledger.md)."""
+    mine = [(k, m) for k, m in records if k in TASK_KINDS and m.group(1) == tid]
+    cut = max((i for i, (k, _) in enumerate(mine) if k == "start"), default=-1)
+    return mine[cut + 1 :]
+
+
+def _verdict(rec, status=None) -> bool:
+    return rec[0] == "verdict" and (status is None or rec[1].group(2) == status)
+
+
+def eligible_rulings(rs) -> list[int]:
+    """Indexes in ``rs`` of the Ruling lines that are eligible (refs/retry.md, Ruling
+    eligibility rule): (a) a halt follows the latest blocked line, the Ruling follows that
+    halt, and no verdict lies between them; or (b) the task has no retry and no halt, the
+    Ruling follows its latest blocked line, and no verdict lies between them."""
+    blocked = [i for i, r in enumerate(rs) if _verdict(r, "blocked")]
+    if not blocked:
+        return []
+    last = blocked[-1]
+    halts = [i for i, r in enumerate(rs) if r[0] == "halt"]
+    plain = not halts and not any(r[0] == "retry" for r in rs)
+    out = []
+    for i, r in enumerate(rs):
+        if r[0] != "ruling":
+            continue
+        anchors = [last] if plain else [h for h in halts if h > last]
+        if any(a < i and not any(_verdict(x) for x in rs[a + 1 : i]) for a in anchors):
+            out.append(i)
+    return out
+
+
+def preflight_stop(plan, mode, archive, records, facts):
+    """What a real run would stop on, found from the ledger alone and read-only, for a
+    plan-only run whose executor saw no refusal: (stop, reason, halt_reason, task).
+    ``stop`` is ``none`` when the run would go on. Order of the real run: the PLAN pin
+    rule (refs/managed-workspace.md), then the first non-complete task through the
+    per-task resume table (refs/ledger.md): row R, rows P and H, row B."""
+    go = ("none", None, None, None)
+    if mode == "managed" and archive == "already-archived":
+        return go  # the archive helper answers already-archived and no task runs
+    pins = [m for k, m in records if k == "plan"]
+    if mode == "managed" and pins and any(k == "start" for k, _ in records):
+        # Before the first start line a differing hash is re-pinned and stops nothing.
+        now, source = plan_sha256(plan), Path(plan).parent / "source.md"
+        pinned_plan, pinned_source = pins[-1].group(1), pins[-1].group(2)
+        if now is not None and (
+            pinned_plan != now
+            or (source.is_file() and pinned_source != plan_sha256(source))
+        ):
+            return ("E-PLAN-CHANGED", None, None, None)
+    tid = facts["first_open"]
+    if tid is None:
+        return go
+    rs = task_records(records, tid)
+    good = eligible_rulings(rs)
+    if any(not any(_verdict(x, "complete") for x in rs[i + 1 :]) for i in good):
+        return go  # row R: the eligible Ruling is turned into the complete line
+    has_halt = any(r[0] == "halt" for r in rs)
+    has_retry = any(r[0] == "retry" for r in rs)
+    verdicts = [r for r in rs if _verdict(r)]
+    if has_halt or (verdicts and _verdict(verdicts[-1], "blocked") and not has_retry):
+        return ("E-HALT-QA", None, "operator-review-not-run", tid)  # rows H and P
+    live = [r for i, r in enumerate(rs) if r[0] != "ruling" or i in good]
+    if has_retry and live and _verdict(live[-1], "blocked"):  # row B
+        n = int([m for k, m in rs if k == "retry"][-1].group(2))
+        if n == 5:
+            return ("E-HALT-QA", None, "ladder-end", tid)
+    return go
+
 
 def stop_status(stop, reason, final_review):
     """failed or blocked for a stop code, None for a code the helper does not know.
@@ -826,19 +908,32 @@ def build_contract(a) -> dict:
         if flag and review is None:
             review = dict(WAIVED_REVIEW)
 
+    if a.plan_only and stop == "none" and (
+        a.final_review != "n/a" or a.archive not in ("n/a", "already-archived")
+    ):
+        raise Refuse("a plan-only run has no final review and no archive: pass n/a for both")
+
     ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
-    facts, corrupt = NO_FACTS, False
+    facts, records, corrupt = NO_FACTS, [], False
     if ledger is not None:
         try:
-            facts = ledger_facts(read_ledger(ledger))
+            records = read_ledger(ledger)
+            facts = ledger_facts(records)
         except LedgerCorrupt:
             corrupt = True
     if corrupt:  # the ledger is the proof, so it overrides what the executor passed
         stop, reason = "E-LEDGER-CORRUPT", None
     total = 0 if preplan else a.tasks_total
     done = len(facts["complete"])
+    pre_halt = pre_task = None  # what a preflight found in the ledger
+    if a.plan_only and stop == "none":
+        stop, reason, pre_halt, pre_task = preflight_stop(
+            a.plan, a.mode, a.archive, records, facts
+        )
     if stop == "none":
-        if total > 0 and done == total:
+        if a.plan_only:
+            status = "succeeded"  # nothing runs: the checks all passed
+        elif total > 0 and done == total:
             check_finished(a, total, facts)
             status = "succeeded"
         elif facts["halted"] is not None:
@@ -855,9 +950,12 @@ def build_contract(a) -> dict:
             raise Refuse(f"unknown stop code {stop}")
     waived = bool(review and review.get("waived"))
     if status == "succeeded":
-        derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
-        derived += ["final review found issues"] if a.final_review == "issues" else []
-        derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
+        if a.plan_only:  # nothing ran: only the waiver is left to say
+            derived, unresolved = [], []
+        else:
+            derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
+            derived += ["final review found issues"] if a.final_review == "issues" else []
+            derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
         derived += [WAIVED_LINE] if waived else []
         unresolved = derived + [u for u in unresolved if u not in derived]  # one line per cause
         status = "partial" if unresolved else "succeeded"
@@ -867,6 +965,10 @@ def build_contract(a) -> dict:
         halt_reason = facts["halt_reason"]
     if halt_reason == "operator-review-not-run":
         halted = facts["first_open"]
+    if pre_task is not None:  # the preflight named the task and the reason itself
+        halted, halt_reason = pre_task, pre_halt
+    elif a.plan_only and status in ("succeeded", "partial"):
+        halted = None  # a ready preflight halted nothing, whatever an old ledger line says
     question = None
     if status == "blocked":
         if preplan and stop == "E-NO-RULING":  # --force: no ledger, no question file; fixed text
@@ -877,12 +979,12 @@ def build_contract(a) -> dict:
             )
         else:
             raise Refuse("a blocked result needs a non-empty --question-file")
-    return {
+    contract = {
         "worker_contract_version": "1",
         "worker_status": status,
         "command": a.command,
-        "report_path": None if preplan else ledger,
-        "artifacts": [] if preplan else collect_artifacts(
+        "report_path": None if preplan or a.plan_only else ledger,
+        "artifacts": [] if preplan or a.plan_only else collect_artifacts(
             a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
         ),
         "blocked_question": question,
@@ -907,6 +1009,20 @@ def build_contract(a) -> dict:
             "staging": "deferred",
         },
     }
+    if a.plan_only:  # the three keys a preflight adds to the UI-07 set
+        if status in ("succeeded", "partial"):
+            how = (
+                "ready-gate-waived" if waived
+                else "ready" if review is not None
+                else "ready-gate-not-checked"
+            )  # fmt: skip
+        else:
+            how = None  # a refusal: status and reason are the real run's, nothing is ready
+        contract["implement"]["plan_only"] = True
+        contract["implement"]["preflight"] = how
+        if how == "ready-gate-not-checked":
+            contract["implement"]["preflight_note"] = PREFLIGHT_NOTE
+    return contract
 
 
 def plan_sha256(plan):
@@ -1030,6 +1146,7 @@ def build_parser() -> argparse.ArgumentParser:
     w.add_argument("--mode", choices=MODES)
     w.add_argument("--final-review", choices=FINAL_VALUES)
     w.add_argument("--archive", choices=ARCHIVE_VALUES)
+    w.add_argument("--plan-only", action="store_true", help="write the preflight contract")
     w.add_argument("--reason")
     w.add_argument("--halt-reason")
     for name in ("question", "followups", "unresolved", "plan-review", "exclude"):

diff --git aa/tests/skills/test_implement_unattended_report.py b/tests/skills/test_implement_unattended_report.py
index 48d61d17c..73ba17994 100644
--- aa/tests/skills/test_implement_unattended_report.py
+++ b/tests/skills/test_implement_unattended_report.py
@@ -2035,6 +2035,400 @@ def test_write_refuses_a_ledger_without_a_plan_for_every_pre_plan_stop(capsys, w
     assert ur.main(argv) == 2 and not wenv.rd.exists()
 
 
+# --- Task 5: the plan-only preflight -----------------------------------------------
+PF_KEYS = [*UI07_KEYS, "plan_only", "preflight"]
+_REVIEW = {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "a" * 12, "check_exit": 0,
+           "waived": False}  # fmt: skip
+_PF_WAIVE_CMD = "/sc:implement --unattended --plan-only --waive-plan-review --report-dir r plan.md"
+_PF_CMD = "/sc:implement --unattended --plan-only --report-dir r plan.md"
+
+
+def pf_run(env, capsys, name, stop="none", *, review=None, question=True, plan_only=True,
+           command=_PF_CMD, extra=(), **kw):  # fmt: skip
+    """Run ``write`` (plan-only by default) into ``.dev/stories/1/<name>``; return the
+    exit code, the error text and the contract (None when nothing was written)."""
+    argv = env.argv(stop, command=command, extra=list(extra), **kw)
+    rd = env.repo / ".dev/stories/1" / name
+    argv[argv.index("--report-dir") + 1] = str(rd)
+    if plan_only:
+        argv.append("--plan-only")
+    if review is not None:
+        argv += ["--plan-review-json", str(env.json_file(f"{name}-review.json", review))]
+    if question:
+        argv += ["--question-file", str(env.text_file(f"{name}-q.txt", "Say what is needed.\n"))]
+    code = ur.main(argv)
+    err = capsys.readouterr().err
+    out = rd / "return-contract.yaml"
+    return code, err, (yaml.safe_load(out.read_text(encoding="utf-8")) if out.is_file() else None)
+
+
+def pin_line(plan: Path, source: Path | None = None) -> str:
+    src = hashlib.sha256(source.read_bytes()).hexdigest() if source else "c" * 64
+    return f"PLAN: sha256={hashlib.sha256(plan.read_bytes()).hexdigest()} source_sha256={src}"
+
+
+def test_parse_plan_only_needs_no_report_and_takes_the_waiver(capsys, plan):
+    base = f"--unattended --report-dir .dev/r --plan-only {plan}"
+    code, out = run_parse(capsys, base)
+    assert code == 0 and out["plan_only"] is True and out["plan_review"] is None
+    assert out["waive_plan_review"] is False and "refusal" not in out
+    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --plan-only --plan-review r.md {plan}")
+    assert code == 0 and out["plan_only"] is True and out["plan_review"] == "r.md"
+    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --plan-only --waive-plan-review {plan}")
+    assert code == 0 and out["plan_only"] and out["waive_plan_review"] and "refusal" not in out
+    assert out["source"] == [plan]
+
+
+def test_parse_plan_only_without_unattended_is_refused(capsys, plan):
+    code, out = run_parse(capsys, f"--plan-only {plan}")
+    assert code == 2 and out["refusal"] == FLAGS and out["stop_code"] is None
+    code, out = run_parse(capsys, f"--plan-only --report-dir .dev/r --plan-review r.md {plan}")
+    assert code == 2 and out["refusal"] == FLAGS
+    code, out = run_parse(capsys, f"--plan-only --waive-plan-review {plan}")  # the waiver text is first
+    assert code == 2 and out["refusal"] == WAIVE
+
+
+def test_parse_plan_only_after_one_existing_file(capsys, plan):
+    code, out = run_parse(capsys, f"{plan} --unattended --report-dir .dev/r --plan-only")
+    assert code == 0 and out["plan_only"] is True and out["source"] == [plan]
+
+
+def test_preflight_ready_with_and_without_a_report(capsys, wenv):
+    before = _tree(wenv.repo)
+    code, err, c = pf_run(wenv, capsys, "pf-rep", ledger=False, review=_REVIEW)
+    assert code == 0, err
+    impl = c["implement"]
+    assert list(c) == [*WC4_NAMES, "implement"] and list(impl) == PF_KEYS
+    assert (c["worker_status"], c["reason"], c["report_path"], c["artifacts"]) == ("succeeded", None, None, [])
+    assert (impl["plan_only"], impl["preflight"], impl["staging"]) == (True, "ready", "deferred")
+    assert (impl["tasks_total"], impl["tasks_complete"], impl["stop_code"]) == (2, 0, None)
+    assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
+    assert impl["plan_review"] == _REVIEW and impl["unresolved"] == [] and c["blocked_question"] is None
+    code, err, c = pf_run(wenv, capsys, "pf-none", ledger=False)
+    assert code == 0, err
+    impl = c["implement"]
+    assert c["worker_status"] == "succeeded" and impl["preflight"] == "ready-gate-not-checked"
+    assert impl["plan_review"] is None and c["report_path"] is None
+    assert list(impl) == [*PF_KEYS, "preflight_note"]
+    note = impl["preflight_note"]
+    assert "not permission to build" in note and "--plan-review" in note and "--waive-plan-review" in note
+    # nothing but the two report directories and their contracts: no ledger, ref or folder
+    assert _tree(wenv.repo) - before == {
+        ".dev/stories/1/pf-rep", ".dev/stories/1/pf-rep/return-contract.yaml",
+        ".dev/stories/1/pf-none", ".dev/stories/1/pf-none/return-contract.yaml",
+    }  # fmt: skip
+    assert not wenv.led.exists() and before - _tree(wenv.repo) == set()
+
+
+def test_preflight_waived_is_partial_with_the_one_waiver_line(capsys, wenv):
+    code, err, c = pf_run(wenv, capsys, "pf-w", ledger=False, command=_PF_WAIVE_CMD)
+    assert code == 0, err
+    impl = c["implement"]
+    assert c["worker_status"] == "partial" and c["reason"] is None and impl["preflight"] == "ready-gate-waived"
+    assert impl["plan_review"] == {"waived": True, "report": None, "spec12": None, "review": None}
+    assert impl["unresolved"] == [ur.WAIVED_LINE] and "preflight_note" not in impl
+    assert list(impl) == PF_KEYS and c["report_path"] is None
+
+
+def test_preflight_reads_a_ledger_without_changing_it(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    raw = wenv.led.read_bytes()
+    before = _tree(wenv.repo)
+    code, err, c = pf_run(wenv, capsys, "pf-led")
+    assert code == 0, err
+    impl = c["implement"]
+    assert (c["worker_status"], impl["tasks_complete"], impl["preflight"]) == ("succeeded", 1, "ready-gate-not-checked")
+    assert (c["report_path"], c["artifacts"]) == (None, [])  # nothing is produced
+    assert impl["ledger_path"] == str(wenv.led)  # the ledger it read
+    assert wenv.led.read_bytes() == raw
+    assert _tree(wenv.repo) - before == {".dev/stories/1/pf-led", ".dev/stories/1/pf-led/return-contract.yaml"}
+
+
+def test_preflight_ignores_executor_extras_for_a_ready_plan(capsys, wenv):
+    extra = ["--unresolved-json", str(wenv.json_file("u.json", ["something the executor invented"]))]
+    code, err, c = pf_run(wenv, capsys, "pf-x", ledger=False, extra=extra)
+    assert code == 0, err
+    assert c["worker_status"] == "succeeded" and c["implement"]["unresolved"] == []
+
+
+def test_preflight_runs_a_final_review_or_archive_never(capsys, wenv):
+    for kw in ({"final": "pass"}, {"archive": "archived"}):
+        code, err, c = pf_run(wenv, capsys, "pf-n", ledger=False, **kw)
+        assert code == 2 and "plan-only" in err and c is None
+        assert not (wenv.repo / ".dev/stories/1/pf-n").exists()
+
+
+# the refusals a preflight meets keep the status and reason of the real run
+_SAME = [
+    ("no-ac", "E-NO-AC", [], False, "failed"),
+    ("no-tasks", "E-NO-TASKS", [], False, "failed"),
+    ("skip-final", "E-ARCHIVE-BLOCKED", [], False, "failed"),
+    ("plan-changed-gate", "E-PLAN-NOT-REVIEWED", ["--reason", "plan-changed"], False, "failed"),
+    ("tampered", "E-PLAN-NOT-REVIEWED", ["--reason", "tampered"], False, "failed"),
+    ("fail-1", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-1"], True, "blocked"),
+    ("fail-3", "E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-3"], True, "blocked"),
+    ("managed-invalid", "E-MANAGED-INVALID", [], False, "failed"),
+    ("source-missing", "E-SOURCE-MISSING", [], False, "failed"),
+]
+
+
+@pytest.mark.parametrize("case", _SAME, ids=[c[0] for c in _SAME])
+def test_preflight_refusals_equal_the_real_runs(capsys, wenv, case):
+    name, stop, extra, ask, status = case
+    real = pf_run(wenv, capsys, f"real-{name}", stop, plan_only=False, extra=extra, question=ask, ledger=False)
+    pre = pf_run(wenv, capsys, f"pre-{name}", stop, extra=extra, question=ask, ledger=False)
+    assert real[0] == pre[0] == 0, (real[1], pre[1])
+    r, p = real[2], pre[2]
+    assert p["worker_status"] == r["worker_status"] == status
+    assert (p["reason"], p["blocked_question"]) == (r["reason"], r["blocked_question"])
+    assert (p["report_path"], p["artifacts"]) == (None, [])
+    ri, pi = r["implement"], p["implement"]
+    assert list(ri) == UI07_KEYS and list(pi) == PF_KEYS
+    assert (pi["plan_only"], pi["preflight"]) == (True, None)  # nothing is ready
+    for key in UI07_KEYS:
+        if key not in ("ledger_path",):
+            assert pi[key] == ri[key], key
+
+
+def test_preflight_an_unusable_report_directory_is_the_check_dirs_refusal(capsys, wenv):
+    code, _, c = pf_run(wenv, capsys, "pf-1", ledger=False)
+    assert code == 0 and c is not None
+    code, out = check(capsys, wenv.repo, wenv.repo / ".dev/stories/1/pf-1")
+    assert code == 2 and "return-contract.yaml" in out  # the same refusal as for a real run
+    again = wenv.repo / ".dev/stories/1/pf-1/return-contract.yaml"
+    raw = again.read_bytes()
+    code, err, _ = pf_run(wenv, capsys, "pf-1", ledger=False)
+    assert code == 2 and "already exists" in err and again.read_bytes() == raw
+
+
+@pytest.mark.parametrize(
+    "name, stop, status",
+    [("force", "E-NO-RULING", "blocked"), ("legacy", "E-LEGACY", "failed"), ("nosrc", "E-NO-SOURCE", "failed")],
+)
+def test_preflight_a_pre_plan_refusal_writes_the_real_runs_record(capsys, wenv, name, stop, status):
+    kw = dict(ledger=False, plan=False, total=None, mode=False, final=None, archive=None, question=False)
+    real = pf_run(wenv, capsys, f"real-{name}", stop, plan_only=False, **kw)
+    pre = pf_run(wenv, capsys, f"pre-{name}", stop, **kw)
+    assert real[0] == pre[0] == 0, (real[1], pre[1])
+    r, p = real[2], pre[2]
+    assert p["worker_status"] == status
+    assert {k: v for k, v in p.items() if k != "implement"} == {k: v for k, v in r.items() if k != "implement"}
+    assert {k: v for k, v in p["implement"].items() if k not in ("plan_only", "preflight")} == r["implement"]
+    assert list(p["implement"]) == PF_KEYS and list(r["implement"]) == UI07_KEYS
+    assert (p["implement"]["plan_only"], p["implement"]["preflight"]) == (True, None)
+    assert (p["implement"]["plan_path"], p["implement"]["tasks_total"]) == (None, 0)
+
+
+# rows P and H of the resume table, row B at k = 5 and a ladder that goes on (F5, MF-3)
+_ROW_P = [l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked")]
+_RETRY5 = [f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=5 step=review"]
+_BLOCKED2 = l_done(2, "missing", "blocked")
+_OP_REVIEW = "operator-review-not-run"
+_PF_BLOCKED = [
+    ("row-p", _ROW_P, _OP_REVIEW),
+    ("row-h", _HALTED, _OP_REVIEW),
+    ("row-h-ineligible-ruling", _RULING_AFTER_HALT, _OP_REVIEW),
+    ("row-h-after-operator-review", [*_HALTED, _BLOCKED2], _OP_REVIEW),
+    ("row-b-k5", [*_ROW_P, *_RETRY5, _BLOCKED2], "ladder-end"),
+    ("row-b-k5-ineligible-ruling", [*_ROW_P, *_RETRY5, _BLOCKED2, "T2: Ruling: accept — AC1 — low"], "ladder-end"),
+]  # fmt: skip
+
+
+@pytest.mark.parametrize("case", _PF_BLOCKED, ids=[c[0] for c in _PF_BLOCKED])
+def test_preflight_blocked_kinds_need_a_question_and_name_the_task(capsys, wenv, case):
+    name, lines, halt = case
+    wenv.ledger(*lines)
+    raw, before = wenv.led.read_bytes(), _tree(wenv.repo)
+    code, err, c = pf_run(wenv, capsys, f"pf-{name}", question=False)
+    assert code == 2 and "question" in err and c is None  # N3: refused, nothing written
+    assert _tree(wenv.repo) == before
+    code, err, c = pf_run(wenv, capsys, f"pf-{name}")
+    assert code == 0, err
+    impl = c["implement"]
+    assert (c["worker_status"], c["reason"], impl["stop_code"]) == ("blocked", "E-HALT-QA", "E-HALT-QA")
+    assert (impl["halt_reason"], impl["halted_task"], impl["preflight"]) == (halt, "T2", None)
+    assert impl["plan_only"] is True and list(impl) == PF_KEYS
+    assert c["blocked_question"].startswith("Task T2") and c["blocked_question"].endswith("Next: fix | ruling | resume")
+    assert (c["report_path"], c["artifacts"]) == (None, []) and wenv.led.read_bytes() == raw
+    _, problems = _sweep_check(wenv.rd.parent / f"pf-{name}" / "return-contract.yaml")
+    assert problems == ()
+
+
+@pytest.mark.parametrize("n", [3, 4])
+def test_preflight_a_blocked_line_after_a_retry_below_five_is_ready(capsys, wenv, n):
+    wenv.ledger(
+        *_ROW_P, f"T2: retry n={n} step=open checkpoint={SHA40} tier=unknown",
+        f"T2: retry n={n} step=review", _BLOCKED2,
+    )  # fmt: skip
+    code, err, c = pf_run(wenv, capsys, "pf-b", question=False)
+    assert code == 0, err
+    assert c["worker_status"] == "succeeded" and c["implement"]["preflight"] == "ready-gate-not-checked"
+    assert c["implement"]["halt_reason"] is None and c["implement"]["halted_task"] is None
+
+
+_RULING = "T2: Ruling: accept the gap — AC1 only — low"
+_PF_READY = [
+    ("eligible-ruling-after-row-p", [*_ROW_P, _RULING]),
+    ("eligible-ruling-after-a-halt", [*_HALTED, _RULING]),
+    ("retry-step-review-last", [*_ROW_P, f"T2: retry n=3 step=open checkpoint={SHA40} tier=unknown",
+                                "T2: retry n=3 step=review"]),
+    ("start-line-only", [l_start(1), l_done(1), l_start(2)]),
+    ("a-halt-of-an-earlier-start", [l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"),
+                                    l_start(1)]),
+    ("all-tasks-complete", [*_TWO, l_final()]),
+]  # fmt: skip
+
+
+@pytest.mark.parametrize("case", _PF_READY, ids=[c[0] for c in _PF_READY])
+def test_preflight_cases_the_real_run_goes_on_with_are_ready(capsys, wenv, case):
+    wenv.ledger(*case[1])
+    code, err, c = pf_run(wenv, capsys, "pf-r", question=False)
+    assert code == 0, err
+    assert c["worker_status"] == "succeeded" and c["implement"]["preflight"] == "ready-gate-not-checked"
+    assert c["implement"]["halt_reason"] is None and c["blocked_question"] is None
+
+
+def test_preflight_an_eligible_ruling_keeps_a_ready_result_not_operator_review(capsys, wenv):
+    wenv.ledger(*_ROW_P)  # row P without a Ruling is the blocked result
+    assert pf_run(wenv, capsys, "pf-no", question=False)[0] == 2
+    wenv.ledger(*_ROW_P, _RULING)
+    code, err, c = pf_run(wenv, capsys, "pf-yes", question=False)
+    assert code == 0, err
+    assert c["worker_status"] == "succeeded" and c["implement"]["halt_reason"] is None
+
+
+def _managed(repo, tmp_path, *lines, source=False):
+    env = WEnv(repo, tmp_path, managed=True)
+    src = None
+    if source:
+        src = env.plan.parent / "source.md"
+        src.write_text("the source\n", encoding="utf-8")
+    env.ledger(pin_line(env.plan, src), *lines)
+    return env, src
+
+
+def test_preflight_a_changed_plan_after_the_first_start_is_e_plan_changed(capsys, repo, tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    env, _ = _managed(repo, tmp_path, l_start(1))
+    env.plan.write_text("an edited plan\n", encoding="utf-8")
+    raw = env.led.read_bytes()
+    code, err, c = pf_run(env, capsys, "pf-ch", question=False)
+    assert code == 0, err
+    impl = c["implement"]
+    assert (c["worker_status"], c["reason"], impl["stop_code"]) == ("failed", "E-PLAN-CHANGED", "E-PLAN-CHANGED")
+    assert impl["preflight"] is None and impl["plan_only"] is True and env.led.read_bytes() == raw
+    assert c["blocked_question"] is None and c["report_path"] is None
+
+
+def test_preflight_a_changed_source_after_the_first_start_is_e_plan_changed(capsys, repo, tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    env, src = _managed(repo, tmp_path, l_start(1), source=True)
+    code, err, c = pf_run(env, capsys, "pf-same", question=False)
+    assert code == 0 and c["worker_status"] == "succeeded", err  # same hashes: nothing stops
+    src.write_text("a changed source\n", encoding="utf-8")
+    code, err, c = pf_run(env, capsys, "pf-src", question=False)
+    assert code == 0 and c["reason"] == "E-PLAN-CHANGED" and c["worker_status"] == "failed", err
+
+
+def test_preflight_the_latest_pin_counts(capsys, repo, tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    env = WEnv(repo, tmp_path, managed=True)
+    env.plan.write_text("an edited plan\n", encoding="utf-8")
+    env.ledger(PLAN_LINE, pin_line(env.plan), l_start(1))  # re-pinned before the first start
+    code, err, c = pf_run(env, capsys, "pf-lp", question=False)
+    assert code == 0 and c["worker_status"] == "succeeded", err
+
+
+def test_preflight_a_differing_pin_before_the_first_start_stops_nothing(capsys, repo, tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    env = WEnv(repo, tmp_path, managed=True)
+    env.ledger()  # header and the PLAN line of other hashes, no start line
+    assert PLAN_LINE in env.led.read_text(encoding="utf-8")
+    code, err, c = pf_run(env, capsys, "pf-hdr", question=False)
+    assert code == 0, err
+    assert c["worker_status"] == "succeeded" and c["implement"]["stop_code"] is None
+    assert c["implement"]["preflight"] == "ready-gate-not-checked"
+
+
+def test_preflight_a_legacy_ledger_has_no_pin_to_break(capsys, wenv):
+    wenv.ledger(l_start(1))
+    code, err, c = pf_run(wenv, capsys, "pf-leg", question=False)
+    assert code == 0 and c["worker_status"] == "succeeded", err
+
+
+def test_preflight_a_corrupt_ledger_is_e_ledger_corrupt_and_stays_unrepaired(capsys, wenv):
+    wenv.ledger(raw=ledger_text(l_start(1), l_done(1))[:-9])  # the last line is cut
+    raw = wenv.led.read_bytes()
+    code, err, c = pf_run(wenv, capsys, "pf-cor", question=False)
+    assert code == 0, err
+    assert (c["worker_status"], c["reason"]) == ("failed", "E-LEDGER-CORRUPT")
+    assert c["implement"]["preflight"] is None and c["implement"]["tasks_complete"] == 0
+    assert wenv.led.read_bytes() == raw
+
+
+def test_preflight_an_archived_plan_is_succeeded_whatever_the_old_ledger_says(capsys, repo, tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)
+    env, _ = _managed(repo, tmp_path, *_TWO, l_final(), "ARCHIVE: start x")
+    env.plan.write_text("edited after the archive\n", encoding="utf-8")  # no E-PLAN-CHANGED
+    code, err, c = pf_run(env, capsys, "pf-arc", archive="already-archived", question=False,
+                          review=_REVIEW)  # fmt: skip
+    assert code == 0, err
+    impl = c["implement"]
+    assert (c["worker_status"], impl["archive"], impl["preflight"]) == ("succeeded", "already-archived", "ready")
+    assert impl["tasks_total"] == 2 and impl["tasks_complete"] == 2 and c["report_path"] is None
+    # the same ledger with a halt is still not asked about once the archive helper has answered
+    env.ledger(pin_line(env.plan), *_HALTED)
+    code, err, c = pf_run(env, capsys, "pf-arc2", archive="already-archived", question=False)
+    assert code == 0 and c["worker_status"] == "succeeded", err
+
+
+def test_preflight_a_waiver_with_a_report_json_is_refused_like_the_real_run(capsys, wenv):
+    code, err, c = pf_run(wenv, capsys, "pf-wr", ledger=False, command=_PF_WAIVE_CMD, review=_REVIEW)
+    assert code == 2 and "waive" in err and c is None
+
+
+def test_preflight_a_waiver_conflict_is_failed_like_the_real_run(capsys, wenv):
+    cmd = "/sc:implement --unattended --plan-only --waive-plan-review --plan-review r.md --report-dir r p.md"
+    code, err, c = pf_run(wenv, capsys, "pf-wc", "E-PLAN-NOT-REVIEWED", ledger=False, command=cmd,
+                          extra=["--reason", "waiver-conflict"], question=False)  # fmt: skip
+    assert code == 0, err
+    assert (c["worker_status"], c["reason"]) == ("failed", "E-PLAN-NOT-REVIEWED reason=waiver-conflict")
+    assert c["implement"]["preflight"] is None and c["implement"]["plan_only"] is True
+
+
+def test_a_real_contract_has_no_preflight_key(capsys, wenv):
+    wenv.ledger(*_TWO)
+    assert wenv.run(capsys, "none", final="skipped")[0] == 0
+    assert list(wenv.contract()["implement"]) == UI07_KEYS  # MF-8
+
+
+def test_preflight_write_changes_no_ledger_ref_or_folder_in_a_repository(capsys, tmp_path, monkeypatch):
+    root = tmp_path / "real"
+    (root / ".dev/stories/1").mkdir(parents=True)
+    subprocess.run(["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV})
+    plan_file = root / ".dev/stories/1/plan.md"
+    plan_file.write_text(_PLAN_TEXT, encoding="utf-8")
+    monkeypatch.chdir(root)
+    _git(root, "add", "-A")
+    _git(root, "commit", "-q", "-m", "fixture")
+    head, refs = _git(root, "rev-parse", "HEAD"), _git(root, "for-each-ref")
+    before = set(_git(root, "status", "--porcelain", "-uall").splitlines())
+    rd = root / ".dev/stories/1/impl-pf"
+    argv = [
+        "write", "--report-dir", str(rd), "--root", str(root), "--plan", str(plan_file),
+        "--tasks-total", "2", "--mode", "legacy-file", "--final-review", "n/a", "--archive", "n/a",
+        "--stop", "none", "--command", _PF_CMD, "--plan-only",
+    ]  # fmt: skip
+    assert ur.main(argv) == 0, capsys.readouterr().err
+    capsys.readouterr()
+    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "for-each-ref") == refs
+    assert _git(root, "diff", "--cached", "--name-only") == ""
+    assert set(_git(root, "status", "--porcelain", "-uall").splitlines()) - before == {
+        "?? .dev/stories/1/impl-pf/return-contract.yaml"
+    }
+    assert not (root / ".dev/implement").exists()
+
+
 # --- script hygiene --------------------------------------------------------------
 _ALLOWED_IMPORTS = {
     "__future__", "argparse", "copy", "json", "os", "pathlib", "sys",


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b: no dependents outside the touched set were listed for this task.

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
