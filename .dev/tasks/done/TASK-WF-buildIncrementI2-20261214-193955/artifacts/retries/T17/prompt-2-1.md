45f948b731c85068bb74101d8c19975f28fda879
Review one task for spec compliance.

Task brief: ## Task 17: End check of wave 11, board counts in the escalations, and the lock order of `status --final`

In `<skill>/data/vocabulary.json` remove 11 from `unbuilt_waves` (so `lib/intake.py` lines 604 and 644 stop writing and checking the line `wave 11 not built in this version`, and `closeout.unbuilt_waves` stops reporting it); a run made by I-1 that still holds that line is harmless. In `<skill>/scripts/lib/state.py` replace `ends_11` (line 857): approval row for the current plan hash exists (`ends_10`); the newest `apply` receipt that records an approval id is ok (exit 0, so the count rule held: design G13); `journal.last_states(run)` holds an entry for every row of `apply-plan.tsv` that is not filtered out and none is `intent`, `failed` or `drift`; the newest `ready-check` receipt is ok and `ready-check.md` exists and is later than the journal's last row; and `qa.plan_stale(run)` is empty. A run with no approval is not at the end of wave 11. Set `WAVE_INPUTS[11]` to hash `@plan`, `approvals.tsv` and `apply-plan.tsv`.

In `<skill>/scripts/lib/closeout.py`: `board_counts` and `escalations` read `journal.last_states` (the last state per action), not every row, so a repeated run does not double the counts and a failure fixed later stops escalating; make `last_states` tolerant of a journal with fewer columns than the schema (read only `action id` and `state`). Add to `escalations` one item per last state that waits on a person: `failed` (story and reason), `drift` (the piece and the value now), `restricted` (who can make the write) and each story that `ready-check.md` lists in its section "Would be skipped by the watcher" (never its section "Start left to a person": design 11.1 says those stories are not failures, so they are not escalations), each with its one next step (R4-F2), and one item that states the board counts (`written`, `unchanged`, `closed`, `restricted`, `mismatches`) only when `closed`, `restricted` or `mismatches` is non-zero (R3-F1: a clean run that wrote rows adds no counts item and has only the two not-built escalations, "wave 8 is not built" and "wave 12 is not built"). Fix `status --final` in `<skill>/scripts/iterplan.py` `_status` (lines 2410 to 2415): check that this session holds the lock before `result.md` is written (`state.lock_holder` and the session; refuse with `E-ITER-RUN-LOCKED` as `closeout.close` does for another session's lock), so a refused `--final` leaves no `result.md`.

Update every test and fixture the removal breaks, in this task: `tests/skills/test_iteration_plan_return_contract.py` (lines 117 to 123 and 231 to 261, the "wave 11 is not built" escalation, and lines 441 to 445, a 3-column journal fixture), `tests/skills/fixtures/iteration_plan_return/partial.md` ("three waves are not built"), `<tests>/test_intake.py` (lines 289 to 291), `<tests>/test_replay_fixture.py` (lines 299 to 301, the `ENDS[11]` assertion), `<tests>/test_state.py` (lines 403 to 407) and `<tests>/test_render_status.py` (lines 164 to 166, "wave 11 is not built"); `<tests>/test_driver.py` was reduced by Task 10.

Failing-first tests: after an apply with one `failed`, one `drift` and one `restricted` row the result block's `escalations` names each, states the counts (assert their values) and `outcome` is `partial`; the result block of a clean run is asserted at three points against what `closeout.escalations` produces (it adds one "wave N has not ended (<reason>)" item for the wave `state.next_wave` returns unless that wave is unbuilt, then the review-rows item, then one "wave N is not built" item per unbuilt wave that has its record line): right after `apply --approved` the block holds the item "wave 11 has not ended" plus the two not-built items; after `ready-check` and before `status --final` it holds "wave 13 has not ended" plus the two; the block that `status --final` writes (after `closeout.close`, so `next_wave` returns none) has `outcome: partial`, `wave: 13` (`closeout.last_wave`), `escalations` exactly "wave 8 is not built" and "wave 12 is not built" as `closeout.escalations` words them, `next` "install a later increment of the skill, then resume this run", the journal's counts in `board`, and no failed, drift, restricted or board-count item, whatever stories the writer owns (R4-F1, R4-F2; waves 8 and 12 stay unbuilt until I-3); a repeat apply does not double the counts; `status --final` while another session holds the lock exits 4 and leaves no `result.md`; `ends_11` holds only after a clean apply and ready-check, fails with one `drift` row, fails when every row is `verified` but the count rule made `apply` exit 1, and an `apply-plan.tsv` edit afterwards makes it stale; a fresh run that stops after wave 10 reports `outcome: partial` with the approval or wave 11 escalation, not "wave 11 is not built".

Acceptance criteria:
- The lock-order test and the escalation cases fail on the base commit and pass after.
- `<nolive> uv run pytest <tests>/test_state.py <tests>/test_driver.py <tests>/test_render_status.py <tests>/test_intake.py <tests>/test_replay_fixture.py tests/skills/test_iteration_plan_return_contract.py -q` passes.

Depends on: Task 15, Task 16

AC ids (source order):
T17.AC1: The lock-order test and the escalation cases fail on the base commit and pass after.
T17.AC2: `<nolive> uv run pytest <tests>/test_state.py <tests>/test_driver.py <tests>/test_render_status.py <tests>/test_intake.py <tests>/test_replay_fixture.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 45f948b731c85068bb74101d8c19975f28fda879
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index 8c1e3750f..f8b3b4325 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -23,7 +23,7 @@ The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/com
 - Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
 - Every run file the session writes starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete`.
 - A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line.
-- This version reads GitHub and writes only the run folder. Wave 11 (the board write) is not built, so an approval records the go and changes nothing on the board.
+- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names, and `Approved` is written only by the guarded function and only from the approver's account.
 - The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
 - Resume with `--resume <run-id>`: every wave records input and output hashes, and the run continues at the first unfinished or stale wave.
 
@@ -44,7 +44,7 @@ Run the waves in order. Read each ref only when the session reaches that wave.
 | 8 | Handoffs | `refs/handoffs.md` | not built in this version | G9 |
 | 9 | Independent review | `refs/review.md` | the plan ledger holds PASS with no deferred row, or the cap wait is answered | G10 |
 | 10 | Live check and approval | `refs/approve.md` | an approval line carries the current plan hash | G11, G12 |
-| 11 | Apply to the board | `refs/apply.md` | not built in this version | G13 |
+| 11 | Apply to the board | `refs/apply.md` | every row journaled and read back, the counts add up, `ready-check` lists no story the watcher would skip | G13 |
 | 12 | Publish brief and messages | `refs/publish.md` | not built in this version | G14 |
 | 13 | Close and return | `refs/return-contract.md` | record says `Status: complete` and the result block is printed | none |
 | R | Refresh | `refs/refresh.md` | not built in this version | none |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index d94f2edd6..600eb3b27 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -298,7 +298,6 @@
   ],
   "unbuilt_waves": [
     8,
-    11,
     12
   ],
   "unbuilt_wave_line": "wave {n} not built in this version",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 5779edbbd..6eb6e25a0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -2521,6 +2521,7 @@ def _status(ctx: Ctx) -> Result:
         )
     run = state.open_run(a.run)
     if a.final:
