0ae4b56ab43c0c915b84ce62febca67dd48c377d
Review one task for spec compliance.

Task brief: ## Task 15: Write the `approved` rows in `apply`, with the count rule and the exit codes

In `<skill>/scripts/lib/apply.py`, after the other rows of a story are final, build the `ctx` of Task 14 and call `set_approved()` for each `approved` row. An `approved` row whose action id already has a `verified` journal state (a repeat run) is read again, not trusted: `Yes` read back is journaled `already-correct` with no call, anything else is `drift`. A story with no `approved` row in the plan is listed as "start left to a person" (from `plan.start_left` of `plan-writes`) and is not a failure. After all rows, apply the read-back count rule (REQ 7.8, M32), per target iteration: the planned stories whose board Iteration read back equals the target must equal the planned stories minus the stories with a `skipped-closed` row, minus those whose `iteration` row is `restricted`, minus those whose `iteration` row is `left-alone` (a carried-over story keeps its old Iteration), minus those whose `iteration` kind the approval line dropped or the config switched off; each subtraction is listed by key in `apply-log.md`; any other difference exits 1 with `E-ITER-WRITE-FAILED`. Exit codes: 0 when every action's last journal state is `verified`, `already-correct`, `left-alone`, `skipped-closed` or `restricted` and the counts add up (restricted and held-back stories are escalations, outcome `partial`, still exit 0); 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT` when a last state is `failed` or `drift`, an `intent` is unsettled, or the count rule fails. Print the five counts (`written`, `unchanged`, `closed`, `restricted`, `mismatches`) in the `ITERPLAN apply` line, counted from the last journal state per action, and record the receipt inputs and outputs and the approval id.

Tests in `<tests>/test_apply.py`: a full replay of one story to `approved` (all eight kinds) exits 0 with counts that add up; one `drift` makes exit 1 and no `approved` write for that story; a carried-over story whose Iteration stays another value is listed in the subtraction and the counts still add up; the count rule fails when the fake reports a board value other than the target (exit 1 with every row `verified`); a story held back at planning by condition (f) (no `approved` row) is listed and the exit is 0; a closed issue and a read-only repository with a watcher story exit 0 with both escalated and no `failed` row; a repeat `apply --approved` on the same fake world writes nothing and exits 0; an approval removed between runs is `drift` on the repeat run.

