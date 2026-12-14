"""Build the merged findings-v2 block; every quote is asserted to occur verbatim in its cited line range."""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
PK = ".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027"
PL = f"{PK}/TASK-WF-designSpecRegen1-20261213-071027.md"
SP = f"{PK}/source.md"
RF = "src/superclaude/skills/sc-workflow-protocol/refs/remediation.md"
RM = "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
TF = "tests/skills/test_workflow_remediation.py"
MR = ".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md"
FL = "docs/user-guide/flags.md"
AG = "src/superclaude/agents/workflow-reviser.md"
PR = "src/superclaude/output-styles/pragmatic.md"


def c(role, path, a, b, quote=None):
    d = {"role": role, "path": path, "line_start": a, "line_end": b}
    if quote:
        d["quote"] = quote
    return d


F = []


def add(fid, sev, blocking, cat, claim, refs, cits):
    assert len(claim) <= 300, (fid, len(claim))
    F.append({"id": fid, "severity": sev, "blocking": blocking, "category": cat, "lens": "reflect-pre",
              "claim": claim, "refs": refs, "citations": cits})


add("F1", "MAJOR", True, "unpassable-check",
    "Task 6 acceptance says task 2's package-validation, chain-count and old-package tests pass, but those are CLI tests wired by --package only in task 8, and task 7 says the CLI route tests stay red until then.",
    ["REQ-1319002", "REQ-1319008"],
    [c("plan", PL, 109, 109, "The package-validation and chain-count tests of task 2 pass"),
     c("plan", PL, 110, 110, "counts 0 and reads as not first"),
     c("plan", PL, 55, 55, "`test_cli_route_validates_the_package`"),
     c("plan", PL, 119, 119, "so the CLI route tests stay red until then"),
     c("plan", PL, 132, 132, "`_cmd_route` validates the package (task 6)")])
add("F2", "MAJOR", True, "unpassable-check",
    "Task 19 acceptance requires dispositions recorded in ./artifacts/pr-notes.md, a file task 21 writes; task 19 depends only on task 16, so the bullet cannot pass where stated and breaks the plan's own no-forward-result rule.",
    ["REQ-1319010"],
    [c("plan", PL, 287, 287, "has a recorded disposition in `./artifacts/pr-notes.md` (task 21)"),
     c("plan", PL, 280, 280, "Depends on: Task 16"),
     c("plan", PL, 310, 310, "Write `./artifacts/pr-notes.md` with plain bullets"),
     c("plan", PL, 24, 24, "no acceptance bullet may name a result that an earlier task cannot reach")])
add("F3", "MAJOR", True, "unpassable-check",
    "Task 8 acceptance runs pytest -k \"test_route or cli or reader or package\", which selects the pin test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed; task 4 rewrites that pin to task 12's text, so it is red until task 12.",
    ["REQ-1319002", "REQ-1319008"],
    [c("plan", PL, 137, 137, "-k \"test_route or cli or reader or package\""),
     c("spec", TF, 1158, 1158, "def test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed"),
     c("plan", PL, 79, 79, "the pin of the old counter and link-flag sentences at lines 1158-1169"),
     c("plan", PL, 185, 185, "Depends on: Task 11")])
add("F4", "MAJOR", False, "contradiction",
    "Task 12 names only a clause of REF line 83, so its last sentence (flags repeated unchanged) stays false, and merged-requirements.md:302 says line 83 is unchanged; lines 90 and 91 are reached only through the 'MR section 6' pointer, are not listed, and no pin reads them.",
    ["REQ-1319006"],
    [c("spec", RF, 83, 83, "so the counter is on the new package when `route` reads it"),
     c("spec", RF, 90, 90, "(on the regenerate route repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in this call)"),
     c("spec", RF, 91, 91, "(on the regenerate route this same call also repeats"),
     c("plan", PL, 187, 187, "the sentence at line 88 that the final verdict call"),
     c("spec", MR, 302, 302, "`:83` unchanged (pinned at `test_workflow_remediation.py:1162-1166`)"),
     c("spec", SP, 253, 253, "keep sentences the new rule makes false")])