+        closeout.check_lock(run, ctx.session)  # a refused --final leaves no result.md
         first = closeout.values_for(run, a.stop or None)
         run.p("result.md").write_text(
             closeout.render_block(first), encoding="utf-8"
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index 4d80d1c0c..2faaf79a0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -12,8 +12,8 @@ from pathlib import Path
 from types import SimpleNamespace
 
 from . import gh as ghmod
-from . import keys as keymod
 from . import (
+    journal,
     live,
     planrecord,
     render,
@@ -24,6 +24,7 @@ from . import (
     state,
     tables,
 )
+from . import keys as keymod
 
 TEMPLATES = state.SKILL_BASE / "templates" / "build"
 BLOCK_KEYS = (
@@ -49,6 +50,12 @@ JOURNAL_COUNT = {
     "drift": "mismatches",
     "failed": "mismatches",
 }
+PROJECT_KINDS = (
+    "board-add",
+    "iteration",
+    "pipeline",
+    "status",
+)  # the writes that need access to the Project
 CLICKUP_LINE = "ClickUp: not called (not built in this version)"
 NEXT_UNBUILT = "install a later increment of the skill, then resume this run"
 
@@ -114,23 +121,11 @@ def board_counts(run: state.Run) -> dict:
     """The five counts of the apply journal, from the last state of each action: written, unchanged, closed, restricted and mismatches.
     A row `left-alone` or `intent` counts nowhere."""
     counts = dict.fromkeys(BOARD_KEYS, 0)
-    p = run.p("apply-journal.tsv")
-    if p.is_file():
-        lines = p.read_text(encoding="utf-8").splitlines()
-        head = lines[0].split("\t") if lines else []
-        if "state" in head:
-            i = head.index("state")
-            a = head.index("action id") if "action id" in head else None
-            last: dict = {}
-            for n, ln in enumerate(lines[1:]):
-                cells = ln.split("\t")
-                if len(cells) > i:
-                    last[cells[a] if a is not None and len(cells) > a else n] = cells[
-                        i
-                    ]  # the last row of an action is its state
-            for st in last.values():
-                if st in JOURNAL_COUNT:
-                    counts[JOURNAL_COUNT[st]] += 1
+    for st in journal.last_states(
+        run
+    ).values():  # the last row of an action is its state
+        if st in JOURNAL_COUNT:
+            counts[JOURNAL_COUNT[st]] += 1
     return counts
 
 
@@ -141,6 +136,89 @@ def stop_of(run: state.Run, forced: str | None = None) -> str | None:
     return stopped["code"] if stopped else None
 
 
+def skipped_by_the_watcher(run: state.Run) -> list:
+    """The stories of the section "Would be skipped by the watcher" of `ready-check.md`, as (story key, the rest of its line). The section
+    "Start left to a person" is never read: those stories are not failures (design section 11.1)."""
+    p = run.p("ready-check.md")
+    if not p.is_file():
+        return []
+    out, inside = [], False
+    for ln in p.read_text(encoding="utf-8").splitlines():
+        if ln.startswith("## "):
+            inside = ln[3:] == "Would be skipped by the watcher"
+        elif inside and ln.startswith("- "):
+            key, _, rest = ln[2:].partition(": ")
+            out.append((key, rest))
+    return out
+
+
+def write_items(run: state.Run) -> list:
+    """What the writes leave for a person, each with its one next step: a failed action (the story and why), a drifted one (the piece and the
+    value now), a restricted one (who can make the write), each story the watcher would skip, and the board counts when any is not clean."""
+    out: list = []
+    rows = journal.last_rows(run)
+    again = "run `apply --approved` again with the same approval id"
+    for aid, r in rows.items():
+        st, key, kind = r["state"], r.get("story key", "?"), r.get("kind", "row")
+        detail = render.untrusted_title(r.get("detail", ""), 200)
+        if st == "failed":
+            action = f"fix what the reason names, then {again}"
+            out.append(
+                (
+                    f"{key} {kind}: failed ({detail or 'no reason recorded'}): {action}.",
+                    action,
+                )
+            )
+        elif st == "intent":
+            action = f"{again}: it reads the value first and settles the row"
+            out.append(
+                (
+                    f"{key} {kind}: interrupted, its call was never settled: {action}.",
+                    action,
+                )
+            )
+        elif st == "drift":
+            now = render.untrusted_title(
+                r.get("observed after") or r.get("observed before") or "not set", 100
+            )
+            action = f"look at {key} on the board, decide it by hand, then {again}"
+            out.append(
+                (
+                    f"{key} {kind}: drift, the value is now {now} and not the planned one: {action}.",
+                    action,
+                )
+            )
+        elif st == "restricted":
+            who = (
+                "an owner of the organization, or a member the Project grants write access"
+                if kind in PROJECT_KINDS
+                else "a collaborator with write access to the repository"
+            )
+            action = (
+                f"ask {who} to make the write by hand (restricted-writes.md names who)"
+            )
+            out.append(
+                (
+                    f"{key} {kind}: the writer's account may not make this write: {action}.",
+                    action,
+                )
+            )
+    for key, rest in skipped_by_the_watcher(run):
+        action = "make the change the skip word names, then run `ready-check` again"
+        out.append(
+            (
+                f"{key}: the watcher would skip it ({render.untrusted_title(rest, 200)}): {action}.",
+                action,
+            )
+        )
+    counts = board_counts(run)
+    if any(counts[k] for k in ("closed", "restricted", "mismatches")):
+        action = "read apply-log.md and restricted-writes.md for each row"
+        said = ", ".join(f"{k} {counts[k]}" for k in BOARD_KEYS)
+        out.append((f"board counts: {said}: {action}.", action))
+    return out
+
+
 def escalations(run: state.Run, held: dict) -> list:
     """[(one sentence "<item>: <why it waits and the one next step>", the next action)] in the order a person meets them."""
     out: list = []
@@ -168,6 +246,7 @@ def escalations(run: state.Run, held: dict) -> list:
                 action,
             )
         )
+    out += write_items(run)
     for n in unbuilt_waves(run):
         out.append(
             (
@@ -381,17 +460,27 @@ def new_status_path(run: state.Run, now) -> tuple[Path, str]:
 
 
 # ---------------------------------------------------------------- closing the run
-def close(run: state.Run, session: str) -> None:
-    """`status --final`: the ClickUp line (once), then the record's first line last, then the lock. The caller writes `result.md` before and after."""
+def check_lock(run: state.Run, session: str) -> None:
+    """Another session's lock refuses `status --final` (E-ITER-RUN-LOCKED, exit 4), before any file of the close is written."""
     holder = state.lock_holder(run)
-    if holder is None:
-        return
-    if holder["session"] != session and not state.load_state(run).get("stopped"):
+    if (
+        holder is not None
+        and holder["session"] != session
+        and not state.load_state(run).get("stopped")
+    ):
         raise state.StateError(
             "E-ITER-RUN-LOCKED",
             "another session holds this run; resume with --take-over",
             4,
         )
+
+
+def close(run: state.Run, session: str) -> None:
+    """`status --final`: the ClickUp line (once), then the record's first line last, then the lock. The caller writes `result.md` before and after."""
+    holder = state.lock_holder(run)
+    if holder is None:
+        return
+    check_lock(run, session)
     if not any(ln.startswith("ClickUp:") for ln in state.record_text(run).split("\n")):
         state.append_record(run, CLICKUP_LINE)
     text = state.record_text(run)
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
index 1d6c0b960..04d87744e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
@@ -43,12 +43,29 @@ def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
     return out
 
 
+def last_rows(run: state.Run) -> dict[str, dict]:
+    """The last row of each action id (the columns the file holds, as text), in the order the actions first appear.
+
+    The reader needs only the `action id` and `state` columns, so a journal with fewer columns than the schema is read too."""
+    p = run.p(NAME)
+    if not p.is_file():
+        return {}
+    lines = p.read_text(encoding="utf-8").splitlines()
+    head = lines[0].split("\t") if lines else []
+    if "action id" not in head or "state" not in head:
+        return {}
+    last: dict[str, dict] = {}
+    for ln in lines[1:]:
+        cells = ln.split("\t")
+        if len(cells) >= len(head):
+            row = dict(zip(head, cells))
+            last[row["action id"]] = row
+    return last
+
+
 def last_states(run: state.Run) -> dict[str, str]:
     """The last state of each action id, in the order the actions first appear."""
-    last: dict[str, str] = {}
-    for r in rows(run):
-        last[r["action id"]] = r["state"]
-    return last
+    return {a: r["state"] for a, r in last_rows(run).items()}
 
 
 def open_intents(run: state.Run) -> list[str]:
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
index 6deb5ce5c..deae3e6fc 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
@@ -444,7 +444,7 @@ WAVE_INPUTS: dict[int, list[str]] = {
     # waves 9 and 10 read the plan hash inputs, apply-plan.tsv among them, so a later change to that file marks both stale
     9: ["@plan"],
     10: ["@plan", "live/plan-facts.tsv"],
-    11: CONFIG,
+    11: ["@plan", "approvals.tsv", "apply-plan.tsv"],
     12: CONFIG,
     13: CONFIG,
 }
@@ -855,7 +855,61 @@ def ends_10(run: Run) -> bool:
 
 
 def ends_11(run: Run) -> bool:
-    return _unbuilt(run, 11)
+    """Wave 11 ends when the approval for this plan was written under and checked: the newest `apply` that records an approval id is ok (so the
+    count rule held), every row of `apply-plan.tsv` that was not taken out of the run has a journal state and none is `intent`, `failed` or `drift`,
+    the newest `ready-check` is ok and its file is not older than the journal, and the write plan is not stale. A run with no approval has not got here."""
+    if not ends_10(run):
+        return False
+    from . import (  # these read the run through this module: imported here, when the check runs
+        journal,
+        qa,
+    )
+
+    mine = [
+        r
+        for r in receipts(run)
+        if r["verb"] == "apply" and r["wave"] == 11 and r["extra"].get("approval")
+    ]
+    if not mine or mine[-1]["status"] != "ok":
+        return False
+    approval = next(
+        (
+            a
+            for a in tables.read(run.p("approvals.tsv"))
+            if a["id"] == mine[-1]["extra"]["approval"]
+        ),
+        None,
+    )
+    if approval is None or approval["plan_hash"] != plan_hash(run):
+        return False
+    dropped = set(filter(None, approval["without"].split(",")))
+    try:
+        writes = json.loads(run.p("config.lock.json").read_text(encoding="utf-8")).get(
+            "writes", {}
+        )
+    except (OSError, ValueError):
+        writes = {}
+    off = {k for k, v in writes.items() if v is False}
+    final = journal.last_states(run)
+    run_rows = [
+        r
+        for r in tables.read(run.p("apply-plan.tsv"))
+        if r["kind"] not in dropped and r["kind"] not in off
+    ]
+    for row in run_rows:
+        if final.get(row["action id"]) in (None, "intent", "failed", "drift"):
+            return False
+    ready = latest(run, "ready-check", 11)
+    check, jf = run.p("ready-check.md"), run.p("apply-journal.tsv")
+    if not (ready and ready["status"] == "ok" and check.is_file()):
+        return False
+    if (
+        run_rows and not jf.is_file()
+    ):  # no journal is fine only when the approval took every row out of the run
+        return False
+    if jf.is_file() and check.stat().st_mtime_ns <= jf.stat().st_mtime_ns:
+        return False
+    return qa.plan_stale(run) is None
 
 
 def ends_12(run: Run) -> bool:
diff --git a/tests/skills/fixtures/iteration_plan_return/partial.md b/tests/skills/fixtures/iteration_plan_return/partial.md
index 900affa67..d97dbb2d0 100644
--- a/tests/skills/fixtures/iteration_plan_return/partial.md
+++ b/tests/skills/fixtures/iteration_plan_return/partial.md
@@ -1,14 +1,14 @@
-An I-1 run closed with `status --final`: three waves are not built in this version, so the outcome is partial.
+An I-2 run closed with `status --final`: two waves are not built in this version, so the outcome is partial.
 
 ```yaml
 iteration_plan_return:
   run: "iteration-4-20261212-0600"
-  wave: 12
+  wave: 13
   outcome: partial
   plan: "0a1b2c3d4e5f"
   board: {written: 0, unchanged: 0, closed: 0, restricted: 0, mismatches: 0}
   published: null
-  escalations: ["wave 8 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 11 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 12 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run."]
+  escalations: ["wave 8 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 12 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run."]
   stop: null
   next: "install a later increment of the skill, then resume this run"
 ```
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index f89375470..6b59dd58b 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -126,8 +126,13 @@ def test_lib_journal_is_the_only_writer_of_the_journal_file():
         for p in (SKILL / "scripts").rglob("*.py")
         if "apply-journal" in p.read_text(encoding="utf-8")
     }
-    # closeout only reads it, and the driver only names it in the `writes=` of the `apply` registration
-    assert named == {"lib/journal.py", "lib/closeout.py", "iterplan.py"}
+    # closeout and state only read it, and the driver only names it in the `writes=` of the `apply` registration and in a receipt output
+    assert named == {"lib/journal.py", "lib/closeout.py", "iterplan.py", "lib/state.py"}
+    for rel in ("lib/closeout.py", "lib/state.py"):
+        src = (SKILL / "scripts" / rel).read_text(encoding="utf-8")
+        for ln in src.splitlines():
+            if "apply-journal" in ln:
+                assert not re.search(r"write|open\(|append|unlink|touch", ln), (rel, ln)
     text = (SKILL / "scripts" / "lib" / "closeout.py").read_text(encoding="utf-8")
     assert "write_text" not in text.split("def board_counts")[1].split("\ndef ")[0]
     driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
@@ -1699,10 +1704,16 @@ def test_only_apply_writes_restricted_writes_md():
         for p in (SKILL / "scripts").rglob("*.py")
         if "restricted-writes" in p.read_text(encoding="utf-8")
     }
-    assert named == {
-        "iterplan.py",
-        "lib/apply.py",
-    }  # the driver only names it in the `writes=` of `apply`
+    assert named == {"iterplan.py", "lib/apply.py", "lib/closeout.py"}
+    for ln in (
+        (SKILL / "scripts" / "lib" / "closeout.py")
+        .read_text(encoding="utf-8")
+        .splitlines()
+    ):
+        if (
+            "restricted-writes" in ln
+        ):  # the status report names the file in an escalation, as text
+            assert not re.search(r"write_text|open\(|append|unlink|touch", ln), ln
     driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
     assert driver.count("restricted-writes") == 1
     assert (
diff --git a/tests/skills/iteration_plan/test_intake.py b/tests/skills/iteration_plan/test_intake.py
index 32598eca4..0ac99eb28 100644
--- a/tests/skills/iteration_plan/test_intake.py
+++ b/tests/skills/iteration_plan/test_intake.py
@@ -286,9 +286,13 @@ def test_a_clean_intake_leaves_a_lock_facts_a_config_copy_and_a_stub_record(
         and "RF_PLACEHOLDER" not in record
         and "Models: session=" in record
     )
-    for w in (8, 11, 12):
+    for w in (8, 12):
         assert f"wave {w} not built in this version" in record.splitlines()
         assert state.ENDS[w](run), w
+    assert (
+        "wave 11 not built in this version" not in record.splitlines()
+    )  # wave 11 is built: it ends by its own checks
+    assert not state.ENDS[11](run)
     assert state.ENDS[0](run) and state.latest(run, "intake", 0)["status"] == "ok"
     facts = json.loads(run.p("facts.json").read_text())
     web = facts["repositories"]["WEB"]
diff --git a/tests/skills/iteration_plan/test_render_status.py b/tests/skills/iteration_plan/test_render_status.py
index d7d394631..e2a8aace1 100644
--- a/tests/skills/iteration_plan/test_render_status.py
+++ b/tests/skills/iteration_plan/test_render_status.py
@@ -160,8 +160,5 @@ def test_status_says_where_the_run_resumes_and_what_waits_on_a_person(
     report = report_files(live_box)[0].read_text(encoding="utf-8")
     wave, reason = state.next_wave(live_box)
     assert f"Resume at wave {wave} ({reason})." in report
-    assert (
-        "wave 8 is not built" in report
-        and "wave 11 is not built" in report
-        and "wave 12 is not built" in report
-    )
+    assert "wave 8 is not built" in report and "wave 12 is not built" in report
+    assert "wave 11 is not built" not in report
diff --git a/tests/skills/iteration_plan/test_replay_fixture.py b/tests/skills/iteration_plan/test_replay_fixture.py
index 3f700bc6c..8881f59e8 100644
--- a/tests/skills/iteration_plan/test_replay_fixture.py
+++ b/tests/skills/iteration_plan/test_replay_fixture.py
@@ -13,6 +13,7 @@ import re
 import shutil
 import subprocess
 import time
+from datetime import datetime, timezone
 from pathlib import Path
 
 import iterplan  # noqa: E402
@@ -82,6 +83,10 @@ class Replay:
 
     def __init__(self, tmp_path, monkeypatch, capsys):
         self.tmp, self.capsys, self.monkeypatch = tmp_path, capsys, monkeypatch
+        # the invented board starts Iteration 4 on 14 December 2026: the day the driver reads as `today` is fixed, so the run does not age with the calendar
+        monkeypatch.setattr(
+            state, "utc_now", lambda: datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+        )
         self.world = ReplayWorld()
         monkeypatch.setattr(gh, "default_transport", lambda: self.world)
         real = gh.Gh
@@ -297,7 +302,7 @@ def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, ca
     # the record, the guard logs and the folders
     record = run.p("record.md").read_text(encoding="utf-8").splitlines()
     assert record[0] == "Status: complete" and all(
-        f"wave {w} not built in this version" in record for w in (8, 11, 12)
+        f"wave {w} not built in this version" in record for w in (8, 12)
     )
     logs = sorted(run.p("guard").glob("*.log"))
     assert len(logs) >= 14 and all(
diff --git a/tests/skills/iteration_plan/test_state.py b/tests/skills/iteration_plan/test_state.py
index 05b4f0cc0..93e1f75c9 100644
--- a/tests/skills/iteration_plan/test_state.py
+++ b/tests/skills/iteration_plan/test_state.py
@@ -19,7 +19,7 @@ sys.path.insert(0, str(SKILL / "scripts"))
 from lib import review, state, tables  # noqa: E402
 
 NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
-UNBUILT = [8, 11, 12]
+UNBUILT = [8, 12]
 
 
 def make_run(tmp_path, title="Iteration 4", session="s1"):
@@ -400,11 +400,14 @@ def test_unbuilt_waves_end_only_with_their_record_line(tmp_path):
         assert not state.ENDS[w](run)
     for w in UNBUILT:
         state.append_record(run, f"wave {w} not built in this version")
-    assert state.ends_8(run) and state.ends_11(run) and state.ends_12(run)
-    assert state.has_unbuilt_line(run, 11) and not state.has_unbuilt_line(run, 9)
+    assert state.ends_8(run) and state.ends_12(run)
+    assert state.has_unbuilt_line(run, 12) and not state.has_unbuilt_line(run, 9)
+    assert 11 not in UNBUILT and not state.ends_11(
+        run
+    )  # wave 11 is built: a record line does not end it
     run2 = make_run(tmp_path, "Other")
-    state.append_record(run2, "wave 11 not built in this version (extra words)")
-    assert not state.ends_11(run2)  # the line must be exact
+    state.append_record(run2, "wave 12 not built in this version (extra words)")
+    assert not state.ends_12(run2)  # the line must be exact
 
 
 def test_wave_10_needs_an_approval_row_for_the_current_plan_hash_and_wave_13_a_complete_record(
diff --git a/tests/skills/test_iteration_plan_return_contract.py b/tests/skills/test_iteration_plan_return_contract.py
index 73bb1be34..3c5494c93 100644
--- a/tests/skills/test_iteration_plan_return_contract.py
+++ b/tests/skills/test_iteration_plan_return_contract.py
@@ -114,11 +114,10 @@ def test_each_fixture_is_a_block_of_nine_keys_in_order(name, outcome):
     assert check_block(fixture(name))["outcome"] == outcome
 
 
-def test_the_partial_fixture_names_the_three_unbuilt_waves_and_the_early_stop_has_no_run():
+def test_the_partial_fixture_names_the_two_unbuilt_waves_and_the_early_stop_has_no_run():
     body = check_block(fixture("partial"))
     assert [e.split(":")[0] for e in body["escalations"]] == [
         "wave 8 is not built",
-        "wave 11 is not built",
         "wave 12 is not built",
     ]
     stop = check_block(fixture("early_stop"))
@@ -228,7 +227,7 @@ def made_run(world, engine, tmp_path, capsys, edit=None):  # noqa: F811
     return state.open_run(runs(tmp_path)[0])
 
 
-def test_status_of_an_i1_run_is_partial_with_the_three_unbuilt_waves_and_the_block_is_last_and_once(
+def test_status_of_a_fresh_run_is_partial_with_the_two_unbuilt_waves_and_the_block_is_last_and_once(
     world, engine, tmp_path, capsys
 ):  # noqa: F811
     run = made_run(world, engine, tmp_path, capsys)
@@ -256,9 +255,8 @@ def test_status_of_an_i1_run_is_partial_with_the_three_unbuilt_waves_and_the_blo
     ]
     assert [e.split(":")[0] for e in unbuilt] == [
         "wave 8 is not built",
-        "wave 11 is not built",
         "wave 12 is not built",
-    ]
+    ]  # wave 11 is built now
     assert (
         body["escalations"][0].startswith("wave 1 has not ended")
         and body["board"] == dict.fromkeys(BOARD, 0)

--- new file tests/skills/iteration_plan/test_wave_11_end.py (full contents) ---
# ruff: noqa: F811
"""The end of wave 11 (design G13), the board counts in the escalations and the lock order of `status --final`.

The fake GitHub, the approved-run fixture and the helpers are those of the apply tests."""

import iterplan
from lib import apply as applymod
from lib import closeout, journal, state, tables

from tests.skills.test_iteration_plan_return_contract import check_block

from .test_apply import (  # noqa: F401  (pytest fixtures and helpers of the apply tests)
    APPROVED_YES,
    approve,
    go,
    live_box,
    planned,
    run_live,
    set_iteration,
    verb,
    web_issue,
    world,
    write_cards,
)

WEB = "sample-org/web"
TWO = ["wave 8 is not built", "wave 12 is not built"]
NEXT = "install a later increment of the skill, then resume this run"


def walked(run, monkeypatch, through=10):
    """The apply fixture is built straight from files, so its waves 0 to 10 have no receipts: here their end checks hold and the two unbuilt waves have
    their record line, as in a run that walked to wave 11 (the full walk is the replay test)."""
    for w in range(0, through + 1):
        if w != 8:
            monkeypatch.setitem(state.ENDS, w, lambda r: True)
    for w in (8, 12):
        state.append_record(run, f"wave {w} not built in this version")
    return run


def block(capsys, run, *extra, session="s1"):
    """(exit code, the result block of `status`)."""
    code = iterplan.main(
        ["status", "--run", str(run.path), "--session", session, *extra]
    )
    out = capsys.readouterr().out
    return code, (
        check_block(out[out.index("```yaml") :]) if "```yaml" in out else None
    )


def heads(body):
    return [e.split(":")[0] for e in body["escalations"]]


def ready(capsys, run):
    code, line = verb(capsys, run, "ready-check")
    assert code == 0, line


# ---------------------------------------------------------------- the escalations
def test_a_run_with_one_failed_one_drifted_and_one_restricted_row_names_each_and_states_the_counts(
    world, planned, capsys
):
    web_issue(world, 12)["issue_field_values"] = (
        APPROVED_YES  # WEB-12 was approved since planning: drift
    )
    planned.hub.mode["pipeline"] = "error"  # WEB-13's Pipeline fails
    planned.hub.mode["trigger-label"] = "refused"  # WEB-13's label is refused
    go(capsys, planned, code=1)
    code, body = block(capsys, planned)
    assert code == 0 and body["outcome"] == "partial"
    # WEB-12: board-add and assignee re-read (unchanged), iteration written, label, Pipeline, Status and approved drifted;
    # WEB-13: board-add, iteration and assignee written, label restricted, Pipeline failed, Status failed on it, approved restricted on the label
    five = {"written": 4, "unchanged": 2, "closed": 0, "restricted": 2, "mismatches": 6}
    assert closeout.board_counts(planned) == five
    assert body["board"] == five
    text = "\n".join(body["escalations"])
    assert "WEB-13 pipeline: failed" in text
    assert "WEB-12 trigger-label: drift" in text
    assert "WEB-13 trigger-label: the writer's account may not make this write" in text
    counts = [e for e in body["escalations"] if e.startswith("board counts:")]
    assert len(counts) == 1
    assert all(f"{k} {v}" in counts[0] for k, v in five.items())


def test_a_clean_run_adds_no_failed_drift_restricted_or_count_item_at_any_point(
    world, planned, capsys, monkeypatch
):
    walked(planned, monkeypatch)
    # right after apply --approved: wave 11 has not ended, beside the two not-built items
    go(capsys, planned)
    _, body = block(capsys, planned)
    assert (
        heads(body) == ["wave 11 has not ended (unfinished)", *TWO]
        and body["outcome"] == "partial"
    )
    # after ready-check and before status --final: wave 13 has not ended
    ready(capsys, planned)
    _, body = block(capsys, planned)
    assert len(body["escalations"]) == 3 and heads(body)[0].startswith(
        "wave 13 has not ended"
    )
    assert heads(body)[1:] == TWO
    # the block status --final writes
    code, body = block(capsys, planned, "--final")
    assert code == 0
    assert body["outcome"] == "partial" and body["wave"] == 13
    assert body["escalations"] == [
        f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: {NEXT}."
        for n in (8, 12)
    ]
    assert body["next"] == NEXT
    assert (
        body["board"] == closeout.board_counts(planned)
        and body["board"]["mismatches"] == 0
    )
    assert planned.p("result.md").is_file()


def test_the_writers_own_story_and_a_held_back_story_are_never_escalations(
    world, planned, capsys, monkeypatch
):
    walked(planned, monkeypatch)
    import json

    mp = planned.p("plan", "map.json")
    data = json.loads(mp.read_text())
    data["stories"]["WEB-13"]["owner"] = (
        "kim"  # kim is the writer: no approved row for the story
    )
    mp.write_text(json.dumps(data))
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    go(capsys, planned)
    ready(capsys, planned)
    _, body = block(capsys, planned, "--final")
    assert heads(body) == TWO and body["outcome"] == "partial"
    assert "start left" not in "\n".join(body["escalations"])


def test_a_story_the_watcher_would_skip_is_an_escalation_and_a_start_left_story_is_not(
    world, planned, capsys
):
    go(capsys, planned)
    web_issue(world, 12)["assignees"] = []  # the watcher would skip it: unassigned
    code, line = verb(capsys, planned, "ready-check")
    assert code == 1 and "E-ITER-WATCH-NOT-READY" in line
    _, body = block(capsys, planned)
    mine = [
        e
        for e in body["escalations"]
        if e.startswith("WEB-12: the watcher would skip it")
    ]
    assert len(mine) == 1 and "unassigned" in mine[0]


def test_a_repeat_apply_does_not_double_the_counts(world, planned, capsys):
    go(capsys, planned)
    n = len(journal.last_states(planned))
    first = sum(closeout.board_counts(planned).values())
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert len(journal.last_states(planned)) == n
    assert (
        sum(closeout.board_counts(planned).values()) == first
    )  # the last state of each action, not every row


def test_a_failure_fixed_by_a_later_run_stops_escalating(world, planned, capsys):
    planned.hub.mode["pipeline"] = "error"
    go(capsys, planned, code=1)
    assert any("failed" in e for e in block(capsys, planned)[1]["escalations"])
    planned.hub.mode.clear()
    assert (
        verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    )  # the same approval, the world is well again
    ready(capsys, planned)
    _, body = block(capsys, planned)
    assert not any(": failed" in e for e in body["escalations"])


def test_a_journal_with_fewer_columns_than_the_schema_is_read_for_its_states(tmp_path):
    run = state.Run(tmp_path)
    run.p("apply-journal.tsv").write_text(
        "action id\tstate\nA\tintent\nA\tverified\nB\tdrift\n", encoding="utf-8"
    )
    assert journal.last_states(run) == {"A": "verified", "B": "drift"}
    assert closeout.board_counts(run) == {
        "written": 1,
        "unchanged": 0,
        "closed": 0,
        "restricted": 0,
        "mismatches": 1,
    }


def test_a_fresh_run_that_stops_after_wave_10_says_what_waits_not_that_wave_11_is_not_built(
    world, planned, capsys, monkeypatch
):
    walked(planned, monkeypatch, through=9)
    _, body = block(capsys, planned)
    assert not any("wave 11 is not built" in e for e in body["escalations"])
    assert any(
        e.startswith("approval:") for e in body["escalations"]
    )  # nobody approved the plan yet
    assert body["outcome"] == "partial"
    approve(planned)
    _, body = block(capsys, planned)
    assert any(e.startswith("wave 11 has not ended") for e in body["escalations"])
    assert not any("wave 11 is not built" in e for e in body["escalations"])
    assert body["outcome"] == "partial"


# ---------------------------------------------------------------- the lock order of `status --final`
def test_status_final_while_another_session_holds_the_lock_exits_4_and_leaves_no_result_md(
    world, planned, capsys
):
    go(capsys, planned)
    ready(capsys, planned)
    assert not planned.p("result.md").exists()
    code, body = block(capsys, planned, "--final", session="someone-else")
    assert code == 4 and body is None
    assert not planned.p("result.md").exists()  # a refused --final writes nothing
    assert state.record_text(planned).split("\n", 1)[0] != "Status: complete"
    code, body = block(
        capsys, planned, "--final"
    )  # the session that holds the lock may close
    assert code == 0 and planned.p("result.md").is_file()


# ---------------------------------------------------------------- ends_11
def test_ends_11_holds_only_after_a_clean_apply_and_a_clean_ready_check(
    world, planned, capsys
):
    assert not state.ENDS[11](planned)  # no approval
    go(capsys, planned)
    assert not state.ENDS[11](planned)  # no ready-check yet
    ready(capsys, planned)
    assert state.ENDS[11](planned)


def test_ends_11_does_not_hold_with_one_drifted_row(world, planned, capsys):
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
    go(capsys, planned, code=1)
    ready(capsys, planned)
    assert not state.ENDS[11](planned)


def test_ends_11_does_not_hold_when_every_row_is_verified_but_the_count_rule_made_apply_exit_1(
    world, planned, capsys, monkeypatch
):
    real = applymod.count_rule

    def flipped(*a, **k):
        set_iteration(world, 12, "Iteration 3")
        return real(*a, **k)

    monkeypatch.setattr(applymod, "count_rule", flipped)
    go(capsys, planned, code=1)
    assert set(journal.last_states(planned).values()) <= {"verified", "already-correct"}
    ready(capsys, planned)
    assert not state.ENDS[11](planned)


def test_ends_11_goes_stale_when_the_write_plan_is_edited_afterwards(
    world, planned, capsys
):
    go(capsys, planned)
    ready(capsys, planned)
    assert state.ENDS[11](planned)
    rows = tables.read(planned.p("apply-plan.tsv"))
    rows[0] = {**rows[0], "reason": rows[0]["reason"] + " edited"}
    tables.write(planned.p("apply-plan.tsv"), rows)
    assert not state.ENDS[11](planned)


def test_a_second_apply_after_ready_check_needs_ready_check_again(
    world, planned, capsys
):
    go(capsys, planned)
    ready(capsys, planned)
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert not state.ENDS[11](planned)  # the journal is newer than the check
    ready(capsys, planned)
    assert state.ENDS[11](planned)


def test_a_restricted_item_names_who_can_make_the_write_for_its_kind_and_an_open_intent_is_called_interrupted(
    tmp_path,
):
    run = state.Run(tmp_path)
    run.p("apply-journal.tsv").write_text(
        "action id\tstory key\tkind\tstate\tdetail\n"
        "A\tWEB-1\tstatus\trestricted\tneeds the Project\n"
        "B\tWEB-1\ttrigger-label\trestricted\tneeds the repository\n"
        "C\tWEB-2\tassignee-add\tintent\t\n",
        encoding="utf-8",
    )
    items = [t for t, _ in closeout.write_items(run)]
    assert (
        "WEB-1 status: the writer's account may not make this write: ask an owner of the organization"
        in items[0]
    )
    assert "ask a collaborator with write access to the repository" in items[1]
    assert items[2].startswith(
        "WEB-2 assignee-add: interrupted, its call was never settled"
    )
    assert "failed" not in items[2]



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the fix pass changed state.py (`ends_11`: equal file times refuse; no journal is fine only when the approval took every row out of the run), closeout.py (the restricted item names who can make the write for its kind; an open intent is called interrupted), SKILL.md (the first rule: a set value is never overwritten except the two rulings) and test_wave_11_end.py. The whole iteration_plan folder, protocol, return-contract and worker-contract tests passed before this pass (2384). Acceptance run: artifacts/t17-test.log.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index c26e3ec84..f8b3b4325 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -23,7 +23,7 @@ The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/com
 - Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
 - Every run file the session writes starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete`.
 - A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line.
-- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows, never over a value already set; `Approved` is written only by the guarded function and only from the approver's account.
+- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names, and `Approved` is written only by the guarded function and only from the approver's account.
 - The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
 - Resume with `--resume <run-id>`: every wave records input and output hashes, and the run continues at the first unfinished or stale wave.
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index ecc0068f2..2faaf79a0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -50,6 +50,12 @@ JOURNAL_COUNT = {
     "drift": "mismatches",
     "failed": "mismatches",
 }
+PROJECT_KINDS = (
+    "board-add",
+    "iteration",
+    "pipeline",
+    "status",
+)  # the writes that need access to the Project
 CLICKUP_LINE = "ClickUp: not called (not built in this version)"
 NEXT_UNBUILT = "install a later increment of the skill, then resume this run"
 
@@ -155,10 +161,22 @@ def write_items(run: state.Run) -> list:
     for aid, r in rows.items():
         st, key, kind = r["state"], r.get("story key", "?"), r.get("kind", "row")
         detail = render.untrusted_title(r.get("detail", ""), 200)
-        if st in ("failed", "intent"):
-            why = detail or "its call was not settled"
+        if st == "failed":
             action = f"fix what the reason names, then {again}"
-            out.append((f"{key} {kind}: failed ({why}): {action}.", action))
+            out.append(
+                (
+                    f"{key} {kind}: failed ({detail or 'no reason recorded'}): {action}.",
+                    action,
+                )
+            )
+        elif st == "intent":
+            action = f"{again}: it reads the value first and settles the row"
+            out.append(
+                (
+                    f"{key} {kind}: interrupted, its call was never settled: {action}.",
+                    action,
+                )
+            )
         elif st == "drift":
             now = render.untrusted_title(
                 r.get("observed after") or r.get("observed before") or "not set", 100
@@ -171,7 +189,14 @@ def write_items(run: state.Run) -> list:
                 )
             )
         elif st == "restricted":
-            action = "ask an owner of the organization or a collaborator with write access to make the write by hand (restricted-writes.md names who)"
+            who = (
+                "an owner of the organization, or a member the Project grants write access"
+                if kind in PROJECT_KINDS
+                else "a collaborator with write access to the repository"
+            )
+            action = (
+                f"ask {who} to make the write by hand (restricted-writes.md names who)"
+            )
             out.append(
                 (
                     f"{key} {kind}: the writer's account may not make this write: {action}.",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
index 4af46a509..deae3e6fc 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
@@ -891,16 +891,23 @@ def ends_11(run: Run) -> bool:
         writes = {}
     off = {k for k, v in writes.items() if v is False}
     final = journal.last_states(run)
-    for row in tables.read(run.p("apply-plan.tsv")):
-        if row["kind"] in dropped or row["kind"] in off:
-            continue
+    run_rows = [
+        r
+        for r in tables.read(run.p("apply-plan.tsv"))
+        if r["kind"] not in dropped and r["kind"] not in off
+    ]
+    for row in run_rows:
         if final.get(row["action id"]) in (None, "intent", "failed", "drift"):
             return False
     ready = latest(run, "ready-check", 11)
     check, jf = run.p("ready-check.md"), run.p("apply-journal.tsv")
-    if not (ready and ready["status"] == "ok" and check.is_file() and jf.is_file()):
+    if not (ready and ready["status"] == "ok" and check.is_file()):
+        return False
+    if (
+        run_rows and not jf.is_file()
+    ):  # no journal is fine only when the approval took every row out of the run
         return False
-    if check.stat().st_mtime_ns < jf.stat().st_mtime_ns:
+    if jf.is_file() and check.stat().st_mtime_ns <= jf.stat().st_mtime_ns:
         return False
     return qa.plan_stale(run) is None
 
diff --git a/tests/skills/iteration_plan/test_wave_11_end.py b/tests/skills/iteration_plan/test_wave_11_end.py
index be8460847..ebee423a1 100644
--- a/tests/skills/iteration_plan/test_wave_11_end.py
+++ b/tests/skills/iteration_plan/test_wave_11_end.py
@@ -71,8 +71,10 @@ def test_a_run_with_one_failed_one_drifted_and_one_restricted_row_names_each_and
     go(capsys, planned, code=1)
     code, body = block(capsys, planned)
     assert code == 0 and body["outcome"] == "partial"
-    five = closeout.board_counts(planned)
-    assert five["mismatches"] > 0 and five["restricted"] > 0
+    # WEB-12: board-add and assignee re-read (unchanged), iteration written, label, Pipeline, Status and approved drifted;
+    # WEB-13: board-add, iteration and assignee written, label restricted, Pipeline failed, Status failed on it, approved restricted on the label
+    five = {"written": 4, "unchanged": 2, "closed": 0, "restricted": 2, "mismatches": 6}
+    assert closeout.board_counts(planned) == five
     assert body["board"] == five
     text = "\n".join(body["escalations"])
     assert "WEB-13 pipeline: failed" in text
@@ -105,7 +107,10 @@ def test_a_clean_run_adds_no_failed_drift_restricted_or_count_item_at_any_point(
     code, body = block(capsys, planned, "--final")
     assert code == 0
     assert body["outcome"] == "partial" and body["wave"] == 13
-    assert heads(body) == TWO
+    assert body["escalations"] == [
+        f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: {NEXT}."
+        for n in (8, 12)
+    ]
     assert body["next"] == NEXT
     assert (
         body["board"] == closeout.board_counts(planned)
@@ -201,10 +206,12 @@ def test_a_fresh_run_that_stops_after_wave_10_says_what_waits_not_that_wave_11_i
     assert any(
         e.startswith("approval:") for e in body["escalations"]
     )  # nobody approved the plan yet
+    assert body["outcome"] == "partial"
     approve(planned)
     _, body = block(capsys, planned)
     assert any(e.startswith("wave 11 has not ended") for e in body["escalations"])
     assert not any("wave 11 is not built" in e for e in body["escalations"])
+    assert body["outcome"] == "partial"
 
 
 # ---------------------------------------------------------------- the lock order of `status --final`
@@ -279,3 +286,26 @@ def test_a_second_apply_after_ready_check_needs_ready_check_again(
     assert not state.ENDS[11](planned)  # the journal is newer than the check
     ready(capsys, planned)
     assert state.ENDS[11](planned)
+
+
+def test_a_restricted_item_names_who_can_make_the_write_for_its_kind_and_an_open_intent_is_called_interrupted(
+    tmp_path,
+):
+    run = state.Run(tmp_path)
+    run.p("apply-journal.tsv").write_text(
+        "action id\tstory key\tkind\tstate\tdetail\n"
+        "A\tWEB-1\tstatus\trestricted\tneeds the Project\n"
+        "B\tWEB-1\ttrigger-label\trestricted\tneeds the repository\n"
+        "C\tWEB-2\tassignee-add\tintent\t\n",
+        encoding="utf-8",
+    )
+    items = [t for t, _ in closeout.write_items(run)]
+    assert (
+        "WEB-1 status: the writer's account may not make this write: ask an owner of the organization"
+        in items[0]
+    )
+    assert "ask a collaborator with write access to the repository" in items[1]
+    assert items[2].startswith(
+        "WEB-2 assignee-add: interrupted, its call was never settled"
+    )
+    assert "failed" not in items[2]
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T17.AC1 at=tests/skills/iteration_plan/test_wave_11_end.py:75 anchor="states the counts (assert their values)" chk=n,n,n,y family=counts-asserted-against-themselves fix=Assert the literal counts the fixture produces: the test compares the counts item with closeout.board_counts itself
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
