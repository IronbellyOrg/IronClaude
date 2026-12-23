"""Render REPORT.md for the second review from the merged register and the coverage matrix (Wave 5; template refs/report-template.md).

Usage: make_report.py <run-dir>
"""
import json
import re
import sys
from pathlib import Path

RUN = Path(sys.argv[1])
text = (RUN / "adversarial/merged-output.md").read_text()
cm = json.loads((RUN / "artifacts/coverage-matrix.json").read_text())
S = cm["summary"]
PLAN = ".dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md"
SRC = ".dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md"
INFERRED_IDS = {"M-13"}  # the harm rests on a mechanism nobody ran (consumer-unknown)
CIT_TOTAL = 122
CIT_HELD = 122
CIT_DROPPED = 0

# --- parse the finding sections of the register
F = []
body = text.split("\n## Findings\n", 1)[1].split("\n## Repair constraints", 1)[0]
for blk in re.split(r"\n(?=### M-\d+ )", "\n" + body):
    m = re.match(r"### (M-\d+) (.*)", blk.strip())
    if not m:
        continue

    def field(name):
        mm = re.search(rf"^{name}: (.*)$", blk, re.M)
        return mm.group(1).strip() if mm else ""

    cites = []
    for line in blk.splitlines():
        b = re.match(r"^- `([^`]+?):(\d+)(?:-(\d+))?` (.*)$", line)
        if b:
            rest = b.group(4).strip()
            q = rest[1 : rest.rfind('"')] if rest.startswith('"') else (rest[1 : rest.find("`", 1)] if rest.startswith("`") else rest)
            cites.append({"path": b.group(1), "line_start": int(b.group(2)), "line_end": int(b.group(3) or b.group(2)), "quote": q})
    F.append({"id": m.group(1), "title": m.group(2).strip(), "grade": field("Grade"), "task": field("Task"), "sources": field("Source"),
              "claim": field("Defect"), "affected": field("Affected action"), "fix": field("Repair"), "citations": cites})

VERIFIER = {
    "M-01": "Read Task 18: it runs `check --files` over `./artifacts/`, converts uncited files, ends `partial` with the cited refusals, and keeps the range check as a separate post-commit check.",
    "M-02": "Run `uv run pytest tests/issue_pipeline/test_handoff.py tests/issue_pipeline/test_handoff_cli.py -v`: the write and read-back of `cleanup.backup=pending` and the old four-key record both pass.",
    "M-03": "Read Task 12: the header block after the start-sha line is not compared, and a test runs the comparison over a real `capture --kind prompt` output.",
    "M-04": "Grep Tasks 4 and 6 for `os.replace` and the durable-raw sentence; the failure-injection tests pass.",
    "M-05": "Grep Task 6 for `--keep-first` and the unknown-kind exit 2; `tests/evidence/test_capture.py` has one case each.",
    "M-06": "Read Task 1: it stops when a derived limit would not refuse the three raw fixtures; run its script on this repository and read the result.",
    "M-07": "Read Task 4: reuse needs equal argv, exit code and result; the same-bytes different-exit-code test gives `E-EVIDENCE-CONFLICT`.",
    "M-08": "Grep Task 5 for the exit-zero rule; tests cover failing exit-zero output, unrecognized output and incomplete diagnostics as launch success.",
    "M-09": "Grep Tasks 5 and 6 for `64 MiB`, `2 s` and `15 s`; the measured values are in `./artifacts/`.",
    "M-10": "Grep Task 5 for the review and transcript bodies; one generated-fixture test each.",
    "M-11": "Read Tasks 2 and 13: the red test is written in Task 2 behind a strict expected-failure mark that Task 13 removes; `uv run pytest` stays green.",
    "M-12": "Grep the plan for `range-check-pr.md` in Task 16 and `range-check.md` in Task 18.",
    "M-13": "Read Task 13: the moved-unchanged rule is stated and a whole-package move case exists in `tests/vcs/test_stage_plan_bulky_evidence.py`.",
    "M-14": "Grep Tasks 11 and 12 for `check --files` in the acceptance lines.",
    "M-15": "Read Task 1 for the template counts and Task 12 for the recompute test.",
    "M-16": "Read Task 3: one acceptance case for a CRLF line and one for a lone CR byte.",
    "M-17": "Re-read Task 1's acceptance line for the 70,000-line fixture.",
    "M-18": "None needed: recorded only.",
    "M-19": "None needed: recorded only.",
    "M-20": "None needed: recorded only.",
}


