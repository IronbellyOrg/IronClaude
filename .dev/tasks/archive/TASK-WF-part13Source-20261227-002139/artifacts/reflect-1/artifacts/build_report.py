"""Write REPORT.md.draft for this review run from the merged verdict of the debate and the coverage table.

Usage: build_report.py <citations_revalidated> <citations_dropped> [<validator note for the header>]
Claims, citations and fix texts are read from adversarial/adversarial/merged-verdict.yaml, so the report
and the merged verdict cannot disagree. Only the plain-words text per finding (TEXT) is written here.
"""

import json
import sys
from pathlib import Path

import yaml

OUT = Path(__file__).resolve().parent.parent
ID = "TASK-WF-part13Source-20261227-002139"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"

V = yaml.safe_load((OUT / "adversarial" / "adversarial" / "merged-verdict.yaml").read_text(encoding="utf-8"))

# id -> (category, refs, title, plain-words text)
TEXT = {
    "M1": ("other", ["INF-004", "INF-014"],
           "Medium: the guide task keeps a clause that assumes a pinned copy the reader may not have.",
           "The guide has a paragraph on removing the old, unpinned copy of the plugin. The plan rewrites it and says to keep the existing sentences on what the removal command removes and what it does not touch. One of those sentences says a leftover file is one \"which the pinned copy goes on using\". After this part the installer no longer adds the pinned copy, so the usual reader has only the unpinned one and is told about a copy they do not have. The plan is also silent on the paragraph's last sentence, which tells the reader to wait for a line the installer prints only when both copies are switched on. No decision, command or completion check changes. Source: reviewer-1 F1 and the first-pass card F1; narrowed and given its wording in the debate."),
    "M2": ("unpassable-check", ["INF-004"],
           "Medium: the counting recipe of a guide check gives 31 as worded, not the required 27.",
           "The guide says how many entries the installer adds on a clean home folder. The plan corrects that sentence to 27 entries and 8 plugins, which is right, and has a completion check that compares the sentence with a count of the defaults file. The check lists what to count as \"top-level keys without the catalog\" and four groups. Read literally that counts the four groups twice: 14 + 3 + 5 + 8 + 1 = 31. The 27 counts only the 10 top-level keys that hold a single value. A checker who follows the check as worded gets a number that does not equal the sentence. The repair is one phrase. Source: the debate, Round 2; recounted by the fault-finder (INV-007) and by the judge."),
    "M3": ("other", ["INF-008", "INF-013"],
           "Medium: the replaced settings test loses one assertion and has no case with both copies switched on.",
           "Task 1 replaces a test about a user's own entries for the plugin. The old test first checks that the installer ran some command and then that no command names the plugin. The plan carries over only the second check, which also passes when the plugin step ran nothing at all. The list of starting settings also has no case with both the old and the new id switched on, which is the state the earlier default produced for a user of the unpinned copy. Source: the fault-finder (INV-009) and both advocates in Round 2."),
    "N1": ("contradiction", ["INF-011"],
           "Note: the catalog's own description still says \"installs by default\".",
           "The defaults file describes its catalog as \"Third-party plugins IronClaude installs by default, each pinned to a reviewed commit\". After this part the third catalog entry is no longer installed by default. The coordinator's order allows only line 41 of that file to change, so the plan leaves the sentence; it is an open point for the coordinator. Source: reviewer-1 F2."),
    "N2": ("other", [],
           "Note: the review's own coverage table has no row for the two execution conditions of the source.",
           "The source says part 10 must be merged first and that this part must not run in parallel with another. Both are orders to whoever schedules the work; part 10 is merged. No text of the plan changes. Source: reviewer-2 F1."),
    "N3": ("other", ["INF-016"],
           "Note: the closing file records the coordinator's answer on the work-list change, and no task waits for it.",
           "The plan states the change for the coordinator's approval and bars commit and push without the coordinator's word, so a refusal can still be reversed. Source: the blind calibration of reviewer 2's card and the debate, Round 2."),
    "N4": ("other", ["INF-006"],
           "Note: that the real Claude Code installs the plugin at its pinned commit is not tested.",
           "The tests use a stand-in for the `claude` program. The planned guide text says a hand-switched plugin \"is then installed at the pinned commit\". This part changes neither the pin nor the install commands, and the source lets the real-install check of part 03 lapse. It is an open point for the coordinator. Source: the fault-finder (INV-014)."),
    "N5": ("other", [],
           "Note: the plugin moves to the end of the install list.",
           "When the shared time budget runs out, it is now the first of the three catalog plugins to be cut; the installer reports it by name and a later run retries it. No test and no requirement states an order. Source: the debate, Round 2, and the fault-finder (INV-011)."),
    "N6": ("other", [],
           "Note: two lines of the installer's opening description are not reworded.",
           "They say plugins listed in the defaults are installed. Task 2 rewords the four lines after them. Wording only. Source: the fault-finder (INV-012)."),
    "N7": ("other", [],
           "Note: no saved run shows the test file passing before the first edit.",
           "The plan names the tests that must fail after each step; an older failure could not be told apart from them. Source: the fault-finder (INV-015)."),
    "N8": ("other", [],
           "Note: two older installer behaviours stay as they are.",
           "A marketplace update that failed is not repeated on the next run when no installed plugin is at an old commit, and the advice line about two copies is printed only when the install record holds the pinned commit. Neither is changed by this part. Source: the fault-finder (INV-002, INV-005)."),
}
GRADE = {k: ("Medium: " if k.startswith("M") else "Note: ") for k in TEXT}


