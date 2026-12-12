1c70bf2a1c250170ff00c45ddc7ffaf069e3f847
Review one task for spec compliance.

Task brief: ## Task 24: Build the review check and the ledger gate

Depends on: Task 6, Task 23

Extend `iterplan.py` with `check qa --target plan|links` and the reading side of the engine's ledger (the session runs `superclaude review merge`, `ledger verdict`, `ledger revise` and `ledger defer` through Bash; the driver only builds paths and reads the JSON the engine writes, design section 10). `check qa` runs before every merge and checks: no fill marker left, the findings block present and closed, every category one of `safety`, `data-loss`, `missing-requirement`, `other`, every finding of the first three blocking, every `anchor` and `anchor2` a plain substring of the round's candidate, every `prior` line naming a ledger row, a `prior` line `open` or `regressed` refused when the block holds no finding whose anchor lies in that row's text, and the stub's recorded hashes equal to the current ones; it then flips the stub's first line. Implement the strictest-member rule (a ledger row counts at the strictest category of any member, read from each member's own report through the ledger's `members`), "accepted at the cap" (a ledger whose last round is PASS while any row is `deferred` is recorded so in `status`, the gate log and `record.md`, never PASS), `ends_4()` and `ends_9()` reading ledger rows as well as the stored verdict (`ends_4()` also holds on a `no-pairs` record with no ledger), and one shared helper that makes `brief` and `ruling approve` refuse while a ledger row whose strictest category is `missing-requirement`, `safety` or `data-loss` is not `resolved` (the later `apply` and `publish-prep` verbs will call the same helper; they are not registered in I-1). G10 requires the `plan` ledger only. Complete `test_review_loop.py` against the real `superclaude review` engine on fixture runs and add the strictest-member cases to `test_rulings.py`.

Acceptance criteria:
- `test_review_loop.py` shows, each beside a passing case: an anchor or `anchor2` not in the candidate, a fill marker left, a missing or unclosed findings block, a category outside the four, a non-blocking `safety` or `missing-requirement` finding, a `prior` line naming no row, and a `prior` line `open` with no finding anchored in that row's text each failing `check qa`; the merge refusing a report with no findings block; the fix map moving applied rows to `resolved_check`, a round that does not re-find them clearing them, and a round that files the finding again keeping the row open; every open `other` row deferred leaving a stored verdict of PASS recorded as accepted at the cap; no fourth round; a missing `superclaude` stopping wave 0 with `E-ITER-NO-REVIEW-ENGINE`.
- `test_rulings.py` calls the shared helper directly (no `brief` or `ruling approve`, which Task 25 builds) and shows it refusing on an unresolved row whose strictest category is `missing-requirement`, `safety` or `data-loss`, counting a row whose first member is `other` and whose other member is `safety` at `safety`, and passing a row whose members are all `other` and a `resolved` row.