add("F5", "MAJOR", False, "other",
    "Task 21 has no dependency on task 18 (nor any chain reaching it), yet its acceptance runs tests/skills/test_worker_contract.py, which needs the O8 edit of task 18.",
    ["REQ-1319002"],
    [c("plan", PL, 308, 308, "Depends on: Task 8, Task 9"),
     c("plan", PL, 267, 267, "Depends on: Task 4"),
     c("plan", PL, 313, 313, "tests/skills/test_worker_contract.py")])
add("F6", "MAJOR", False, "other",
    "Task 3 leaves its medium-ids refusal, failure-injection and id-order tests unnamed, and task 2 does not say how its lineage fixtures are built; a name holding cli or package, or a fixture needing task 9's place --route medium, would be red inside task 8's -k run.",
    ["REQ-1319003"],
    [c("plan", PL, 68, 68, "Add failure-injection tests with temporary checkouts"),
     c("plan", PL, 137, 137, "-k \"test_route or cli or reader or package\""),
     c("plan", PL, 55, 55, "`test_cli_route_derives_the_cycle_count`")])
# F7 (task 7 never asks for R<n> row comments) was DROPPED by the evidence validator: source section 4.1,
# which P:119 tells the executor to apply, carries the # R1 to # R9 comments (source.md:58-72).
add("F8", "MAJOR", False, "other",
    "A block-less first-review report that place copied to artifacts/prior-findings.md has no return-contract.yaml beside it, so medium-ids counts it unreadable and a clean quick-depth plan routes medium after a surgical cycle; the package contract holds finding_counts but the rule does not use it.",
    ["REQ-1319003", "REQ-1319007"],
    [c("plan", PL, 158, 158, "takes its Medium count from `finding_counts.medium` of the `return-contract.yaml` next to the report"),
     c("spec", SP, 243, 243, "counts its Medium findings from the `finding_counts.medium` of the `return-contract.yaml` that sits next to the report"),
     c("spec", RM, 748, 748, "prior-findings.md")])
add("F9", "MAJOR", False, "other",
    "The chain walk of task 6 follows the supersedes value from contract text into archive/ and to-do/, but the strict reader of task 5 covers only regenerations, medium_pass and remediation_route; a hand-edited supersedes (path parts, empty, repeated) is unchecked on read and untested.",
    ["REQ-1319002"],
    [c("plan", PL, 106, 106, "follows `supersedes` (each ancestor looked up in the sibling `archive/` and then `to-do/`"),
     c("plan", PL, 94, 94, "applies a fixed value rule per key"),
     c("spec", RM, 656, 664, "tasks_dir = pkg.resolve().parent.parent")])
add("F10", "MAJOR", False, "other",
    "docs/user-guide/flags.md:93 states the old rule ('Only blocking findings are repaired, in at most 2 fix cycles') and is in no task, no disposition list and no pr-notes item; it becomes false after the change and no acceptance bullet would catch it.",
    ["REQ-1319010"],
    [c("spec", FL, 93, 93, "Only blocking findings are repaired, in at most 2 fix cycles."),
     c("plan", PL, 287, 287, "has a recorded disposition in `./artifacts/pr-notes.md` (task 21)")])
add("F11", "MINOR", False, "other",
    "Task 11 does not list the REF line 67 output change to one line per id in the brief; REF keeps one line per blocking id, which stays true for the blocking pass and is reachable only through the MR 4.2 pointer.",
    ["REQ-1319003"],
    [c("spec", RF, 67, 67, "one line per blocking id"),
     c("spec", MR, 242, 242, "one line per id in the brief")])
