"""Write REPORT.md.draft for this review run from the merged verdict of the debate and the coverage table.

Usage: build_report.py <citations_revalidated> <citations_dropped>
Claims, citations and fix texts are read from adversarial/adversarial/merged-verdict.yaml, so the report
and the merged verdict cannot disagree. Only the plain-words text per finding (TEXT) is written here.
"""

import json
import sys
from pathlib import Path

import yaml

OUT = Path(__file__).resolve().parent.parent
ID = "TASK-WF-plan07SmallGuard-20261226-052357"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"
TEST_ID = "tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback"

V = yaml.safe_load((OUT / "adversarial" / "adversarial" / "merged-verdict.yaml").read_text(encoding="utf-8"))

# id -> (category, refs, title, plain-words text)
TEXT = {
    "B1": ("safety", ["C-0525"],
           "Blocking (Safety): with `.claude` itself a link, the planned scaffold check still lets a write into the real folder through.",
           "Affected action: `superclaude init-lite --scaffold`. The planned helper compares each step of the way only with the spelled path `<project>/.claude`. When `.claude` is itself a link to another folder, `refs` in the scaffold folder links straight into that folder, and the `README.md` there is a link that leads out again, the old check (which follows every link to its end) and the new helper both allow the write, and the command replaces that `README.md` entry inside the real `.claude` folder (when the link points at nothing, as in the test case, or with `--force`; a link to an existing file is skipped without `--force`). The plan's stated limit covers a link inside `.claude/`, not `.claude` itself. Also, none of the planned cases fails for a build that drops the old check; a sixth case pins it. Source: reviewer-1 F1; the fault-finder's INV-005 and INV-006 are in the repair."),
    "B2": ("unpassable-check", [],
           "Blocking (Decision): the by-hand acceptance line of Task 2 cannot be met as written.",
           "Task 2 requires the same file listings of the seeded home before and after the by-hand run. Its command starts a second `uv run` under that seeded home. `uv` then creates its cache folder there (on this machine the cache folder follows the home folder and no override is set), so the listings differ for a correct build. Nobody ran it. Source: reviewer-1 F2."),
    "B3": ("safety", ["INF-019"],
           "Blocking (Safety): the dependents run of Task 4, and the full test run, start real outside programs.",
           "Affected action: the test command of Task 4's dependents criterion and the full test run. One existing test in `tests/cli/test_install_failures.py` runs the real installer and replaces only its codegraph step. The installer's user-setup part then runs: its browser step starts `npx` to download a browser (on this machine `npx` is installed and Google Chrome is not), and its Orca step can start `orca`. The source forbids tests that use the network. The temporary home does not stop this, and as written the plan does not put the full run under a temporary home at all. Nobody observed a download; the path is reachable by reading the code. Source: reviewer-2 F1; the fault-finder's INV-001 (HIGH), INV-002, INV-003 and INV-009 are in the repair."),
    "M1": ("missing-requirement", ["C-1239"],
           "Medium: no test checks the advice words of the new note.",
           "Task 4 requires the note of the core installer, with its advice to run with `--force` or `superclaude update` and the name of the backup file. The planned tests read only the words `differ from this version`, the count and the names. A build that prints the count and the names without the advice passes every test. Reviewer 1 graded this blocking; both sides of the debate and the blind calibrator settled on Medium, because the plan requires the words and only their test is missing. Source: reviewer-1 F3; the fault-finder's INV-008 is in the repair."),
    "M2": ("contradiction", ["C-0525"],
           "Medium: the Goal, the Constraints and the changelog bullet claim more than the check covers.",
           "They say the command refuses when the way to a scaffold file passes through `.claude/`. The helper walks only the folder of each scaffold file. A scaffold file that is itself a link through `.claude/` to a place outside is not refused. Nothing is written into `.claude/` in that case, because the write replaces the link itself; only the claim is too wide, and the Constraints sentence is copied into the pull request. The two advocates split on the grade and the repair; the judge settled Medium and a narrower sentence, and both accepted it in Round 3. Source: reviewer-1 F4; the fault-finder's INV-004 is in the repair."),
    "M3": ("other", ["C-0526"],
           "Medium: after the pinned version is set back, the cleanup can delete the newer codegraph folder in the same run.",
           "`fresh` is the mark in the installer's record that keeps the previous codegraph version for one more run. When the pinned version is set back to an older folder the record lists, the reuse path leaves the mark as it is, so the cleanup of the same run can delete the newer folder; the download path would keep it one more run. The source prescribes this rule, and the reviewer's own repair breaks the plan's reuse test, so both sides settled on recording the limit without a code change. The window is narrow. Source: reviewer-1 F5."),
    "N1": ("other", [],
           "Note: a sentence about link loops proposed in the debate was too broad; it is not added to the plan.",
           "The helper receives the folder of a scaffold file, so it never sees a loop at `SKILL.md` or `README.md` itself. In Round 3 both advocates accepted a narrower sentence for the place after the plan's own line on link loops; the judge left it out, because a Note is not repaired and that line already states the known behaviour. No change. Source: the fault-finder's INV-007."),
}
GRADE = {"B1": "Blocking (Safety): ", "B2": "Blocking (Decision): ", "B3": "Blocking (Safety): ",
         "M1": "Medium: ", "M2": "Medium: ", "M3": "Medium: ", "N1": "Note: "}


