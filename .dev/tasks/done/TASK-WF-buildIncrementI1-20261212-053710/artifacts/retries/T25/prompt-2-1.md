30abc73fcc130053fa6b345a0785af0b1c8a1528
Review one task for spec compliance.

Task brief: ## Task 25: Build the approval brief and the approval ruling

Depends on: Task 18, Task 21, Task 24

Extend `iterplan.py` with `brief` and `ruling approve --message M --at T --by ID --channel chat|relay [--relayed-by NAME]`; create `<skill>/templates/build/approval-brief.md` (class B). Implement design sections 10 and 11 and DV1: `brief` builds `approval-brief.md` once review and live read are current and refuses with `E-ITER-LIVE-STALE` (exit 4) when the newest live read is not newer than the last build and its plan projection differs from the one the build used (REQ 7.5, merged-requirements.md line 513), with `E-ITER-REVIEW-STALE` (exit 4) when the hashes recorded when wave 9 ended differ from the current plan hash (detected by comparing those recorded hashes with the current ones), and with exit 5 and `E-ITER-REVIEW-CAP` while a Missing or Safety ledger row is not resolved, the wait text listing the blocking row ids as `<target>:<ledger id>` with each row's strictest-member category and ending with one `DECISION NEEDED:` line (design-spec.md lines 178, 615 and 782). It also refuses when its first line lacks the plan code, the models and the reviewer-model statement (D12, D25: every reviewer runs on the same model as the workers, independence rests on a fresh context and a different prompt, this differs from the review panel's rule of a different model class, and the person may decide otherwise), or when a `watcher` story is planned without the mandatory watcher paragraph (what `Approved` lets the watcher do, the coordinator must be running, `without approved`, the models, counts per write kind leaving re-read and `left-alone` rows out, each story's Pipeline level with its reason and the four card facts beside it (kind, size, gate, architecture change), the stories deferred by the cap, the stories held back by a prerequisite, the repositories not watcher-ready, the stories left to a person including a story whose planned Status is `backlog`), or when a "Left alone" section is missing while `apply-plan.tsv` holds a `left-alone` row (one line per piece: "already set to X; the plan wanted Y; left alone" with `blocks Approved`, and the other-assignee line naming the `assignee-remove` ruling). In I-1 the "what yes writes" part opens with "Approval records your go; nothing is written to GitHub until increment I-2", lists planned restricted rows (no handoff folder exists), names each story's launch route and says "claim it by hand" for a `manual` story, says a recorded `move` ruling moves nothing on the board in this version, and shows the features and tasks view of design section 11 (theme-to-feature table, themes in Other, `meaning` themes offered as `features[].themes` additions, task list per person, shared themes with their split rule, proposed task merges). `ruling approve` records an exact line `approved ap-<run id>-plan-<plan code>` with optional `without <kind>[,<kind>]`, `no-publish`, `accept-findings <target>:<ledger id>[,...]`, bound to the plan hash, with its channel and relay name, refusing anything else (`E-ITER-APPROVAL-REFUSED`), a non-approver (`E-ITER-NOT-APPROVER`), a stale hash (`E-ITER-APPROVAL-STALE`), a stale review (`E-ITER-REVIEW-STALE`), and an `accept-findings` naming a row whose strictest category is not `other`.

Acceptance criteria:
- A test file `tests/skills/iteration_plan/test_brief.py` shows `brief` refusing for each missing part named above and one separate test each for `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE` and the exit 5 review-cap wait with its row ids, strictest categories and `DECISION NEEDED:` line, each beside a passing brief, and the opening sentence about I-2 present.
- `test_rulings.py` additions show `ruling approve` accepting the exact line from channel `chat` and from `relay` with a name and quoted line, and refusing a paraphrase, a wrong plan code, a non-approver, and an `accept-findings` of a `safety` row; also `ruling approve` refusing on an unresolved Missing or Safety row, `accept-findings` refused before any `ledger defer` for a row whose first member is `other` and whose other member is `safety`, and `brief` refusing on such a row, each beside a row whose members are all `other` (moved from Task 24, M2).
- A ruling after approval changes the plan hash so the recorded approval no longer matches.

AC ids (source order):
T25.AC1: A test file `tests/skills/iteration_plan/test_brief.py` shows `brief` refusing for each missing part named above and one separate test each for `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE` and the exit 5 review-cap wait with its row ids, strictest categories and `DECISION NEEDED:` line, each beside a passing brief, and the opening sentence about I-2 present.
T25.AC2: `test_rulings.py` additions show `ruling approve` accepting the exact line from channel `chat` and from `relay` with a name and quoted line, and refusing a paraphrase, a wrong plan code, a non-approver, and an `accept-findings` of a `safety` row; also `ruling approve` refusing on an unresolved Missing or Safety row, `accept-findings` refused before any `ledger defer` for a row whose first member is `other` and whose other member is `safety`, and `brief` refusing on such a row, each beside a row whose members are all `other` (moved from Task 24, M2).
T25.AC3: A ruling after approval changes the plan hash so the recorded approval no longer matches.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 30abc73fcc130053fa6b345a0785af0b1c8a1528
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index fb059c42c..c14d6512d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -18,6 +18,7 @@ import json
 import os
 import sys
 from dataclasses import dataclass, field
+from datetime import datetime
 from pathlib import Path
 from typing import Callable
 
@@ -26,6 +27,7 @@ sys.path.insert(0, str(Path(__file__).resolve().parent))
 
 from lib import (  # noqa: E402
     assignment,
+    brief,
     cards,
     config,
     intake,
@@ -1128,5 +1130,120 @@ def _check_qa(ctx: Ctx) -> Result:
 register("check qa", _check_qa, None, _check_qa_args)
 
 
+# ---------------------------------------------------------------- the approval brief and the approval (wave 10)
+def _brief_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--root", default=".", help="the checkout the session runs in (to read the worker agent's model line)")
+
+
+def _refusal(exc: Exception) -> Result:
+    """A refusal of `brief` or `ruling approve`: exit 5 is a wait with its one DECISION NEEDED line, anything else a stop or a failed check."""
+    code, message, exit_code, wait = exc.code, exc.message, exc.exit_code, exc.wait
+    if not code:
+        return Result("failed", exit_code, {"message": message}, errors=[message])
+    return Result("wait" if exit_code == 5 else "failed", exit_code, {"code": code, "message": message}, errors=[f"{code}: {message}"], wait=wait)
+
+
+def _brief(ctx: Ctx) -> Result:
+    """Wave 10: `approval-brief.md`, once the live read and the review are current. A built brief is the approval wait (exit 5)."""
+    run = ctx.run
+    cfg, facts = ctx.config(), _facts(ctx)
+    if not run.p("plan", "map.json").is_file():
+        return Result("failed", 1, {"message": "there is no map: run build map first"}, errors=["no plan/map.json"])
+    reason = live.stale_reason(run) or qa.plan_stale(run)
+    if reason:
+        reason = reason if "`plan-writes`" in reason else f"{qa.PLAN_STALE} ({reason})"
+        return Result("failed", 4, {"code": "E-ITER-LIVE-STALE", "message": reason}, errors=[f"E-ITER-LIVE-STALE: {reason}"])
+    try:
+        review.refuse_while_blocking(run)
+    except qa.QaRefused as exc:
+        return _refusal(exc)
+    info = review.loop_state(run, "plan")
+    if not (info["state"] in ("pass", "accepted-at-cap") or (info["state"] == "escalate" and review.open_decision_rows(run, "plan"))):
+        why = {"stale": "the plan or the candidate changed after the last review round: the hashes recorded then differ from the current ones",
+               "none": "the plan review has not run", "revise": "the plan review has not passed", "escalate": "the plan review ended without a Decision row to accept",
+               "blocked": "the plan review ledger is blocked"}.get(info["state"], "the plan review has not passed")
+        return Result("failed", 4, {"code": "E-ITER-REVIEW-STALE", "message": why}, errors=[f"E-ITER-REVIEW-STALE: {why}"])
+    try:
+        r = brief.Read(run, cfg, facts, ctx.args.root)
+        if tables.render("apply-plan.tsv", r.rows) != run.p("apply-plan.tsv").read_text(encoding="utf-8"):
+            return Result("failed", 4, {"code": "E-ITER-LIVE-STALE", "message": qa.PLAN_STALE}, errors=[f"E-ITER-LIVE-STALE: {qa.PLAN_STALE}"])
+        text = brief.build(r)
+    except (workmap.MapError, render.RenderError) as exc:
+        return Result("failed", 1, {"message": exc.message}, errors=[exc.message])
+    problems = brief.check_brief(text, state.plan_code(run), len(brief.watcher_keys(r)), any(writeplan.classify(x) == "left-alone" for x in r.rows))
+    if problems:
+        return Result("failed", 1, {"problems": len(problems), "first": problems[0]}, errors=problems)
+    run.p("approval-brief.md").write_text(text, encoding="utf-8")
+    line = brief.approval_line(run)
+    return Result("wait", 5, {"plan_code": state.plan_code(run), "brief": "approval-brief.md", "watcher_stories": len(brief.watcher_keys(r)),
+                              "writes": sum(brief.write_counts(r.rows).values())},
+                  wait=f"DECISION NEEDED: the approver reads approval-brief.md and answers with exactly `{line}` (optionally followed by without, no-publish, accept-findings).",
+                  outputs=["approval-brief.md"])
+
+
+register("brief", _brief, 10, _brief_args)
+
+
+def _ruling_approve_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--message", required=True, help="the approver's own words: the exact approval line")
+    p.add_argument("--at", required=True, help="when the approver wrote it (ISO 8601)")
+    p.add_argument("--by", required=True, help="the approver's person id")
+    p.add_argument("--channel", required=True, choices=["chat", "relay"], help="chat: the person's own message; relay: a coordinator's recorded relay quoting it")
+    p.add_argument("--relayed-by", dest="relayed_by", default="", help="the coordinator's name (relay only)")
+
+
+def _ruling_approve(ctx: Ctx) -> Result:
+    """Wave 10: record the approver's exact line, bound to the plan hash. Writes `approvals.tsv`; defers nothing (the session defers accepted rows)."""
+    cfg = ctx.config()
+    try:
+        return _approve(ctx, cfg)
+    except (brief.BriefError, qa.QaRefused) as exc:
+        return _refusal(exc)
+
+
+def _approve(ctx: Ctx, cfg: dict) -> Result:
+    a, run = ctx.args, ctx.run
+    approver = rulings._approver(cfg)
+    if a.by != approver["id"]:
+        raise brief.BriefError("E-ITER-NOT-APPROVER", f"{a.by!r} is not the approver of the team file", 4)
+    if a.channel == "relay" and not a.relayed_by.strip():
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", "a relayed approval needs the coordinator's name (--relayed-by)", 4)
+    if a.channel == "chat" and a.relayed_by:
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", "--relayed-by belongs to the relay channel only", 4)
+    try:
+        datetime.fromisoformat(a.at.replace("Z", "+00:00"))
+    except ValueError:
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", f"--at {a.at!r} is not an ISO 8601 time", 4) from None
+    parsed = brief.parse_line(a.message, a.channel)
+    if parsed["run"] != run.id:
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", f"the line names run {parsed['run']!r}, not this run", 4)
+    code = state.plan_code(run)
+    if parsed["code"] != code:
+        raise brief.BriefError("E-ITER-APPROVAL-STALE", f"the plan code {parsed['code']} is not the current one ({code}): the plan changed, read the brief again", 4)
+    problems = review.acceptance_problems(run, parsed["accept"])
+    if problems:
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", "accept-findings refused: " + "; ".join(problems), 4)
+    review.refuse_while_blocking(run)
+    info = review.loop_state(run, "plan")
+    named = set(parsed["accept"])
+    open_decisions = {f"plan:{x['lid']}" for x in review.open_decision_rows(run, "plan")}
+    if not (info["state"] in ("pass", "accepted-at-cap") or (info["state"] == "escalate" and open_decisions and open_decisions <= named)):
+        raise brief.BriefError("E-ITER-REVIEW-STALE", "the plan review has not passed for this plan, and every open Decision row is not named in accept-findings", 4)
+    shown = run.p("approval-brief.md")
+    if not shown.is_file() or f"Plan code {code}" not in shown.read_text(encoding="utf-8").split("\n", 1)[0]:
+        raise brief.BriefError("E-ITER-APPROVAL-STALE", "approval-brief.md is missing or was built for another plan code: run brief again", 4)
+    existing = tables.read(run.p("approvals.tsv")) if run.p("approvals.tsv").is_file() else []
+    aid = f"A{len(existing) + 1}"
+    tables.append(run.p("approvals.tsv"), {"id": aid, "time": a.at, "approver": a.by, "plan_code": code, "plan_hash": state.plan_hash(run), "line": parsed["line"],
+                                           "channel": a.channel, "relayed_by": a.relayed_by.strip(), "without": ",".join(parsed["without"]),
+                                           "no_publish": "yes" if parsed["no_publish"] else "no", "accept_findings": ",".join(parsed["accept"])})
+    return Result("ok", 0, {"approval": aid, "plan_code": code, "channel": a.channel, "without": ",".join(parsed["without"]) or "none",
+                            "no_publish": "yes" if parsed["no_publish"] else "no", "accept_findings": ",".join(parsed["accept"]) or "none"},
+                  outputs=["approvals.tsv"])
+
+
+register("ruling approve", _ruling_approve, 10, _ruling_approve_args)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
new file mode 100644
index 000000000..d05f31077
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
@@ -0,0 +1,330 @@
+"""The approval brief (`brief`, design sections 10 and 11) and the approval line (`ruling approve`, DV1).
+
+The brief is built whole from run files by a class B template (`templates/build/approval-brief.md`), from what the plan writes, what
+the review left open and what the live read shows now. `check_brief` is the self-check: a brief that lacks a part the design requires is
+refused, never written. The approval line is the one exact line the approver answers with, bound to the plan hash. Standard library only.
+"""
+from __future__ import annotations
+
+import json
+import re
+from collections import Counter
+from types import SimpleNamespace
+
+from . import config, live, planrecord, review, state, tables, workers, writeplan
+from . import keys as keymod
+
+SKILL_BASE = state.SKILL_BASE
+TEMPLATE = SKILL_BASE / "templates" / "build" / "approval-brief.md"
+with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
+    WATCHER = json.load(_fh)["watcher"]
+
+OPENING = "Approval records your go; nothing is written to GitHub until increment I-2."
+REVIEWER_LINE = ("every reviewer runs on the same model as the workers, the one `model:` line of `iterplan-worker`; their independence rests on a fresh "
+                 "context and a different prompt; this differs from the review panel's rule that a reviewer be of a different model class; you may decide otherwise")
+WATCHER_LABELS = ("Models:", "Writes:", "Pipeline level of each story:", "Deferred by the label cap:", "Held back by a prerequisite:",
+                  "Repositories not watcher-ready:", "Left to a person:")
+WATCHER_PHRASES = ("From the moment `Approved` is set on an issue", "may start an agent on that issue", "`Worktree` stops", "`Full` runs", "`Full Submit` also",
+                   "coordinator must be running", "`without approved`")
+PIPELINE_LINE = re.compile(r"(?m)^- .+: .+ \(kind .+, size .+, gate .+, architecture change .+\)$")      # a story's level, its reason and the four card facts
+LEFT_ALONE_HEADING = "## Left alone"
+
+
+class BriefError(Exception):
+    """A refusal of `brief` or of `ruling approve`: the error code (empty for a plain failed check), the exit code and, for a wait, its line."""
+
+    def __init__(self, code: str, message: str, exit_code: int, wait: str = ""):
+        self.code, self.message, self.exit_code, self.wait = code, message, exit_code, wait
+        super().__init__(f"{code}: {message}")
+
+
+# ---------------------------------------------------------------- reading what the brief stands on
+class Read:
+    """Everything one brief reads, taken from the run files once."""
+
+    def __init__(self, run: state.Run, cfg: dict, facts: dict, root: str):
+        self.run, self.cfg, self.facts = run, cfg, facts
+        self.data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
+        self.keys = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
+        newest = live.reads_in_order(run)[-1]
+        rows = {r["key"]: r for r in tables.read(newest.with_suffix(".tsv"), "live-read.tsv")}
+        counts = json.loads(newest.read_text(encoding="utf-8")).get("owner_trigger_counts", {})
+        self.inp = writeplan.load_inputs(run, cfg, facts, rows, counts)
+        self.plan = writeplan.build(self.inp)
+        self.rows = self.plan.rows
+        self.shim = SimpleNamespace(cfg=cfg, keys=self.keys)
+        self.people = {p["id"]: p for p in cfg["people"]}
+        self.models = models_text(run, root)
+
+    def mark(self, key: str) -> str:
+        return planrecord.mark(key)
+
+    def name(self, pid: str) -> str:
+        return self.people[pid]["name"] if pid in self.people else pid
+
+
+def models_text(run: state.Run, root: str) -> str:
+    """The models used (D12): the session's, from the run record, and the worker agent's `model:` line."""
+    m = re.search(r"^Models: session=([^;]*);", state.record_text(run), re.M)
+    session = (m.group(1).strip() if m else "") or "not reported"
+    worker = "not reported"
+    try:
+        agent = workers.preflight(root).get("agent")
+        found = re.search(r"^model:\s*(\S+)\s*$", open(agent, encoding="utf-8").read(), re.M) if agent else None
+        worker = found.group(1) if found else worker
+    except OSError:
+        pass
+    return f"session {session}; workers and reviewers {worker}"
+
+
+# ---------------------------------------------------------------- the parts
+def first_line(plan_code: str, models: str) -> str:
+    return f"Plan code {plan_code}. Models: {models}. Reviewer model: {REVIEWER_LINE}."
+
+
+def write_counts(rows: list) -> Counter:
+    """Rows by write kind that a call would write: re-read rows and left-alone rows are never written, so they are not counted."""
+    return Counter(r["kind"] for r in rows if writeplan.classify(r) == "write")
+
+
+def counts_text(rows: list) -> str:
+    c = write_counts(rows)
+    return ", ".join(f"{k} {c[k]}" for k in writeplan.RELEASE["write_order_per_story"] if c.get(k)) or "none"
+
+
+def story_routes(r: Read) -> dict:
+    return {row["story key"]: row["launch"] for row in r.rows}
+
+
+def watcher_keys(r: Read) -> list:
+    return sorted((k for k, v in story_routes(r).items() if v == "watcher"), key=keymod.parse_key)
+
+
+def pipeline_lines(r: Read) -> list:
+    out = []
+    for key in watcher_keys(r):
+        row = next((x for x in r.rows if x["story key"] == key and x["kind"] == "pipeline"), None)
+        card = r.inp.cards[key]
+        facts = f"kind {card.get('kind', 'unknown')}, size {card.get('size', 'unknown')}, gate {card.get('gate', 'none') or 'none'}, architecture change {card.get('architecture-change', 'none')}"
+        if row:
+            out.append(f"{r.mark(key)}: {row['desired']}, because {row['reason']} ({facts})")
+        else:
+            out.append(f"{r.mark(key)}: no Pipeline row is planned ({facts})")
+    return out
+
+
+def held_back(r: Read) -> list:
+    return sorted({ln.split(":")[0] for ln in r.plan.start_left if "start left to a person: waits for" in ln}, key=keymod.parse_key)
+
+
+def left_to_person(r: Read) -> list:
+    out = []
+    for ln in r.plan.start_left:
+        key, _, why = ln.partition(": start left to a person: ")
+        if not why.startswith("waits for"):
+            out.append(f"{r.mark(key)}: {why}")
+    return out
+
+
+def not_ready(r: Read) -> list:
+    out = []
+    for key, info in sorted(r.facts.get("repositories", {}).items()):
+        if info.get("watched") and not info.get("watcher_ready"):
+            out.append(f"{key}: {'; '.join(info.get('reasons') or ['not ready'])}")
+    return out
+
+
+def watcher_paragraph(r: Read) -> str:
+    """The paragraph that must carry any plan with a story on the `watcher` route (DV6, G12)."""
+    per_cycle, per_day = WATCHER["starts_per_cycle"], WATCHER["starts_per_24_hours"]
+    head = (f"From the moment `Approved` is set on an issue, the issue watcher on its owner's machine may start an agent on that issue in its next cycle, "
+            f"at most {per_cycle} start per cycle and {per_day} per 24 hours, at the Pipeline level shown for each story below. `Worktree` stops at the plan "
+            "boundary until a person approves the plan; `Full` runs every step including `/sc:implement` but makes no commit or push; `Full Submit` also "
+            "commits, pushes the branch and opens the pull request, and never merges. The repository's coordinator must be running, or the agents the watcher "
+            "starts wait: nothing starts for a claimed issue while it is down. Approving with `without approved` writes everything else and leaves each start to a person.")
+    return "\n\n".join([
+        head,
+        f"Models: {r.models}",
+        f"Writes: {counts_text(r.rows)}",
+        "Pipeline level of each story:\n" + planrecord.bullets(pipeline_lines(r)),
+        "Deferred by the label cap: " + (", ".join(r.mark(k) for k in r.plan.deferred) or "none"),
+        "Held back by a prerequisite: " + (", ".join(r.mark(k) for k in held_back(r)) or "none"),
+        "Repositories not watcher-ready: " + ("; ".join(not_ready(r)) or "none"),
+        "Left to a person:\n" + planrecord.bullets(left_to_person(r)),
+    ])
+
+
+def what_yes_writes(r: Read) -> str:
+    routes = story_routes(r)
+    restricted = [f"{row['kind']} on {r.mark(row['story key'])}" for row in r.rows if writeplan.classify(row) == "write" and row["restricted"] == "yes"]
+    launch = [f"{r.mark(k)}: {'watcher' if v == 'watcher' else 'manual, claim it by hand'}" for k, v in sorted(routes.items(), key=lambda kv: keymod.parse_key(kv[0]))]
+    parts = [OPENING,
+             f"Rows by write kind (rows that only read a value already at the plan, and rows left alone, are not counted): {counts_text(r.rows)}.",
+             "Restricted rows (the writer lacks the permission; no handoff folder exists in this version): " + (", ".join(restricted) or "none") + ".",
+             "Launch route of each story:\n" + planrecord.bullets(launch),
+             "A recorded `move` ruling moves nothing on the board in this version."]
+    if watcher_keys(r):
+        parts.append(watcher_paragraph(r))
+    return "\n\n".join(parts)
+
+
+def decisions(r: Read, plan_code: str) -> str:
+    items = []
+    for ln in r.plan.escalations:
+        if "start left to a person" in ln:
+            items.append(f"{ln}\n  - Yes, clear it: change what the line names (a ruling, or the value by hand on GitHub), then rebuild, run `live` and review again.\n"
+                         "  - No, leave it: the story is left to a person and gets no `approved` row.")
+        else:
+            items.append(f"{ln}\n  - Yes: move it on the board by hand, then run `live` again.\n  - No: the next plan selects it out as `other-iteration`.")
+    return "\n".join(f"- {i}" for i in items) if items else "None."
+
+
+def findings_at_cap(r: Read) -> str:
+    rows = review.open_decision_rows(r.run, "plan")
+    if not rows:
+        return "None."
+    ledger = review.loop_ledger(r.run, "plan")[1] or {}
+    claims = {x["lid"]: x.get("claim", "") for x in ledger.get("rows", [])}
+    return "\n".join(f"- plan:{x['lid']} (a Decision row): {claims.get(x['lid'], '')}. Accept it with `accept-findings plan:{x['lid']}` in the approval line." for x in rows)
+
+
+def left_alone_section(r: Read) -> str:
+    rows = [x for x in r.rows if writeplan.classify(x) == "left-alone"]
+    if not rows:
+        return ""
+    lines = []
+    for x in rows:
+        who = r.mark(x["story key"])
+        if x["kind"] == "assignee-add":
+            others = [a for a in x["observed before"].split(",") if a and a.lower() != x["desired"].lower()] or [x["observed before"]]
+            lines += [f"story {who} still has {a} assigned; ruling `assignee-remove` would clear it (blocks Approved: {x['blocks approved']})" for a in others]
+        else:
+            lines.append(f"{who}: the {x['kind']} is already set to {x['observed before']}; the plan wanted {x['desired']}; left alone (blocks Approved: {x['blocks approved']})")
+    return f"\n{LEFT_ALONE_HEADING}\n\n" + planrecord.bullets(lines) + "\n"
+
+
+def features_and_tasks(r: Read) -> str:
+    d, st = r.data, r.data["stories"]
+    theme_rows = [[t["theme"], t["feature"], t["reason"], r.name(t["owner"]) if t.get("owner") else "none", len(t["stories"])] for t in d.get("themes", [])]
+    shared = []
+    for t in d.get("themes", []):
+        owners = sorted({st[k]["owner"] for k in t["stories"] if k in st})
+        if len(owners) > 1:
+            rules = sorted({st[k].get("split_rule") or "none" for k in t["stories"] if k in st})
+            shared.append(f"theme {t['theme']} is shared by {', '.join(r.name(o) for o in owners)}; split rule: {'; '.join(rules)}")
+    tasks = [[t["person"] and r.name(t["person"]), t["id"], t["feature"], t["stories"]] for t in sorted(d.get("tasks", []), key=lambda t: (t["person"], t["id"]))]
+    merges = [f"task {a} would merge into {b}; it happens only on a task-merge ruling" for a, b in d.get("task_merge_proposals", {}).items()
+              if not any(m["task"] == a for m in d.get("task_merges", []))]
+    return "\n\n".join([
+        planrecord.table(["Theme", "Feature", "Reason", "Proposed owner", "Stories"], theme_rows),
+        "Themes in Other:\n" + planrecord.bullets([t["theme"] for t in d.get("themes", []) if t["feature"] == "other"]),
+        "Themes placed by meaning, offered as additions to `features[].themes`:\n"
+        + planrecord.bullets([f"feature {t['feature']}: add the theme {t['theme']}" for t in d.get("themes", []) if t["reason"] == "meaning"]),
+        "Tasks by person:\n" + planrecord.table(["Person", "Task", "Feature", "Stories"], tasks),
+        "Themes shared by several people:\n" + planrecord.bullets(shared),
+        "Proposed task merges:\n" + planrecord.bullets(merges),
+    ])
+
+
+def approval_line(run: state.Run) -> str:
+    return f"approved ap-{run.id}-plan-{state.plan_code(run)}"
+
+
+def your_answer(r: Read) -> str:
+    base = approval_line(r.run)
+    return "\n\n".join([
+        "Answer with exactly this line, typed by you (or quoted by a coordinator, with the coordinator's name):",
+        f"`{base}`",
+        "It may be followed by `without <kind>[,<kind>]` (the write kinds you drop), `no-publish`, and `accept-findings <target>:<ledger id>[,<target>:<ledger id>]` "
+        "(only for Decision rows listed above), in that order. Anything else is refused. A ruling or a rebuild after you answer changes the plan code, and the "
+        "answer no longer matches.",
+    ])
+
+
+# ---------------------------------------------------------------- the whole brief and its self-check
+def build(r: Read) -> str:
+    code = state.plan_code(r.run)
+    values = {
+        "FIRST_LINE": first_line(code, r.models), "ITERATION": r.data.get("iteration") or r.facts["iteration"]["title"], "RUN_ID": r.run.id,
+        "WHAT_YES_WRITES": what_yes_writes(r), "DECISIONS": decisions(r, code), "FINDINGS": findings_at_cap(r), "LEFT_ALONE_SECTION": left_alone_section(r),
+        "FEATURES_AND_TASKS": features_and_tasks(r), "YOUR_ANSWER": your_answer(r),
+    }
+    text = planrecord.fill(TEMPLATE.read_text(encoding="utf-8"), values)
+    text = re.sub(r"\n{3,}", "\n\n", text)
+    return planrecord.finish(r.shim, text)
+
+
+def check_brief(text: str, plan_code: str, watcher_stories: int, left_alone: bool) -> list:
+    """What a brief lacks: the plan code, the models and the reviewer-model statement in its first line, the opening sentence about I-2, the watcher
+    paragraph when a story is on the watcher route and the Left alone section when the write plan holds a left-alone row."""
+    problems = []
+    first = text.split("\n", 1)[0]
+    if f"Plan code {plan_code}" not in first:
+        problems.append("the first line does not hold the plan code")
+    if "Models:" not in first or "workers and reviewers" not in first:
+        problems.append("the first line does not name the models")
+    if "different model class" not in first or "same model as the workers" not in first:
+        problems.append("the first line does not carry the reviewer-model statement")
+    if OPENING not in text:
+        problems.append("the part on what yes writes does not open with the sentence about increment I-2")
+    if watcher_stories:
+        missing = [label for label in WATCHER_LABELS if not re.search(rf"(?m)^{re.escape(label)}", text)]      # at the start of a line: the first line holds `Models:` too
+        missing += [phrase for phrase in WATCHER_PHRASES if phrase not in text]
+        if missing:
+            problems.append("a story is planned on the watcher route but the watcher paragraph is missing or incomplete: " + ", ".join(missing))
+        shown = len(PIPELINE_LINE.findall(text))
+        if shown != watcher_stories:
+            problems.append(f"the watcher paragraph shows {shown} story lines with a Pipeline level, its reason and the four card facts, but {watcher_stories} stories are on the watcher route")
+    if left_alone and LEFT_ALONE_HEADING not in text:
+        problems.append("the write plan holds a left-alone row but the brief has no 'Left alone' section")
+    return problems
+
+
+# ---------------------------------------------------------------- the approval line
+APPROVAL = re.compile(r"^approved ap-(?P<run>\S+?)-plan-(?P<code>[0-9a-f]{12})(?P<rest>(?: \S+)*)$")
+TOKEN = re.compile(r"^(?:links|plan):L[0-9]+$")
+
+
+def parse_line(message: str, channel: str) -> dict:
+    """The parts of the exact approval line; anything but the exact line is E-ITER-APPROVAL-REFUSED. A relayed line may be quoted."""
+    text = message.strip()
+    if channel == "relay" and len(text) > 1 and text[0] == text[-1] and text[0] in "\"'":
+        text = text[1:-1].strip()
+    m = APPROVAL.match(text)
+    if not m:
+        raise BriefError("E-ITER-APPROVAL-REFUSED", "the message is not the exact approval line: approved ap-<run id>-plan-<plan code>, then optionally "
+                                                    "`without <kind>[,<kind>]`, `no-publish` and `accept-findings <target>:<ledger id>[,...]`", 4)
+    rest = m.group("rest").split()
+    out = {"line": text, "run": m.group("run"), "code": m.group("code"), "without": [], "no_publish": False, "accept": []}
+    i = 0
+    if i < len(rest) and rest[i] == "without":
+        if i + 1 >= len(rest):
+            raise BriefError("E-ITER-APPROVAL-REFUSED", "`without` needs a list of write kinds", 4)
+        out["without"] = rest[i + 1].split(",")
+        bad = [k for k in out["without"] if k not in config.WRITE_KINDS]
+        if bad:
+            raise BriefError("E-ITER-APPROVAL-REFUSED", f"`without` names {', '.join(bad)}, which is not a write kind ({', '.join(config.WRITE_KINDS)})", 4)
+        i += 2
+    if i < len(rest) and rest[i] == "no-publish":
+        out["no_publish"] = True
+        i += 1
+    if i < len(rest) and rest[i] == "accept-findings":
+        if i + 1 >= len(rest):
+            raise BriefError("E-ITER-APPROVAL-REFUSED", "`accept-findings` needs <target>:<ledger id>", 4)
+        out["accept"] = rest[i + 1].split(",")
+        if not all(TOKEN.match(t) for t in out["accept"]):
+            raise BriefError("E-ITER-APPROVAL-REFUSED", "`accept-findings` takes <target>:<ledger id>[,...] with the target links or plan", 4)
+        i += 2
+    if i != len(rest):
+        raise BriefError("E-ITER-APPROVAL-REFUSED", f"the line has words after the allowed parts: {' '.join(rest[i:])}", 4)
+    return out
+
+
+def approval_current(run: state.Run) -> dict | None:
+    """The newest approval row whose recorded plan hash is the plan hash now (a ruling after approval makes it None)."""
+    p = run.p("approvals.tsv")
+    if not p.is_file():
+        return None
+    now = state.plan_hash(run)
+    rows = [r for r in tables.read(p) if r["plan_hash"] == now]
+    return rows[-1] if rows else None
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py
index d389d57ef..6cf075e5e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py
@@ -262,6 +262,38 @@ def record_acceptance(run: state.Run, target: str) -> bool:
     return True
 
 
+# ---------------------------------------------------------------- Decision rows the approver may accept at the cap
+def open_decision_rows(run: state.Run, target: str) -> list[dict]:
+    """Rows of the current loop that are still open and count as `other` at their strictest member: the only rows `accept-findings` may name."""
+    _, ledger = loop_ledger(run, target)
+    if not ledger:
+        return []
+    return [{"target": target, "lid": r["lid"], "status": r["status"]} for r in ledger.get("rows", [])
+            if r.get("blocking") and r.get("status") in ("open", "regressed") and not is_strict(strictest(run, ledger, r))]
+
+
+def acceptance_problems(run: state.Run, tokens: list[str]) -> list[str]:
+    """Why an `accept-findings` list is refused (empty when every token may be accepted): each token is `<target>:<ledger id>`, names an open
+    row of that target's current loop whose strictest member is `other`, and the loop is at its cap. Nothing is deferred here: the session
+    runs `superclaude review ledger defer` for the accepted rows only after the approval is recorded."""
+    out = []
+    for token in tokens:
+        target, _, lid = token.partition(":")
+        _, ledger = loop_ledger(run, target) if target in TARGETS else ("", None)
+        row = next((r for r in (ledger or {}).get("rows", []) if r["lid"] == lid), None)
+        if row is None:
+            out.append(f"{token} is not a row of the {target} review of this loop")
+        elif row.get("status") not in ("open", "regressed"):
+            out.append(f"{token} is {row.get('status')}, not open: nothing to accept")
+        elif not row.get("blocking"):
+            out.append(f"{token} is not blocking: nothing to accept")
+        elif is_strict(cat := strictest(run, ledger, row)):
+            out.append(f"{token} counts as {cat}: only a Decision row can be accepted")
+        elif loop_state(run, target)["state"] != "escalate":
+            out.append(f"{token}: the {target} review is not at its cap, so a Decision row is fixed, not accepted")
+    return out
+
+
 # ---------------------------------------------------------------- what blocks the later steps
 def blocking_rows(run: state.Run) -> list[dict]:
     """Every row of a current loop's ledger that counts as Missing, Safety or Data-loss and is not `resolved` (a deferred one included)."""
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/approval-brief.md b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/approval-brief.md
new file mode 100644
index 000000000..f4f9eb5b9
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/approval-brief.md
@@ -0,0 +1,25 @@
+{{FIRST_LINE}}
+
+# Approval brief for {{ITERATION}}
+
+Run: {{RUN_ID}}
+
+## What yes writes
+
+{{WHAT_YES_WRITES}}
+
+## Decisions
+
+{{DECISIONS}}
+
+## Open findings at the cap
+
+{{FINDINGS}}
+{{LEFT_ALONE_SECTION}}
+## The features and tasks
+
+{{FEATURES_AND_TASKS}}
+
+## Your answer
+
+{{YOUR_ANSWER}}
diff --git a/tests/skills/iteration_plan/test_brief.py b/tests/skills/iteration_plan/test_brief.py
new file mode 100644
index 000000000..243918d1b
--- /dev/null
+++ b/tests/skills/iteration_plan/test_brief.py
@@ -0,0 +1,240 @@
+"""The approval brief (`brief`, design sections 10 and 11, DV1): what it holds, each refusal beside a passing brief, and the waits.
+
+The review ledger is the real engine's (see test_review_loop.py); the brief is built from the run files a plan run leaves."""
+import json
+import re
+
+import pytest
+from lib import brief, review, state, tables  # noqa: E402
+
+from .snapworld import issue
+from .test_ongoing_live import live_box, world  # noqa: E402,F401
+from .test_review_loop import _in_the_run_folder, finding, plan_box, review_round  # noqa: E402,F401
+from .test_select import card_text
+
+MAP_EXTRA = {
+    "iteration": "Iteration 4",
+    "themes": [{"theme": "Invoices", "feature": "billing", "reason": "meaning", "owner": "lou", "stories": ["WEB-12"]},
+               {"theme": "Forms", "feature": "other", "reason": "none", "owner": "lou", "stories": ["WEB-13"]}],
+    "tasks": [{"id": "billing-lou", "person": "lou", "feature": "billing", "stories": 1, "merged_from": []},
+              {"id": "other-lou", "person": "lou", "feature": "other", "stories": 1, "merged_from": []}],
+    "task_merge_proposals": {"other-lou": "billing-lou"},
+    "task_merges": [],
+}
+
+
+def lines(out):
+    return [ln for ln in out.splitlines()]
+
+
+@pytest.fixture
+def brief_box(plan_box, capsys):  # noqa: F811 (pytest fixtures imported from test_review_loop)
+    """The plan run of test_review_loop with a fuller map (themes, tasks, a proposed task merge) and a clean review PASS."""
+    run = plan_box.run
+    data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
+    for k, s in data["stories"].items():
+        s.update(owner="lou", split_rule="", feature="billing" if k == "WEB-12" else "other")      # a member who is neither the approver nor the writer
+    data.update(MAP_EXTRA)
+    run.p("plan", "map.json").write_text(json.dumps(data), encoding="utf-8")
+    run.p("cards", "batch-01.md").write_text(
+        "Status: complete\n\n" + card_text("WEB-12", **{"kind": "bug-fix"}) + card_text("WEB-13", **{"kind": "feature"}), encoding="utf-8")
+    for item in plan_box.world.issues["sample-org/web"]:
+        item["issue_field_values"] = []                                                   # an issue whose organization fields can be read, none set
+    cfg = json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
+    next(p for p in cfg["people"] if p["id"] == "lou")["launch"] = "watcher"             # the owner's stories start by the watcher
+    run.p("config.lock.json").write_text(json.dumps(cfg), encoding="utf-8")
+    plan_box.refresh(capsys)
+    review_round(plan_box, capsys, [])
+    return plan_box
+
+
+def run_brief(box, capsys, *extra):
+    code = box.drive(capsys, "brief", "--root", str(box.root), *extra)
+    return code
+
+
+def text_of(box):
+    return box.run.p("approval-brief.md").read_text(encoding="utf-8")
+
+
+# ---------------------------------------------------------------- a passing brief
+def test_a_brief_is_built_on_a_current_review_and_live_read_and_is_the_approval_wait(brief_box, capsys):
+    code, line, out = run_brief(brief_box, capsys)
+    assert code == 5 and "ITERPLAN brief wait" in line, line
+    assert lines(out)[-1].startswith("DECISION NEEDED:") and f"approved ap-{brief_box.run.id}-plan-{state.plan_code(brief_box.run)}" in lines(out)[-1]
+    text = text_of(brief_box)
+    first = text.split("\n", 1)[0]
+    assert f"Plan code {state.plan_code(brief_box.run)}" in first and "Models: session" in first and "workers and reviewers sonnet" in first
+    assert "different model class" in first and "same model as the workers" in first
+    assert "## What yes writes\n\nApproval records your go; nothing is written to GitHub until increment I-2." in text
+    assert "A recorded `move` ruling moves nothing on the board in this version." in text
+    for label in brief.WATCHER_LABELS:
+        assert re.search(rf"(?m)^{re.escape(label)}", text), label
+    assert "coordinator must be running" in text and "`without approved`" in text and "at most 1 start per cycle and 50 per 24 hours" in text
+    assert "- sample-org/web #12 (Issue 12): watcher" in text and "- sample-org/web #13 (Issue 13): watcher" in text
+    assert "manual, claim it by hand" not in text                                          # both stories are on the watcher route
+    assert "Writes: assignee-add 1, trigger-label 2, pipeline 2, status 2, approved 2" in text            # the story nobody was assigned to gets its owner
+    assert "## Left alone" in text and "the iteration is already set to Iteration 3; the plan wanted Iteration 4; left alone (blocks Approved: no)" in text
+    assert "still has" not in text and "## Open findings at the cap\n\nNone." in text
+    assert "Invoices" in text and "Themes placed by meaning" in text and "feature billing: add the theme Invoices" in text
+    assert "task other-lou would merge into billing-lou" in text and "Tasks by person:" in text
+    assert not re.search(f"[{chr(0x2013)}{chr(0x2014)}]", text) and "{{" not in text
+
+
+def test_the_brief_names_each_stories_level_with_its_reason_and_the_four_card_facts(brief_box, capsys):
+    run_brief(brief_box, capsys)
+    text = text_of(brief_box)
+    assert "- sample-org/web #12 (Issue 12): Full, because bug (kind bug-fix, size S, gate none, architecture change none)" in text
+    assert "- sample-org/web #13 (Issue 13): Full, because feature (kind feature, size S, gate none, architecture change none)" in text
+
+
+def test_counts_leave_re_read_and_left_alone_rows_out(brief_box, capsys):
+    rows = tables.read(brief_box.run.p("apply-plan.tsv"))
+    kinds = {name: [r for r in rows if brief.writeplan.classify(r) == name] for name in ("write", "re-read", "left-alone")}
+    assert kinds["re-read"] and kinds["left-alone"] and len(kinds["write"]) < len(rows)         # rows that no call writes exist beside the writes
+    run_brief(brief_box, capsys)
+    assert f"Writes: {brief.counts_text(rows)}" in text_of(brief_box)
+    assert sum(brief.write_counts(rows).values()) == len(kinds["write"])
+
+
+# ---------------------------------------------------------------- each missing part is a refusal, beside the passing brief
+def refused_then_passes(box, capsys, monkeypatch, what, why):
+    code, line, _ = run_brief(box, capsys)
+    assert code == 1 and why in line, line
+    assert not box.run.p("approval-brief.md").exists()
+    monkeypatch.undo()
+    assert run_brief(box, capsys)[0] == 5                                                  # the same run passes once the part is back
+    box.run.p("approval-brief.md").unlink()
+
+
+def test_a_first_line_without_the_plan_code_is_refused(brief_box, capsys, monkeypatch):
+    monkeypatch.setattr(brief, "first_line", lambda code, models: f"Models: {models}. Reviewer model: {brief.REVIEWER_LINE}.")
+    refused_then_passes(brief_box, capsys, monkeypatch, "plan code", "the first line does not hold the plan code")
+
+
+def test_a_first_line_without_the_models_is_refused(brief_box, capsys, monkeypatch):
+    monkeypatch.setattr(brief, "first_line", lambda code, models: f"Plan code {code}. Reviewer model: {brief.REVIEWER_LINE}.")
+    refused_then_passes(brief_box, capsys, monkeypatch, "models", "the first line does not name the models")
+
+
+def test_a_first_line_without_the_reviewer_model_statement_is_refused(brief_box, capsys, monkeypatch):
+    monkeypatch.setattr(brief, "first_line", lambda code, models: f"Plan code {code}. Models: {models}.")
+    refused_then_passes(brief_box, capsys, monkeypatch, "reviewer", "the first line does not carry the reviewer-model statement")
+
+
+def test_a_what_yes_writes_part_without_the_i_2_opening_is_refused(brief_box, capsys, monkeypatch):
+    monkeypatch.setattr(brief, "what_yes_writes", lambda r: "Counts only.")
+    refused_then_passes(brief_box, capsys, monkeypatch, "opening", "does not open with the sentence about increment I-2")
+
+
+def test_a_watcher_story_without_the_watcher_paragraph_is_refused(brief_box, capsys, monkeypatch):
+    assert brief.OPENING                                                                    # the opening stays; only the paragraph goes
+    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: "")
+    refused_then_passes(brief_box, capsys, monkeypatch, "paragraph", "the watcher paragraph is missing or incomplete")
+
+
+@pytest.mark.parametrize("label", list(brief.WATCHER_LABELS))
+def test_a_watcher_paragraph_missing_one_of_its_parts_is_refused(label, brief_box, capsys, monkeypatch):
+    real = brief.watcher_paragraph
+    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: real(r).replace(label, "Dropped:"))
+    refused_then_passes(brief_box, capsys, monkeypatch, label, "the watcher paragraph is missing or incomplete")
+
+
+@pytest.mark.parametrize("phrase", list(brief.WATCHER_PHRASES))
+def test_a_watcher_paragraph_without_one_of_its_statements_is_refused(phrase, brief_box, capsys, monkeypatch):
+    """The statement of what `Approved` lets the watcher do, the three levels, the coordinator and `without approved`: none carries a label."""
+    real = brief.watcher_paragraph
+    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: real(r).replace(phrase, "something else"))
+    refused_then_passes(brief_box, capsys, monkeypatch, phrase, "the watcher paragraph is missing or incomplete")
+
+
+def test_a_watcher_story_without_its_pipeline_line_or_with_a_line_missing_its_card_facts_is_refused(brief_box, capsys, monkeypatch):
+    real = brief.pipeline_lines
+    monkeypatch.setattr(brief, "pipeline_lines", lambda r: real(r)[:1])                                    # one of the two stories has no line
+    refused_then_passes(brief_box, capsys, monkeypatch, "line", "shows 1 story lines with a Pipeline level, its reason and the four card facts, but 2 stories")
+    monkeypatch.setattr(brief, "pipeline_lines", lambda r: [ln.split(" (kind ")[0] for ln in real(r)])      # the level and reason, but not the card facts
+    refused_then_passes(brief_box, capsys, monkeypatch, "facts", "shows 0 story lines with a Pipeline level, its reason and the four card facts, but 2 stories")
+
+
+def test_with_no_story_on_the_watcher_route_no_paragraph_is_needed(brief_box, capsys, monkeypatch):
+    monkeypatch.setattr(brief, "watcher_keys", lambda r: [])
+    monkeypatch.setattr(brief, "story_routes", lambda r: {k: "manual" for k in ("WEB-12", "WEB-13")})
+    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: "")
+    assert run_brief(brief_box, capsys)[0] == 5
+    assert "claim it by hand" in text_of(brief_box) and "Left to a person:" not in text_of(brief_box)
+
+
+@pytest.fixture
+def left_box(world, brief_box, capsys):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
+    """The brief run, with another person assigned beside the owner of one story: a `left-alone` row that blocks Approved."""
+    world.issues["sample-org/web"][2] = {**issue(13, ["lou-sample", "other-person"], title="Tidy the form"), "issue_field_values": []}
+    return brief_box
+
+
+def test_a_left_alone_row_needs_its_section_in_the_brief(left_box, capsys, monkeypatch):
+    assert left_box.drive(capsys, "live")[0] == 1                                           # someone was assigned on GitHub since the last read: drift
+    left_box.refresh(capsys)
+    review_round(left_box, capsys, [], rebuild=True)                                        # the facts changed, so a new loop opens: its first round (a file the old loop's round 1 used) passes
+    rows = [r for r in tables.read(left_box.run.p("apply-plan.tsv")) if brief.writeplan.classify(r) == "left-alone"]
+    assert [r["kind"] for r in rows if r["blocks approved"] == "yes"] == ["assignee-add"]       # beside the iteration row, which blocks nothing
+    code, line, _ = run_brief(left_box, capsys)
+    assert code == 5, line
+    text = text_of(left_box)
+    assert "## Left alone" in text and "still has other-person assigned; ruling `assignee-remove` would clear it (blocks Approved: yes)" in text
+    left_box.run.p("approval-brief.md").unlink()
+    monkeypatch.setattr(brief, "left_alone_section", lambda r: "")
+    code, line, _ = run_brief(left_box, capsys)
+    assert code == 1 and "no 'Left alone' section" in line
+
+
+# ---------------------------------------------------------------- the stops
+def test_a_ruling_after_the_live_read_makes_the_brief_refuse_with_the_live_code_and_a_new_read_lifts_it(brief_box, capsys):
+    brief_box.ruling("R5", "note")
+    code, line, _ = run_brief(brief_box, capsys)
+    assert code == 4 and "E-ITER-LIVE-STALE" in line and "`live`" in line and "`plan-writes`" in line
+    assert not brief_box.run.p("approval-brief.md").exists()
+
+
+def test_a_plan_changed_after_the_review_passed_makes_the_brief_refuse_with_the_review_code_and_a_new_round_lifts_it(brief_box, capsys):
+    brief_box.ruling("R5", "note")
+    brief_box.refresh(capsys)                                                               # the live read is current again, the review is not
+    code, line, _ = run_brief(brief_box, capsys)
+    assert code == 4 and "E-ITER-REVIEW-STALE" in line and "hashes recorded then differ" in line
+    review_round(brief_box, capsys, [])                                                     # a ruling inside the loop keeps the ledger: round 2 passes
+    assert run_brief(brief_box, capsys)[0] == 5
+
+
+def test_an_unresolved_missing_requirement_row_is_the_review_cap_wait_with_its_row_ids_and_strictest_category(plan_box, capsys):  # noqa: F811
+    review_round(plan_box, capsys, [finding()])
+    code, line, out = run_brief(plan_box, capsys)
+    assert code == 5 and "E-ITER-REVIEW-CAP" in line
+    assert "plan:L1 (missing-requirement, open)" in out and lines(out)[-1].startswith("DECISION NEEDED:") and "plan:L1" in lines(out)[-1]
+    assert not plan_box.run.p("approval-brief.md").exists()
+
+
+def test_a_row_whose_first_member_is_other_and_later_member_is_safety_is_the_cap_wait_beside_an_all_other_row_that_builds(plan_box, capsys):  # noqa: F811
+    review_round(plan_box, capsys, [finding(category="other")])
+    review_round(plan_box, capsys, [finding(fid="F2", category="safety")])
+    code, line, out = run_brief(plan_box, capsys)
+    assert code == 5 and "E-ITER-REVIEW-CAP" in line and "plan:L1 (safety, " in out
+
+
+def test_at_the_cap_with_only_decision_rows_the_brief_lists_them_for_accept_findings(plan_box, capsys):  # noqa: F811
+    for _ in range(3):
+        review_round(plan_box, capsys, [finding(category="other", severity="MAJOR")])
+    assert review.loop_state(plan_box.run, "plan")["state"] == "escalate"
+    code, line, out = run_brief(plan_box, capsys)
+    assert code == 5 and "ITERPLAN brief wait" in line, out
+    text = text_of(plan_box)
+    assert "plan:L1 (a Decision row)" in text and "`accept-findings plan:L1`" in text
+
+
+def test_no_review_yet_is_the_review_stop(plan_box, capsys):  # noqa: F811
+    code, line, _ = run_brief(plan_box, capsys)
+    assert code == 4 and "E-ITER-REVIEW-STALE" in line and "has not run" in line
+
+
+def test_a_brief_needs_a_map(live_box, capsys):                                             # noqa: F811
+    import iterplan
+    assert iterplan.main(["brief", "--run", str(live_box.path), "--session", "s1"]) == 1
+    assert "no map" in capsys.readouterr().out
diff --git a/tests/skills/iteration_plan/test_review_loop.py b/tests/skills/iteration_plan/test_review_loop.py
index 93a8e6f0b..707f4f317 100644
--- a/tests/skills/iteration_plan/test_review_loop.py
+++ b/tests/skills/iteration_plan/test_review_loop.py
@@ -419,9 +419,9 @@ def engine_ledger_cmd(box, *args, target="plan"):
     return CliRunner().invoke(ledger_cmd.command, [args[0], "--ledger", ledger_of(box, target)[0], *args[1:]])
 
 
