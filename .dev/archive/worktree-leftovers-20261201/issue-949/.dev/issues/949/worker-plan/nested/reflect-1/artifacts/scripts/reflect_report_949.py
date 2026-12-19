"""Populate REPORT.md for the issue-949 UC-1 Tier 2 run from on-disk artifacts, and write the citation list.
Usage: reflect_report_949.py draft            -> writes REPORT.md (header counts pending) + artifacts/citations.tsv
       reflect_report_949.py final drops.json -> rewrites REPORT.md with the validator result applied
"""
import json
import re
import sys

import yaml

R = ".dev/issues/949/worker-plan/nested/reflect-1"
ADVD = f"{R}/nested/adversarial-1"
PKG = ".dev/tasks/to-do/TASK-WF-designReport-20261130-195848"
PLAN = f"{PKG}/TASK-WF-designReport-20261130-195848.md"
SRC = f"{PKG}/source.md"
CODE = {
    "brief.py": "src/superclaude/cli/issue_pipeline/brief.py",
    "cli.py": "src/superclaude/cli/issue_pipeline/cli.py",
    "approval_record.py": "src/superclaude/cli/issue_pipeline/approval_record.py",
    "test_brief.py": "tests/issue_pipeline/test_brief.py",
    "orca_worktree.py": "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py",
}
PATHMAP = {"plan": PLAN, "src": SRC, "source.md": SRC, **CODE}
INFERRED_FINDINGS = {"M-F12", "M-F13", "M-F16", "M-F19", "M-F20"}
# Text corrections made after the evidence validator re-read every citation. They are applied when rendering only;
# the citation list (and so every cid the validator saw) is built from the original evidence cells.
PATCH = {
    "M-F6": {"claim": [(', "two coordinators race: one start"', ", and one real start under a two-coordinator race (Task 6 tests only a record-level race of two concurrent marks)")], "evidence": [("plan:104, 239-244", "plan:239-244 (plan:104 dropped by the validator)")]},
    "M-F12": {"evidence": [("plan:63, 71, 77, 252", "plan:63, 71, 75, 252")]},
    "M-F13": {"evidence": [("source.md:81, 84; plan:32, 51", "source.md:81, 85; plan:32, 51")]},
    "M-F16": {"claim": [("leaves an unbound nonce; this fails safe (the adoption row blocks a retry) but the plan does not say so", "leaves an unbound nonce; source.md:239 covers the wider crash window between `pending` and `worker-start`, and the adoption row blocks a retry, so it fails safe, but the plan does not say so")]},
    "M-F19": {"claim": [("not verified against the matrix by any advocate", "proposed by V3 and consistent with the Tier 1 card's own row review (`t1-card.md`), but not re-checked row by row in Tier 2")]},
}
REAL_UNMAPPED = {"INF-025", "INF-031", "INF-032", "INF-058"}

# --- merged findings
rows = []
for line in open(f"{ADVD}/merged-review-card.md", encoding="utf-8"):
    if re.match(r"\| (M-F\d+|\(not a defect\)) ", line):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        rows.append({"id": c[0], "claim": c[1], "evidence": c[2], "grade": c[3], "reason": c[4] if len(c) > 4 else ""})


def klass(g):
    g = g.lower()
    return "blocking" if g.startswith("blocking") else "medium" if g.startswith("medium") else "note" if g.startswith("note") else "none"


for r in rows:
    r["class"] = klass(r["grade"])

# --- citations from findings
CITE = re.compile(r"\b(plan|src|source\.md|brief\.py|cli\.py|approval_record\.py|test_brief\.py|orca_worktree\.py):\s*([0-9][0-9,\- ]*[0-9])")
cites = []
for r in rows:
    for m in CITE.finditer(r["evidence"]):
        for part in [p.strip() for p in m.group(2).split(",") if p.strip()]:
            cites.append({"owner": r["id"], "path": PATHMAP[m.group(1)], "lines": part, "claim": re.sub(r"\s+", " ", r["claim"])[:200]})
seen = set()
uniq = []
for c in cites:
    k = (c["owner"], c["path"], c["lines"])
    if k not in seen:
        seen.add(k)
        uniq.append(c)
cites = uniq

# --- inferred rows + matrix
matrix = yaml.safe_load(open(f"{R}/artifacts/coverage-matrix.yaml", encoding="utf-8"))
summ, mrows = matrix["summary"], matrix["matrix"]
inf_cites = [{"owner": m["requirement_id"], "path": SRC, "lines": m["citation"].rsplit(":", 1)[1], "claim": m["quote"][:200], "quote": m["quote"]} for m in mrows]