Acceptance criteria:
- The cases pass; the exit code of each state combination is asserted.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_approved_guard.py <tests>/test_never_overwrite.py -q` passes.

Depends on: Task 13, Task 14

AC ids (source order):
T15.AC1: The cases pass; the exit code of each state combination is asserted.
T15.AC2: `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_approved_guard.py <tests>/test_never_overwrite.py -q` passes.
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
Start sha: 0ae4b56ab43c0c915b84ce62febca67dd48c377d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 8f8c3996e..5c8587288 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -2388,19 +2388,23 @@ def _apply(ctx: Ctx) -> Result:
         got = applymod.approved_run(run, cfg, _facts(ctx), g, approval, ctx.now)
     except (brief.BriefError, qa.QaRefused) as exc:
         return _refusal(exc)
+    kv = {
+        "mode": "approved",
+        "approval": approval["id"],
+        "rows": got["rows"],
+        "run": got["run"],
+        "not_run": got["not_run"],
+        **got["board"],
+    }
+    if got["exit"]:
+        kv.update(code=got["code"], message=got["message"])
     return Result(
-        "ok",
-        0,
-        {
-            "mode": "approved",
-            "approval": approval["id"],
-            "rows": got["rows"],
-            "run": got["run"],
-            "not_run": got["not_run"],
-            **{k.replace("-", "_"): v for k, v in sorted(got["counts"].items())},
-        },
+        "failed" if got["exit"] else "ok",
+        got["exit"],
+        kv,
+        errors=[f"{got['code']}: {got['message']}"] if got["exit"] else [],
         inputs=["apply-plan.tsv", "approvals.tsv"],
-        outputs=[applymod.LOG]
+        outputs=[applymod.LOG, applymod.RESTRICTED]
         + (["apply-journal.tsv"] if run.p("apply-journal.tsv").is_file() else []),
         extra={"approval": approval["id"]},
     )
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
index 5b44e4c07..22d9ab7ce 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
@@ -10,11 +10,27 @@ from __future__ import annotations
 
 import json
 import re
+from dataclasses import replace
 from datetime import datetime
 from urllib.parse import quote
 
-from . import brief, intake, journal, live, qa, render, review, snapshot, state, tables
+from . import (
+    brief,
+    closeout,
+    intake,
+    journal,
+    live,
+    qa,
+    render,
+    review,
+    rulings,
+    selection,
+    snapshot,
+    state,
+    tables,
+)
 from . import gh as ghmod
+from . import keys as keymod
 
 BLOCKED_BY_KINDS = ("blocked-by", "blocked-by-remove")
 LOG = "apply-log.md"
@@ -274,8 +290,8 @@ WATCHER_PIECES = (
     "status",
 )  # what the watcher reads before it sees `Approved`
 EXECUTED = (
-    BOARD_KINDS + ISSUE_KINDS + FIELD_KINDS
-)  # the kinds this executor writes; `approved` joins it in Task 15
+    BOARD_KINDS + ISSUE_KINDS + FIELD_KINDS + ("approved",)
+)  # the eight kinds this build writes; the two blocked-by kinds stay off
 GOOD_REQUIRES = ("verified", "already-correct", "left-alone")
 INHERIT_REQUIRES = ("restricted", "skipped-closed")
 REFUSED = re.compile(r"\b(403|404)\b")
@@ -291,7 +307,12 @@ PERMISSION = {
     "assignee-add": "write access to the repository (assign issues)",
     "assignee-remove": "write access to the repository (assign issues)",
     "trigger-label": "write access to the repository (label issues)",
+    "approved": "write access to the repository, and the writer's approver rule for it",
 }
+WAIT_TRIES = (
+    6  # the bounded wait for the next whole second of GitHub's clock (condition b)
+)
+WAIT_SECONDS = 0.5
 
 
 def _v(text) -> str:
@@ -303,8 +324,20 @@ class Applier:
     """The rows of one approved run, one story after another: read, decide, journal an intent, write once, read back."""
 
     def __init__(
-        self, run: state.Run, cfg: dict, g, reader: Reader, project: dict, rows: list
+        self,
+        run: state.Run,
+        cfg: dict,
+        g,
+        reader: Reader,
+        project: dict,
+        rows: list,
+        facts: dict | None = None,
+        approval: dict | None = None,
+        all_rows: list | None = None,
     ):
+        self.facts, self.approval = facts or {}, approval
+        self.all_rows = all_rows if all_rows is not None else rows
+        self._edges = None
         self.run, self.cfg, self.g, self.reader, self.project = (
             run,
             cfg,
@@ -380,6 +413,8 @@ class Applier:
                 else "the issue is closed"
             )
             return self.note(row, "skipped-closed", detail=why)
+        if row["kind"] == "approved":
+            return self._approve(row, issue, blocked)
         gone = self.approved_since_planning(row, issue)
         if gone:
             return self.note(row, "drift", detail=gone)
@@ -431,6 +466,184 @@ class Applier:
             )
         return self._write(row, cur)
 
+    # ------------------------------------------------------------ the Approved row
+    def _approved_field(self) -> str:
+        return (self.cfg.get("release") or {}).get("approved_field", "")
+
+    def _approve(self, row: dict, issue: dict, blocked) -> str:
+        """The `approved` row of a story, last of its rows: read again when an earlier run verified it, else guarded and written once."""
+        option = (self.cfg.get("release") or {}).get("approved_option", "")
+        value = live.approved_value(issue, self._approved_field())
+        if (
+            self.prior.get(row["action id"]) == "verified"
+        ):  # a repeat run reads it again, never trusts it
+            if value == option:
+                return self.note(row, "already-correct", before=value, after=value)
+            return self.note(
+                row,
+                "drift",
+                before=value,
+                after=value,
+                detail="an earlier run approved this issue and the approval is not there now",
+            )
+        if (
+            value != ""
+        ):  # approved by someone since planning, or unreadable: never written over
+            return self.note(
+                row,
+                "drift",
+                before=value,
+                detail="the approval cannot be read"
+                if value == "unknown"
+                else "the issue is already approved; the skill never writes over a set value",
+            )
+        if blocked:
+            return self.note(row, blocked[0], detail=blocked[1])
+        if row["restricted"] == "yes":
+            return self.note(
+                row,
+                "restricted",
+                before=value,
+                detail=f"needs {PERMISSION['approved']}; the plan marks the writer as lacking it",
+            )
+        ctx = self._context(row, issue)
+        refusals = ghmod.approved_refusals(replace(ctx, login=self.g.login()))
+        if refusals:
+            code, reason = refusals[0]
+            return self.note(row, "failed", before=value, detail=f"{code}: {reason}")
+        self.note(row, "intent", before=value)
+        tmp = self.run.p("tmp")
+        tmp.mkdir(exist_ok=True)
+        try:
+            res = ghmod.set_approved(self.g, ctx, tmp)
+        except (
+            ghmod.GhError
+        ) as exc:  # the guard read the account and the conditions again and refused
+            return self.note(
+                row, "failed", before=value, detail=f"{exc.code}: {exc.message}"
+            )
+        timed_out = res.rc in (124, 125) or bool(TIMEOUT.search(res.err))
+        if res.rc != 0 and not timed_out:
+            if REFUSED.search(res.err):
+                return self.note(
+                    row,
+                    "restricted",
+                    before=value,
+                    detail=f"needs {PERMISSION['approved']}; GitHub refused: {render.untrusted_title(res.err, 200)}",
+                )
+            return self.note(
+                row,
+                "failed",
+                before=value,
+                detail=f"the call failed: {render.untrusted_title(res.err, 200)}",
+            )
+        after = live.approved_value(
+            self.reader.issue(row, fresh=True), self._approved_field()
+        )
+        if after == option:
+            return self.note(row, "verified", before=value, after=after)
+        if after == "":
+            why = (
+                "the call timed out and the issue is not approved"
+                if timed_out
+                else "the read-back shows the issue is not approved"
+            )
+            return self.note(row, "failed", before=value, after=after, detail=why)
+        return self.note(
+            row,
+            "drift",
+            before=value,
+            after=after,
+            detail="the approval read back is not the configured option",
+        )
+
+    def _story_edges(self) -> list:
+        if self._edges is None:
+            self._edges = live.hard_edges(self.run, self.cfg, self.facts)
+        return self._edges
+
+    def _owner(self, key: str) -> str:
+        data = json.loads(self.run.p("plan", "map.json").read_text(encoding="utf-8"))
+        return (data["stories"].get(key) or {}).get("owner", "")
+
+    def _clock_after(self, row: dict, label_time):
+        """GitHub's clock from a fresh events read; when it is still in the second of the label's event it waits for the next one, a bounded number of tries."""
+        path = f"repos/{row['repository']}/issues/{row['issue']}/events?per_page=1"
+        clock = self.g.read_with_date(path)[1]
+        for _ in range(WAIT_TRIES):
+            if (
+                label_time is None
+                or int(clock.timestamp()) - int(label_time.timestamp()) >= 1
+            ):
+                break
+            self.g.sleep(WAIT_SECONDS)
+            clock = self.g.read_with_date(path)[1]
+        return clock
+
+    def _context(self, row: dict, issue: dict) -> "ghmod.ApprovedCtx":
+        """Every read the guard judges, made now: the account is read again inside set_approved."""
+        cfg, key = self.cfg, row["story key"]
+        repo, number = row["repository"], int(row["issue"])
+        people = {p["id"]: p for p in cfg["people"]}
+        writer = people[cfg["writer"]]
+        owner = people.get(self._owner(key), {})
+        label = (cfg.get("release") or {}).get("trigger_label", "")
+        stamp = live.trigger_time(self.g, repo, number, label)
+        label_time = None if stamp in ("", "unknown") else _time(stamp)
+        clock = self._clock_after(row, label_time)
+        found = snapshot.read_blocked_by(self.g, repo, number)
+        repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
+        prereqs = []
+        for a, b in self._story_edges():
+            if a == key:
+                prefix, n = keymod.parse_key(b)
+                state_now = (
+                    self.g.api_json(f"repos/{repos[prefix]}/issues/{n}") or {}
+                ).get("state", "open")
+                prereqs.append(f"{b}:{'open' if state_now != 'closed' else 'closed'}")
+        release = (self.facts.get("release") or {}).get("approved") or {}
+        return ghmod.ApprovedCtx(
+            login="",
+            writer_login=writer["login"],
+            writer_role=writer["role"],
+            writer_person=writer["id"],
+            owner_person=owner.get("id", ""),
+            owner_login=owner.get("login", ""),
+            plan_hash=state.plan_hash(self.run),
+            approval=self.approval,
+            kind_on=bool(cfg.get("writes", {}).get("approved", True)),
+            story_rows=[
+                {
+                    "action id": r["action id"],
+                    "kind": r["kind"],
+                    "blocks approved": r["blocks approved"],
+                }
+                for r in self.all_rows
+                if r["story key"] == key and r["kind"] != "approved"
+            ],
+            states=dict(self.states),
+            approved_value=live.approved_value(issue, self._approved_field()),
+            label_time=label_time,
+            clock=clock,
+            approver_rule=str(
+                (
+                    (self.facts.get("repositories") or {}).get(keymod.parse_key(key)[0])
+                    or {}
+                ).get("approver_rule", "")
+            ),
+            open_blockers=[]
+            if found is None
+            else [b for b in found if (b or {}).get("state", "open") == "open"],
+            hard_prereqs=prereqs,
+            blocker_read="unknown" if found is None else "ok",
+            assignees=[
+                (a or {}).get("login", "") for a in issue.get("assignees") or []
+            ],
+            repo=repo,
+            number=number,
+            field_id=release.get("field_id", ""),
+        )
+
     def resume(self, rows: list) -> None:
         """Settle each action whose last journal row is `intent` by reading its value: the planned one is `verified`, a third one is `drift`;
         the plan-time value means the write did not happen, so the row stays open and is attempted again in its order."""
@@ -746,11 +959,110 @@ def project_of(g, cfg: dict, facts: dict) -> dict:
     return project
 
 
+def start_left(run: state.Run) -> list:
+    """The lines `plan-writes` recorded for the stories it planned no `approved` row for ("<key>: start left to a person: <reason>")."""
+    done = [
+        r
+        for r in state.receipts(run)
+        if r["verb"] == "plan-writes" and r["status"] == "ok"
+    ]
+    return list(done[-1]["extra"].get("start_left", [])) if done else []
+
+
+def count_rule(
+    run: state.Run,
+    cfg: dict,
+    facts: dict,
+    reader: Reader,
+    all_rows: list,
+    approval: dict,
+) -> list:
+    """The read-back count rule (REQ 7.8), per target iteration: the planned stories whose board Iteration now equals their target must be the
+    planned stories minus those with a `skipped-closed` row, an `iteration` row that is `restricted` or `left-alone`, or no iteration row because
+    the approval dropped the kind or the config switched it off. A story's target is the run's iteration, or the title of its `move` ruling.
+    Each subtraction is listed by key in `apply-log.md`. Returns the problems (empty when it adds up)."""
+    default = (facts.get("iteration") or {}).get("title", "")
+    targets = {k: default for k in {r["story key"] for r in all_rows}}
+    targets.update(
+        {
+            k: t
+            for k, t in selection.iteration_moves(
+                rulings.read_effective(run), cfg
+            ).items()
+            if k in targets
+        }
+    )
+    states = journal.last_states(run)
+    off = set(filter(None, (approval or {}).get("without", "").split(",")))
+    off |= {k for k, v in (cfg.get("writes") or {}).items() if not v}
+    board, _fields = reader.board(fresh=True)
+    problems = []
+    for target in sorted(set(targets.values())):
+        stories = sorted(
+            (k for k, t in targets.items() if t == target), key=keymod.parse_key
+        )
+        expected, listed = [], []
+        for key in stories:
+            mine = [r for r in all_rows if r["story key"] == key]
+            it = next((r for r in mine if r["kind"] == "iteration"), None)
+            why = None
+            if any(states.get(r["action id"]) == "skipped-closed" for r in mine):
+                why = "it has a skipped-closed row"
+            elif "iteration" in off or it is None:
+                why = "its iteration kind was dropped by the approval or switched off"
+            elif states.get(it["action id"]) == "restricted":
+                why = "its iteration row is restricted"
+            elif states.get(it["action id"]) == "left-alone":
+                why = "its iteration row is left alone (a carried-over story keeps its old Iteration)"
+            if why:
+                listed.append(f"- count rule: {key} is not counted: {why}")
+            else:
+                expected.append(key)
+        at_target = [
+            k for k in expected if (board.get(k) or {}).get("iteration") == target
+        ]
+        name = render.untrusted_title(target)
+        log(
+            run,
+            f"- count rule: {len(at_target)} of {len(expected)} counted stories are in {name} ({len(stories)} planned)",
+        )
+        for ln in listed:
+            log(run, ln)
+        problems += [
+            f"{k} is not in {name} on the board" for k in expected if k not in at_target
+        ]
+    return problems
+
+
+def verdict(run: state.Run, problems: list) -> tuple:
+    """(exit code, error code, message): 0 when every action ends well and the counts add up; 1 with E-ITER-WRITE-DRIFT or E-ITER-WRITE-FAILED otherwise."""
+    final = journal.last_states(run)
+    failed = sorted(a for a, s in final.items() if s in ("failed", "intent"))
+    drifted = sorted(a for a, s in final.items() if s == "drift")
+    if failed or problems:
+        why = []
+        if failed:
+            why.append(f"{len(failed)} action(s) failed or are unsettled")
+        if drifted:
+            why.append(f"{len(drifted)} drifted")
+        why += problems
+        return 1, "E-ITER-WRITE-FAILED", "; ".join(why)
+    if drifted:
+        return (
+            1,
+            "E-ITER-WRITE-DRIFT",
+            f"{len(drifted)} action(s) found a value that changed since planning",
+        )
+    return 0, "", ""
+
+
 def approved_run(
     run: state.Run, cfg: dict, facts: dict, g, approval: dict, now: datetime
 ) -> dict:
-    """An approved run: the Project is resolved first (a refusal writes nothing), rows taken out are listed, then each row is attempted."""
-    keep, out = filtered(plan_rows(run), cfg, approval)
+    """An approved run: the Project is resolved first (a refusal writes nothing), rows taken out are listed, then each row is attempted,
+    the count rule is applied and the exit code follows from the last journal state of every action."""
+    all_rows = plan_rows(run)
+    keep, out = filtered(all_rows, cfg, approval)
     project = project_of(g, cfg, facts)
     log(
         run,
@@ -759,9 +1071,13 @@ def approved_run(
     )
     for r, why in out:
         log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
+    for line in start_left(
+        run
+    ):  # a story with no approved row is a person's to start, never a failure
+        log(run, f"- {render.untrusted_title(line, 300)}")
     reader = Reader(g, cfg)
     reader.board()
-    applier = Applier(run, cfg, g, reader, project, keep)
+    applier = Applier(run, cfg, g, reader, project, keep, facts, approval, all_rows)
     applier.resume(keep)
     for r in keep:
         if r["action id"] in applier.settled:
@@ -771,12 +1087,18 @@ def approved_run(
         else:
             log(
                 run,
-                f"- not attempted: {r['action id']} {r['story key']} {r['kind']}: no executor in this build step",
+                f"- not attempted: {r['action id']} {r['story key']} {r['kind']}: this version does not write it",
             )
+    problems = count_rule(run, cfg, facts, reader, all_rows, approval)
     write_restricted(run, now)
+    code, error, message = verdict(run, problems)
     return {
         "rows": len(keep) + len(out),
         "run": len(keep),
         "not_run": len(out),
         "counts": applier.counts,
+        "board": closeout.board_counts(run),
+        "exit": code,
+        "code": error,
+        "message": message,
     }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index 6b2c9a4a4..4d80d1c0c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -111,7 +111,8 @@ def published(run: state.Run) -> str | None:
 
 
 def board_counts(run: state.Run) -> dict:
-    """The five counts of the apply journal: written, unchanged, closed, restricted and mismatches. A journal row `left-alone` counts nowhere."""
+    """The five counts of the apply journal, from the last state of each action: written, unchanged, closed, restricted and mismatches.
+    A row `left-alone` or `intent` counts nowhere."""
     counts = dict.fromkeys(BOARD_KEYS, 0)
     p = run.p("apply-journal.tsv")
     if p.is_file():
@@ -119,10 +120,17 @@ def board_counts(run: state.Run) -> dict:
         head = lines[0].split("\t") if lines else []
         if "state" in head:
             i = head.index("state")
-            for ln in lines[1:]:
+            a = head.index("action id") if "action id" in head else None
+            last: dict = {}
+            for n, ln in enumerate(lines[1:]):
                 cells = ln.split("\t")
-                if len(cells) > i and cells[i] in JOURNAL_COUNT:
-                    counts[JOURNAL_COUNT[cells[i]]] += 1
+                if len(cells) > i:
+                    last[cells[a] if a is not None and len(cells) > a else n] = cells[
+                        i
+                    ]  # the last row of an action is its state
+            for st in last.values():
+                if st in JOURNAL_COUNT:
+                    counts[JOURNAL_COUNT[st]] += 1
     return counts
 
 
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index 278a04159..0e4f04bc8 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -214,7 +214,8 @@ def set_iteration(world, number, title):
 def world(request):
     """WEB-12 is on the board with no Iteration, WEB-13 is not on the board, WEB-123 and DOCS-5 are in Iteration 3.
 
-    An indirect parameter changes WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board)."""
+    An indirect parameter changes WEB-12: `assignees` (its assignee logins), `nodes` (its other field values on the board),
+    `iteration` (its Iteration on the board), `blocked` (the blockers GitHub lists for it)."""
     opts = getattr(request, "param", {})
     w = World()
     w.issues["sample-org/web"] = [
@@ -230,11 +231,15 @@ def world(request):
             ] = []  # the approval can be read: nothing is approved
     first = bare_item(12)
     first["fieldValues"]["nodes"] = list(opts.get("nodes", []))
+    if opts.get("blocked"):
+        w.blocked[(WEB_ISSUES, 12)] = opts["blocked"]
     w.board = [
         first,
         item(123, "sample-org/web", "Iteration 3"),
         item(5, "sample-org/docs", "Iteration 3"),
     ]
+    if opts.get("iteration"):
+        set_iteration(w, 12, opts["iteration"])
     for node in w.board:  # the item ids of a real Project hold no slash
         node["id"] = node["id"].replace("/", "-")
     return w
@@ -247,14 +252,23 @@ class Hub:
     def __init__(self, world):
         self.world, self.mode, self.labels = world, {}, {TRIGGER}
 
+    @staticmethod
+    def slot(path):
+        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)", path)
+        return m.group(1), int(m.group(2))
+
     def rest(self, args):
         """POST or DELETE of assignees, POST of labels: applied to the issue the world holds, answered like GitHub answers."""
         method, path, file = args[2], args[3], args[5]
-        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)/(assignees|labels)$", path)
+        m = re.match(
+            r"repos/([^/]+/[^/]+)/issues/(\d+)/(assignees|labels|issue-field-values)$",
+            path,
+        )
         repo, number, what = m.group(1), int(m.group(2)), m.group(3)
         name = {
             "assignees": "assignee-" + ("add" if method == "POST" else "remove"),
             "labels": "trigger-label",
+            "issue-field-values": "approved",
         }[what]
         body = json.loads(open(file, encoding="utf-8").read())
         if self.fail(name):
@@ -264,6 +278,22 @@ class Hub:
         if mode != "lost":
             if what == "labels":
                 issue["labels"] += [{"name": x} for x in body["labels"]]
+                self.world.events.setdefault((repo, number), []).append(
+                    {
+                        "event": "labeled",
+                        "label": {"name": body["labels"][0]},
+                        "created_at": self.LABELED_AT,
+                    }
+                )
+            elif what == "issue-field-values":
+                issue["issue_field_values"] = [
+                    {
+                        "issue_field_name": "Approved",
+                        "single_select_option": {
+                            "name": body["issue_field_values"][0]["value"]
+                        },
+                    }
+                ]
             elif method == "POST" and mode != "unassignable":
                 issue["assignees"] += [{"login": x} for x in body["assignees"]]
             elif method == "DELETE":
@@ -273,7 +303,18 @@ class Hub:
                 ]
         return self.raised(name) or self.reply(name, issue)
 
+    CLOCK = "Sat, 12 Dec 2026 06:00:00 GMT"  # GitHub's clock in every answer; the labels it adds are dated a minute earlier
+    LABELED_AT = "2026-12-12T05:59:00Z"
+
     def handle(self, args):
+        if args[:2] == [
+            "api",
+            "-i",
+        ]:  # a read with the headers: only the Date matters to the skill
+            body = json.dumps(self.world.events.get(self.slot(args[2]), []) or [])
+            return ghmod.Result(
+                0, f"HTTP/2.0 200 OK\r\nDate: {self.CLOCK}\r\n\r\n{body}", ""
+            )
         if args[:1] == ["api"] and "-X" in args:
             self.world.calls.append(list(args))
             return self.rest(args)
@@ -417,6 +458,7 @@ def planned(world, live_box, capsys, monkeypatch):
     facts = json.loads(live_box.p("facts.json").read_text())
     facts["writer"] = {"person": cfg["writer"]}
     facts["project"] = {"id": "PVT_sample", "title": "Sample board", "number": 3}
+    facts["release"]["approved"] = {"field_id": "IF_approved", "option": "Yes"}
     live_box.p("facts.json").write_text(json.dumps(facts))
     login = next(p["login"] for p in cfg["people"] if p["id"] == cfg["writer"])
     account = {"login": login}
@@ -427,6 +469,8 @@ def planned(world, live_box, capsys, monkeypatch):
         done = hub.handle(args)
         if done is not None:
             return done
+        if args[:2] == ["api", "user"] and "--jq" in args:  # Gh.login()
+            return ghmod.Result(0, account["login"] + "\n", "")
         if args[:2] == ["api", "user"]:
             return ghmod.Result(
                 0, json.dumps({"login": account["login"], "id": 1, "type": "User"}), ""
@@ -512,7 +556,7 @@ def test_an_approved_run_passes_every_check_and_logs_the_line_neutral_and_the_dr
 ):
     approve(planned, without="iteration")
     code, line = verb(capsys, planned, "apply", "--approved", "A1")
-    assert code == 0 and "mode=approved" in line and "approval=A1" in line, line
+    assert code == 1 and "mode=approved" in line and "approval=A1" in line, line
     log = planned.p("apply-log.md").read_text(encoding="utf-8")
     assert log.startswith("# Apply log\n") and "approval A1" in log
     assert "‮" not in log and "`" not in log