AC ids (source order):
T24.AC1: `test_review_loop.py` shows, each beside a passing case: an anchor or `anchor2` not in the candidate, a fill marker left, a missing or unclosed findings block, a category outside the four, a non-blocking `safety` or `missing-requirement` finding, a `prior` line naming no row, and a `prior` line `open` with no finding anchored in that row's text each failing `check qa`; the merge refusing a report with no findings block; the fix map moving applied rows to `resolved_check`, a round that does not re-find them clearing them, and a round that files the finding again keeping the row open; every open `other` row deferred leaving a stored verdict of PASS recorded as accepted at the cap; no fourth round; a missing `superclaude` stopping wave 0 with `E-ITER-NO-REVIEW-ENGINE`.
T24.AC2: `test_rulings.py` calls the shared helper directly (no `brief` or `ruling approve`, which Task 25 builds) and shows it refusing on an unresolved row whose strictest category is `missing-requirement`, `safety` or `data-loss`, counting a row whose first member is `other` and whose other member is `safety` at `safety`, and passing a row whose members are all `other` and a `resolved` row.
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
Start sha: 1c70bf2a1c250170ff00c45ddc7ffaf069e3f847
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 21b8d1d0e..fb059c42c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -35,6 +35,7 @@ from lib import (  # noqa: E402
     planrecord,
     qa,
     render,
+    review,
     rulings,
     selection,
     snapshot,
@@ -1081,5 +1082,51 @@ def _qa_round(ctx: Ctx, cfg: dict, target: str) -> Result:
 register("prepare qa", _prepare_qa, None, _prepare_qa_args)
 
 
+def _check_qa_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--target", required=True, help="the subject of the round to check: plan or links")
+
+
+def _check_qa(ctx: Ctx) -> Result:
+    """Before every merge: judge the reviewer's report for the round `prepare qa` last built; only a report that passes has its first line flipped."""
+    target = ctx.args.target
+    if target not in qa.TARGET_WAVE:
+        message = qa.unbuilt_message(target)
+        if message:
+            return Result("not-built", 2, {"message": message})
+        raise UsageError(f"--target must be plan or links, not {target!r}")
+    ctx.config()
+    rec = state.load_state(ctx.run).get("qa", {}).get(target)
+    if not rec:
+        return Result("failed", 1, {"message": "no review round is prepared: run prepare qa first"}, errors=["no round recorded in state.json"])
+    n = rec["round"]
+    stub_rel, cand_rel = f"qa/{target}-r{n}.md", f"qa/candidate-{target}-r{n}.md"
+    if not ctx.run.p(stub_rel).is_file() or not ctx.run.p(cand_rel).is_file():
+        return Result("failed", 1, {"message": f"{stub_rel} or {cand_rel} is missing: run prepare qa again"}, errors=[f"{stub_rel} is missing"])
+    if qa.ledger_rel(target, qa.loop_hash(ctx.run, target)) != rec["ledger"]:
+        return Result("failed", 1, {"message": "the review loop changed after the round was prepared (an amended team file or a change on GitHub): run prepare qa again"},
+                      errors=["the loop hash changed"])
+    report = ctx.run.p(stub_rel).read_text(encoding="utf-8")
+    problems, block = review.check_report(report, ctx.run.p(cand_rel).read_text(encoding="utf-8"), qa.read_ledger(ctx.run, rec["ledger"]))
+    problems += review.stub_hash_problems(ctx.run, target, report, cand_rel)
+    if report.split("\n", 1)[0] not in ("Status: incomplete", "Status: complete"):
+        problems.append("the first line of the report is not a status line")
+    if problems:
+        if len(workers.worker_ids_for(ctx.run, stub_rel)) >= 2:       # the reviewer was replaced once already
+            raise workers.stalled(f"the replacement reviewer of {stub_rel} also failed: {problems[0]}")
+        return Result("failed", 1, {"target": target, "round": n, "problems": len(problems), "first": problems[0]}, errors=problems, inputs=[stub_rel, cand_rel])
+    head, sep, rest = report.partition("\n")
+    if head != "Status: complete":
+        flipped = "Status: complete" + sep + rest
+        ctx.run.p(stub_rel).write_text(flipped, encoding="utf-8")
+        st = state.load_state(ctx.run)
+        st.setdefault("flipped", {})[stub_rel] = state.sha256_bytes(flipped.encode("utf-8"))
+        state.save_state(ctx.run, st)
+    return Result("ok", 0, {"target": target, "round": n, "findings": len(block["findings"]), "blocking": sum(1 for f in block["findings"] if f["blocking"]),
+                            "priors": len(block["priors"])}, inputs=[cand_rel], outputs=[stub_rel])
+
+
+register("check qa", _check_qa, None, _check_qa_args)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py
new file mode 100644
index 000000000..d389d57ef
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/review.py
@@ -0,0 +1,282 @@
+"""The reading side of the review loop (design section 10, DV10): `check qa`, the ledger the shared engine writes, and the gates built on it.
+
+The session runs `superclaude review merge`, `ledger verdict`, `ledger revise` and `ledger defer` through Bash. This module only reads
+the files they write (the ledger JSON and the reviewers' reports) and answers four questions: is a reviewer's report fit to merge
+(`check_report`), what does a ledger row count as (`strictest`), does the ledger hold the gate of its wave (`ledger_gate`, which
+`state.ends_4` and `state.ends_9` call) and does anything block the later steps (`refuse_while_blocking`, which `brief`,
+`ruling approve`, `apply` and `publish-prep` share). Standard library only.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+from pathlib import Path
+
+from . import qa, state
+
+CATEGORIES = ("safety", "data-loss", "missing-requirement", "other")
+ALWAYS_BLOCKING = ("safety", "data-loss", "missing-requirement")
+SEVERITIES = ("CRITICAL", "MAJOR", "MINOR")
+PRIOR_STATUSES = ("resolved", "open", "regressed")
+UNREADABLE = "unreadable"                       # a member whose report cannot be read back counts as the strictest kind: unknown is not no
+STRICTNESS = {"safety": 0, "data-loss": 1, "missing-requirement": 2, UNREADABLE: 3, "other": 9}
+FILL = re.compile(r"\{\{RF_PLACEHOLDER:[^{}]*\}\}|<!-- fill -->")
+HEADING = re.compile(r"^#{1,6}\s+Findings block\s*$", re.M | re.I)
+FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*([^`\s]*)\s*$")
+TARGETS = ("links", "plan")
+
+
+# ---------------------------------------------------------------- the findings block of a report
+def parse_block(text: str) -> dict:
+    """{"found", "closed", "findings", "priors", "errors"} of the `## Findings block` heading and its first fenced `findings-v1` block."""
+    out: dict = {"found": False, "closed": False, "findings": [], "priors": [], "errors": []}
+    m = HEADING.search(text)
+    if not m:
+        out["errors"].append("the heading '## Findings block' is missing")
+        return out
+    lines = text[m.end():].splitlines()
+    start = fence = None
+    for i, line in enumerate(lines):
+        f = FENCE.match(line)
+        if f and f.group(2) == "findings-v1":
+            start, fence = i, f.group(1)
+            break
+    if start is None:
+        out["errors"].append("no fenced block with the info string findings-v1 follows the heading")
+        return out
+    out["found"] = True
+    body = []
+    for line in lines[start + 1:]:
+        f = FENCE.match(line)
+        if f and f.group(1)[0] == fence[0] and len(f.group(1)) >= len(fence) and not f.group(2):
+            out["closed"] = True
+            break
+        body.append(line)
+    if not out["closed"]:
+        out["errors"].append("the findings-v1 block is not closed: the report ends inside it")
+    for raw in body:
+        if not raw.strip():
+            continue
+        try:
+            obj = json.loads(raw)
+        except ValueError:
+            out["errors"].append(f"a line of the block is not valid JSON: {raw.strip()[:60]}")
+            continue
+        if not isinstance(obj, dict):
+            out["errors"].append(f"a line of the block is not a JSON object: {raw.strip()[:60]}")
+        elif "prior" in obj:
+            out["priors"].append(obj)
+        else:
+            out["findings"].append(obj)
+    return out
+
+
+def _flat(text: str) -> str:
+    return " ".join(text.split())
+
+
+def check_finding(f: dict, candidate: str, seen: set) -> list[str]:
+    """The reasons one finding line is refused (empty when it is fit to merge)."""
+    fid = f.get("id")
+    if not isinstance(fid, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,15}", fid):
+        return [f"a finding has no usable id ({fid!r})"]
+    if fid in seen:
+        return [f"{fid}: the id is used twice in the report"]
+    seen.add(fid)
+    out = []
+    if f.get("severity") not in SEVERITIES:
+        out.append(f"{fid}: severity must be CRITICAL, MAJOR or MINOR")
+    if not isinstance(f.get("blocking"), bool):
+        out.append(f"{fid}: blocking must be true or false")
+    if f.get("category") not in CATEGORIES:
+        out.append(f"{fid}: category {f.get('category')!r} is not one of {', '.join(CATEGORIES)}")
+    elif f["category"] in ALWAYS_BLOCKING and f.get("blocking") is not True:
+        out.append(f"{fid}: a {f['category']} finding is always blocking")
+    if not isinstance(f.get("claim"), str) or not f["claim"].strip() or len(f["claim"]) > 300:
+        out.append(f"{fid}: claim must be one line of at most 300 characters")
+    for name in ("anchor", "anchor2"):
+        if name == "anchor2" and f.get("anchor2") is None:
+            continue
+        a = f.get(name)
+        if not isinstance(a, str) or not 12 <= len(a) <= 200 or "\n" in a:
+            out.append(f"{fid}: {name} must be one line of 12 to 200 characters copied from the candidate")
+        elif a not in candidate:
+            out.append(f"{fid}: {name} is not in the round's candidate: {a[:60]!r}")
+    return out
+
+
+def span_of(text: str, quote: str | None) -> tuple[int, int] | None:
+    if not quote:
+        return None
+    i = text.find(quote)
+    return (i, i + len(quote)) if i >= 0 else None
+
+
+def check_report(report: str, candidate: str, ledger: dict | None) -> tuple[list[str], dict]:
+    """(problems, the parsed block) of one reviewer report for `candidate` against the ledger of the loop (None in round 1)."""
+    problems: list[str] = []
+    if FILL.search(report):
+        problems.append("a fill marker is left in the report")
+    block = parse_block(report)
+    problems += block["errors"]
+    rows = {r["lid"]: r for r in (ledger or {}).get("rows", [])}
+    seen: set = set()
+    for f in block["findings"]:
+        problems += check_finding(f, candidate, seen)
+    spans = [s for f in block["findings"] for s in (span_of(candidate, f.get("anchor")), span_of(candidate, f.get("anchor2"))) if s]
+    for p in block["priors"]:
+        pid, status = p.get("prior"), p.get("status")
+        if pid not in rows:
+            problems.append(f"a prior line names {pid!r}, which is not a row of the ledger")
+        elif status not in PRIOR_STATUSES:
+            problems.append(f"the prior line of {pid} has status {status!r}: resolved, open or regressed")
+        elif status in ("open", "regressed"):
+            row_spans = [s for s in (span_of(candidate, rows[pid].get("anchor")), span_of(candidate, rows[pid].get("anchor2"))) if s]
+            if not any(a < d and c < b for a, b in row_spans for c, d in spans):
+                problems.append(f"the prior line of {pid} says {status}, but no finding is anchored in that row's text in the candidate: file the finding again")
+    return problems, block
+
+
+def recorded(report: str, name: str) -> str:
+    m = re.search(rf"^{re.escape(name)}: (\S+)\s*$", report, re.M)
+    return m.group(1) if m else ""
+
+
+def sha_text(text: str) -> str:
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+def stub_hash_problems(run: state.Run, target: str, report: str, cand_rel: str) -> list[str]:
+    """The hashes recorded in the stub must equal the current ones: the candidate file and, for the plan, the plan hash."""
+    out = []
+    if recorded(report, "Candidate hash") != state.sha256_file(run.p(cand_rel)):
+        out.append(f"the candidate hash recorded in the stub differs from {cand_rel} now")
+    if target == "plan" and recorded(report, "Plan hash") != state.plan_hash(run):
+        out.append("the plan hash recorded in the stub differs from the plan now: the plan changed after the round was prepared")
+    return out
+
+
+# ---------------------------------------------------------------- the ledger: rows graded by their strictest member
+def read_report_text(run: state.Run, path: str) -> str | None:
+    for p in (run.path / path, Path(path)):
+        if p.is_file():
+            return p.read_bytes().decode("utf-8", errors="replace")
+    return None
+
+
+def member_category(run: state.Run, ledger: dict, member: dict) -> str:
+    """The category a member filed under, read from that member's own report (the ledger keeps only the first member's)."""
+    rnd = next((r for r in ledger.get("rounds", []) if r.get("n") == member.get("round")), None)
+    entry = next((e for e in (rnd or {}).get("reviewers", []) if e.get("reviewer_id") == member.get("reviewer_id")), None)
+    text = read_report_text(run, entry["report"]) if entry and entry.get("report") else None
+    if text is None or sha_text(text) != entry.get("report_sha256"):
+        return UNREADABLE
+    for f in parse_block(text)["findings"]:
+        if f.get("id") == member.get("fid"):
+            return f.get("category") if f.get("category") in CATEGORIES else UNREADABLE
+    return UNREADABLE
+
+
+def strictest(run: state.Run, ledger: dict, row: dict) -> str:
+    """A row counts at the strictest category of any member (the engine keeps the first member's and never changes it)."""
+    cats = [member_category(run, ledger, m) for m in row.get("members", [])] or [row.get("category", "other")]
+    return min(cats, key=lambda c: STRICTNESS.get(c, STRICTNESS[UNREADABLE]))
+
+
+def is_strict(category: str) -> bool:
+    return category != "other"
+
+
+def loop_ledger(run: state.Run, target: str) -> tuple[str, dict | None]:
+    rel = qa.ledger_rel(target, qa.loop_hash(run, target))
+    return rel, qa.read_ledger(run, rel)
+
+
+def subject_current(run: state.Run, target: str, ledger: dict) -> bool:
+    """The last round reviewed what the run holds now: the same candidate text and, for the plan, the same plan hash (no change after a PASS is exempt)."""
+    last = ledger["rounds"][-1]
+    try:
+        text = qa.candidate_text(run, qa.candidate_parts(run, target))
+    except qa.QaRefused:
+        return False
+    if sha_text(text) != last.get("doc_sha256"):
+        return False
+    if target == "plan":
+        stub = run.p("qa", f"plan-r{last['n']}.md")
+        if not stub.is_file() or recorded(stub.read_text(encoding="utf-8"), "Plan hash") != state.plan_hash(run):
+            return False
+    return True
+
+
+def loop_state(run: state.Run, target: str) -> dict:
+    """{"state", "ledger", "rounds", "deferred", "blocking"} for the current loop of a target.
+
+    state: none (no round merged), revise, escalate, blocked (a PASS that defers or leaves a Missing, Safety or Data-loss row), stale (the
+    work changed after the last round), pass, or accepted-at-cap (a PASS whose open Decision rows were deferred by the approver)."""
+    rel, ledger = loop_ledger(run, target)
+    base = {"state": "none", "ledger": rel, "rounds": 0, "deferred": [], "blocking": []}
+    if not ledger or not ledger.get("rounds"):
+        return base
+    last = ledger["rounds"][-1]
+    rows = ledger.get("rows", [])
+    blocking = [{"lid": r["lid"], "category": c, "status": r.get("status", "")} for r in rows
+                if is_strict(c := strictest(run, ledger, r)) and r.get("status") != "resolved"]
+    deferred = [r["lid"] for r in rows if r.get("status") == "deferred"]
+    base.update(rounds=len(ledger["rounds"]), deferred=deferred, blocking=blocking)
+    if last.get("verdict") != "PASS":
+        base["state"] = "escalate" if last.get("decision") == "ESCALATE" else "revise"
+    elif blocking:
+        base["state"] = "blocked"
+    elif not subject_current(run, target, ledger):
+        base["state"] = "stale"
+    else:
+        base["state"] = "accepted-at-cap" if deferred else "pass"
+    return base
+
+
+def ledger_gate(run: state.Run, target: str) -> bool:
+    """G5 and G10: the current loop's ledger holds PASS with no Missing, Safety or Data-loss row left, and the work is what was reviewed.
+    A PASS that defers Decision rows holds the gate too, but is recorded as accepted at the cap, never as PASS."""
+    return loop_state(run, target)["state"] in ("pass", "accepted-at-cap")
+
+
+state.ledger_gate = ledger_gate
+
+
+def status_word(run: state.Run, target: str) -> str:
+    """What `status` prints for a target's review: PASS is never printed for a loop that was accepted at the cap."""
+    s = loop_state(run, target)["state"]
+    return {"pass": "PASS", "accepted-at-cap": "accepted at the cap"}.get(s, s)
+
+
+def record_acceptance(run: state.Run, target: str) -> bool:
+    """Write the accepted-at-the-cap line into record.md (once); True when a line was written. `ruling approve` calls it after its defers."""
+    info = loop_state(run, target)
+    if info["state"] != "accepted-at-cap":
+        return False
+    line = f"accepted at the cap: {target} review {info['ledger']} rows {','.join(info['deferred'])}"
+    if line in state.record_text(run).split("\n"):
+        return False
+    state.append_record(run, line)
+    return True
+
+
+# ---------------------------------------------------------------- what blocks the later steps
+def blocking_rows(run: state.Run) -> list[dict]:
+    """Every row of a current loop's ledger that counts as Missing, Safety or Data-loss and is not `resolved` (a deferred one included)."""
+    out = []
+    for target in TARGETS:
+        for b in loop_state(run, target)["blocking"]:
+            out.append({"target": target, **b})
+    return out
+
+
+def refuse_while_blocking(run: state.Run) -> None:
+    """The one helper `brief`, `ruling approve`, `apply` and `publish-prep` call: refuse (E-ITER-REVIEW-CAP, exit 5) while such a row stands."""
+    rows = blocking_rows(run)
+    if rows:
+        names = ", ".join(f"{r['target']}:{r['lid']} ({r['category']}, {r['status']})" for r in rows)
+        raise qa.QaRefused(
+            "E-ITER-REVIEW-CAP", f"review rows that are not resolved and count as missing, safety or data-loss: {names}", 5,
+            f"DECISION NEEDED: fix {names} with rulings and a rebuild, then run a new review round; such a row can never be accepted at the cap.")
diff --git a/tests/skills/iteration_plan/test_checks_cards_buckets_links.py b/tests/skills/iteration_plan/test_checks_cards_buckets_links.py
index 9a830effc..0ba2dcd99 100644
--- a/tests/skills/iteration_plan/test_checks_cards_buckets_links.py
+++ b/tests/skills/iteration_plan/test_checks_cards_buckets_links.py
@@ -587,7 +587,8 @@ def test_pairs_needs_the_themes_complete(box, capsys):
     assert code == 1 and "run check buckets first" in line
 
 
-def test_a_valid_report_is_checked_applied_dry_run_first_and_a_second_apply_changes_nothing(box, capsys):
+def test_a_valid_report_is_checked_applied_dry_run_first_and_a_second_apply_changes_nothing(box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "ledger_gate", lambda run, target: True)   # the review ledger is tested in test_review_loop.py; this test is about the repeat-safe probe
     to_links_wave(box, capsys)
     fill_report(box, quiet=False)
     code, line = box.drive(capsys, "check links")
diff --git a/tests/skills/iteration_plan/test_review_loop.py b/tests/skills/iteration_plan/test_review_loop.py
index 4568a6d78..93a8e6f0b 100644
--- a/tests/skills/iteration_plan/test_review_loop.py
+++ b/tests/skills/iteration_plan/test_review_loop.py
@@ -1,16 +1,19 @@
 """The review rounds of the plan and the link reports (design section 10, DV10): what `prepare qa` builds for a fresh reviewer, where the
 ledger lives, when a ledger continues or a new one starts, and the cap. The ledger itself is made by the shared engine, never by
-`prepare qa`. The ledger gate and `check qa` are tested with the later tasks of the loop (Task 24)."""
+`prepare qa`. The second half runs `check qa`, the ledger gate and the strictest-member rule against the real `superclaude review` engine
+(its merge and ledger commands run in process, from the run folder, with run-relative paths as the session runs them)."""
 import json
 import re
 from pathlib import Path
 
 import iterplan  # noqa: E402
 import pytest
-from lib import qa, state, tables, workers  # noqa: E402
+from click.testing import CliRunner
+from lib import intake, qa, review, state, tables, workers  # noqa: E402
 
 from superclaude.cli.review import findings as engine_findings
 from superclaude.cli.review import ledger as engine_ledger
+from superclaude.cli.review import ledger_cmd, merge_cmd
 
 from .snapworld import install_home, pr  # noqa: E402
 from .test_ongoing_live import live_box, world  # noqa: E402,F401
@@ -379,3 +382,323 @@ def test_pull_requests_are_named_by_repository_and_number_or_by_address():
     assert qa.pr_refs("see sample-org/web PR 7 (x) and github.com/sample-org/web/pull/9, sample-org/web PR 7 again, other-org/x PR 3", repos) == \
         [("sample-org/web", 7), ("sample-org/web", 9)]
     assert qa.pr_refs("PR 7 alone", repos) == []
+
+
+# ================================================================ check qa, the ledger gate and the rows, against the real engine (Task 24)
+ANCHOR = "WEB-12: fix the invoice total, owner lou-sample"
+ANCHOR2 = "WEB-13: tidy the form, owner lou-sample"
+
+
+def finding(fid="F1", category="missing-requirement", blocking=True, anchor=ANCHOR, **more):
+    return {"id": fid, "severity": "MAJOR", "blocking": blocking, "category": category, "anchor": anchor, "claim": "the total has no currency", **more}
+
+
+def fill(stub, findings=(), priors=()):
+    """The stub as a reviewer leaves it: every marker replaced, one JSON line per finding or prior."""
+    text = stub.replace("{{RF_PLACEHOLDER:checked}}", "Read the plan, the candidate and the live files.")
+    text = re.sub(r"\{\{RF_PLACEHOLDER:result\}\}", "recounted, no difference", text)
+    return text.replace("{{RF_PLACEHOLDER:findings}}", "\n".join(json.dumps(x) for x in (*findings, *priors)))
+
+
+def check(box, capsys, target="plan"):
+    return box.drive(capsys, "check", "qa", "--target", target)
+
+
+def ledger_of(box, target="plan"):
+    rel = qa.ledger_rel(target, qa.loop_hash(box.run, target))
+    return rel, json.loads(box.run.p(rel).read_text(encoding="utf-8")) if box.run.p(rel).is_file() else None
+
+
+def merge(box, n, target="plan"):
+    """`superclaude review merge`, run the way the session runs it: from the run folder, with run-relative paths."""
+    return CliRunner().invoke(merge_cmd.command, ["--ledger", ledger_of(box, target)[0], "--doc", f"qa/candidate-{target}-r{n}.md", "--round", str(n),
+                                                  "--report", f"qa=qa/{target}-r{n}.md", "--out", f"qa/{target}-r{n}-merged.md"])
+
+
+def engine_ledger_cmd(box, *args, target="plan"):
+    return CliRunner().invoke(ledger_cmd.command, [args[0], "--ledger", ledger_of(box, target)[0], *args[1:]])
+
+
+def review_round(box, capsys, findings=(), priors=(), target="plan"):
+    """One whole round: prepare, a reviewer fills the stub, check, merge. Returns the engine's printed result."""
+    code, line, _ = box.qa(capsys, target)
+    assert code == 0, line
+    n = int(kv(line, "round"))
+    box.run.p("qa", f"{target}-r{n}.md").write_text(fill(box.stub(n, target), findings, priors), encoding="utf-8")
+    code, line, _ = check(box, capsys, target)
+    assert code == 0, line
+    res = merge(box, n, target)
+    assert res.exit_code == 0, res.output
+    return json.loads(res.output)
+
+
+BAD = {
+    "an anchor that is not in the candidate": (lambda s: fill(s, [finding(anchor="a sentence that is nowhere in the candidate text")]), "is not in the round's candidate"),
+    "an anchor2 that is not in the candidate": (lambda s: fill(s, [finding(anchor2="another sentence that is nowhere in it")]), "anchor2 is not in the round's candidate"),
+    "a fill marker left": (lambda s: fill(s, [finding()]).replace("## What you checked\n", "## What you checked\n{{RF_PLACEHOLDER:checked}}\n"), "fill marker"),
+    "a missing findings block": (lambda s: fill(s, [finding()]).replace("## Findings block", "## Another block"), "heading '## Findings block' is missing"),
+    "an unclosed findings block": (lambda s: fill(s, [finding()]).replace("```\n\n<!-- Status", "\n<!-- Status"), "not closed"),
+    "a category outside the four": (lambda s: fill(s, [finding(category="contradiction")]), "is not one of"),
+    "a non-blocking safety finding": (lambda s: fill(s, [finding(category="safety", blocking=False)]), "always blocking"),
+    "a non-blocking missing-requirement finding": (lambda s: fill(s, [finding(category="missing-requirement", blocking=False)]), "always blocking"),
+    "a prior line naming no row": (lambda s: fill(s, [], [{"prior": "L9", "status": "open"}]), "not a row of the ledger"),
+}
+GOOD = {
+    "a blocking missing-requirement finding": lambda s: fill(s, [finding()]),
+    "a second anchor in the candidate": lambda s: fill(s, [finding(anchor2=ANCHOR2)]),
+    "a decision finding that does not block": lambda s: fill(s, [finding(category="other", blocking=False, severity="MINOR")]),
+    "no finding at all": lambda s: fill(s, []),
+}
+
+
+@pytest.fixture(autouse=True)
+def _in_the_run_folder(request, monkeypatch):
+    if "plan_box" in request.fixturenames:
+        monkeypatch.chdir(request.getfixturevalue("plan_box").run.path)
+
+
+@pytest.mark.parametrize("name", sorted(GOOD))
+def test_check_qa_flips_a_good_report_and_the_engine_merges_it(name, plan_box, capsys):
+    plan_box.qa(capsys)
+    plan_box.run.p("qa", "plan-r1.md").write_text(GOOD[name](plan_box.stub()), encoding="utf-8")
+    code, line, _ = check(plan_box, capsys)
+    assert code == 0 and "round=1" in line, line
+    assert plan_box.stub().startswith("Status: complete\n")
+    res = merge(plan_box, 1)
+    assert res.exit_code == 0 and json.loads(res.output)["verdict"] in ("PASS", "FAIL")
+    assert check(plan_box, capsys)[0] == 0                                                 # a flipped report passes again, byte for byte
+
+
+@pytest.mark.parametrize("name", sorted(BAD))
+def test_check_qa_refuses_a_report_that_is_not_fit_to_merge_and_leaves_its_first_line(name, plan_box, capsys):
+    plan_box.qa(capsys)
+    make, why = BAD[name]
+    plan_box.run.p("qa", "plan-r1.md").write_text(make(plan_box.stub()), encoding="utf-8")
+    code, line, _ = check(plan_box, capsys)
+    assert code == 1 and "problems=" in line and why in line, line
+    assert plan_box.stub().startswith("Status: incomplete\n")
+
+
+def test_check_qa_needs_a_prepared_round_and_a_loop_that_did_not_change(plan_box, capsys):
+    assert check(plan_box, capsys)[0] == 1
+    plan_box.qa(capsys)
+    plan_box.run.p("qa", "plan-r1.md").write_text(fill(plan_box.stub(), [finding()]), encoding="utf-8")
+    cfg = json.loads(plan_box.run.p("config.lock.json").read_text())
+    cfg["time_zone"] = "Asia/Tokyo"
+    plan_box.run.p("config.lock.json").write_text(json.dumps(cfg))
+    code, line, _ = check(plan_box, capsys)
+    assert code == 1 and "prepare qa again" in line
+
+
+def test_check_qa_refuses_a_stub_whose_recorded_hashes_are_not_the_current_ones(plan_box, capsys):
+    plan_box.qa(capsys)
+    plan_box.run.p("qa", "plan-r1.md").write_text(fill(plan_box.stub(), [finding()]), encoding="utf-8")
+    plan_map = plan_box.run.p("plan", "map.json")                                          # a plan file the plan hash covers
+    original = plan_map.read_text(encoding="utf-8")
+    plan_map.write_text(original + "\n", encoding="utf-8")
+    code, line, _ = check(plan_box, capsys)
+    assert code == 1 and "plan hash recorded in the stub differs" in line
+    plan_map.write_text(original, encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 0                                                 # the same stub passes once the plan is back as it was
+    candidate = plan_box.run.p("qa", "candidate-plan-r1.md")
+    candidate.write_text(candidate.read_text(encoding="utf-8") + "x", encoding="utf-8")
+    code, line, _ = check(plan_box, capsys)
+    assert code == 1 and "candidate hash recorded in the stub differs" in line
+
+
+def test_a_second_failed_report_after_a_replacement_stops_the_wave(plan_box, capsys):
+    plan_box.qa(capsys)
+    plan_box.run.p("qa", "plan-r1.md").write_text(BAD["a fill marker left"][0](plan_box.stub()), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 1                                                 # the first failure: replace the reviewer once
+    assert plan_box.qa(capsys, "plan", "--rebuild")[0] == 0
+    plan_box.run.p("qa", "plan-r1.md").write_text(BAD["a fill marker left"][0](plan_box.stub()), encoding="utf-8")
+    code, line, _ = check(plan_box, capsys)
+    assert code == 4 and "E-ITER-WORKER-STALLED" in line
+
+
+def test_the_targets_this_version_does_not_build_are_refused_by_check_qa(plan_box, capsys):
+    code, line, _ = check(plan_box, capsys, "handoffs")
+    assert code == 2 and "not-built" in line and "wave 8 not built in this version" in line
+
+
+# ---------------------------------------------------------------- prior lines against a ledger row
+def second_round(box, capsys):
+    review_round(box, capsys, [finding()])
+    code, line, _ = box.qa(capsys)
+    assert code == 0 and kv(line, "round") == "2"
+
+
+def test_a_prior_line_open_needs_a_finding_anchored_in_that_rows_text(plan_box, capsys):
+    second_round(plan_box, capsys)
+    stub = plan_box.stub(2)
+    prior = {"prior": "L1", "status": "open"}
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(stub, [], [prior]), encoding="utf-8")
+    code, line, _ = check(plan_box, capsys)
+    assert code == 1 and "no finding is anchored in that row's text" in line
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(stub, [finding(fid="F2")], [prior]), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 0                                                 # the same prior line beside its finding passes
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(stub, [finding(fid="F2", anchor=ANCHOR2)], [prior]), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 1                                                 # a finding anchored elsewhere does not back it
+
+
+def test_a_prior_line_resolved_needs_no_finding_and_a_status_outside_the_three_is_refused(plan_box, capsys):
+    second_round(plan_box, capsys)
+    stub = plan_box.stub(2)
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(stub, [], [{"prior": "L1", "status": "resolved"}]), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 0
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(stub, [], [{"prior": "L1", "status": "maybe"}]), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 1
+
+
+# ---------------------------------------------------------------- the engine: a report with no findings block is not a review
+def test_the_merge_refuses_a_report_with_no_findings_block_and_creates_no_ledger(plan_box, capsys):
+    plan_box.qa(capsys)
+    stub = plan_box.stub()
+    plan_box.run.p("qa", "plan-r1.md").write_text(fill(stub, []).replace("## Findings block", "## Notes"), encoding="utf-8")
+    res = merge(plan_box, 1)
+    assert res.exit_code != 0 and "no reviewer produced a valid findings block" in res.output
+    assert not plan_box.run.p(ledger_of(plan_box)[0]).exists()
+    plan_box.run.p("qa", "plan-r1.md").write_text(fill(stub, []), encoding="utf-8")                # beside a report that has the block
+    assert merge(plan_box, 1).exit_code == 0 and plan_box.run.p(ledger_of(plan_box)[0]).is_file()
+
+
+# ---------------------------------------------------------------- the fix map, `ledger revise` and what the next round does with the row
+def revised(box, capsys):
+    """Round 1 files a finding, a ruling names its row, the plan is rebuilt, round 2 is prepared and `ledger revise` takes the fix map."""
+    review_round(box, capsys, [finding()])
+    box.ruling("R9", "plan:L1", "the euro")
+    plan = box.run.p("PLAN.md")
+    plan.write_text(plan.read_text(encoding="utf-8").replace(ANCHOR, "WEB-12: fix the invoice total in euros, owner lou-sample"), encoding="utf-8")
+    box.refresh(capsys)
+    code, line, _ = box.qa(capsys)
+    assert code == 0 and kv(line, "round") == "2", line
+    res = engine_ledger_cmd(box, "revise", "--old", "qa/candidate-plan-r1.md", "--new", "qa/candidate-plan-r2.md", "--fixmap", "qa/plan-fixmap-2.md")
+    assert res.exit_code == 0, res.output
+    return ledger_of(box)[1]
+
+
+def test_the_fix_map_moves_the_applied_row_to_resolved_check_and_a_round_that_does_not_re_find_it_clears_it(plan_box, capsys):
+    ledger = revised(plan_box, capsys)
+    assert ledger["rows"][0]["status"] == "resolved_check"
+    assert review.loop_state(plan_box.run, "plan")["blocking"][0]["status"] == "resolved_check"          # it still counts until a round clears it
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(plan_box.stub(2), []), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 0
+    assert merge(plan_box, 2).exit_code == 0
+    ledger = ledger_of(plan_box)[1]
+    assert ledger["rows"][0]["status"] == "resolved" and ledger["rounds"][-1]["verdict"] == "PASS"
+    assert review.loop_state(plan_box.run, "plan")["state"] == "pass" and state.ends_9(plan_box.run) and review.ledger_gate(plan_box.run, "plan")
+    assert review.blocking_rows(plan_box.run) == []
+
+
+def test_a_round_that_does_not_re_find_the_row_clears_it_whatever_its_prior_line_says(plan_box, capsys):
+    revised(plan_box, capsys)
+    report = fill(plan_box.stub(2), [], [{"prior": "L1", "status": "open"}])                  # `check qa` would refuse this line; the engine must not be fooled by it
+    plan_box.run.p("qa", "plan-r2.md").write_text(report, encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 1
+    assert merge(plan_box, 2).exit_code == 0 and ledger_of(plan_box)[1]["rows"][0]["status"] == "resolved"
+
+
+def test_a_round_that_files_the_finding_again_keeps_the_row_open(plan_box, capsys):
+    revised(plan_box, capsys)
+    again = finding(fid="F2", anchor="WEB-12: fix the invoice total in euros, owner lou-sample")
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(plan_box.stub(2), [again]), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 0
+    assert merge(plan_box, 2).exit_code == 0
+    ledger = ledger_of(plan_box)[1]
+    assert [r["status"] for r in ledger["rows"]] == ["regressed"] and ledger["rounds"][-1]["verdict"] == "FAIL"
+    assert review.loop_state(plan_box.run, "plan")["state"] == "revise" and not state.ends_9(plan_box.run)
+
+
+# ---------------------------------------------------------------- the gates: PASS, accepted at the cap, blocked and stale
+def test_a_clean_pass_holds_the_gate_and_is_never_recorded_as_accepted_at_the_cap(plan_box, capsys):
+    assert not state.ends_9(plan_box.run)                                                  # no round yet
+    review_round(plan_box, capsys, [])
+    info = review.loop_state(plan_box.run, "plan")
+    assert info["state"] == "pass" and info["deferred"] == [] and state.ends_9(plan_box.run)
+    assert review.status_word(plan_box.run, "plan") == "PASS" and review.record_acceptance(plan_box.run, "plan") is False
+    assert "accepted at the cap" not in state.record_text(plan_box.run)
+    assert engine_ledger_cmd(plan_box, "verdict").exit_code == 0
+
+
+def test_every_open_decision_row_deferred_leaves_a_stored_pass_recorded_as_accepted_at_the_cap(plan_box, capsys):
+    review_round(plan_box, capsys, [finding(category="other")])
+    assert review.loop_state(plan_box.run, "plan")["state"] == "revise" and not state.ends_9(plan_box.run)
+    res = engine_ledger_cmd(plan_box, "defer", "--lid", "L1", "--reason", "approved: accept-findings plan:L1")
+    assert res.exit_code == 0, res.output
+    assert engine_ledger_cmd(plan_box, "verdict").exit_code == 0                              # the engine now stores PASS
+    assert ledger_of(plan_box)[1]["rounds"][-1]["verdict"] == "PASS"
+    info = review.loop_state(plan_box.run, "plan")
+    assert info["state"] == "accepted-at-cap" and info["deferred"] == ["L1"] and info["blocking"] == []
+    assert review.status_word(plan_box.run, "plan") == "accepted at the cap" and state.ends_9(plan_box.run)
+    assert review.record_acceptance(plan_box.run, "plan") is True and review.record_acceptance(plan_box.run, "plan") is False
+    lines = [ln for ln in state.record_text(plan_box.run).split("\n") if ln.startswith("accepted at the cap")]
+    assert len(lines) == 1 and "plan-" in lines[0] and "L1" in lines[0]
+    review.refuse_while_blocking(plan_box.run)                                              # a deferred Decision row blocks nothing
+
+
+def test_a_deferred_missing_requirement_row_is_never_a_pass(plan_box, capsys):
+    review_round(plan_box, capsys, [finding()])
+    assert engine_ledger_cmd(plan_box, "defer", "--lid", "L1", "--reason", "wrongly accepted").exit_code == 0      # the engine does not refuse by category
+    assert ledger_of(plan_box)[1]["rounds"][-1]["verdict"] == "PASS"
+    info = review.loop_state(plan_box.run, "plan")
+    assert info["state"] == "blocked" and info["blocking"][0]["category"] == "missing-requirement"
+    assert not review.ledger_gate(plan_box.run, "plan") and not state.ends_9(plan_box.run)
+    with pytest.raises(qa.QaRefused) as ei:
+        review.refuse_while_blocking(plan_box.run)
+    assert ei.value.code == "E-ITER-REVIEW-CAP" and ei.value.exit_code == 5 and "plan:L1" in ei.value.message
+
+
+def test_a_row_whose_first_member_is_other_and_whose_later_member_is_safety_blocks_at_safety(plan_box, capsys):
+    review_round(plan_box, capsys, [finding(category="other")])
+    code, line, _ = plan_box.qa(capsys)
+    assert code == 0 and kv(line, "round") == "2"
+    plan_box.run.p("qa", "plan-r2.md").write_text(fill(plan_box.stub(2), [finding(fid="F2", category="safety")]), encoding="utf-8")
+    assert check(plan_box, capsys)[0] == 0 and merge(plan_box, 2).exit_code == 0
+    ledger = ledger_of(plan_box)[1]
+    assert [r["lid"] for r in ledger["rows"]] == ["L1"] and ledger["rows"][0]["category"] == "other" and len(ledger["rows"][0]["members"]) == 2
+    assert review.strictest(plan_box.run, ledger, ledger["rows"][0]) == "safety"
+    assert [b["category"] for b in review.blocking_rows(plan_box.run)] == ["safety"]
+
+
+def test_a_pass_is_stale_once_the_plan_or_the_candidate_changes_after_it(plan_box, capsys):
+    review_round(plan_box, capsys, [])
+    assert state.ends_9(plan_box.run)
+    plan = plan_box.run.p("PLAN.md")
+    original = plan.read_text(encoding="utf-8")
+    plan.write_text(original + "\n- WEB-13: a late edit\n", encoding="utf-8")
+    assert review.loop_state(plan_box.run, "plan")["state"] == "stale" and not state.ends_9(plan_box.run)
+    plan.write_text(original, encoding="utf-8")
+    assert state.ends_9(plan_box.run)
+    plan_box.ruling("R7", "note")                                                           # a ruling changes the plan hash: no change after a PASS is exempt
+    assert review.loop_state(plan_box.run, "plan")["state"] == "stale"
+
+
+def test_the_links_loop_holds_its_gate_on_the_link_reports_alone(plan_box, capsys):
+    link_box(plan_box)
+    assert review_round(plan_box, capsys, [], target="links")["verdict"] == "PASS"
+    assert review.loop_state(plan_box.run, "links")["state"] == "pass" and review.ledger_gate(plan_box.run, "links")
+    plan = plan_box.run.p("PLAN.md")
+    plan.write_text(plan.read_text(encoding="utf-8") + "\n- a later wave wrote this\n", encoding="utf-8")        # later waves change the plan files, not the reviewed reports
+    assert review.ledger_gate(plan_box.run, "links")
+    report = plan_box.run.p("plan", "links", "links-01.md")
+    report.write_text(report.read_text(encoding="utf-8").replace("both touch billing", "they touch other things"), encoding="utf-8")
+    assert not review.ledger_gate(plan_box.run, "links")
+
+
+def test_wave_4_needs_the_links_ledger_when_slices_exist(plan_box, capsys, monkeypatch):
+    monkeypatch.setattr(state, "links_repeat_safe", None)
+    link_box(plan_box)
+    plan_box.run.p("plan", "links", "slices.tsv").write_text("x", encoding="utf-8")
+    state.write_receipt(plan_box.run, "check links", 4, "ok")
+    state.write_receipt(plan_box.run, "apply links", 4, "ok")
+    assert not state.ends_4(plan_box.run)
+    review_round(plan_box, capsys, [], target="links")
+    assert state.ends_4(plan_box.run)
+
+
+# ---------------------------------------------------------------- the engine must be there
+def test_a_missing_superclaude_stops_wave_0_with_the_review_engine_code(tmp_path, monkeypatch):
+    monkeypatch.setenv("PATH", str(tmp_path))
+    with pytest.raises(intake.IntakeError) as ei:
+        intake.check_review_engine()
+    assert ei.value.code == "E-ITER-NO-REVIEW-ENGINE" and ei.value.exit_code == 2
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index 4ca803f21..eee98b74f 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -1,4 +1,6 @@
 """rulings.py: the append-only rulings.tsv and the rule of every ruling kind (REQ 7.9, design sections 7.1 and 7.2)."""
+import hashlib
+import json
 import sys
 from datetime import datetime, timezone
 from pathlib import Path
@@ -7,7 +9,7 @@ import pytest
 
 SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
 sys.path.insert(0, str(SKILL / "scripts"))
-from lib import rulings, state, tables  # noqa: E402
+from lib import qa, review, rulings, state, tables  # noqa: E402
 
 NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
 QUOTE = 'Kim wrote: "yes, put it in"'
@@ -215,3 +217,70 @@ def test_driver_ruling_list_filters_by_kind_and_the_plan_hash_moves(driven, caps
     assert code == 0 and "count=1" in lines[0] and "\troute\t" in out and "\tlaunch\t" not in out
     code, lines, out = _driver(capsys, driven, "ruling", "list")
     assert "count=2" in lines[0]
+
+
+# ---------------------------------------------------------------- the strictest member of a ledger row (design section 10), and what blocks the later steps
+def ledger_run(run, rows, reports):
+    """A run holding the ledger the engine would have written for the plan loop: `rows` is [(lid, status, [(round, finding id)])] and `reports`
+    maps a round to the categories its reviewer filed, by finding id. The shared helper reads exactly these files, so it is called directly."""
+    run.p("qa").mkdir(exist_ok=True)
+    rounds = []
+    for n, cats in sorted(reports.items()):
+        lines = "\n".join(json.dumps({"id": fid, "severity": "MAJOR", "blocking": True, "category": cat, "anchor": "an anchor of twelve or more", "claim": "c"})
+                          for fid, cat in cats.items())
+        text = f"Status: complete\n## Findings block\n```findings-v1\n{lines}\n```\n"
+        run.p("qa", f"plan-r{n}.md").write_text(text, encoding="utf-8")
+        rounds.append({"n": n, "verdict": "FAIL", "decision": "REVISE", "doc_sha256": "x",
+                       "reviewers": [{"reviewer_id": "qa", "report": f"qa/plan-r{n}.md", "report_sha256": hashlib.sha256(text.encode()).hexdigest()}]})
+    ledger = {"schema": "x", "cap_reviews": 3, "rounds": rounds,
+              "rows": [{"lid": lid, "status": status, "blocking": True, "category": "other", "claim": "c",
+                        "members": [{"round": n, "reviewer_id": "qa", "fid": fid, "blocking": True} for n, fid in members]} for lid, status, members in rows]}
+    run.p(qa.ledger_rel("plan", qa.loop_hash(run, "plan"))).write_text(json.dumps(ledger), encoding="utf-8")
+    return ledger
+
+
+@pytest.mark.parametrize("category", ["missing-requirement", "safety", "data-loss"])
+def test_an_unresolved_row_of_a_strict_category_makes_the_shared_helper_refuse(run, category):
+    ledger_run(run, [("L1", "open", [(1, "F1")])], {1: {"F1": category}})
+    assert review.strictest(run, review.loop_ledger(run, "plan")[1], review.loop_ledger(run, "plan")[1]["rows"][0]) == category
+    with pytest.raises(qa.QaRefused) as ei:
+        review.refuse_while_blocking(run)
+    assert ei.value.code == "E-ITER-REVIEW-CAP" and ei.value.exit_code == 5 and f"plan:L1 ({category}, open)" in ei.value.message and ei.value.wait.startswith("DECISION NEEDED:")
+
+
+def test_a_row_whose_first_member_is_other_and_whose_other_member_is_safety_counts_at_safety(run):
+    ledger = ledger_run(run, [("L1", "open", [(1, "F1"), (2, "F1")])], {1: {"F1": "other"}, 2: {"F1": "safety"}})
+    assert ledger["rows"][0]["category"] == "other" and review.strictest(run, ledger, ledger["rows"][0]) == "safety"
+    with pytest.raises(qa.QaRefused):
+        review.refuse_while_blocking(run)
+    assert [b["category"] for b in review.blocking_rows(run)] == ["safety"]
+
+
+def test_a_row_whose_members_are_all_other_and_a_resolved_row_do_not_block(run):
+    ledger_run(run, [("L1", "open", [(1, "F1"), (2, "F1")]), ("L2", "resolved", [(1, "F2")])],
+               {1: {"F1": "other", "F2": "missing-requirement"}, 2: {"F1": "other"}})
+    assert review.blocking_rows(run) == []
+    review.refuse_while_blocking(run)                                               # returns: nothing blocks
+
+
+def test_a_deferred_or_checked_row_of_a_strict_category_still_blocks_and_only_resolved_clears_it(run):
+    for status in ("deferred", "resolved_check", "regressed"):
+        ledger_run(run, [("L1", status, [(1, "F1")])], {1: {"F1": "missing-requirement"}})
+        assert [b["lid"] for b in review.blocking_rows(run)] == ["L1"], status
+    ledger_run(run, [("L1", "resolved", [(1, "F1")])], {1: {"F1": "missing-requirement"}})
+    assert review.blocking_rows(run) == []
+
+
+def test_a_member_whose_report_cannot_be_read_back_counts_as_the_strictest_kind(run):
+    ledger_run(run, [("L1", "open", [(1, "F1")])], {1: {"F1": "other"}})
+    run.p("qa", "plan-r1.md").write_text("Status: complete\nchanged after the merge\n", encoding="utf-8")        # the merged report no longer matches its recorded hash
+    assert [b["category"] for b in review.blocking_rows(run)] == ["unreadable"]
+    run.p("qa", "plan-r1.md").unlink()
+    assert [b["category"] for b in review.blocking_rows(run)] == ["unreadable"]
+
+
+def test_only_the_current_loops_ledgers_are_read(run):
+    ledger_run(run, [("L1", "open", [(1, "F1")])], {1: {"F1": "safety"}})
+    assert review.blocking_rows(run)
+    run.p("config.lock.json").write_text('{"time_zone": "Asia/Tokyo"}', encoding="utf-8")                       # a change from outside the loop: a new ledger name
+    assert review.blocking_rows(run) == []
diff --git a/tests/skills/iteration_plan/test_state.py b/tests/skills/iteration_plan/test_state.py
index 4b9f9b4eb..7046509bf 100644
--- a/tests/skills/iteration_plan/test_state.py
+++ b/tests/skills/iteration_plan/test_state.py
@@ -256,15 +256,13 @@ def test_wave_4_ends_on_a_no_pairs_record_with_no_ledger_and_otherwise_needs_the
     state.write_receipt(run2, "apply links", 4, "ok")
     assert state.ends_4(run2)  # no slices, so no ledger is read
     put(run2, "plan/links/slices.tsv", "x")
-    # interim form until the review loop installs state.ledger_gate (Task 24): every slice passing and apply links repeat-safe
+    assert not state.ends_4(run2)  # slices exist and the review loop (lib/review.py) has no merged round: the ledger decides
+    monkeypatch.setattr(state, "ledger_gate", lambda r, target: False)
+    assert not state.ends_4(run2)
+    monkeypatch.setattr(state, "ledger_gate", lambda r, target: target == "links")
+    assert state.ends_4(run2)
+    monkeypatch.setattr(state, "ledger_gate", None)  # no review loop installed: every slice passing and apply links repeat-safe is enough
     assert state.ends_4(run2)
-    state.ledger_gate = lambda r, target: False
-    try:
-        assert not state.ends_4(run2)  # slices exist, so the ledger decides
-        state.ledger_gate = lambda r, target: target == "links"
-        assert state.ends_4(run2)
-    finally:
-        state.ledger_gate = None
 
 
 def test_ledger_gate_decides_waves_4_and_9_once_installed(tmp_path, monkeypatch):


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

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