def prio(g):
    return "P0" if g.startswith("Blocking") else ("P1" if g == "Medium" else "P2")


def loc(f):
    if not f["citations"]:
        return "(no single location: see the plan tasks named in the claim)"
    c = f["citations"][0]
    return f"{c['path']}:{c['line_start']}" + (f"-{c['line_end']}" if c["line_end"] != c["line_start"] else "")


def ev(f):
    if not f["citations"]:
        return "(no quoted evidence; the finding rests on the Tier 1 verdicts of both cards)"
    return f"\"{f['citations'][0]['quote']}\" ({loc(f)}, re-Read 2026-12-22)"


n = {"b": sum(1 for f in F if f["grade"].startswith("Blocking")), "m": sum(1 for f in F if f["grade"] == "Medium"), "n": sum(1 for f in F if f["grade"] == "Note")}
assert (n["b"], n["m"], n["n"]) == (11, 5, 4), n
out = []
out.append(f"""```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.68
citations_total: {CIT_TOTAL}
citations_revalidated: {CIT_HELD}
citations_dropped: {CIT_DROPPED}
citations_inferred: {len(INFERRED_IDS)}
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
verdict: FAIL
finding_counts: {{blocking: {n['b']}, label_high: 0, medium: {n['m']}, note: {n['n']}}}
```

> **Zero-drop flag.** The evidence validator dropped 0 of {CIT_TOTAL} citations. A zero-drop pass on a report this size is an audit flag, not a clean signal (`zero-drop-flag: true`): the validators were sonnet-class agents, the citation list was built by the orchestrator, 55 of the {CIT_TOTAL} are one-line spec quotes, and the same quotes were also matched against the cited lines by a script (`artifacts/quote-check.json`, 122 of 122 held) before the agents read them.
> **Citation budget.** {CIT_TOTAL} citations exceed the 20 of the default full-re-read bound; all {CIT_TOTAL} were re-Read by choice (`full_reread`), in three validator shares of 41, 41 and 40.

# Reflect report (UC-1, pre-execution): plan TASK-WF-designSpecR1-20261222-204658 against its design spec

## In plain words

Background: This is the second automated review of the plan to keep bulky test and CI evidence out of git commits (issue 1591). The first plan failed its review and was replaced by this 18-task version; this version was checked against the revised design spec and the merged requirements before anyone runs it. Two reviewers on different model classes read the plan, a debate settled their disagreements, and a separate fault-finder probed the proposed repairs.
What each answer does: No answer needed from a person. The verdict is FAIL: {n['b']} Blocking findings, {n['m']} Medium and {n['n']} Notes. `/sc:workflow` reads this report next and repairs the plan on a copy (a second review routes to the surgical repair, not to a new regeneration); nothing in the plan was changed by this review.
Risks: The review rests on reading, nothing was run. One finding (M-13) depends on a mechanism nobody ran and is marked `[INFERRED]`. Reviewer 1 reported itself as a different model than the one it was pinned to; its findings were checked line by line instead of being taken on its word, and all that were opened held. The grade of one Medium finding (M-16) is still disputed (see Unresolved in the register).

## Run summary

- Mode and inputs: `--mode pre`; spec `{SRC}`; tasklist `{PLAN}`. Input tree hash cc1b06de...f4a9b9a5 (2 files); no drift at Wave 5 (both file hashes re-computed and equal to the snapshot).
- Tier decision (`artifacts/tier_decision.yaml`): Tier 1 card calibrated at C = 0.68; the parse-density guard fired (55 inferred rows against 4 parsed ids), which forbids a Tier 1 stop; rule 4 fired (S_domains = 5); Tier 2.
- Tier 2 engine: requested `panel` (the default), effective `legacy`: `superclaude review panel resolve --template @wonsol --env anthropic-only --hard-exclude-class sonnet --strict-distinct` returned ExclusionExhausted for the anchor slot (rule D4). Reviewers after removing the executor class (sonnet): reviewer 1 analyzer on haiku (claude-gw-tier2), reviewer 2 qa on opus (claude-gw-tier1a). Model-class diversity full (3 aliases), vendor diversity single, calibrator class sonnet (disjoint from the reviewers; it equals the executor class).
- Identity: reviewer 1 self-reported "OpenAI ChatGPT" against its pin (`identity_mismatch_suspected`); reviewer 2 matched its pin.
- Calibration (blind): Tier 1 card 0.68; reviewer cards 0.70 and 0.87.
- Adversarial merge (`sc-adversarial-protocol`, Mode A, depth standard): convergence 0.952 (20 of 21 points), base Variant A by tiebreaker level 1 (10 points to 7), status success, invariant probe passed (8 rows, no unaddressed HIGH item). Merged register: `adversarial/merged-output.md`.
- Coverage: parsed ids 4 of 4 matched (`coverage_pct` 1.0); union 55 of 59 (`coverage_pct_union` 0.9322); `S_dev_density` 0.0678. The four unmatched rows were read one by one and are lexical misses: INF-005 (candidate-tree re-check) is the candidate-tree test case at plan line 228; INF-034 (slice order S4, S5, S6) is the slice map in the plan's Constraints; INF-037 (guard tasks after producer tasks) is Task 13 depending on Task 12; INF-047 (the task that registers `evidence` updates the roster test) is in Task 6.
- Verification run: not applicable in UC-1 (no diff); `verification_ran: false`.""")