def role(path):
    return "plan" if path == PLAN else "spec" if path == SRC else "code"


F = []
for m in V["merged_findings"]:
    cat, refs, title, text = TEXT[m["id"]]
    cites = [{"role": role(c["path"]), "path": c["path"], "line_start": c["line_start"], "line_end": c["line_end"]}
             for c in m["citations"]]
    F.append(dict(id=m["id"], severity="MINOR" if m["id"].startswith("N") else "MAJOR", blocking=m["blocking"],
                  category=cat, refs=refs, title=title, text=text, claim=GRADE[m["id"]] + m["claim"], cites=cites,
                  fix=m["disposition"]["recommended_fix"]))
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
revalidated, dropped = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (0, 0)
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
status: success   # the debate converged (13 of 13 points; the one HIGH item of the fault-finder was settled in a third round) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.85   # blind calibration of the Tier 1 card; per-finding scores of the two reviewer cards are in panel/cards
citations_total: {total}
citations_revalidated: {revalidated}
citations_dropped: {dropped}
citations_inferred: 0
citation_budget_policy: full_reread   # every citation was re-read although the total is above 20
coverage_degraded: parsed-sparse
```

Plan: `{PLAN}`
Source: `{SRC}`

## In plain words

Background: This is the review of the rebuilt work plan for issue 1766, part 07, before any code is written. The first plan failed its review and was written again; this is the first review of the new plan. The plan covers three small installer changes: `superclaude init-lite --scaffold` refuses to write into the project's `.claude/` folder through a link; the codegraph install step reuses a copy it already installed instead of downloading it again; and a plain install names the kept agents and templates that differ from the shipped files. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings. The workflow repairs those three on a copy of the plan and has the repaired plan reviewed again, without asking anyone; the three Medium findings are repaired afterwards in one separate pass.
Risks: Two blocking findings are safety gaps. One: when a project's `.claude` is itself a link, a link in the scaffold folder points straight into the real folder and the file entry there is a link that leads out again, the planned check still lets the command replace that entry inside the real folder. Two: a test command the plan tells the builder to run can start real outside programs, among them a browser download. The third blocking finding is an acceptance line that a correct build cannot meet. The repair of the second gap leaves one existing test out of every local test run, the full run included; a full run with that test left out has not been tried (full runs under a temporary home were done for parts 03 and 06 of issue 1766). Nobody has run a test, the installer or the planned link-following helper; every prediction here comes from reading the code.

## Verdict

FAIL (merged verdict, adversarial merge, 13 of 13 debated points resolved, 12 of them by agreement of both sides; judge: the orchestrating session). Tier 2 ran because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} note.

## Coverage

- Parsed requirements: none (the source's labels, audit statements such as C-0525 and the finding ids of the first review such as B1, do not match the requirement-id pattern), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 33 (`coverage_pct_union` 0.6875). The first-pass card read the 15 unmatched rows by hand (`reflection-card.yaml`, `unmapped_reading`) and found the behaviour each one names in Tasks 1 to 5 or in the plan's Constraints section. Reviewer 2 pointed out that this record leaves out some clauses of the source; the plan carries them, so the debate raised no finding on it.
- The source's tests and both acceptance checks each have a task. B1 is a gap in the planned check itself, B2 an acceptance line that cannot pass, B3 a test command that breaks the source's safety rule.
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (B1 to B3, M1 to M3, N1). Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## What each finding calls for

Line numbers below are those of the reviewed plan. Blocking finding ids: B1 to B3.

{fixes('B')}

Medium finding ids: M1 to M3.

{fixes('M')}

## Follow-up outside this plan

- The existing test `{TEST_ID}` can start real outside programs (`npx`, `orca`, when they are installed; no start was observed, and the test is skipped for the root user), and the full runs of the earlier parts of issue 1766 included it. It should replace the user-setup step, as other installer tests do. The rest of the test suite was not searched for other such tests. Not a finding on the plan; it goes on the follow-up list for the coordinator.
- The temporary file that `init-lite` writes before it replaces a target (`src/superclaude/cli/init_lite.py:230-232`) is not checked for a planted link. Named by the fault-finder as outside this plan; follow-up list.

## Inferred requirements (Pass 2)

{inferred}

## Grounding notes

{NOTES}

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / {total}` = 0.00

## Recommendations

### Recommendation R-001: Repair the three blocking findings on a copy of the plan and review the repaired plan again

- **File:** {PLAN}
- **Change:** Surgical route of the workflow skill: the changes listed for B1, B2 and B3 under "What each finding calls for", on a copy that replaces this package; afterwards one separate pass for M1 to M3 and one final review.
- **Verifier:** The re-review reports B1, B2 and B3 resolved and no new blocking finding, and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; findings B1 to B3, M1 to M3)
- **Priority:** P0

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
