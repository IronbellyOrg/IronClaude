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
ID = "TASK-WF-part05Source-20261226-102847"
PKG = ".dev/tasks/to-do/" + ID
PLAN = PKG + "/" + ID + ".md"
SRC = PKG + "/source.md"

V = yaml.safe_load((OUT / "adversarial" / "adversarial" / "merged-verdict.yaml").read_text(encoding="utf-8"))

# id -> (category, refs, title, plain-words text)
TEXT = {
    "B1": ("unpassable-check", [],
           "Blocking (Decision): a completion check of Task 5 can never pass.",
           "Task 5 must add a test that checks that the old function that asks for a key (`prompt_for_api_key`) is gone, so the test file holds that name. The same task's completion check searches the product code and the tests for that name and requires the search to print nothing. A correct build cannot meet both. Both reviewers found this. Source: reviewer-1 F1, reviewer-2 F1."),
    "B2": ("unpassable-check", [],
           "Blocking (Decision): the proof of Task 1 can pass on files left by its own first run.",
           "The proof starts two stand-in servers twice: once with the test variable set and once with it unset. Each server writes a file named after itself, and nothing deletes those files between the two runs. The rule for success needs the second server to have started in the second run; the file of the first run satisfies it even when the server never started. The result of the proof decides whether the key change (Task 5) is built at all. Source: reviewer-1 F2."),
    "B3": ("unpassable-check", [],
           "Blocking (Decision): the proof can say \"succeeded\" although the installer would then store the key itself.",
           "The proof registers its stand-in servers before the test variable is set. The installer of Task 5 registers a server only while the variable is set. If the real Claude Code program fills in a variable at the moment a server is added, and also fills in references when it starts a server, the proof would not see it: it notes the stored text but its rule for success does not use it. The installer would then write the key into the settings file, while the source requires the text `NAME=${NAME}` and never the value. Nobody knows how the real program behaves here; that is what the proof is for. Neither reviewer found this; the debate's fault-finder did (INV-001), and both sides accepted it as blocking in Round 3."),
    "M1": ("missing-requirement", [],
           "Medium: the message \"the stored key was replaced\" has no test, no stated read order, and can be false.",
           "After replacing an older registration the installer is to say that the stored key was replaced by a reference. The source limits that message to an older entry that held a typed key. The plan prints it for any replaced entry unless the user's old entry already held the reference, so also for one that never held a key or one in project or local settings that the installer cannot read. The plan does not say that the old entry is read before it is removed, and no planned test checks the message. Reviewer 1 graded the missing test blocking; both sides settled on Medium, because the plan states the message and only the check and the order are missing. Source: reviewer-1 F3 and F4; the fault-finder's INV-002, INV-003 and INV-009 are in the repair."),
    "M2": ("other", [],
           "Medium: the proof covers a server in the user's settings only, and nothing says so.",
           "The source chose the user's settings for the proof on purpose. Task 5 sends the reference for every settings location (`--scope`). If Claude Code does not fill in the reference for a local or project registration, that server gets no working key while the installer reports success. The repair is one sentence in the pull request text, not a wider proof. Source: reviewer-1 F5."),
    "M3": ("other", ["INF-047"],
           "Medium: the folder-wide test run the source requires has no task that records its result.",
           "The source's first acceptance check is one test run over the whole `tests/cli` folder, selected by name. This session's launch guard refuses any command that names one test file of that folder, and the plan does not use the folder form to get around that refusal, so it sends the command to the coordinator. No task requires the returned result or says where it is saved; the plan's own passing record covers six named files. Source: reviewer-2 F2 and the first-pass card F2; the fault-finder's INV-008 is in the repair."),
    "M4": ("contradiction", [],
           "Medium: two dry-run checks pass on today's code, against the plan's count of failing tests.",
           "A dry run only prints what would be done. The planned dry-run test for a fresh install checks only that the output names the variable, which today's code already does, so it never checks the new \"is not set\" text. The dry-run cases of the key-leak test also pass today. The plan's criterion says seven of eight tests fail before the fix, which holds only when each test is one function. Source: the first-pass card F1, refined in the debate."),
    "M5": ("other", [],
           "Medium: how Claude Code stores a gateway registration is a guess that no step checks.",
           "Task 2 accepts the answer \"already exists\" only when the stored entry has a `type` of `sse` and the gateway's `url`, and looks for that answer on the error output. No real entry was read, and the planned tests write the same guess, so they cannot show it wrong. A wrong guess would report a correctly registered gateway as failed on a rerun; it fails loudly and loses nothing. The repair lets the proof step also record one real entry and both outputs of a second add. Source: the first-pass card F3; the fault-finder's INV-004 and INV-005 are in the repair."),
    "M6": ("other", ["INF-069"],
           "Medium: the Tavily test file gets no temporary home of its own.",
           "After the key change, two or three existing tests of `tests/cli/test_install_mcp_tavily.py` read the user's settings file. The source requires a temporary home in every test. The plan's command prefix gives one for runs on this machine only; a plain run by another contributor would read their own file (nothing is changed or printed). Source: the debate, Rounds 1 and 2."),
    "M7": ("missing-requirement", [],
           "Medium: no test sets the key variable to an empty value.",
           "The plan and the source say a server that needs a key is ready only when its variable is set and not empty. No planned test uses an empty value, so a build that only checks that the name exists would pass, and would remove a working registration and register a reference to nothing. Source: the fault-finder's INV-006."),
    "M8": ("other", [],
           "Medium: a key typed by hand into an older registration's command can be printed, as today; the plan does not name this limit.",
           "When the installer replaces an older registration it prints the old command with its arguments, and for a web-address server its headers. A key that someone typed there by hand reaches the screen. This is today's behaviour. Both sides of the debate read it as outside the source: the source's deliverable covers keys the installer itself puts into commands, and they read its rule against key values in any log line as a rule for this work's own commands and records. That is a reading, not a statement of the source. The plan gets one sentence that names it as a follow-up; no code changes. Source: the fault-finder's INV-007."),
    "N1": ("other", [],
           "Note: \"without a shell\" is said for every system, but Windows keeps `cmd /c`.",
           "Wording in the Goal and the changelog text. Source: the debate."),
    "N2": ("other", [],
           "Note: \"15 call sites\" becomes 14 once Task 3 is done.",
           "No acceptance check uses the number. Source: the debate."),
    "N3": ("other", [],
           "Note: Task 6 can leave `import pytest` unused.",
           "It names only the import of `os`. When the fixture of M6 is not built, the lint check would flag the unused import. A Note is not repaired by the review route, so this stays open for the executor. Source: the debate, Round 2."),
    "N4": ("other", [],
           "Note: a comment inside a branch of the installer still describes the old name search after Task 3.",
           "Both lookups are then the same exact lookup, so the branch for a similar name without an exact registration runs only when the second lookup fails or times out after the first one succeeded. The branch stays. Its own comment still speaks of a substring match; the task body names only the comment above the check for rewriting, and the task's criterion covers the left-over one. Source: the first-pass card F4."),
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
status: success   # the debate converged (13 of 13 points; the two HIGH items of the fault-finder were settled in a third round) and the evidence validator ran; the verdict on the plan is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.30   # blind calibration of the Tier 1 card (capped because nothing was run); per-finding scores of the two reviewer cards are in panel/cards
citations_total: {total}
citations_revalidated: {revalidated}
citations_dropped: {dropped}
citations_inferred: 0
citation_budget_policy: full_reread   # the evidence validator re-read all 45 finding citations and all 85 inferred rows: 2 citation ranges corrected, 0 dropped
coverage_degraded: parsed-sparse
```

Plan: `{PLAN}`
Source: `{SRC}`

## In plain words

Background: This is the first review of the work plan for issue 1766, part 05, before any code is written. The plan changes how the installer sets up MCP servers (helper programs that Claude Code starts): the gateway step reports success only when the gateway is healthy and registered; a server shows as installed only when a server of exactly that name is registered; outside programs are started without a shell; and, only if a proof step shows that Claude Code fills in a `${{NAME}}` reference, a server that needs a key is registered with that reference and never with the key. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings. The workflow repairs those three on a copy of the plan and has the repaired plan reviewed again, without asking anyone; the eight Medium findings are repaired afterwards in one separate pass.
Risks: Two blocking findings concern the proof step, whose result decides whether the key change is built: it can pass on files left by its own first run, and it can say "succeeded" although the installer would then write the key itself into the settings file. The third is a completion check that a correct build cannot meet. Nobody has run a test, the installer or the real Claude Code program; every prediction here comes from reading the code. How the real Claude Code program stores and fills in registrations is unknown until the proof runs, and the proof runs on this machine only with the coordinator's word.

## Verdict

FAIL (merged verdict, adversarial merge, 13 of 13 debated points and 9 of 9 fault-finder items settled with the same grade from both sides; judge: the orchestrating session). Tier 2 ran because the source has no requirement ids the parser recognises (0 parsed, {rows} inferred), which forbids a Tier 1 stop. {counts['B']} blocking findings, {counts['M']} medium findings, {counts['N']} notes.

## Coverage

- Parsed requirements: none (the source's labels, audit statements such as C-0437, do not match the requirement-id pattern), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: {rows}; the text matcher mapped 66 (`coverage_pct_union` 0.7765). The first-pass card read the 19 unmatched rows by hand (`reflection-card.yaml`, `unmapped_reading`) and found each one in a task or in the plan's Constraints section. The card took row INF-080 for the folder-wide acceptance run; that is wrong: INF-080 is the rule on the order of this work and deliverable 4, which the plan's Constraints carry. The folder-wide run is row INF-047, which the matcher mapped to Task 5 although no task owns its result (M3). Reviewer 2 pointed out that this record leaves out two clauses of the source; the plan carries both, so the debate raised no finding on it.
- All 18 tests the source lists have a task. B1 is a completion check that cannot pass; B2 and B3 are holes in the proof step.
- Machine-readable merged findings of the debate: `adversarial/merged-verdict.yaml` (B1 to B3, M1 to M8, N1 to N4). Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

{bullets('B', True)}

### Medium (warning)

{bullets('M', True)}

### Notes

{bullets('N', False)}

## What each finding calls for

Line numbers below are those of the reviewed plan. Text between `>>>` and `<<<` is the exact text for the plan. Blocking finding ids: B1 to B3.

{fixes('B')}

Medium finding ids: M1 to M8.

{fixes('M')}

Notes (not repaired by the review route):

{fixes('N')}

## Follow-up outside this plan

- The re-register line of the installer prints an older registration's command, arguments or headers, so a key typed there by hand is printed (M8 names it in the plan; a code change is a follow-up).
- An older registration in local or project settings that holds a typed key gets only the conditional sentence of M1, because the installer cannot read those entries.
- `tests/recommend/test_plugin_eval.py` reaches the installed-server check without a fake and so starts the real `claude` program when it is installed, today and after this work.
- The follow-up from part 07 (one shared refusal function for the two writes of `init-lite`) does not fit this part's files; the plan says so in its Constraints.
- These go on the follow-up list for the coordinator; no GitHub issue is created.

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
- **Change:** Surgical route of the workflow skill: the changes listed for B1, B2 and B3 under "What each finding calls for", on a copy that replaces this package; afterwards one separate pass for M1 to M8 and one final review.
- **Verifier:** The re-review reports B1, B2 and B3 resolved and no new blocking finding, and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; findings B1 to B3, M1 to M8)
- **Priority:** P0

## Findings block

```findings-v2
{block}
```
"""
(OUT / "REPORT.md.draft").write_text(report, encoding="utf-8")
print("citations_total", total, "rows", rows, counts)