with open(f"{R}/artifacts/citations.tsv", "w", encoding="utf-8") as f:
    f.write("cid\towner\tpath\tlines\tclaim_or_quote\n")
    for i, c in enumerate(cites, 1):
        f.write(f"F{i:03d}\t{c['owner']}\t{c['path']}\t{c['lines']}\t{c['claim']}\n")
    for c in inf_cites:
        f.write(f"{c['owner']}\t{c['owner']}\t{c['path']}\t{c['lines']}\tQUOTE: {c['quote']}\n")

mode = sys.argv[1]
drops = {}
if mode == "final":
    drops = json.load(open(sys.argv[2], encoding="utf-8"))  # {"dropped_ids": [...], "reasons": {id: reason}, "revalidated": N}
dropped_ids = set(drops.get("dropped_ids", []))
dropped_inf = sorted(i for i in dropped_ids if i.startswith("INF-"))
dropped_f = sorted(i for i in dropped_ids if i.startswith("F"))

total = len(cites) + len(inf_cites)
revalidated = drops.get("revalidated", 0) if mode == "final" else 0
n_drop = len(dropped_ids)
extrap = round(n_drop * (total / revalidated)) if revalidated else 0

# recompute the union over surviving INF rows
surv = [m for m in mrows if m["requirement_id"] not in set(dropped_inf)]
matched = sum(1 for m in surv if m["match_method"] != "none")
unm = [m["requirement_id"] for m in surv if m["match_method"] == "none"]
cov_union = round(matched / len(surv), 4) if surv else None
dens = round(len(unm) / len(surv), 4) if surv else None

# findings that lost a citation (dropped) are reported, never silently kept
dropped_owner = sorted({c["owner"] for i, c in enumerate(cites, 1) if f"F{i:03d}" in dropped_f})

counts = {"blocking": 0, "label_high": 0, "medium": 0, "note": 0}
for r in rows:
    if r["class"] in counts:
        counts[r["class"]] += 1
status = "partial"  # Tier 2 adversarial status partial (judge-only invariant adjudication) and any drop force partial
header = {
    "contract_version": "1.9.0",
    "status": status,
    "mode": "pre",
    "tier_reached": 2,
    "confidence_calibrated": 0.76,
    "citations_total": total,
    "citations_revalidated": revalidated if mode == "final" else "pending",
    "citations_dropped": n_drop if mode == "final" else "pending",
    "citations_inferred": len(INFERRED_FINDINGS),
    "citation_budget_policy": "sampled",
    "coverage_degraded": "parsed-sparse",
}
hdr = "```yaml\n" + yaml.safe_dump(header, sort_keys=False) + "```\n"
if mode == "final":
    hdr += (
        f"\n> **Citation budget: sampled mode (policy by count; every citation was re-read)**\n"
        f"> - `citations_revalidated: {revalidated}` of `citations_total: {total}`.\n"
        f"> - `citations_dropped: {n_drop}` (observed in the re-read set; gates promotion).\n"
        f"> - `citations_dropped_extrapolated: {extrap}`.\n"
        f"> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.\n"
    )

summary = (
    "The plan for issue 949 (one primary coordinator owns all active work in the new issue worktree after a watcher claim) has **7 Blocking findings**, 8 Medium, 5 Note and one row that is not a defect, so this review's verdict is **FAIL**. "
    "None of the 7 is a design problem: they are ordering mistakes between tasks, one self-contradiction in Task 2, a state-machine step that cannot be satisfied as written, and checks the design requires that no task schedules. "
    "Each can be fixed by editing the plan, without changing the design. "
    "Three independent reviewer cards (analyzer, qa, refactorer) were debated and merged through `sc-adversarial-protocol`: convergence 0.9032, base card V3 (the refactorer card), with the debate and probe artifacts under `nested/adversarial-1/`. "
    "Limits: the five HIGH items found by the invariant probe were settled by the orchestrator against the plan and source lines, not by a further debate round (three of them stay as Medium findings), and the status is therefore `partial`."
)
if mode == "final" and n_drop:
    summary += f" The evidence validator dropped {n_drop} citation(s): {', '.join(sorted(dropped_ids))}; see Dropped citations and validator notes below."

order = {"blocking": 0, "medium": 1, "note": 2, "none": 3}
ft = ["Legend: `plan` = " + PLAN + "; `source.md` = " + SRC + "; code paths are repository-relative. Lines are 1-indexed. Every claim below is Grounded by the cited lines unless it starts with `[INFERRED]`.\n",
      "| id | grade | claim | evidence | origin |", "|---|---|---|---|---|"]