def role(path):
    return "plan" if path == PLAN else "spec" if path == SRC else "code"


F = []
for m in V["merged_findings"]:
    cat, refs, title, text = TEXT[m["id"]]
    cites = [{"role": role(c["path"]), "path": c["path"], "line_start": c["line_start"], "line_end": c["line_end"]}
             for c in m["citations"]]
    F.append(dict(id=m["id"], severity="MINOR" if m["id"].startswith("N") else "MAJOR", blocking=m["blocking"],
                  category=cat, refs=refs, title=title, text=text, claim=GRADE[m["id"]] + m["claim"].strip(),
                  cites=cites, fix=m["disposition"]["recommended_fix"] or "No change."))
assert [f["id"] for f in F] == list(TEXT), [f["id"] for f in F]


def short(cite):
    name = {PLAN: "plan", SRC: "source.md"}.get(cite["path"], cite["path"])
    a, b = cite["line_start"], cite["line_end"]
    return f"{name}:{a}" if a == b else f"{name}:{a}-{b}"


def bullets(prefix, bold):
    out = []
    for f in F:
        if not f["id"].startswith(prefix):
            continue
        ev = ", ".join(short(x) for x in f["cites"])
        if bold:
            out.append(f"- **{f['id']}. {f['title']}** {f['text']}\n  - Evidence: {ev}.")
        else:
            out.append(f"- {f['id']}. {f['title']} {f['text']} Evidence: {ev}.")
    return "\n".join(out)


def fixes(prefix):
    out = []
    for f in F:
        if f["id"].startswith(prefix):
            body = "\n".join("  " + line for line in f["fix"].strip().splitlines())
            out.append(f"- **{f['id']}**:\n{body}")
    return "\n".join(out)


inferred = (OUT / "artifacts" / "inferred-requirements.md").read_text(encoding="utf-8").strip()
rows = sum(1 for line in inferred.splitlines() if line.startswith("| INF-"))
total = rows + sum(len(f["cites"]) for f in F)
revalidated, dropped = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) >= 3 else (0, 0)
vnote = sys.argv[3] if len(sys.argv) >= 4 else "the evidence validator has not run yet"
block = "\n".join(
    json.dumps({"id": f["id"], "severity": f["severity"], "blocking": f["blocking"], "category": f["category"],
                "lens": "reflect-pre", "claim": f["claim"], "refs": f["refs"], "citations": f["cites"]},
               ensure_ascii=False)
    for f in F
)
counts = {k: sum(1 for f in F if f["id"].startswith(k)) for k in "BMN"}
NOTES = (OUT / "artifacts" / "report-grounding-notes.md").read_text(encoding="utf-8").strip()

