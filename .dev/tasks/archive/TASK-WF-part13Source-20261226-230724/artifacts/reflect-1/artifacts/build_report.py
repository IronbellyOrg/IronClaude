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
ID = "TASK-WF-part13Source-20261226-230724"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"

V = yaml.safe_load((OUT / "adversarial" / "adversarial" / "merged-verdict.yaml").read_text(encoding="utf-8"))

# id -> (category, refs, title, plain-words text)
TEXT = {
    "B1": ("unpassable-check", ["INF-005", "INF-011"],
           "Blocking (Decision): Task 1 keeps a test that must fail, yet requires every test to pass.",
           "Task 1 takes the plugin out of the shipped defaults and says one existing test (the one about a user who has both copies of the plugin switched on) is left alone until Task 2. Once the plugin is out of the defaults, the installer prints its advice line in a case where that test requires it to be absent, so the test fails; the test also uses a constant that Task 1 removes. Task 1's own completion check requires every test of the file to pass. A builder who follows the text cannot meet the check. Both reviewers and the first-pass card found this. Source: reviewer-1 F1, reviewer-2 F1."),
    "B2": ("unpassable-check", ["INF-003"],
           "Blocking (Decision): a completion check of Task 2 counts two reads of a lookup table where the code has one.",
           "The installer has a small table of plugin ids that were renamed (`_RENAMED_PLUGINS`). Task 2 removes one of its two entries and requires a saved search to show the table \"still read at the two places\" in the function that applies the settings defaults. Inside that function only one line reads the table; the other line the plan names reads the user's settings. The saved search can show one read, never two, so whoever compares the output with the check must mark it unmet. The repair is a few words. Source: reviewer-1 F2."),
    "M1": ("other", ["INF-001", "INF-008"],
           "Medium: the Task 3 tests do not say which starting setup they need.",
           "Task 3 makes the installer keep a catalog entry that is already on disk while the user's settings still name that plugin. The installer rewrites the catalog only when one of the plugins it still ships with a pinned commit is switched on. The planned tests name only a made-up old plugin, so with that setup alone the catalog is never rewritten, the two \"entry is kept\" tests pass before any code is changed, and the required failing run cannot be shown. A second run that runs no command also needs the install record and the registered marketplace. The plan's later check that every test passes would expose a bare setup, which is why this does not block. Source: reviewer-1 F3, reviewer-2 F2; the fault-finder's INV-009 adds one test case."),
    "M2": ("contradiction", ["INF-004"],
           "Medium: one planned sentence of the guide is not always true.",
           "The guide is to say that deleting the plugin's key from the settings makes the next install drop the kept catalog entry. The catalog is not rewritten when Ponytail and TypeSafe are both switched off, or when the `claude` program is not found, so in those cases the entry stays. A leftover entry that no settings key names installs nothing. Source: reviewer-1 F4."),
    "M3": ("other", ["INF-003"],
           "Medium: Task 1 saves no reference search for the names it removes.",
           "The plan's own rule is that before a function or test is removed, a search for its name is saved. Task 1 removes one constant and three tests whose names are spelled with underscores and saves only a search for the hyphen spelling, which cannot match them. Such a search would have shown the use of the constant that is half of B1. Source: reviewer-1 F5 and the first-pass card F2."),
    "M4": ("missing-requirement", ["INF-008"],
           "Medium: no test reads the installer's message for an entry a user already has.",
           "The source's second acceptance check says an install over settings that already hold the entry leaves it as it is \"and says nothing false about it\". The planned tests check values, files and commands, never the returned text. For this change the behaviour is right, because Task 2 removes the only text about the plugin; what is missing is a test that would catch a later message. This is the weakest of the Medium findings. Source: reviewer-1 F6 and the first-pass card F4."),
    "M5": ("other", ["INF-001"],
           "Medium: the text the coordinator approves for Task 3 does not say what Task 3 gives up.",
           "Task 3 keeps an on-disk catalog entry while the user's settings hold its key, and the installer writes the key of every shipped default into every user's settings. So once a release has shipped a plugin pinned to a commit, a later release can no longer withdraw it just by dropping it from the catalog: the entry stays, at the old commit, with every user who has the key. Such a release would need removal code. Task 3 is an open point that waits for the coordinator's answer, and the plan's text for that decision gives the reason for keeping the entry and not this cost. Neither reviewer card holds this; it comes from reviewer 1's cut-off first reply and the debate. Three smaller limits found by the fault-finder go into the same sentence."),
    "M6": ("other", ["INF-010"],
           "Medium: the test that proves the browser download is pinned is outside the plan's evidence run.",
           "The source says the pin of the browser download from part 03 is unchanged, \"shown by their tests\". The plan's evidence run selects tests by two name fragments, and neither matches `test_playwright_installer_is_version_pinned`, the test written to prove the pin; the plan does not name that test anywhere. The whole-file run still runs it, so no outcome changes. The coordinator's order for this part says the part 03 tests must still pass and that the plan names them. Source: the debate, Round 2; confirmed against the test names."),
    "N1": ("contradiction", ["INF-005", "INF-009"],
           "Note: the source's search check and its changelog deliverable disagree on wording.",
           "Among changelog lines, source line 23 allows the plugin's name only in released ones, yet source line 16 requires a new entry under Unreleased. The plan already allows the new entry in its closing search, so nothing in the plan changes; the pull request text should say so. Source: reviewer-2 F4 and the first-pass card F7."),
    "N2": ("other", [],
           "Note: \"changed tests must fail first\" is not true of the tests that guard kept behaviour.",
           "Those tests pass before the edit by design. The completion checks already say exactly which tests must fail. Source: the first-pass card F6."),
    "N3": ("other", [],
           "Note: the list of things to count for the guide adds up to 31 as worded, not 27.",
           "The number 27 in the plan is right; the list says \"top-level keys\" where it means the 10 plain settings. Source: the debate, Round 2."),
    "N4": ("other", [],
           "Note: the installer's opening description of the catalog goes out of date after Task 3.",
           "It says every catalog entry comes from the shipped defaults and pins a commit. No task updates it; the file is in scope, so the executor can. Source: the debate, Round 2."),
}
GRADE = {k: ("Blocking (Decision): " if k.startswith("B") else "Medium: " if k.startswith("M") else "Note: ") for k in TEXT}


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
status: success   # the debate converged (11 of 12 points with the same answer from both sides, the same two blocking findings, no serious open item from the fault-finder) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.87   # blind calibration of the Tier 1 card; per-finding scores of the two reviewer cards are in panel/cards
citations_total: {total}
citations_revalidated: {revalidated}
citations_dropped: {dropped}
citations_inferred: 0
citation_budget_policy: full_reread   # {vnote}
coverage_degraded: parsed-sparse
```

Plan: `{PLAN}`
Source: `{SRC}`

## In plain words

Background: This is the first review of the work plan for issue 1766, part 13, before any code is written. The plan stops the installer from switching on and installing the plugin Understand-Anything by default: it takes the plugin out of the shipped settings defaults, removes installer code that exists only for that plugin, updates the installation guide and the changelog, and (as an open point the coordinator has not yet answered) makes the installer keep the plugin's catalog entry for a user who already has it. Two reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed for the review itself. The verdict is FAIL with two blocking findings; the workflow repairs those two on a copy of the plan and has the repaired plan reviewed again, without asking anyone, and repairs the six Medium findings afterwards in one separate pass. One decision stays with the coordinator and is asked with the plan, not here: whether Task 3 (keeping the catalog entry) is built. Yes: the plan stands as repaired, and a later release that wants to retire a pinned plugin needs removal code. No: Task 3 and the sentences that rest on it are taken out, and a user who has the pinned copy may find it no longer loads after the next install.
Risks: Both blocking findings are completion checks that a correct build cannot meet as written; each is repaired by a small change of text. Nobody ran a test or the installer; every prediction here comes from reading the code. The reason for Task 3 (Claude Code does not load a plugin its catalog no longer lists) comes from documentation and was not checked on a machine. Which model each reviewer really ran on is not known, so the two reviews are not claimed to be independent.

## Verdict

FAIL (merged verdict, adversarial merge, 11 of 12 debated points with the same answer from both sides and the same two blocking findings; judge: the orchestrating session). Tier 2 ran because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source numbers its deliverables 1 to 5 and has no requirement ids), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 11 (`coverage_pct_union` 0.9167). The one unmatched row, INF-001 (the risk line: the installer must not delete a plugin a user may want; the browser pin stays), was read by hand in the first-pass card (`reflection-card.yaml`): the plan carries it in its Constraints (plan lines 20 and 22) and in Task 3.
- Reviewer 2 pointed out that this table has no row for the source's last section (this part must not run in parallel with another part). That is true of this review's record; it is an order to whoever schedules the work, and no text of the plan changes, so the debate raised no finding on the plan.
- All five deliverables and all five acceptance checks of the source have a task. B1 and B2 are completion checks that cannot pass as written.
- Task 3 is not one of the five deliverables. The plan derives it from the source's risk line and second acceptance check and marks it as an open point for the coordinator (plan line 21). M1, M2 and M5 apply only if Task 3 stays.
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (B1, B2, M1 to M6, N1 to N4). Panel artifacts: `panel/`. Reviewers: sonnet alias (analyzer), haiku alias (qa); see Grounding notes.

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## What each finding calls for

Line numbers below are those of the reviewed plan. Text between `>>>` and `<<<` is the exact text for the plan. Blocking finding ids: B1, B2.

{fixes('B')}

Medium finding ids: M1 to M6.

{fixes('M')}

Notes (not repaired by the review route):

{fixes('N')}

## Follow-up outside this plan

- A later release that wants to retire a plugin it once shipped pinned needs removal code (M5).
- A copy of the plugin that is switched on only in a project's settings is not protected by Task 3 (a limit stated in M5).
- These go on the follow-up list for the coordinator; no GitHub issue is created.

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

{NOTES}

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Repair the two blocking findings on a copy of the plan and review the repaired plan again

- **File:** {PLAN}
- **Change:** Surgical route of the workflow skill: the changes listed for B1 and B2 under "What each finding calls for", on a copy that replaces this package; afterwards one separate pass for M1 to M6 and one final review.
- **Verifier:** The re-review reports B1 and B2 resolved and no new blocking finding, and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; findings B1, B2, M1 to M6)
- **Priority:** P0

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