@@ -645,7 +689,7 @@ def test_a_kind_the_config_switched_off_and_a_kind_the_approval_dropped_are_list
     planned.p("config.lock.json").write_text(json.dumps(cfg))
     approve(planned, without="iteration")
     code, line = verb(capsys, planned, "apply", "--approved", "A1")
-    assert code == 0 and "not_run=" in line, line
+    assert code == 1 and "not_run=" in line, line
     log = planned.p("apply-log.md").read_text(encoding="utf-8")
     assert "board-add: the config switches board-add off" in log
     assert "iteration: the approval dropped iteration (without)" in log
@@ -681,10 +725,11 @@ def final_of(run, key, kind):
     return journal.last_states(run).get(plan[0]["action id"])
 
 
-def go(capsys, run, aid="A1", **kw):
+def go(capsys, run, aid="A1", code=0, **kw):
+    """Approve and run `apply --approved`; the exit code is asserted (0 unless the case says a row failed or drifted)."""
     approve(run, aid, **kw)
-    code, line = verb(capsys, run, "apply", "--approved", aid)
-    assert code == 0, line
+    got, line = verb(capsys, run, "apply", "--approved", aid)
+    assert got == code, line
     return line
 
 
@@ -704,17 +749,21 @@ def shapes(world):
 E12, E13 = "PVTI_sample-org-web_12", "PVTI_sample-org-web_13"
 LABELS12 = ("POST", "repos/sample-org/web/issues/12/labels")
 LABELS13 = ("POST", "repos/sample-org/web/issues/13/labels")