-def review_round(box, capsys, findings=(), priors=(), target="plan"):
+def review_round(box, capsys, findings=(), priors=(), target="plan", rebuild=False):
     """One whole round: prepare, a reviewer fills the stub, check, merge. Returns the engine's printed result."""
-    code, line, _ = box.qa(capsys, target)
+    code, line, _ = box.qa(capsys, target, *(["--rebuild"] if rebuild else []))
     assert code == 0, line
     n = int(kv(line, "round"))
     box.run.p("qa", f"{target}-r{n}.md").write_text(fill(box.stub(n, target), findings, priors), encoding="utf-8")
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index eee98b74f..ed7da0f4e 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -9,7 +9,18 @@ import pytest
 
 SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
 sys.path.insert(0, str(SKILL / "scripts"))
-from lib import qa, review, rulings, state, tables  # noqa: E402
+from lib import brief, qa, review, rulings, state, tables  # noqa: E402
+
+from .test_brief import brief_box  # noqa: E402,F401
+from .test_ongoing_live import live_box, world  # noqa: E402,F401
+from .test_review_loop import (  # noqa: E402,F401
+    _in_the_run_folder,
+    engine_ledger_cmd,
+    finding,
+    ledger_of,
+    plan_box,
+    review_round,
+)
 
 NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
 QUOTE = 'Kim wrote: "yes, put it in"'
