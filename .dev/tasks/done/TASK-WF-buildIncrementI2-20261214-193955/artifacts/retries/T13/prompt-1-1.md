b6fc6ae21e3ad0dd151e878271b2a48c9e24d14a
Review one task for spec compliance.

Task brief: ## Task 13: Resume an interrupted journal and write `restricted-writes.md`

In `<skill>/scripts/lib/apply.py`: when `apply --approved` starts and `journal.open_intents(run)` lists actions whose last row is `intent`, settle each first by reading the current value and deciding with the same three cases (desired: `verified`; plan-time value: the write did not happen, so the row is attempted again in its order; a third value: `drift`), and journal the settle. A resumed run never writes a row whose final state is already `verified` or `already-correct`. Write `restricted-writes.md` in the run folder at the end of every `--approved` run from the journal's last `restricted` rows: one line per row with the story, the piece, the permission needed, the refusal seen and who can make the write; GitHub-supplied text through `render.untrusted_title`, never a token. (The planned `handoff/restricted-writes.md` is I-3; until then the brief lists planned restricted rows.) Only `apply` writes the file.

Tests in `<tests>/test_apply.py`: a journal that ends after an `intent` row whose write did succeed is settled `verified` with no second write; one whose write did not happen is attempted once; a settled third value is `drift`; the file lists a read-only repository's rows and holds no token and no raw bidi control.