report = f"""# Reflect report (mode pre): plan {ID}

```yaml
contract_version: 1.9.0
status: success   # the debate converged (7 of 7 points with the same grade from both sides, no serious open item from the fault-finder) and the evidence validator ran; the verdict on the plan is PASS
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # blind calibration of the Tier 1 card; per-finding scores of the two reviewer cards are in panel/cards
citations_total: {total}
citations_revalidated: {revalidated}
citations_dropped: {dropped}
citations_inferred: 0
citation_budget_policy: full_reread   # {vnote}
coverage_degraded: parsed-sparse
```

Plan: `{PLAN}`
Source: `{SRC}`

Simple plan: no (stated by the coordinator of this run from `remediate.py complexity`).

## In plain words

Background: This is the first review of the amended work plan for issue 1766, part 13, before any code is written. The plan stops the installer from switching on and installing the plugin Understand-Anything by default. It deletes one line of the shipped settings defaults and keeps the plugin's pinned catalog entry, so a user can still switch the plugin on by hand. It changes how the installer builds its list of plugins to install, so that a plugin a user switched on by hand is still installed at its pinned commit. It removes one entry of a rename table that can no longer apply, and updates the installation guide and the changelog. Two reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed for the review itself. The verdict is PASS with no blocking finding. The workflow repairs the three Medium findings on a copy of the plan in one separate pass and has the result reviewed once more, without asking anyone. Three points stay with the coordinator and are asked with the plan, not here. First, whether the change to the installer's work list is accepted. Yes: the plan stands. No: the requirement that a hand-switched copy is installed at the pin cannot be met by this plan, and Step C of Task 1 with its tests must be redone. Second, whether the catalog's description line, which says "installs by default", may be reworded although only line 41 of that file may change. Third, whether the lapsed real-install check leaves the pin of this plugin unverified on a real machine.
Risks: Nobody ran a test or the installer; every prediction here comes from reading the code. What the real `claude` program does for an uninstall, and whether it installs at the pinned commit, comes from documentation. Which model each reviewer really ran on is not known, so the two reviews are not claimed to be independent.

## Verdict

PASS (merged verdict, adversarial merge, 7 of 7 debated points with the same grade from both sides; judge: the orchestrating session). Tier 2 ran because the blind calibration of the first-pass card was 0.82, under 0.85, and because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source numbers its deliverables 1 to 5 and has no requirement ids), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 14 (`coverage_pct_union` 0.875). The two unmatched rows were read by hand in the first-pass card (`reflection-card.yaml`): INF-001 (the risk line: the installer must not delete a plugin a user may want; the browser pin stays) is carried in the plan's Constraints (plan lines 22 and 25), and INF-015 (nothing rests on the unverified claim) at plan line 24.
- Reviewer 2 pointed out that this table has no row for the source's last two sections (part 10 merged first; not in parallel with another part). That is true of this review's record (N2); both are orders to whoever schedules the work, and no text of the plan changes.
- Deliverables 2 to 5, acceptance checks 1, 2, 4 and 5 and points 1, 3 and 4 of the coordinator's amendment each have a task; point 2 (the catalog-keeping task is dropped, no new mechanism) is carried by plan line 21 under Constraints. Deliverable 1 and acceptance check 3 are replaced by the amendment in the source itself.
- The change to the installer's work list (plan lines 23 and 55) is not one of the deliverables. The source names it as needed for point 3 of the amendment (source line 40) and the plan states it for the coordinator's approval.
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (M1 to M3, N1 to N8). Panel artifacts: `panel/`. Reviewers: sonnet alias (analyzer), haiku alias (qa); see Grounding notes.

## Findings (after the debate)

### Blocking

None.

### Medium (warning)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## What each finding calls for

Line numbers below are those of the reviewed plan. Text between `>>>` and `<<<` is the exact text for the plan. Blocking finding ids: none.

Medium finding ids: M1 to M3.

{fixes('M')}

Notes (not repaired by the review route):

{fixes('N')}

## Follow-up candidates

- The catalog's description line says "installs by default" (N1). For the coordinator.
- A real-machine check that Claude Code installs the catalog entry at its pinned commit (N4). For the coordinator.
- The installer does not repeat a marketplace update that failed (N8); older behaviour.
- These go on the follow-up list for the coordinator; no GitHub issue is created.

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

{NOTES}

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Repair the three Medium findings on a copy of the plan in one pass and review the result once

- **File:** {PLAN}
- **Change:** Medium route of the workflow skill: the changes listed for M1, M2 and M3 under "What each finding calls for", on a copy that replaces this package; then one final review.
- **Verifier:** The final review reports M1 to M3 repaired and no blocking finding, and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; findings M1 to M3)
- **Priority:** P1

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