@@ -284,3 +295,146 @@ def test_only_the_current_loops_ledgers_are_read(run):
     assert review.blocking_rows(run)
     run.p("config.lock.json").write_text('{"time_zone": "Asia/Tokyo"}', encoding="utf-8")                       # a change from outside the loop: a new ledger name
     assert review.blocking_rows(run) == []
+
+
+# ---------------------------------------------------------------- ruling approve (design section 10, DV1): the exact line, bound to the plan hash
+AT = "2026-12-12T09:30:00Z"
+
+
+def approval_line(box, tail=""):
+    return f"approved ap-{box.run.id}-plan-{state.plan_code(box.run)}{tail}"
+
+
+def approve(box, capsys, message, by="kim", channel="chat", relayed_by=None, at=AT):
+    argv = ["ruling", "approve", "--message", message, "--at", at, "--by", by, "--channel", channel]
+    if relayed_by is not None:
+        argv += ["--relayed-by", relayed_by]
+    return box.drive(capsys, *argv)
+
+
+def approvals(box):
+    p = box.run.p("approvals.tsv")
+    return tables.read(p) if p.is_file() else []
+
+
+def built(box, capsys):
+    assert box.drive(capsys, "brief", "--root", str(box.root))[0] == 5
+    return box
+
+
+def test_ruling_approve_accepts_the_exact_line_from_chat_and_from_relay_with_a_name_and_a_quoted_line(brief_box, capsys):  # noqa: F811
+    built(brief_box, capsys)
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
+    assert code == 0 and "approval=A1" in line and "channel=chat" in line, line
+    row = approvals(brief_box)[0]
+    assert (row["approver"], row["channel"], row["relayed_by"], row["line"], row["time"]) == ("kim", "chat", "", approval_line(brief_box), AT)
+    assert row["plan_hash"] == state.plan_hash(brief_box.run) and row["plan_code"] == state.plan_code(brief_box.run) and state.ends_10(brief_box.run)
+    code, line, _ = approve(brief_box, capsys, f'"{approval_line(brief_box)}"', channel="relay", relayed_by="Coordinator Sam")
+    assert code == 0 and "approval=A2" in line
+    second = approvals(brief_box)[1]
+    assert (second["channel"], second["relayed_by"], second["line"]) == ("relay", "Coordinator Sam", approval_line(brief_box))
+
+
+def test_ruling_approve_records_what_the_approver_dropped(brief_box, capsys):  # noqa: F811
+    built(brief_box, capsys)
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box, " without approved,status no-publish"))
+    assert code == 0 and "without=approved,status" in line and "no_publish=yes" in line
+    row = approvals(brief_box)[0]
+    assert row["without"] == "approved,status" and row["no_publish"] == "yes" and row["accept_findings"] == ""
+
+
+@pytest.mark.parametrize("name,kwargs,code_word,exit_code", [
+    ("a paraphrase", {"message": "yes, go ahead and approve the plan"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("a wrong plan code", {"tail": None, "message": "approved ap-{run}-plan-000000000000"}, "E-ITER-APPROVAL-STALE", 4),
+    ("a short plan code", {"message": "approved ap-{run}-plan-abc"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("a non-approver", {"by": "lou"}, "E-ITER-NOT-APPROVER", 4),
+    ("a relay with no name", {"channel": "relay"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("a name given to a chat approval", {"relayed_by": "Someone"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("words after the allowed parts", {"tail": " and also merge it"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("a kind that is not a write kind", {"tail": " without everything"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("the parts in another order", {"tail": " no-publish without approved"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("another run's line", {"message": "approved ap-other-run-plan-{code}"}, "E-ITER-APPROVAL-REFUSED", 4),
+    ("a time that is not a time", {"at": "yesterday"}, "E-ITER-APPROVAL-REFUSED", 4),
+])
+def test_ruling_approve_refuses_anything_but_the_exact_line_from_the_approver(name, kwargs, code_word, exit_code, brief_box, capsys):  # noqa: F811
+    built(brief_box, capsys)
+    kw = dict(kwargs)
+    message = kw.pop("message", None)
+    tail = kw.pop("tail", "")
+    message = (message or approval_line(brief_box, tail)).format(run=brief_box.run.id, code=state.plan_code(brief_box.run))
+    code, line, _ = approve(brief_box, capsys, message, **kw)
+    assert code == exit_code and code_word in line, line
+    assert approvals(brief_box) == []                                                       # nothing was recorded
+    assert approve(brief_box, capsys, approval_line(brief_box))[0] == 0                       # beside the exact line, which is
+
+
+def test_ruling_approve_needs_the_brief_that_was_built_for_this_plan(brief_box, capsys):  # noqa: F811
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
+    assert code == 4 and "E-ITER-APPROVAL-STALE" in line and "run brief again" in line
+    built(brief_box, capsys)
+    assert approve(brief_box, capsys, approval_line(brief_box))[0] == 0
+
+
+def test_a_ruling_after_approval_changes_the_plan_hash_so_the_recorded_approval_no_longer_matches(brief_box, capsys):  # noqa: F811
+    built(brief_box, capsys)
+    old = approval_line(brief_box)
+    assert approve(brief_box, capsys, old)[0] == 0
+    assert state.ends_10(brief_box.run) and brief.approval_current(brief_box.run)["id"] == "A1"
+    before = state.plan_hash(brief_box.run)
+    brief_box.ruling("R8", "note")
+    assert state.plan_hash(brief_box.run) != before
+    assert not state.ends_10(brief_box.run) and brief.approval_current(brief_box.run) is None
+    code, line, _ = approve(brief_box, capsys, old)
+    assert code == 4 and "E-ITER-APPROVAL-STALE" in line and len(approvals(brief_box)) == 1
+
+
+# ---------------------------------------------------------------- an unresolved Missing or Safety row, and accept-findings (moved from Task 24)
+def test_ruling_approve_refuses_on_an_unresolved_missing_requirement_row_with_the_cap_wait(plan_box, capsys):  # noqa: F811
+    review_round(plan_box, capsys, [finding()])
+    code, line, out = approve(plan_box, capsys, approval_line(plan_box))
+    assert code == 5 and "E-ITER-REVIEW-CAP" in line and "plan:L1 (missing-requirement, open)" in out and out.splitlines()[-1].startswith("DECISION NEEDED:")
+    assert approvals(plan_box) == []
+
+
+def test_accept_findings_of_a_safety_row_is_refused_and_nothing_is_deferred(plan_box, capsys):  # noqa: F811
+    review_round(plan_box, capsys, [finding(category="safety")])
+    before = ledger_of(plan_box)[1]
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1"))
+    assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line and "plan:L1 counts as safety" in line
+    assert ledger_of(plan_box)[1] == before and not any(r["status"] == "deferred" for r in before["rows"]) and approvals(plan_box) == []
+
+
+def test_accept_findings_for_a_row_whose_first_member_is_other_and_other_member_is_safety_is_refused_before_any_defer(plan_box, capsys):  # noqa: F811
+    for tail in (finding(category="other"), finding(fid="F2", category="safety")):
+        review_round(plan_box, capsys, [tail])
+    assert review.strictest(plan_box.run, ledger_of(plan_box)[1], ledger_of(plan_box)[1]["rows"][0]) == "safety"
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1"))
+    assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line and "counts as safety" in line
+    assert all(r["status"] != "deferred" for r in ledger_of(plan_box)[1]["rows"])
+    assert plan_box.drive(capsys, "brief", "--root", str(plan_box.root))[0] == 5               # the brief refuses on it too: the cap wait
+    assert not plan_box.run.p("approval-brief.md").exists()
+
+
+def test_accept_findings_takes_an_all_other_row_at_the_cap_and_the_session_then_defers_it(plan_box, capsys):  # noqa: F811
+    for _ in range(3):
+        review_round(plan_box, capsys, [finding(category="other")])
+    assert review.loop_state(plan_box.run, "plan")["state"] == "escalate"
+    built(plan_box, capsys)
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box))                       # an open Decision row nobody accepted
+    assert code == 4 and "E-ITER-REVIEW-STALE" in line and approvals(plan_box) == []
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1"))
+    assert code == 0 and "accept_findings=plan:L1" in line, line
+    assert approvals(plan_box)[0]["accept_findings"] == "plan:L1"
+    assert all(r["status"] != "deferred" for r in ledger_of(plan_box)[1]["rows"])             # the verb defers nothing: the session does, with the engine
+    assert engine_ledger_cmd(plan_box, "defer", "--lid", "L1", "--reason", approval_line(plan_box, " accept-findings plan:L1")).exit_code == 0
+    assert review.loop_state(plan_box.run, "plan")["state"] == "accepted-at-cap" and review.record_acceptance(plan_box.run, "plan")
+
+
+def test_accept_findings_naming_a_row_that_is_not_open_or_not_at_the_cap_is_refused(plan_box, capsys):  # noqa: F811
+    review_round(plan_box, capsys, [finding(category="other")])                               # round 1 of 3: fix it, do not accept it
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1"))
+    assert code == 4 and "is not at its cap" in line
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box, " accept-findings plan:L9"))
+    assert code == 4 and "is not a row of the plan review" in line
+    code, line, _ = approve(plan_box, capsys, approval_line(plan_box, " accept-findings elsewhere:L1"))
+    assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 42a897c96..c14d6512d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -1170,7 +1170,7 @@ def _brief(ctx: Ctx) -> Result:
         text = brief.build(r)
     except (workmap.MapError, render.RenderError) as exc:
         return Result("failed", 1, {"message": exc.message}, errors=[exc.message])
-    problems = brief.check_brief(text, state.plan_code(run), bool(brief.watcher_keys(r)), any(writeplan.classify(x) == "left-alone" for x in r.rows))
+    problems = brief.check_brief(text, state.plan_code(run), len(brief.watcher_keys(r)), any(writeplan.classify(x) == "left-alone" for x in r.rows))
     if problems:
         return Result("failed", 1, {"problems": len(problems), "first": problems[0]}, errors=problems)
     run.p("approval-brief.md").write_text(text, encoding="utf-8")
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
index a3c2481db..d05f31077 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
@@ -24,6 +24,9 @@ REVIEWER_LINE = ("every reviewer runs on the same model as the workers, the one
                  "context and a different prompt; this differs from the review panel's rule that a reviewer be of a different model class; you may decide otherwise")
 WATCHER_LABELS = ("Models:", "Writes:", "Pipeline level of each story:", "Deferred by the label cap:", "Held back by a prerequisite:",
                   "Repositories not watcher-ready:", "Left to a person:")
+WATCHER_PHRASES = ("From the moment `Approved` is set on an issue", "may start an agent on that issue", "`Worktree` stops", "`Full` runs", "`Full Submit` also",
+                   "coordinator must be running", "`without approved`")
+PIPELINE_LINE = re.compile(r"(?m)^- .+: .+ \(kind .+, size .+, gate .+, architecture change .+\)$")      # a story's level, its reason and the four card facts
 LEFT_ALONE_HEADING = "## Left alone"
 
 
@@ -251,7 +254,7 @@ def build(r: Read) -> str:
     return planrecord.finish(r.shim, text)
 
 
-def check_brief(text: str, plan_code: str, watcher: bool, left_alone: bool) -> list:
+def check_brief(text: str, plan_code: str, watcher_stories: int, left_alone: bool) -> list:
     """What a brief lacks: the plan code, the models and the reviewer-model statement in its first line, the opening sentence about I-2, the watcher
     paragraph when a story is on the watcher route and the Left alone section when the write plan holds a left-alone row."""
     problems = []
@@ -264,10 +267,14 @@ def check_brief(text: str, plan_code: str, watcher: bool, left_alone: bool) -> l
         problems.append("the first line does not carry the reviewer-model statement")
     if OPENING not in text:
         problems.append("the part on what yes writes does not open with the sentence about increment I-2")
-    if watcher:
+    if watcher_stories:
         missing = [label for label in WATCHER_LABELS if not re.search(rf"(?m)^{re.escape(label)}", text)]      # at the start of a line: the first line holds `Models:` too
-        if missing or "coordinator must be running" not in text or "`without approved`" not in text:
-            problems.append("a story is planned on the watcher route but the watcher paragraph is missing or incomplete: " + ", ".join(missing or ["its explanation"]))
+        missing += [phrase for phrase in WATCHER_PHRASES if phrase not in text]
+        if missing:
+            problems.append("a story is planned on the watcher route but the watcher paragraph is missing or incomplete: " + ", ".join(missing))
+        shown = len(PIPELINE_LINE.findall(text))
+        if shown != watcher_stories:
+            problems.append(f"the watcher paragraph shows {shown} story lines with a Pipeline level, its reason and the four card facts, but {watcher_stories} stories are on the watcher route")
     if left_alone and LEFT_ALONE_HEADING not in text:
         problems.append("the write plan holds a left-alone row but the brief has no 'Left alone' section")
     return problems
diff --git a/tests/skills/iteration_plan/test_brief.py b/tests/skills/iteration_plan/test_brief.py
index 227176846..243918d1b 100644
--- a/tests/skills/iteration_plan/test_brief.py
+++ b/tests/skills/iteration_plan/test_brief.py
@@ -140,6 +140,22 @@ def test_a_watcher_paragraph_missing_one_of_its_parts_is_refused(label, brief_bo
     refused_then_passes(brief_box, capsys, monkeypatch, label, "the watcher paragraph is missing or incomplete")
 
 
+@pytest.mark.parametrize("phrase", list(brief.WATCHER_PHRASES))
+def test_a_watcher_paragraph_without_one_of_its_statements_is_refused(phrase, brief_box, capsys, monkeypatch):
+    """The statement of what `Approved` lets the watcher do, the three levels, the coordinator and `without approved`: none carries a label."""
+    real = brief.watcher_paragraph
+    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: real(r).replace(phrase, "something else"))
+    refused_then_passes(brief_box, capsys, monkeypatch, phrase, "the watcher paragraph is missing or incomplete")
+
+
+def test_a_watcher_story_without_its_pipeline_line_or_with_a_line_missing_its_card_facts_is_refused(brief_box, capsys, monkeypatch):
+    real = brief.pipeline_lines
+    monkeypatch.setattr(brief, "pipeline_lines", lambda r: real(r)[:1])                                    # one of the two stories has no line
+    refused_then_passes(brief_box, capsys, monkeypatch, "line", "shows 1 story lines with a Pipeline level, its reason and the four card facts, but 2 stories")
+    monkeypatch.setattr(brief, "pipeline_lines", lambda r: [ln.split(" (kind ")[0] for ln in real(r)])      # the level and reason, but not the card facts
+    refused_then_passes(brief_box, capsys, monkeypatch, "facts", "shows 0 story lines with a Pipeline level, its reason and the four card facts, but 2 stories")
+
+
 def test_with_no_story_on_the_watcher_route_no_paragraph_is_needed(brief_box, capsys, monkeypatch):
     monkeypatch.setattr(brief, "watcher_keys", lambda r: [])
     monkeypatch.setattr(brief, "story_routes", lambda r: {k: "manual" for k in ("WEB-12", "WEB-13")})
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T25.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:267 anchor="shows `brief` refusing for each missing part named above" chk=y,n,n,n family=watcher-paragraph-parts first=start origin=new: check_brief tests only seven line-start labels and two phrases; the Approved statement and each story Pipeline line with its reason and four card facts are not checked, and no test removes the coordinator or without approved phrase
Saved-probe re-check hit locations (may be empty): F1.1: recheck check_brief (WATCHER_PHRASES, the count of story lines with level, reason and the four card facts), its call in iterplan.py and the new refusal tests in test_brief.py.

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