for r in sorted(rows, key=lambda x: (order[x["class"]], x["id"].zfill(6))):
    claim, ev = r["claim"], r["evidence"]
    for old, new in PATCH.get(r["id"], {}).get("claim", []):
        claim = claim.replace(old, new)
    for old, new in PATCH.get(r["id"], {}).get("evidence", []):
        ev = ev.replace(old, new)
    claim = ("[INFERRED] " if r["id"] in INFERRED_FINDINGS else "") + claim.replace("src:", "source.md:")
    ev = ev.replace("src:", "source.md:")
    ft.append(f"| {r['id']} | {r['grade']} | {claim} | {ev} | {r['reason']} |")
findings = "\n".join(ft)

unm_all = [m for m in mrows if m["match_method"] == "none"]
cov = [
    f"- parsed requirement ids: 0 (the spec and plan carry no `R-`, `REQ-`, `SPEC-` or `T-` ids); `coverage_pct`: null; `coverage_undefined`: false (union is defined)",
    f"- inferred rows (Pass 2): {summ['inferred_total']}; matched to a task by containment (ratio 0.6 or more): {summ['matched']}; unmapped: {len(unm_all)}",
    f"- `coverage_pct_union`: {cov_union}; `S_dev_density`: {dens}; `coverage_degraded`: parsed-sparse",
    f"- Review of the {len(unm_all)} unmapped rows (Tier 1 card, `t1-card.md`, and V3's coverage assessment agree): {len(unm_all) - len(REAL_UNMAPPED & set(m['requirement_id'] for m in unm_all))} are false negatives of the word matcher (a task carries them in words the matcher does not score), {len(REAL_UNMAPPED & set(m['requirement_id'] for m in unm_all))} are real gaps (INF-025 H2 hash recheck, INF-031 zero-or-several Dispatches rule, INF-032 AC-1 live count, INF-058 closing gates). Counting the false negatives as carried, 55 of 59 rows are carried (0.932). The deterministic union value above is kept as computed.",
    "- Best-practice grade: 3 of 5 (unchanged from Tier 1: Tier 2 added defects of the same classes, ordering and missing checks). Missed: ordering defects (M-F2, M-F3), contradictory acceptance (M-F4), test-only tasks split from their implementation, no closing gates (M-F7).",
    "",
    "Unmapped rows and disposition:",
    "",
    "| INF id | Verbatim quote | Disposition |",
    "|---|---|---|",
]
for m in unm_all:
    disp = "real gap" if m["requirement_id"] in REAL_UNMAPPED else "false negative (carried by a task in other words)"
    cov.append(f"| {m['requirement_id']} | {m['quote']} | {disp} |")
coverage = "\n".join(cov)

inf = ["| INF id | Verbatim quote | Citation (file:line) | Match result |", "|---|---|---|---|"]
for m in mrows:
    res = (f"matched Task {m['matched_task_ids'][0]} (ratio {m['ratio']})" if m["match_method"] != "none" else f"unmapped (best ratio {m['ratio']}, task {m.get('best_task')})")
    flag = " [DROPPED]" if m["requirement_id"] in set(dropped_inf) else ""
    inf.append(f"| {m['requirement_id']} | {m['quote']} | {m['citation']} | {res}{flag} |")
if dropped_inf:
    inf.append("")
    inf.append("POSTSCRIPT: dropped by the evidence validator (quote does not match the cited line): " + ", ".join(dropped_inf) + ". `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` above were recomputed over the surviving rows.")
inferred = "\n".join(inf)