add("F12", "MINOR", False, "other",
    "Task 3 acceptance cites 'the two recorded first-review reports named above' but the task body names one report path.",
    [],
    [c("plan", PL, 72, 72, "the two recorded first-review reports named above"),
     c("plan", PL, 68, 68, "for example the findings block at")])
add("F13", "MINOR", False, "other",
    "Task 21 diffs four test files against origin/integration with no merge base, so the check can show other authors' changes if origin/integration has moved on.",
    [],
    [c("plan", PL, 315, 315, "git diff --stat origin/integration")])
add("F14", "MINOR", False, "other",
    "The coverage inventory of this review has no row for source.md:243 (findings-v1 and findings-v2 fences, block-less rule) and drops the every-report-path half of :247; the plan covers both in tasks 3, 10, 11 and 15, so this limits the audit and is no plan defect.",
    ["REQ-1319003", "REQ-1319007"],
    [c("spec", SP, 243, 243, "accept the `findings-v1` and the `findings-v2` fence"),
     c("spec", SP, 247, 247, "the Medium brief names every report path that holds a listed id")])
add("F15", "MINOR", False, "other",
    "Tasks 2 and 5 call the counter tests of mark and place 'lines 637-700', which cuts the last test at line 699 (it ends at 707).",
    [],
    [c("plan", PL, 55, 55, "at lines 637-700"),
     c("spec", TF, 699, 707, "test_place_refuses_a_malformed_old_counter_before_writing_anything")])
add("F16", "MINOR", False, "other",
    "Task 15 edits lines 3, 15, 19, 30 and 35 of workflow-reviser.md but not line 14, which names only the surgical route as the delegating route although the agent now serves the Medium pass too; no test pins that line.",
    ["REQ-1319003"],
    [c("spec", AG, 14, 14, "Wave 4R (surgical route)"),
     c("plan", PL, 228, 228, "Line 15 Triggers names `pass_kind`")])
add("F17", "MINOR", False, "other",
    "S3 stays unchanged ('never run a fourth review') and is copied beside S2 in eleven files, while the design allows a fourth review (the final one); only the qualifier in the new S2 sentence avoids a literal conflict, which is a design choice and not a plan edit.",
    ["REQ-1319009"],
    [c("spec", PR, 320, 320, "never run a fourth review"),
     c("plan", PL, 243, 243, "then runs one final review outside the cap of 2 fix cycles")])
add("F18", "MINOR", False, "other",
    "Edge guards left open: task 6's archive scan says nothing about an unrelated archived contract that is a symlink or malformed (main catches only RemediateError and OSError), and the repo fixture skips on kernels without renameat2, so green runs can hide skipped place and chain tests.",
    ["REQ-1319002"],
    [c("plan", PL, 106, 106, "names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT`"),
     c("spec", RM, 1417, 1424, "RemediateError"),
     c("spec", TF, 216, 222, "pytest.skip(\"kernel lacks renameat2 RENAME_NOREPLACE\")")])

bad = 0
for f in F:
    for ci in f["citations"]:
        lines = (ROOT / ci["path"]).read_text().splitlines()[ci["line_start"] - 1:ci["line_end"]]
        q = ci.get("quote")
        if q and q not in "\n".join(lines):
            bad += 1
            print("QUOTE NOT FOUND", f["id"], ci["path"], ci["line_start"], ci["line_end"], repr(q[:80]))
        if q and len(q) < 12:
            print("SHORT QUOTE", f["id"], repr(q))
n_b = sum(1 for f in F if f["blocking"])
n_m = sum(1 for f in F if not f["blocking"] and f["severity"] == "MAJOR")
n_n = sum(1 for f in F if f["severity"] == "MINOR")
print("findings", len(F), "blocking", n_b, "medium", n_m, "note", n_n, "bad", bad)
text = "\n".join(json.dumps(f, ensure_ascii=False, separators=(",", ":")) for f in F)
(OUT / "artifacts" / "findings-lines.jsonl").write_text(text + "\n")