+APPROVED12 = ("POST", "repos/sample-org/web/issues/12/issue-field-values")
+APPROVED13 = ("POST", "repos/sample-org/web/issues/13/issue-field-values")
 CLEAN = [  # a whole run on the fixture, in the order of the plan: WEB-12 then WEB-13
     ("item-edit", E12, "F_iter", "IT4"),
     LABELS12,
     ("item-edit", E12, "F_pipe", "P_tree"),
     ("item-edit", E12, "F_status", "S_ready"),
+    APPROVED12,
     ("item-add", "sample-org/web/issues/13"),
     ("item-edit", E13, "F_iter", "IT4"),
     ("POST", "repos/sample-org/web/issues/13/assignees"),
     LABELS13,
     ("item-edit", E13, "F_pipe", "P_tree"),
     ("item-edit", E13, "F_status", "S_ready"),
+    APPROVED13,
 ]
 
 
@@ -796,7 +845,7 @@ def test_a_timeout_that_changed_nothing_is_failed_and_not_tried_again(
 ):
     planned.hub.mode["board-add"] = "lost"
     planned.hub.mode["iteration"] = "timeout"  # the edit is applied, then times out
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert len(item_calls(world, "item-add")) == 1  # never retried
     assert final_of(planned, "WEB-13", "board-add") == "failed"  # the add did not take
     assert (
@@ -811,7 +860,7 @@ def test_a_third_observed_value_is_drift_and_no_write_follows(world, planned, ca
     set_iteration(
         world, 12, "Iteration 5"
     )  # changed on the board after the plan was made
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-12", "iteration") == "drift"
     assert not [c for c in iteration_edits(world) if c[3] == "PVTI_sample-org-web_12"]
     assert (
@@ -821,7 +870,7 @@ def test_a_third_observed_value_is_drift_and_no_write_follows(world, planned, ca
 
 def test_a_value_that_is_a_third_one_after_the_write_is_drift(world, planned, capsys):
     planned.hub.mode["iteration"] = "third"
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-12", "iteration") == "drift"
 
 
@@ -892,7 +941,7 @@ def test_a_row_whose_requirement_failed_is_failed_with_the_reason_and_no_call(
     world, planned, capsys
 ):
     planned.hub.mode["board-add"] = "error"
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-13", "board-add") == "failed"
     assert final_of(planned, "WEB-13", "iteration") == "failed"
     reason = [
@@ -908,7 +957,7 @@ def test_the_item_edit_is_never_made_for_an_issue_that_is_not_on_the_board(
     world, planned, capsys
 ):
     planned.hub.mode["board-add"] = "lost"  # the add answers ok and applies nothing
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-13", "board-add") == "failed"
     assert final_of(planned, "WEB-13", "iteration") == "failed"
     assert [c[3] for c in iteration_edits(world)] == ["PVTI_sample-org-web_12"]
@@ -917,7 +966,7 @@ def test_the_item_edit_is_never_made_for_an_issue_that_is_not_on_the_board(
 def test_a_row_whose_requirement_was_taken_out_of_the_run_is_failed_not_written(
     world, planned, capsys
 ):
-    go(capsys, planned, without="board-add")
+    go(capsys, planned, code=1, without="board-add")
     assert final_of(planned, "WEB-13", "board-add") is None
     assert final_of(planned, "WEB-13", "iteration") == "failed"
     assert item_calls(world, "item-add") == []
@@ -968,7 +1017,7 @@ def test_a_move_row_naming_an_iteration_the_board_does_not_list_is_failed_with_n
     world, planned, capsys
 ):
     make_move(planned, capsys, "Iteration 99")
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-123", "iteration") == "failed"
     detail = [
         r["detail"]
@@ -1020,7 +1069,7 @@ def test_a_read_that_raises_while_reading_back_leaves_the_row_failed_and_the_run
         return real(self, row, fresh)
 
     monkeypatch.setattr(applymod.Reader, "current", current)
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-12", "iteration") == "failed"
     assert (
         final_of(planned, "WEB-13", "iteration") == "verified"
@@ -1100,7 +1149,7 @@ def test_a_login_github_does_not_assign_is_failed_not_verified(world, planned, c
     planned.hub.mode["assignee-add"] = (
         "unassignable"  # the answer is ok and the login is not in it
     )
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-13", "assignee-add") == "failed"
     detail = [
         r["detail"]
@@ -1108,7 +1157,9 @@ def test_a_login_github_does_not_assign_is_failed_not_verified(world, planned, c
         if r["kind"] == "assignee-add" and r["state"] == "failed"
     ][0]
     assert "did not assign" in detail and logins(world, 13) == []
-    assert shapes(world) == without(LABELS13)  # the label row requires the assignee row
+    assert shapes(world) == without(
+        LABELS13, APPROVED13
+    )  # the label and approved rows require the assignee row
 
 
 @pytest.mark.parametrize(
@@ -1146,13 +1197,13 @@ def test_a_removal_that_the_issue_ignores_is_failed(world, planned, capsys):
         run_live(planned, capsys)[0] == 0
         and verb(capsys, planned, "plan-writes")[0] == 0
     )
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-12", "assignee-remove") == "failed"
     assert logins(world, 12) == ["lou-sample"]
     assert shapes(world) == [
         CLEAN[0],
         ("DELETE", "repos/sample-org/web/issues/12/assignees"),
-        *without(LABELS12)[1:],
+        *without(LABELS12, APPROVED12)[1:],
     ]
 
 
@@ -1178,7 +1229,7 @@ def test_a_label_the_repository_lacks_is_failed_with_no_write_call(
     world, planned, capsys
 ):
     planned.hub.labels = set()
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-12", "trigger-label") == "failed"
     assert [
         r["detail"]
@@ -1191,7 +1242,7 @@ def test_a_label_the_repository_lacks_is_failed_with_no_write_call(
     assert (
         final_of(planned, "WEB-12", "pipeline") == "verified"
     )  # the Pipeline does not need the label row
-    assert shapes(world) == without(LABELS12, LABELS13)
+    assert shapes(world) == without(LABELS12, LABELS13, APPROVED12, APPROVED13)
 
 
 def test_pipeline_and_status_are_written_from_empty_and_none_is_never_written(
@@ -1244,7 +1295,9 @@ def test_a_status_that_is_set_to_another_word_is_left_alone_and_never_written(
         for c in item_calls(world, "item-edit")
         if c[3] == "PVTI_sample-org-web_12" and "F_status" in c
     ]
-    assert shapes(world) == without(("item-edit", E12, "F_status", "S_ready"))
+    assert shapes(world) == without(
+        ("item-edit", E12, "F_status", "S_ready"), APPROVED12
+    )  # the story has no approved row: its status is left alone
 
 
 def test_the_pipeline_option_none_is_never_resolved_to_a_write(planned):
@@ -1269,7 +1322,7 @@ def test_a_story_approved_after_planning_gets_drift_on_every_watcher_row_and_no_
     web_issue(world, 12)["issue_field_values"] = (
         APPROVED_YES  # approved by someone since the plan was made
     )
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     mine = states_of(planned, "WEB-12")
     assert mine["trigger-label"] == mine["pipeline"] == mine["status"] == "drift"
     assert mine["iteration"] == "verified"  # not a watcher piece
@@ -1290,12 +1343,13 @@ def test_a_story_approved_after_planning_gets_drift_on_every_watcher_row_and_no_
         LABELS12,
         ("item-edit", E12, "F_pipe", "P_tree"),
         ("item-edit", E12, "F_status", "S_ready"),
+        APPROVED12,
     )
 
 
 def test_an_approval_that_cannot_be_read_counts_as_approved(world, planned, capsys):
     del web_issue(world, 12)["issue_field_values"]
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
     why = [
         r["detail"]
@@ -1307,6 +1361,7 @@ def test_an_approval_that_cannot_be_read_counts_as_approved(world, planned, caps
         LABELS12,
         ("item-edit", E12, "F_pipe", "P_tree"),
         ("item-edit", E12, "F_status", "S_ready"),
+        APPROVED12,
     )
     assert (
         states_of(planned, "WEB-12")["pipeline"]
@@ -1374,7 +1429,7 @@ def test_an_assignee_answer_with_nothing_in_it_is_failed_even_when_the_read_back
     world, planned, capsys
 ):
     planned.hub.mode["assignee-add"] = "empty"
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert final_of(planned, "WEB-13", "assignee-add") == "failed"
     detail = [
         r["detail"]
@@ -1382,7 +1437,7 @@ def test_an_assignee_answer_with_nothing_in_it_is_failed_even_when_the_read_back
         if r["kind"] == "assignee-add" and r["state"] == "failed"
     ][0]
     assert "no assignee list" in detail and len(api_calls(world, "assignees")) == 1
-    assert shapes(world) == without(LABELS13)
+    assert shapes(world) == without(LABELS13, APPROVED13)
 
 
 def test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_written_again(
@@ -1408,7 +1463,9 @@ def test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_writte
         "labels"
     ] = []  # the watcher took the trigger label off after picking the story up
     n = len(write_calls(world))
-    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    assert (
+        verb(capsys, planned, "apply", "--approved", "A1")[0] == 1
+    )  # a drift is exit 1
     assert states_of(planned, "WEB-12")["trigger-label"] == "drift"
     assert (
         len(write_calls(world)) == n
@@ -1481,7 +1538,7 @@ def test_an_intent_that_finds_a_third_value_is_drift_and_nothing_is_written_for_
 ):
     aid = interrupt(planned, "WEB-12", "iteration")
     set_iteration(world, 12, "Iteration 5")
-    go(capsys, planned)
+    go(capsys, planned, code=1)
     assert history(planned, aid) == ["intent", "drift"]
     assert not [c for c in iteration_edits(world) if c[3] == E12]
 
@@ -1494,7 +1551,9 @@ def test_an_open_intent_for_an_assignee_is_settled_by_the_set_rule(
         {"login": "lou-sample"},
         {"login": "max-sample"},
     ]  # added, and another beside it
-    go(capsys, planned)
+    go(
+        capsys, planned, code=1
+    )  # the co-assignee blocks the approved row: condition (g)
     assert history(planned, aid) == ["intent", "verified"]
     assert api_calls(world, "assignees") == []
 
@@ -1505,7 +1564,7 @@ def test_a_row_an_earlier_run_verified_is_never_written_again_even_when_its_valu
     go(capsys, planned)
     set_iteration(world, 12, "")  # someone put the plan-time value back
     n = len(write_calls(world))
-    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 1
     assert final_of(planned, "WEB-12", "iteration") == "drift"
     assert len(write_calls(world)) == n
 
@@ -1522,8 +1581,8 @@ def test_restricted_writes_lists_each_restricted_row_with_the_permission_the_ref
     assert "ghp_" not in text and "\u202e" not in text and "`" not in text
     assert "token removed" in text
     assert (
-        text.count("\n- ") == 4 and text.count("- WEB-13 ") == 4
-    )  # board-add, and the iteration, pipeline and status rows that require it
+        text.count("\n- ") == 5 and text.count("- WEB-13 ") == 5
+    )  # board-add, and the iteration, pipeline, status and approved rows that require it
 
 
 def test_restricted_writes_says_so_when_nothing_was_restricted_and_is_written_every_run(
@@ -1554,3 +1613,261 @@ def test_only_apply_writes_restricted_writes_md():
         "restricted-writes"
         in driver.split('register(\n    "apply",')[1].split("\n)\n")[0]
     )
+
+
+# ---------------------------------------------------------------- the Approved rows, the count rule and the exit codes
+FIVE = {"written": 12, "unchanged": 2, "closed": 0, "restricted": 0, "mismatches": 0}
+
+
+def test_a_full_run_of_every_kind_exits_0_and_the_five_counts_add_up(
+    world, planned, capsys
+):
+    line = go(capsys, planned)
+    assert closeout.board_counts(planned) == FIVE
+    for word, n in FIVE.items():
+        assert f"{word}={n}" in line, line
+    final = journal.last_states(planned)
+    assert len(final) == 14 and set(final.values()) <= {"verified", "already-correct"}
+    kinds = {r["kind"] for r in tables.read(planned.p("apply-plan.tsv"))}
+    assert kinds == {
+        "board-add",
+        "iteration",
+        "assignee-add",
+        "trigger-label",
+        "pipeline",
+        "status",
+        "approved",
+    }
+    for key in ("WEB-12", "WEB-13"):
+        assert (
+            logins(world, 13) == ["lou-sample"]
+            and states_of(planned, key)["approved"] == "verified"
+        )
+    assert (
+        "count rule: 2 of 2 counted stories are in Iteration 4"
+        in planned.p("apply-log.md").read_text()
+    )
+
+
+def test_a_story_approved_after_planning_gets_drift_on_its_approved_row_and_the_exit_is_1_with_the_drift_code(
+    world, planned, capsys
+):
+    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
+    line = go(capsys, planned, code=1)
+    assert (
+        "E-ITER-WRITE-DRIFT" in line
+        and states_of(planned, "WEB-12")["approved"] == "drift"
+    )
+    assert APPROVED12 not in shapes(world) and APPROVED13 in shapes(
+        world
+    )  # the other story is approved
+
+
+@pytest.mark.parametrize("world", [{"iteration": "Iteration 3"}], indirect=True)
+def test_a_story_whose_iteration_stays_another_value_is_listed_in_the_subtraction_and_the_counts_add_up(
+    world, planned, capsys
+):
+    line = go(capsys, planned)
+    assert states_of(planned, "WEB-12")["iteration"] == "left-alone"
+    log = planned.p("apply-log.md").read_text()
+    assert "count rule: WEB-12 is not counted: its iteration row is left alone" in log
+    assert "count rule: 1 of 1 counted stories are in Iteration 4" in log
+    assert "E-ITER" not in line
+
+
+def test_the_count_rule_fails_when_the_board_reads_another_value_even_with_every_row_verified(
+    world, planned, capsys, monkeypatch
+):
+    real = applymod.count_rule
+
+    def flipped(*a, **k):
+        set_iteration(
+            world, 12, "Iteration 3"
+        )  # the board changes after the read-back of the row
+        return real(*a, **k)
+
+    monkeypatch.setattr(applymod, "count_rule", flipped)
+    line = go(capsys, planned, code=1)
+    assert (
+        "E-ITER-WRITE-FAILED" in line
+        and "WEB-12 is not in Iteration 4 on the board" in line
+    )
+    assert set(journal.last_states(planned).values()) <= {"verified", "already-correct"}
+
+
+@pytest.mark.parametrize(
+    "world",
+    [
+        {
+            "blocked": [
+                {
+                    "number": 9,
+                    "state": "open",
+                    "repository_url": "https://api.github.com/repos/sample-org/web",
+                }
+            ]
+        }
+    ],
+    indirect=True,
+)
+def test_a_story_held_back_at_planning_by_an_open_blocker_has_no_approved_row_is_listed_and_the_exit_is_0(
+    world, planned, capsys
+):
+    kinds = {
+        r["kind"]
+        for r in tables.read(planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-12"
+    }
+    assert (
+        "approved" not in kinds and "trigger-label" in kinds
+    )  # held back, not dropped
+    receipt = [r for r in state.receipts(planned) if r["verb"] == "plan-writes"][-1]
+    listed = [
+        x
+        for x in receipt["extra"]["start_left"]
+        if x.startswith("WEB-12: start left to a person")
+    ]
+    assert listed and "waits for" in listed[0]
+    go(capsys, planned)
+    assert APPROVED12 not in shapes(world) and APPROVED13 in shapes(world)
+    log = planned.p("apply-log.md").read_text(encoding="utf-8")
+    assert (
+        "- WEB-12: start left to a person: waits for" in log
+    )  # apply lists it too, and it is not a failure
+
+
+def test_a_closed_issue_and_a_read_only_repository_exit_0_both_escalated_with_no_failed_row(
+    world, planned, capsys
+):
+    world.issues["sample-org/web"][2]["state"] = "closed"  # WEB-13
+    planned.hub.mode["trigger-label"] = "refused"  # the label on WEB-12 is refused
+    line = go(capsys, planned)
+    final = journal.last_states(planned)
+    assert "skipped-closed" in final.values() and "restricted" in final.values()
+    assert "failed" not in final.values() and "drift" not in final.values()
+    assert (
+        states_of(planned, "WEB-12")["approved"] == "restricted"
+    )  # it requires the label row
+    five = closeout.board_counts(planned)
+    assert five["closed"] > 0 and five["restricted"] > 0 and five["mismatches"] == 0
+    assert all(f"{k}={v}" in line for k, v in five.items()), line
+    assert (
+        "WEB-13 is not counted: it has a skipped-closed row"
+        in planned.p("apply-log.md").read_text()
+    )
+
+
+def test_an_approval_removed_between_runs_is_drift_on_the_repeat_run(
+    world, planned, capsys
+):
+    go(capsys, planned)
+    web_issue(world, 12)["issue_field_values"] = []  # someone took the approval off
+    n = len(write_calls(world))
+    code, line = verb(capsys, planned, "apply", "--approved", "A1")
+    assert code == 1 and "E-ITER-WRITE-DRIFT" in line
+    assert states_of(planned, "WEB-12")["approved"] == "drift"
+    assert len(write_calls(world)) == n  # the approval is not written again
+
+
+@pytest.mark.parametrize(
+    "states,problems,code,error",
+    [
+        (
+            [
+                "verified",
+                "already-correct",
+                "left-alone",
+                "skipped-closed",
+                "restricted",
+            ],
+            [],
+            0,
+            "",
+        ),
+        (["verified", "failed"], [], 1, "E-ITER-WRITE-FAILED"),
+        (["verified", "drift"], [], 1, "E-ITER-WRITE-DRIFT"),
+        (["failed", "drift"], [], 1, "E-ITER-WRITE-FAILED"),
+        (["verified", "intent"], [], 1, "E-ITER-WRITE-FAILED"),
+        (
+            ["verified", "already-correct"],
+            ["WEB-1 is not in Iteration 4 on the board"],
+            1,
+            "E-ITER-WRITE-FAILED",
+        ),
+        ([], [], 0, ""),
+    ],
+)
+def test_the_exit_code_of_each_state_combination(run, states, problems, code, error):
+    for n, st in enumerate(states):
+        journal.append(
+            run,
+            {
+                "action id": f"a-{n}",
+                "story key": "WEB-1",
+                "kind": "board-add",
+                "state": st,
+            },
+            NOW,
+        )
+    got = applymod.verdict(run, problems)
+    assert got[0] == code and got[1] == error
+
+
+@pytest.mark.parametrize(
+    "world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
+)
+def test_a_full_replay_with_all_eight_kinds_exits_0_and_the_counts_add_up(
+    world, planned, capsys
+):
+    add_ruling(planned, "assignee-remove", "WEB-12", "max-sample", "R9")
+    assert (
+        run_live(planned, capsys)[0] == 0
+        and verb(capsys, planned, "plan-writes")[0] == 0
+    )
+    kinds = {
+        r["kind"]
+        for r in tables.read(planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-12"
+    }
+    assert kinds == {
+        "board-add",
+        "iteration",
+        "assignee-remove",
+        "assignee-add",
+        "trigger-label",
+        "pipeline",
+        "status",
+        "approved",
+    }  # the eight kinds this build writes, on one story
+    line = go(capsys, planned)
+    mine = states_of(planned, "WEB-12")
+    assert set(mine) == kinds and set(mine.values()) <= {"verified", "already-correct"}
+    assert mine["approved"] == mine["assignee-remove"] == "verified"
+    assert logins(world, 12) == ["lou-sample"]
+    five = closeout.board_counts(planned)
+    assert (
+        sum(five.values()) == len(journal.last_states(planned))
+        and five["mismatches"] == 0
+    )
+    assert all(f"{k}={v}" in line for k, v in five.items())
+
+
+def test_the_count_rule_counts_a_moved_story_against_its_own_target(
+    world, planned, capsys, monkeypatch
+):
+    make_move(planned, capsys, "Iteration 5")
+    go(capsys, planned)
+    assert (
+        "1 of 1 counted stories are in Iteration 5 (1 planned)"
+        in planned.p("apply-log.md").read_text()
+    )
+    # a moved story the board does not show in its target fails the rule, every row being verified
+    real = applymod.count_rule
+
+    def flipped(*a, **k):
+        set_iteration(world, 123, "Iteration 3")
+        return real(*a, **k)
+
+    monkeypatch.setattr(applymod, "count_rule", flipped)
+    code, line = verb(capsys, planned, "apply", "--approved", "A1")
+    assert code == 1 and "WEB-123 is not in Iteration 5 on the board" in line


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the fix pass changed lib/apply.py (count_rule per target, start_left listing) and test_apply.py only; callers of count_rule: approved_run (and the tests, which wrap it). The context of the first review holds. The note F1.4 (exact closed and restricted counts) is also fixed. Acceptance run: artifacts/t15-test.log.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
index 039cae884..22d9ab7ce 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
@@ -959,6 +959,16 @@ def project_of(g, cfg: dict, facts: dict) -> dict:
     return project
 
 
+def start_left(run: state.Run) -> list:
+    """The lines `plan-writes` recorded for the stories it planned no `approved` row for ("<key>: start left to a person: <reason>")."""
+    done = [
+        r
+        for r in state.receipts(run)
+        if r["verb"] == "plan-writes" and r["status"] == "ok"
+    ]
+    return list(done[-1]["extra"].get("start_left", [])) if done else []
+
+
 def count_rule(
     run: state.Run,
     cfg: dict,
@@ -967,49 +977,61 @@ def count_rule(
     all_rows: list,
     approval: dict,
 ) -> list:
-    """The read-back count rule (REQ 7.8): the planned stories whose board Iteration now equals the target iteration must be the planned stories
-    minus those with a `skipped-closed` row, an `iteration` row that is `restricted` or `left-alone`, or no iteration row because the approval
-    dropped the kind or the config switched it off. Each subtraction is listed by key in `apply-log.md`. Returns the problems (empty when it adds up)."""
-    target = (facts.get("iteration") or {}).get("title", "")
-    moved = selection.iteration_moves(
-        rulings.read_effective(run), cfg
-    )  # a move ruling's story has its own target
-    stories = sorted(
-        {r["story key"] for r in all_rows} - set(moved), key=keymod.parse_key
+    """The read-back count rule (REQ 7.8), per target iteration: the planned stories whose board Iteration now equals their target must be the
+    planned stories minus those with a `skipped-closed` row, an `iteration` row that is `restricted` or `left-alone`, or no iteration row because
+    the approval dropped the kind or the config switched it off. A story's target is the run's iteration, or the title of its `move` ruling.
+    Each subtraction is listed by key in `apply-log.md`. Returns the problems (empty when it adds up)."""
+    default = (facts.get("iteration") or {}).get("title", "")
+    targets = {k: default for k in {r["story key"] for r in all_rows}}
+    targets.update(
+        {
+            k: t
+            for k, t in selection.iteration_moves(
+                rulings.read_effective(run), cfg
+            ).items()
+            if k in targets
+        }
     )
     states = journal.last_states(run)
     off = set(filter(None, (approval or {}).get("without", "").split(",")))
     off |= {k for k, v in (cfg.get("writes") or {}).items() if not v}
     board, _fields = reader.board(fresh=True)
-    expected, listed = [], []
-    for key in stories:
-        mine = [r for r in all_rows if r["story key"] == key]
-        it = next((r for r in mine if r["kind"] == "iteration"), None)
-        why = None
-        if any(states.get(r["action id"]) == "skipped-closed" for r in mine):
-            why = "it has a skipped-closed row"
-        elif "iteration" in off or it is None:
-            why = "its iteration kind was dropped by the approval or switched off"
-        elif states.get(it["action id"]) == "restricted":
-            why = "its iteration row is restricted"
-        elif states.get(it["action id"]) == "left-alone":
-            why = "its iteration row is left alone (a carried-over story keeps its old Iteration)"
-        if why:
-            listed.append(f"- count rule: {key} is not counted: {why}")
-        else:
-            expected.append(key)
-    at_target = {k for k in expected if (board.get(k) or {}).get("iteration") == target}
-    log(
-        run,
-        f"- count rule: {len(at_target)} of {len(expected)} counted stories are in {render.untrusted_title(target)}"
-        + (" (" + str(len(stories)) + " planned)" if stories else ""),
-    )
-    for ln in listed:
-        log(run, ln)
-    missing = [k for k in expected if k not in at_target]
-    return [
-        f"{k} is not in {render.untrusted_title(target)} on the board" for k in missing
-    ]
+    problems = []
+    for target in sorted(set(targets.values())):
+        stories = sorted(
+            (k for k, t in targets.items() if t == target), key=keymod.parse_key
+        )
+        expected, listed = [], []
+        for key in stories:
+            mine = [r for r in all_rows if r["story key"] == key]
+            it = next((r for r in mine if r["kind"] == "iteration"), None)
+            why = None
+            if any(states.get(r["action id"]) == "skipped-closed" for r in mine):
+                why = "it has a skipped-closed row"
+            elif "iteration" in off or it is None:
+                why = "its iteration kind was dropped by the approval or switched off"
+            elif states.get(it["action id"]) == "restricted":
+                why = "its iteration row is restricted"
+            elif states.get(it["action id"]) == "left-alone":
+                why = "its iteration row is left alone (a carried-over story keeps its old Iteration)"
+            if why:
+                listed.append(f"- count rule: {key} is not counted: {why}")
+            else:
+                expected.append(key)
+        at_target = [
+            k for k in expected if (board.get(k) or {}).get("iteration") == target
+        ]
+        name = render.untrusted_title(target)
+        log(
+            run,
+            f"- count rule: {len(at_target)} of {len(expected)} counted stories are in {name} ({len(stories)} planned)",
+        )
+        for ln in listed:
+            log(run, ln)
+        problems += [
+            f"{k} is not in {name} on the board" for k in expected if k not in at_target
+        ]
+    return problems
 
 
 def verdict(run: state.Run, problems: list) -> tuple:
@@ -1049,6 +1071,10 @@ def approved_run(
     )
     for r, why in out:
         log(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
+    for line in start_left(
+        run
+    ):  # a story with no approved row is a person's to start, never a failure
+        log(run, f"- {render.untrusted_title(line, 300)}")
     reader = Reader(g, cfg)
     reader.board()
     applier = Applier(run, cfg, g, reader, project, keep, facts, approval, all_rows)
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index 412dd0fbe..0e4f04bc8 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -1730,6 +1730,10 @@ def test_a_story_held_back_at_planning_by_an_open_blocker_has_no_approved_row_is
     assert listed and "waits for" in listed[0]
     go(capsys, planned)
     assert APPROVED12 not in shapes(world) and APPROVED13 in shapes(world)
+    log = planned.p("apply-log.md").read_text(encoding="utf-8")
+    assert (
+        "- WEB-12: start left to a person: waits for" in log
+    )  # apply lists it too, and it is not a failure
 
 
 def test_a_closed_issue_and_a_read_only_repository_exit_0_both_escalated_with_no_failed_row(
@@ -1744,7 +1748,9 @@ def test_a_closed_issue_and_a_read_only_repository_exit_0_both_escalated_with_no
     assert (
         states_of(planned, "WEB-12")["approved"] == "restricted"
     )  # it requires the label row
-    assert "restricted=" in line and "closed=" in line
+    five = closeout.board_counts(planned)
+    assert five["closed"] > 0 and five["restricted"] > 0 and five["mismatches"] == 0
+    assert all(f"{k}={v}" in line for k, v in five.items()), line
     assert (
         "WEB-13 is not counted: it has a skipped-closed row"
         in planned.p("apply-log.md").read_text()
@@ -1805,3 +1811,63 @@ def test_the_exit_code_of_each_state_combination(run, states, problems, code, er
         )
     got = applymod.verdict(run, problems)
     assert got[0] == code and got[1] == error
+
+
+@pytest.mark.parametrize(
+    "world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
+)
+def test_a_full_replay_with_all_eight_kinds_exits_0_and_the_counts_add_up(
+    world, planned, capsys
+):
+    add_ruling(planned, "assignee-remove", "WEB-12", "max-sample", "R9")
+    assert (
+        run_live(planned, capsys)[0] == 0
+        and verb(capsys, planned, "plan-writes")[0] == 0
+    )
+    kinds = {
+        r["kind"]
+        for r in tables.read(planned.p("apply-plan.tsv"))
+        if r["story key"] == "WEB-12"
+    }
+    assert kinds == {
+        "board-add",
+        "iteration",
+        "assignee-remove",
+        "assignee-add",
+        "trigger-label",
+        "pipeline",
+        "status",
+        "approved",
+    }  # the eight kinds this build writes, on one story
+    line = go(capsys, planned)
+    mine = states_of(planned, "WEB-12")
+    assert set(mine) == kinds and set(mine.values()) <= {"verified", "already-correct"}
+    assert mine["approved"] == mine["assignee-remove"] == "verified"
+    assert logins(world, 12) == ["lou-sample"]
+    five = closeout.board_counts(planned)
+    assert (
+        sum(five.values()) == len(journal.last_states(planned))
+        and five["mismatches"] == 0
+    )
+    assert all(f"{k}={v}" in line for k, v in five.items())
+
+
+def test_the_count_rule_counts_a_moved_story_against_its_own_target(
+    world, planned, capsys, monkeypatch
+):
+    make_move(planned, capsys, "Iteration 5")
+    go(capsys, planned)
+    assert (
+        "1 of 1 counted stories are in Iteration 5 (1 planned)"
+        in planned.p("apply-log.md").read_text()
+    )
+    # a moved story the board does not show in its target fails the rule, every row being verified
+    real = applymod.count_rule
+
+    def flipped(*a, **k):
+        set_iteration(world, 123, "Iteration 3")
+        return real(*a, **k)
+
+    monkeypatch.setattr(applymod, "count_rule", flipped)
+    code, line = verb(capsys, planned, "apply", "--approved", "A1")
+    assert code == 1 and "WEB-123 is not in Iteration 5 on the board" in line
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T15.AC1 at=tests/skills/iteration_plan/test_apply.py:1632 anchor="a full replay of one story to `approved` (all eight kinds) exits 0 with counts that add up" chk=y,n,n,n family=eight-kinds-replay fix=Add an assignee-remove ruling to a full replay and assert all eight kinds: the replay holds seven kinds
F1.2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:1050 anchor="A story with no `approved` row in the plan is listed as \"start left to a person\" (from `plan.start_left` of `plan-writes`) and is not a failure." chk=n,n,n,y family=apply-start-left-listing fix=Log each plan-writes start_left line in apply-log.md and assert it: apply never lists a held-back story
F1.3 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:978 anchor="apply the read-back count rule (REQ 7.8, M32), per target iteration" chk=n,n,n,y family=count-rule-per-iteration fix=Count each move ruling's story against its own target and log subtractions: the rule checks one target and drops moved stories without a log line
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