process = "\n".join([
    "- Tier decision: Tier 2 (rubric rule 4, three or more domains; pre-filter `coverage_degraded: parsed-sparse`; `S_dev_density` above 0.20). Tier 1 card: 13 findings, 0 Blocking, calibrated C 0.87 (`t1-card.md`).",
    "- Reviewers (read-only `reflect-reviewer` agents): analyzer (sonnet class), qa (haiku class), refactorer (opus alias class). Blind per-card calibration C: 0.71, 0.78, 0.78 (`artifacts/calibration-reviewer-N.yaml`). `calibrator_diversity`: degraded (all three alias classes are used by the reviewers).",
    "- Adversarial merge: `sc-adversarial-protocol` Mode A, depth standard, output `nested/adversarial-1/adversarial/`; convergence 0.9032 (28 of 31 diff points); base V3; combined scores V1 0.7677, V2 0.8667, V3 0.8667 (tiebreaker: points won 11, 6, 4). The merged verdict is `nested/adversarial-1/adversarial/merged-verdict.yaml` (`merge_method: adversarial`).",
    "- Invariant probe (Round 2.5): 12 findings, 5 HIGH unaddressed; adjudicated by the orchestrator against read lines, no further debate round (limit). INV-001, INV-002, INV-003 stand as Medium (M-F10, M-F12, M-F13); INV-004 is not a defect; INV-011 is a documented open fact.",
    "- Judge identity: unknown; `judge_class_collision`: unknown (the installed adversarial contract names no judge). Five rubric disagreements between the two judge passes were resolved by the orchestrator, not a third independent call.",
    "- Input integrity: plan sha256 `1fa1c82a...`, source sha256 `f2da738d...`, tree `1767cce6...`; recomputed at Wave 5, unchanged (`input_drift_detected: false`); the approved plan hash (`superclaude issue-pipeline plan-hash`) is still `6af0d76a...`.",
])

audit = "\n".join([
    f"- `citations_inferred: {len(INFERRED_FINDINGS)}` ({', '.join(sorted(INFERRED_FINDINGS))})",
    f"- Inferred-fraction: `{len(INFERRED_FINDINGS)} / {total}` = {len(INFERRED_FINDINGS) / total:.2f}",
])

RECS = [
    ("R-001", "Add the H2 hash recheck to the plan and test it", PLAN, "Add to Task 15 and Task 5 a step and acceptance line that each `inputs` hash must equal the file now on disk (refusal reported, no start), and a test that edits the launch prompt after create", "`uv run pytest tests/issue_pipeline/test_handoff_cli.py -v` includes a mismatch case that refuses; re-Read plan Task 15 acceptance", "M-F1", "P0"),
    ("R-002", "Merge Task 7 and Task 8", PLAN, "Merge the brief `level` slot (Task 7) and the `[launch]` template section (Task 8), and move the rewrite of `test_the_brief_has_no_level_slot` (Task 9) into the merged task", "`uv run pytest tests/issue_pipeline/test_brief.py -v` passes at the end of the merged task", "M-F2, M-F8", "P0"),
    ("R-003", "Make Task 2's settled check runnable", PLAN, "Move the check that a second attempt is accepted after `settled` to Task 4, or have the Task 2 test write the settled state directly", "Task 2's tests import only Task 1 and Task 2 functions (`grep -n 'mark' tests/issue_pipeline/test_handoff.py` finds none for Task 2)", "M-F3", "P0"),
    ("R-004", "State the create order in Task 2", PLAN, "State that an identical retry returns `already` before rule L is applied, and that a different record while one is open returns `blocked`; align line 48, 49 and 89", "Task 2 test: identical retry returns `already`, different id returns `blocked`", "M-F4", "P0"),
    ("R-005", "Let H3 and H5 progress writes land and apply `sets` with the transition", PLAN, "In Task 3 allow same-state writes of the closed keys (`approval_event_id`, `cleanup.*`) or require them in the `start-reserved` call, apply `sets` before the precondition check, and add an `outcome == ready` check to `mark(start-reserved)`", "Task 3 test: one `handoff-mark --to start-reserved` that sets `cleanup.claim` and `approval_event_id` succeeds from `handed-off`; a `failed` record is refused", "M-F5, M-F14", "P0"),
    ("R-006", "Schedule the lifecycle checks the design requires", PLAN, "Add the record-side tests of the design's Section 4 table to Tasks 2 to 6 (AC-10, AC-11, INV-008 three cases, INV-015, INV-019, INV-011 at record level) and list the live scenarios (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) as observations of the ship gate in Task 12; a unit harness for the live ones would need a decision API the design does not specify, which is an owner decision", "Each named record-side test exists and fails when its behaviour is broken (`uv run pytest tests/issue_pipeline -k handoff -v`); re-Read Task 12's ship-gate list", "M-F6", "P0"),
    ("R-007", "Put the design's gates in the last task's acceptance criteria", PLAN, "Add `uv run pytest`, `make lint` and `make verify-sync` to the acceptance criteria of the last task and a per-task `make verify-sync` line in Constraints; the plan format forbids a verification-only task (`refs/quality-gates.md`, template comment), so do not add one", "re-Read the last task's acceptance lines and the Constraints bullet", "M-F7", "P0"),
    ("R-008", "Add a way to settle a failed or blocked handoff", PLAN, "Add a person's-decision transition from `handed-off` to `settled` (Task 3) and the matching sentence in Task 15", "Task 3 test: after settling a `failed` record a new `handoff-create` returns `written`", "M-F10", "P1"),
    ("R-009", "Say who creates the intent and order the refusals", PLAN, "In Task 15 say that `handoff-mark --to start-reserved` creates the intent, and in Task 4 require every refusal to run before the intent is created", "Task 4 test: each refusal leaves no intent file; Task 18 text test finds the sentence", "M-F11, M-F12", "P1"),
    ("R-010", "Allow a failed record without a worktree", PLAN, "In Task 1 make `worktree_path`, `worktree_key` and `branch` nullable when `outcome` is not `ready`", "Task 1 test: a `failed` record with null path fields validates", "M-F13", "P1"),
    ("R-011", "Resolve the Task 14 scope clash", PLAN, "Add `docs/user-guide/` and `docs/architecture/` to the allowed edit folders in Constraints (line 21), or drop those edits from Task 14", "re-Read plan line 21 and Task 14 acceptance agree", "M-F9", "P1"),
    ("R-012", "Clarify the agent count in H4", PLAN, "State in Task 15 which worktree holds the claim session and what count H4 expects, and add a fixture test", "Task 6 fixture: the count rows for 0, 1 and 2 agents", "M-F15", "P1"),
    ("R-013", "Tidy the Note items", PLAN, "State that an unbound nonce between `pending` and the mark fails safe; make `HandoffError` a subclass of `ApprovalError`; correct the wording items in M-F18", "re-Read the edited lines", "M-F16, M-F17, M-F18", "P2"),
]
rec = []
for rid, head, file_, change, ver, link, pri in RECS:
    rec += [f"### Recommendation {rid}: {head}", "", f"- **File:** {file_}", f"- **Change:** {change}", f"- **Verifier:** {ver}", f"- **Linked finding(s):** {link}", f"- **Priority:** {pri}", ""]