Acceptance criteria:
- The interrupted-journal-resumed case passes in both directions; a Grep of `<skill>/scripts` shows no other writer of `restricted-writes.md`.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_untrusted_sites.py -q` passes.

Depends on: Task 12

AC ids (source order):
T13.AC1: The interrupted-journal-resumed case passes in both directions; a Grep of `<skill>/scripts` shows no other writer of `restricted-writes.md`.
T13.AC2: `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_untrusted_sites.py -q` passes.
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
Start sha: b6fc6ae21e3ad0dd151e878271b2a48c9e24d14a
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
index 1a0bf4ceb..5b44e4c07 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
@@ -313,6 +313,12 @@ class Applier:
             project,
         )
         self.states = journal.last_states(run)
+        self.prior = dict(
+            self.states
+        )  # what earlier runs left: a row they verified is never written again
+        self.settled: set = (
+            set()
+        )  # actions an interrupted run left open and this run settled by reading
         self.counts: dict = {}
         self.approved_ids = {
             r["story key"]: r["action id"] for r in rows if r["kind"] == "approved"
@@ -390,6 +396,21 @@ class Applier:
             )
         if d == "already-correct":
             return self.note(row, "already-correct", before=cur, after=cur)
+        if (
+            d == "write"
+            and self.prior.get(row["action id"])
+            in (
+                "verified",
+                "already-correct",
+            )
+        ):  # a row an earlier run settled is not written again, whatever the value is now
+            return self.note(
+                row,
+                "drift",
+                before=cur,
+                after=cur,
+                detail="an earlier run settled this row and the value has changed since; it is not written again",
+            )
         if (
             d == "write" and self.approved_here(row)
         ):  # the repeat-run exception reads a watcher piece; it never writes one after the approval
@@ -410,6 +431,52 @@ class Applier:
             )
         return self._write(row, cur)
 
+    def resume(self, rows: list) -> None:
+        """Settle each action whose last journal row is `intent` by reading its value: the planned one is `verified`, a third one is `drift`;
+        the plan-time value means the write did not happen, so the row stays open and is attempted again in its order."""
+        by_id = {r["action id"]: r for r in rows}
+        for aid in journal.open_intents(self.run):
+            row = by_id.get(aid)
+            if row is None:
+                continue
+            try:
+                issue = self.reader.issue(row, fresh=True)
+                if is_closed(issue):
+                    continue  # the row is decided in its order: closed issues are skipped there
+                cur = self.reader.current(row, fresh=True)
+                done = cur == row["desired"] or self._set_rule(row, issue)
+                d = "already-correct" if done else decide(row, cur)
+            except (ghmod.GhError, snapshot.SnapshotError):
+                continue  # unreadable now: the row is attempted in its order, which reads it again
+            if done:
+                self.note(
+                    row,
+                    "verified",
+                    after=cur,
+                    detail="settled after an interrupted run: the value is the planned one",
+                )
+            elif d == "drift":
+                self.note(
+                    row,
+                    "drift",
+                    before=cur,
+                    after=cur,
+                    detail="settled after an interrupted run: the value is neither the plan-time nor the planned one",
+                )
+            else:
+                continue
+            self.settled.add(aid)
+
+    @staticmethod
+    def _set_rule(row: dict, issue: dict) -> bool:
+        """The set rule for assignees: the login is in the set (add) or gone from it (remove)."""
+        now = {(a or {}).get("login", "").lower() for a in issue.get("assignees") or []}
+        if row["kind"] == "assignee-add":
+            return row["desired"].lower() in now
+        if row["kind"] == "assignee-remove":
+            return row["observed before"].lower() not in now
+        return False
+
     def approved_here(self, row: dict) -> bool:
         """The journal holds this story's own `approved` action as `verified`: a watcher piece may be read again and never written."""
         done = self.approved_ids.get(row["story key"])
@@ -626,6 +693,45 @@ def _response_logins(res) -> set | None:
     return {(a or {}).get("login", "").lower() for a in got["assignees"] or []}
 
 
+WHO = {  # who can make a write the account was refused
+    "board-add": "an owner of the organization, or a member the Project grants write access",
+    "iteration": "an owner of the organization, or a member the Project grants write access",
+    "pipeline": "an owner of the organization, or a member the Project grants write access",
+    "status": "an owner of the organization, or a member the Project grants write access",
+}
+RESTRICTED = "restricted-writes.md"
+
+
+def write_restricted(run: state.Run, now: datetime) -> None:
+    """`restricted-writes.md`: one line for each action whose last journal state is `restricted`, with the permission it needs, the refusal seen
+    and who can make the write. Only `apply` writes it, at the end of every approved run; the text from GitHub goes through `render.untrusted_title`."""
+    final = journal.last_states(run)
+    lines = [
+        f"# Restricted writes, run {run.id}",
+        "",
+        f"Written at {state.iso(now)}: what the writer's account could not do, and who can.",
+        "",
+    ]
+    seen = {}
+    for r in journal.rows(run):
+        if final.get(r["action id"]) == "restricted":
+            seen[r["action id"]] = r  # the last row of the action is its restricted row
+    if not seen:
+        lines.append("No row was restricted.")
+    for aid, r in seen.items():
+        need = PERMISSION.get(r["kind"], "write access")
+        who = WHO.get(r["kind"], "a collaborator with write access to the repository")
+        refusal = (
+            r["detail"].partition("; ")[2]
+            if r["detail"].startswith("needs ")
+            else r["detail"]
+        )
+        lines.append(
+            f"- {r['story key']} {r['kind']} ({aid}): needs {need}; refusal seen: {render.untrusted_title(refusal, 200) or 'none'}; who can make the write: {who}"
+        )
+    run.p(RESTRICTED).write_text("\n".join(lines) + "\n", encoding="utf-8")
+
+
 def project_of(g, cfg: dict, facts: dict) -> dict:
     """The Project, its field ids and iteration ids, read live by name; refused when its id is not the one intake recorded."""
     project = intake.read_project(g, cfg)
@@ -656,7 +762,10 @@ def approved_run(
     reader = Reader(g, cfg)
     reader.board()
     applier = Applier(run, cfg, g, reader, project, keep)
+    applier.resume(keep)
     for r in keep:
+        if r["action id"] in applier.settled:
+            continue
         if r["kind"] in EXECUTED:
             applier.execute(r)
         else:
@@ -664,6 +773,7 @@ def approved_run(
                 run,
                 f"- not attempted: {r['action id']} {r['story key']} {r['kind']}: no executor in this build step",
             )
+    write_restricted(run, now)
     return {
         "rows": len(keep) + len(out),
         "run": len(keep),
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
index a02a28065..1d6c0b960 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py
@@ -16,7 +16,7 @@ KEYS = ("action id", "story key", "kind", "state")
 OPTIONAL = ("observed before", "desired", "observed after", "detail")
 
 
-def _rows(run: state.Run) -> list[dict]:
+def rows(run: state.Run) -> list[dict]:
     p = run.p(NAME)
     return tables.read(p, NAME) if p.is_file() else []
 
@@ -37,7 +37,7 @@ def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
         raise tables.TablesError(f"{NAME}: column {missing[0]} is missing")
     out = {k: row.get(k, "") for k in KEYS + OPTIONAL}
     out["detail"] = render.untrusted_title(out["detail"], 300)
-    out["seq"] = str(len(_rows(run)) + 1)
+    out["seq"] = str(len(rows(run)) + 1)
     out["time"] = state.iso(now or state.utc_now())
     tables.append(run.p(NAME), out, NAME)
     return out
@@ -46,7 +46,7 @@ def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
 def last_states(run: state.Run) -> dict[str, str]:
     """The last state of each action id, in the order the actions first appear."""
     last: dict[str, str] = {}
-    for r in _rows(run):
+    for r in rows(run):
         last[r["action id"]] = r["state"]
     return last
 
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index 98b0bd901..278a04159 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -300,6 +300,10 @@ class Hub:
         mode = self.mode.get(name)
         if mode == "refused":
             return ghmod.Result(1, "", "gh: Resource not accessible (HTTP 403)")
+        if mode == "refused-token":
+            return ghmod.Result(
+                1, "", "gh: HTTP 403 for ghp_" + "a" * 30 + " \u202e `x`"
+            )
         if mode == "error":
             return ghmod.Result(1, "", "gh: boom")
         return None
@@ -1410,3 +1414,143 @@ def test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_writte
         len(write_calls(world)) == n
     )  # the label is not added again after the approval
     assert shapes(world) == CLEAN
+
+
+# ---------------------------------------------------------------- an interrupted journal, resumed, and restricted-writes.md
+def plan_row(run, key, kind):
+    return next(
+        r
+        for r in tables.read(run.p("apply-plan.tsv"))
+        if r["story key"] == key and r["kind"] == kind
+    )
+
+
+def interrupt(run, key, kind):
+    """A journal that ends on an `intent` row of this action: the run stopped after the intent."""
+    r = plan_row(run, key, kind)
+    journal.append(
+        run,
+        {
+            "action id": r["action id"],
+            "story key": key,
+            "kind": kind,
+            "state": "intent",
+            "observed before": r["observed before"],
+            "desired": r["desired"],
+        },
+    )
+    return r["action id"]
+
+
+def history(run, aid):
+    return [r["state"] for r in rows_of(run) if r["action id"] == aid]
+
+
+def test_an_intent_whose_write_did_succeed_is_settled_verified_with_no_second_write(
+    world, planned, capsys
+):
+    aid = interrupt(planned, "WEB-13", "board-add")
+    world.board.append(bare_item(13))  # the add reached GitHub before the run stopped
+    go(capsys, planned)
+    assert item_calls(world, "item-add") == []
+    assert history(planned, aid) == ["intent", "verified"]
+    assert (
+        final_of(planned, "WEB-13", "iteration") == "verified"
+    )  # the next row went on
+    assert ("item-add", "sample-org/web/issues/13") not in shapes(world)
+    detail = [
+        r["detail"]
+        for r in rows_of(planned)
+        if r["action id"] == aid and r["state"] == "verified"
+    ][0]
+    assert "interrupted run" in detail
+
+
+def test_an_intent_whose_write_did_not_happen_is_attempted_once_in_its_order(
+    world, planned, capsys
+):
+    aid = interrupt(planned, "WEB-13", "board-add")
+    go(capsys, planned)
+    assert len(item_calls(world, "item-add")) == 1
+    assert history(planned, aid) == ["intent", "intent", "verified"]
+    assert shapes(world) == CLEAN
+
+
+def test_an_intent_that_finds_a_third_value_is_drift_and_nothing_is_written_for_it(
+    world, planned, capsys
+):
+    aid = interrupt(planned, "WEB-12", "iteration")
+    set_iteration(world, 12, "Iteration 5")
+    go(capsys, planned)
+    assert history(planned, aid) == ["intent", "drift"]
+    assert not [c for c in iteration_edits(world) if c[3] == E12]
+
+
+def test_an_open_intent_for_an_assignee_is_settled_by_the_set_rule(
+    world, planned, capsys
+):
+    aid = interrupt(planned, "WEB-13", "assignee-add")
+    web_issue(world, 13)["assignees"] = [
+        {"login": "lou-sample"},
+        {"login": "max-sample"},
+    ]  # added, and another beside it
+    go(capsys, planned)
+    assert history(planned, aid) == ["intent", "verified"]
+    assert api_calls(world, "assignees") == []
+
+
+def test_a_row_an_earlier_run_verified_is_never_written_again_even_when_its_value_went_back(
+    world, planned, capsys
+):
+    go(capsys, planned)
+    set_iteration(world, 12, "")  # someone put the plan-time value back
+    n = len(write_calls(world))
+    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    assert final_of(planned, "WEB-12", "iteration") == "drift"
+    assert len(write_calls(world)) == n
+
+
+def test_restricted_writes_lists_each_restricted_row_with_the_permission_the_refusal_and_who_can_write(
+    world, planned, capsys
+):
+    planned.hub.mode["board-add"] = "refused-token"
+    go(capsys, planned)
+    text = planned.p("restricted-writes.md").read_text(encoding="utf-8")
+    assert "WEB-13 board-add" in text and "WEB-13 iteration" in text
+    assert "needs write access to the organization Project" in text
+    assert "who can make the write: an owner of the organization" in text
+    assert "ghp_" not in text and "\u202e" not in text and "`" not in text
+    assert "token removed" in text
+    assert (
+        text.count("\n- ") == 4 and text.count("- WEB-13 ") == 4
+    )  # board-add, and the iteration, pipeline and status rows that require it
+
+
+def test_restricted_writes_says_so_when_nothing_was_restricted_and_is_written_every_run(
+    world, planned, capsys
+):
+    go(capsys, planned)
+    first = planned.p("restricted-writes.md").read_text(encoding="utf-8")
+    assert "No row was restricted." in first
+    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
+    assert "No row was restricted." in planned.p("restricted-writes.md").read_text(
+        encoding="utf-8"
+    )
+
+
+def test_only_apply_writes_restricted_writes_md():
+    named = {
+        p.relative_to(SKILL / "scripts").as_posix()
+        for p in (SKILL / "scripts").rglob("*.py")
+        if "restricted-writes" in p.read_text(encoding="utf-8")
+    }
+    assert named == {
+        "iterplan.py",
+        "lib/apply.py",
+    }  # the driver only names it in the `writes=` of `apply`
+    driver = (SKILL / "scripts" / "iterplan.py").read_text(encoding="utf-8")
+    assert driver.count("restricted-writes") == 1
+    assert (
+        "restricted-writes"
+        in driver.split('register(\n    "apply",')[1].split("\n)\n")[0]
+    )


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `journal._rows` was renamed `journal.rows` (public); its callers are journal.py and the new lib/apply.py only. The new Applier.resume runs before the main loop of approved_run; a row it settles is skipped by the loop. A row an earlier run settled `verified` or `already-correct` is never written: a changed value is `drift`. `write_restricted` writes restricted-writes.md at the end of every approved run (the driver only names the file in the `writes=` of `apply`; a Grep of scripts shows two files). The folder run (1049 passed) had one red, the known base failure test_replay_fixture; test_untrusted_sites passes. Acceptance run: artifacts/t13-test.log.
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