out.append("\n## Findings\n")
out.append(f"{n['b']} Blocking, {n['m']} Medium, {n['n']} Note. Each finding is a deviation of the plan from its spec or requirements, or a defect that stops the plan from reaching its stated outcome. Ids M-01 to M-20 are the ids of the merged register; the full claim, all citations, repair text and any dissent are there.\n")
for order in ("Blocking", "Medium", "Note"):
    for f in F:
        if not f["grade"].startswith(order):
            continue
        tag = "[INFERRED] " if f["id"] in INFERRED_IDS else ""
        dissent = " Dissent: advocate A held Blocking(Missing); the ruling is Medium." if f["id"] == "M-16" else ""
        out.append(f"""### Finding {f['id']}: {f['title']}

- **Location:** {loc(f)}
- **Mapped task:** Task {f['task']} ({f['sources']})
- **Grade:** {f['grade']}
- **Claim:** {tag}{f['claim']}
- **Evidence:** {ev(f)}
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).{dissent}
- **Default remediation:** {f['fix']}
""")

out.append("## Inferred requirements (Pass 2)\n")
out.append("| INF id | Verbatim quote | Citation (file:line) | Match result |\n|---|---|---|---|")
for r in cm["rows"]:
    if r["source"] == "inferred":
        q = r["quote"].replace("|", "\\|")
        res = ("matched Task %d (containment %.3f)" % (r["tasks"][0], r["ratio"])) if r["tasks"] else ("unmatched (best Task %d at %.3f)" % (r["nearest_task"], r["ratio"]))
        out.append(f"| {r['id']} | {q} | {SRC}:{r['line']} | {res} |")
out.append("\nPostscript: no inferred row was dropped by the evidence validator (55 of 55 held).\n")

out.append("## Repair constraints for the plan reviser\n")
rc = text.split("\n## Repair constraints\n", 1)[1].split("\n## Tier 1 dispositions", 1)[0].strip()
out.append(rc + "\n")

out.append("## Inferred-claim audit\n")
out.append(f"- `citations_inferred: {len(INFERRED_IDS)}`\n- Inferred-fraction: `{len(INFERRED_IDS)} / {CIT_TOTAL}` = {len(INFERRED_IDS) / CIT_TOTAL:.2f}\n")

out.append("## Recommendations\n")
k = 0
for p in ("P0", "P1", "P2"):
    for f in F:
        if prio(f["grade"]) != p:
            continue
        k += 1
        out.append(f"""### Recommendation R-{k:03d}: {f['title']}

- **File:** {PLAN}
- **Change:** {f['fix']}
- **Verifier:** {VERIFIER[f['id']]}
- **Linked deviation(s):** {f['id']}
- **Priority:** {p}
""")
(RUN / "REPORT.md").write_text("\n".join(out) + "\n")
print("report lines", len("\n".join(out).splitlines()), "recommendations", k, "findings", len(F))