recommendations = "\n".join(rec)

body = open(f"{R}/REPORT.md", encoding="utf-8").read() if False else None
tpl = """# Reflect report: UC-1 pre-execution audit of the issue-949 workflow plan

{HEADER}

## Summary
{SUMMARY}

## Findings
{FINDINGS}

{NOTES}
## Coverage (UC-1)
{COVERAGE}

## Inferred requirements (Pass 2)
{INFERRED}

## Tier 2 process
{PROCESS}

## Inferred-claim audit
{AUDIT}

## Recommendations
{RECS}
"""
notes = ""
if mode == "final":
    reasons = drops.get("reasons", {})
    nl = ["## Dropped citations and validator notes", "",
          f"The evidence validator (independent read-only agent) re-read all {revalidated} citations: {revalidated - n_drop - len(drops.get('weak', {}))} verified, {len(drops.get('weak', {}))} weak, {n_drop} dropped. A pass with zero drops would be suspect; this one dropped {n_drop}.", ""]
    for d in sorted(dropped_ids):
        nl.append(f"- **Dropped {d}**: {reasons.get(d, '')} Original claim kept in the table with the citation marked dropped; the claim text was corrected to what the remaining lines support.")
    for w, why in sorted(drops.get("weak", {}).items()):
        nl.append(f"- Weak {w}: {why}")
    nl += ["", "Corrections made after the validator (re-Read by the orchestrator): M-F12 cites plan:75 (the intent-kept-after-raise criterion), not plan:77; M-F13 cites source.md:85 (the `outcome` row), not source.md:84; M-F16 and M-F19 are now tagged `[INFERRED]` and reworded; M-F6 no longer says no task tests a race (Task 6 tests a record-level race only).", ""]
    notes = "\n".join(nl) + "\n"
out = tpl.format(NOTES=notes, HEADER=hdr, SUMMARY=summary, FINDINGS=findings, COVERAGE=coverage, INFERRED=inferred, PROCESS=process, AUDIT=audit, RECS=recommendations)
open(f"{R}/REPORT.md", "w", encoding="utf-8").write(out)
json.dump({"counts": counts, "total": total, "cites": len(cites), "inf": len(inf_cites), "coverage_pct_union": cov_union, "unmapped_union": unm, "S_dev_density": dens, "dropped": sorted(dropped_ids), "dropped_owner": dropped_owner, "revalidated": revalidated, "extrapolated": extrap}, open(f"{R}/artifacts/report-numbers.json", "w"), indent=1)
print(json.dumps({"counts": counts, "total": total, "finding_cites": len(cites), "inf_cites": len(inf_cites), "cov_union": cov_union}))
sys.exit(0)
