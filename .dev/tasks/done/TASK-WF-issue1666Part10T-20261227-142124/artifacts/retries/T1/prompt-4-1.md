fffb06672fdaf97541d59a167c7e4bd4d2c0e3c8
Review one task for spec compliance.

Task brief: 
## Task 1: Write the script that builds the result file

New module `.dev/eval-workspaces/exp-cost-recording/expcost/result.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_result.py` (tests first, shown failing). Command: `python -m expcost.result <repo root> <private folder> <test summary file> <out file>`. A path saved in a freeze record under `.dev/tasks/to-do/` is read under `.dev/tasks/done/`. It exits non-zero and writes no file when: the verdict file is missing or does not list exactly the sessions of `walk.json`; a quoted line of `pass-rules.md` (a `>` block and its `path:line`) has no outcome in the script's table; a "not run" outcome has no reason; any hash of either freeze record differs, a listed file is missing, or a file under `copies/` is missing or extra; the test summary does not say the tests passed.

The result file holds, in this order: a plain-words opening; one outcome per part (recorder FAIL; each of the five savings "not run" with the reason from `.dev/issues/1666/issue-body.md:52`); one row per case (the 12 packages) with R, F and T per token kind, the shortfall in percent (M1: R, F and T are summed over the package's models, the percent is `(T - R) * 100 / T` of those sums to two decimals, and the verdict is per model, not from these sums) and the elapsed and working seconds, then lowest, middle and highest over the 12 for each of these; the per-model rows copied from the verdict file; every rejected package with its reason from `walk.json`; every package and session left out on purpose (`left_out_packages` and `left_out_ids` of `walk.json`, seven in the real study) with its reason from `TASK-WF-recorderWalk-20261227-103651.md:75` (the packages are all work of issue 1666, the sessions are its three exploration sessions), noting that `recorderWalk`, marked false, was never a candidate (B3); and every failing session with its reason from the verdict file; every quoted pass-rule line, the rule lines of `pass-rule.md`, the two owner answers at `pass-rules.md:115` and `:239` (plain text, not `>` blocks; marked "not run") (M2), and the issue's replaced 1% recorder line (`issue-body.md:48`, measured from the verdict's numbers as how far R is short of T, two ways, each with how many of the 12 are within 1%: per package summed over all models and kinds, saying that cached tokens dominate that sum, and per package the worst single model and token kind (B1)), each marked measured with its value, partly measured, applied, or "not run" with a reason (M4); the five acceptance criteria of the issue, each met, not met or not applicable with the reason (no cases, arms or scorer were written for the savings); the hash check; the limits in plain sentences, including the four named in the part, each marked as not applying where its saving was not run, plus (M3) the recorder rule's limits (`pass-rule.md:27-33` of the ruleCheck package), that 11 of the 12 packages are issue summaries and that 38 of the 41 "recent" rejections were never checked (`artifacts/walk.md:7,32` of the walk package); and what is kept out of git: the sha256 of `walk.json`, the number of copies, and the sha256 of the walk package's `freeze.md`, which lists every copy's hash; also (M6) the path and sha256 of each untracked file under `.dev/issues/1666/` that this record names, and of each log over 1000 lines under the two studies' `.dev/evidence/` folders (ignored by git), or that there is no such log.

Seconds are read with `record.rows` from the frozen copies and each package's `progress.md` in `.dev/tasks/done/`. A package's elapsed and working seconds are the sums of `wall_s` and `work_s` over its rows of kind `task`; the file says this is task time only, while the token counts cover the whole session (B2). The file says they were computed when it was built, were not frozen and decide nothing, and lists each `progress.md` hash.

Acceptance criteria:
- A test each, on made-up input, for: a missing verdict file, a session absent from the verdict, a quoted pass-rule line with no outcome, a "not run" with no reason, a changed frozen file, a missing and an extra copy, a failing test summary; each exits non-zero and leaves no output file.
- One test builds a complete made-up study and checks the recorder outcome, the five "not run" outcomes, the spread and both figures of the 1% line (B1), and that each left-out package and session is listed with its reason (B3); no message or command text of the made-up sessions appears in the output. With a round and a review present, its seconds equal the sums over the task rows alone (B2).
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- `uv run ruff check .dev/eval-workspaces/exp-cost-recording` passes (`./artifacts/t1-lint.md`) (M8).
- No existing module of `expcost` and no existing test changes.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:1
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- No file named in either freeze record is changed (`.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/freeze.md`, `.dev/tasks/done/TASK-WF-recorderWalk-20261227-103651/artifacts/freeze.md`), and nothing in either finished package is edited.
- Nothing is walked, frozen or scored again. `recorderrule.judge`, `verdict.freeze`, `verdict.score` and `eligibility.walk` are not run on the real packages.
- The private copies under `~/.local/share/exp-cost-recording/recorder-12/` are read, never changed. No session file, copy, message text or command text enters git.
- No paid model call. No full local test run; the hosted checks are the gate.
Start sha: fffb06672fdaf97541d59a167c7e4bd4d2c0e3c8
Diff against the start snapshot: 

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/expcost/result.py
"""Build the result file of issue 1666 from the two frozen studies (part 10).

`python -m expcost.result <repo root> <private folder> <test summary file> <out file>`

It reads; it walks, freezes and scores nothing. Any difference from a freeze, a rule line without an outcome or a
missing input stops it before the result file is written. The file holds names, ids, model names, counts, seconds,
hashes and reason words, and lines copied from the plan and rule files.
"""

import json
import re
import statistics
import sys
from pathlib import Path

from expcost import record, sessions
from expcost.eligibility import sha256
from expcost.verdict import FENCE

WALK = "TASK-WF-recorderWalk-20261227-103651"
RULE = "TASK-WF-ruleCheck-20261227-080425"
ISSUE = ".dev/issues/1666"
KINDS = ("new input", "cached read", "cache write", "output")

CUT = "the recorder missed its rule, so the savings were not tested (issue-body.md:52)"
SAVINGS = (
    "Saving 1, the short state file",
    "Saving 2, the model by step",
    "Saving 3, the short page",
    "Saving 4, cheap checks first",
    "Saving 5, the shared test limit",
)

# One outcome for every quoted line of pass-rules.md: a line with no entry here stops the build.
OUTCOMES = {
    "issue-body.md:41": ("partly measured", "the 12 finished packages were measured; no stage 2 pair was run"),
    "issue-body.md:42": ("not run", CUT),
    "issue-body.md:43": ("partly measured", "tokens, time and the recorder's difference were measured; hidden checks "
                                            "and questions belong to the savings, which were not run"),
    "issue-body.md:44": ("applied", "the recorder rule, its code and its inputs were hashed before the one score (see "
                                    "the hash check); no saving had cases, arms or a scorer"),
    "issue-body.md:49": ("not run", CUT),
    "issue-body.md:50": ("not run", CUT),
    "issue-body.md:52": ("applied", "the recorder missed its rule, the savings were not tested, the findings are kept"),
    **{
        f"parts/{part}.md:{line}": ("not run", CUT)
        for part, lines in (
            ("03-paired-runner", (14, 15, 16, 18)),
            ("05-cut1-state-file", (5, 7, 14, 15, 18, 22, 26, 27, 28, 29, 35)),
            ("06-cut2-model-by-step", (5, 7, 13, 15, 18, 22, 26, 30, 31, 32, 33)),
            ("07-cut3-short-page", (5, 7, 9, 13, 15, 18, 22, 26, 27, 28, 29)),
            ("08-cut4-cheap-checks", (5, 7, 13, 14, 15, 18, 22, 26, 27, 28, 29)),
            ("09-cut5-test-limit", (5, 7, 13, 14, 15, 20, 24, 28, 29, 30, 31, 32)),
        )
        for line in lines
    },
}

CRITERIA = (
    ("not met", "the recorder rule, code and inputs were hashed before the score and still match; no plan, cases, "
                "arms or scorer were written for the savings"),
    ("met", "for the recorder, the only part run: every case, its tokens and time, the spread and every left-out run "
            "with its reason; no arm was run"),
    ("met", "the recorder is FAIL, each saving is not run, and nothing in the live workflow changed"),
    ("not met", "every line is listed below, but the savings' lines were not measured because nothing was run"),
    ("met", "the saved test summary says the tests passed"),
)

NAMED_LIMITS = (
    "Small tasks may misstate savings on long work. Does not apply: no saving was run.",
    "24 pairs come from only 8 tasks. Does not apply: no pair was run.",
    "The cheap-check shares come from two different places. Does not apply: saving 4 was not run.",
    "What side A of the shared test limit was. Does not apply: saving 5 was not run.",
)


class Refused(Exception):
    """The result file is not written."""


def _under_done(path):
    return path.replace(".dev/tasks/to-do/", ".dev/tasks/done/")


def _read(path, what):
    try:
        return path.read_text()
    except OSError:
        raise Refused(f"the {what} file is missing: {path.name}") from None


def _verdict(text):
    """(session key to result, session key to {model: {F, R, T}}, session key to reasons, table lines)."""
    results, models, table = {}, {}, []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 9 and cells[4] in ("F", "R", "T", "-"):
            key = (cells[0], cells[1])
            results[key] = cells[2]
            table.append(line)
            if cells[4] != "-":
                models.setdefault(key, {}).setdefault(cells[3], {})[cells[4]] = [int(value) for value in cells[5:9]]
    reasons = {}
    for package, session, reason in re.findall(r"^- (TASK-\S+) (\S+): (.+)$", text, re.M):
        reasons.setdefault((package, session), []).append(reason)
    return results, models, reasons, table


def _check_hashes(root, private):
    """Both freeze records against the files now; returns the walk package's frozen mapping."""
    walk_record = root / ".dev/tasks/done" / WALK / "artifacts/freeze.md"
    frozen = json.loads(_read(walk_record, "walk freeze").split(f"{FENCE}json\n", 1)[1].rsplit(FENCE, 1)[0])
    rows = re.findall(r"^\| `([^`]+)` \| ([0-9a-f]{64}) \|$",
                      _read(root / ".dev/tasks/done" / RULE / "artifacts/freeze.md", "rule freeze"), re.M)
    if not rows:
        raise Refused("the rule freeze lists no file")
    named = [*((_under_done(name), digest) for name, digest in frozen["named"].items()),
             *((_under_done(name), digest) for name, digest in rows)]
    wrong = [name for name, digest in named if not (root / name).is_file() or sha256(root / name) != digest]
    if not (private / "walk.json").is_file() or sha256(private / "walk.json") != frozen["walk.json"]:
        wrong.append("walk.json")
    folder = private / "copies"
    copies = {str(path.relative_to(folder)): sha256(path) for path in folder.rglob("*") if path.is_file()}
    wrong += sorted(name for name in {*copies, *frozen["copies"]} if copies.get(name) != frozen["copies"].get(name))
    if wrong:
        raise Refused(f"differs from a freeze: {len(wrong)} files, first {wrong[0]}")
    return frozen, len({name for name, _ in named})  # the two records share some files


def _quoted(text):
    """(source key, quoted text) for every quote block of pass-rules.md."""
    found, held = [], []
    for line in text.splitlines():
        source = re.fullmatch(r"> \(`\.dev/issues/1666/(.+?)`\)", line)
        if source:
            found.append((source.group(1), " ".join(held)))
            held = []
        elif line.startswith(">"):
            held.append(line[1:].strip())
        elif held:
            raise Refused("a quote in pass-rules.md names no source")
    if held:
        raise Refused("a quote in pass-rules.md names no source")
    return found


def _outcome(key):
    if key not in OUTCOMES:
        raise Refused(f"no outcome for the quoted line {key}")
    mark, reason = OUTCOMES[key]
    if not reason:
        raise Refused(f"no reason for the outcome of {key}")
    return mark, reason


def seconds(rows):
    """(elapsed, working, incomplete) of one package: the sums over its task rows alone."""
    tasks = [row for row in rows if row["kind"] == "task"]
    return (sum(row["wall_s"] for row in tasks), sum(row["work_s"] for row in tasks),
            any(row.get("incomplete") for row in rows))


def _short(recorded, total):
    return (total - recorded) / total * 100 if total else 0.0


def _within_1(recorded, total):
    return (total - recorded) * 100 <= total


def _section(text, title):
    """The non-empty lines under one `## ` heading."""
    body = re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not body:
        raise Refused(f"pass-rule.md has no section {title}")
    return [line.strip() for line in body.group(1).splitlines() if line.strip()]


def _cell(text):
    return text.replace("|", "/")


def _recent_limit(count):
    line = f"- {count} packages were rejected as `recent`."
    if count < 3:
        return line
    return f"{line} Three of them were checked afterwards (walk.md:32); the other {count - 3} were never checked."


def _spread(values, digits):
    return " | ".join(f"{value:.{digits}f}" for value in (min(values), statistics.median(values), max(values)))


def build(root, private, test_summary):
    """The text of the result file; raises Refused and writes nothing."""
    root, private = Path(root), Path(private)
    if not re.search(r"^result: pass$", _read(Path(test_summary), "test summary"), re.M):
        raise Refused("the test summary does not say the tests passed")
    frozen, named_count = _check_hashes(root, private)
    artifacts = root / ".dev/tasks/done" / WALK / "artifacts"
    verdict_text = _read(artifacts / "verdict.md", "verdict")
    results, models, reasons, table = _verdict(verdict_text)
    walk = json.loads((private / "walk.json").read_text())
    accepted = walk["accepted"]
    listed = {(row["package"], session["id"]) for row in accepted for session in row["sessions"]}
    if set(results) != listed:
        raise Refused("the verdict does not list exactly the sessions of walk.json")
    failed = sorted(key for key, result in results.items() if result != "pass")
    recorder = "FAIL" if failed or "**Verdict: PASS**" not in verdict_text else "PASS"
    if recorder != "FAIL":
        raise Refused("the recorder did not fail: this result file is only for a failed recorder")

    tokens, times, records = {}, {}, {}
    for row in accepted:
        package = row["package"]
        sums = {name: [0, 0, 0, 0] for name in ("F", "R", "T")}
        for session in row["sessions"]:
            for figures in models.get((package, session["id"]), {}).values():
                for name, counts in figures.items():
                    sums[name] = [a + b for a, b in zip(sums[name], counts)]
        if not all((package, session["id"]) in models for session in row["sessions"]):
            raise Refused(f"the verdict has no token figures for a session of {package}")
        tokens[package] = sums
        folder = root / ".dev/tasks/done" / package
        paths = [private / "copies" / package / s["project"] / (s["id"] + ".jsonl") for s in row["sessions"]]
        try:
            times[package] = seconds(record.rows(folder, paths))
        except (OSError, ValueError, record.UnmatchedRecord, record.OpenTask, record.OverlappingTasks,
                sessions.UsageError, sessions.MissingHelper) as error:
            raise Refused(f"the times of {package} cannot be read: {type(error).__name__}") from None
        records[package] = sha256(folder / "progress.md")

    total_ok = sum(all(_within_1(sum(t["R"]), sum(t["T"])) for t in [tokens[row["package"]]]) for row in accepted)
    worst = {
        row["package"]: max(
            (_short(figures["R"][i], figures["T"][i])
             for s in row["sessions"] for figures in models.get((row["package"], s["id"]), {}).values()
             for i in range(4)), default=0.0)
        for row in accepted
    }
    worst_ok = sum(
        all(_within_1(figures["R"][i], figures["T"][i])
            for s in row["sessions"] for figures in models.get((row["package"], s["id"]), {}).values()
            for i in range(4))
        for row in accepted
    )
    cached = sum(t["T"][1] for t in tokens.values()) / max(1, sum(sum(t["T"]) for t in tokens.values())) * 100

    issue_lines = _read(root / ISSUE / "issue-body.md", "issue body").splitlines()
    one_percent = [n for n, line in enumerate(issue_lines, 1) if line.startswith("- Recorder:")]
    criteria = [line[6:] for line in issue_lines if line.startswith("- [ ] ")]
    if len(one_percent) != 1 or len(criteria) != len(CRITERIA):
        raise Refused("the issue body does not hold one recorder line and five criteria")
    rules_text = _read(artifacts / "pass-rules.md", "pass rules")
    quoted = [(key, text, *_outcome(key)) for key, text in _quoted(rules_text)]
    answers = re.findall(r'^Owner answer to that question, word for word: "(.+?)"', rules_text, re.M)
    rule_text = _read(root / ".dev/tasks/done" / RULE / "artifacts/pass-rule.md", "recorder rule")

    out = [
        "# Result of issue 1666: the recorder failed, so no saving was tested",
        "",
        "## In plain words",
        "",
        "Background: the recorder adds up a session's token counts from its saved files. It had to prove itself on 12 "
        "finished packages before any saving was measured with it.",
        "What each answer does: No answer needed.",
        f"Risks: the recorder is FAIL ({len(failed)} of {len(results)} sessions failed). The savings were not run, "
        "so nothing here says whether any of them saves anything.",
        "",
        "Built by `expcost/result.py` from the frozen studies. Token figures are those of the verdict file.",
        "",
        "## Outcome of every part",
        "",
        "| Part | Outcome | Reason |",
        "|---|---|---|",
        f"| Recorder | FAIL | {len(failed)} of {len(results)} sessions short of the client's total by more than 3%, "
        "judged per model and token kind |",
        *[f"| {saving} | not run | {CUT} |" for saving in SAVINGS],
        "",
        "## Every case: tokens",
        "",
        "F is the saved-reply sum, R the recorder's sum, T the client's total. Each figure is summed over the "
        "package's models; shortfall is (T-R)/T in percent, two decimals. The verdict is decided per model, so a "
        "small summed shortfall does not mean the case passed.",
        "",
        "| Package | Sessions | Token kind | R | F | T | Shortfall % |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in accepted:
        package, t = row["package"], tokens[row["package"]]
        ids = ", ".join(s["id"] for s in row["sessions"])
        out += [f"| {package} | {ids} | {kind} | {t['R'][i]} | {t['F'][i]} | {t['T'][i]} | "
                f"{_short(t['R'][i], t['T'][i]):.2f} |" for i, kind in enumerate(KINDS)]
    out += [
        "",
        "## Every case: time",
        "",
        "Elapsed and working seconds are summed over the package's task rows only (task time), while the token "
        "counts cover the whole session. They were computed when this file was built, were not frozen and decide "
        "nothing. `incomplete` means a separate model client was started, whose work is in no session file.",
        "",
        "| Package | Elapsed s | Working s | Incomplete | sha256 of progress.md |",
        "|---|---|---|---|---|",
        *[f"| {p} | {times[p][0]:.0f} | {times[p][1]:.0f} | {'yes' if times[p][2] else 'no'} | {records[p]} |"
          for p in times],
        "",
        f"## Spread over the {len(accepted)} cases",
        "",
        "| Figure | lowest | middle | highest |",
        "|---|---|---|---|",
    ]
    for i, kind in enumerate(KINDS):
        for name in ("R", "F", "T"):
            out.append(f"| {kind}, {name} | {_spread([t[name][i] for t in tokens.values()], 0)} |")
        out.append(f"| {kind}, shortfall % | {_spread([_short(t['R'][i], t['T'][i]) for t in tokens.values()], 2)} |")
    out += [
        f"| elapsed seconds | {_spread([v[0] for v in times.values()], 0)} |",
        f"| working seconds | {_spread([v[1] for v in times.values()], 0)} |",
        "",
        "## Per model, copied from the verdict file",
        "",
        "| Package | Session | Result | Model | Sum | New input | Cached read | Cache write | Output |",
        "|---|---|---|---|---|---|---|---|---|",
        *table,
        "",
        "## Left-out runs",
        "",
        f"{len(walk['rejected'])} packages were rejected by the walk before the 12th was accepted. `recent` means a "
        "session that wrote the package's record, or one of its helper files, had been written in the last hour.",
        "",
        "| Package or session | Reason |",
        "|---|---|",
        *[f"| {row['package']} | {row['reason']} |" for row in walk["rejected"]],
        *[f"| {name} | left out on purpose: work of issue 1666"
          + ("" if found else "; never a candidate, it was not in done/") + " |"
          for name, found in walk["left_out_packages"].items()],
        *[f"| {ident} | left out on purpose: one of the three exploration sessions"
          + ("" if found else "; not found") + " |" for ident, found in walk["left_out_ids"].items()],
        "",
        "## Failed runs",
        "",
        "| Package | Session | Reasons |",
        "|---|---|---|",
        *[f"| {p} | {s} | {_cell('; '.join(reasons.get((p, s), ['no reason recorded'])))} |" for p, s in failed],
        "",
        "## Every line of every pass rule",
        "",
        f"### The issue's 1% line for the recorder (issue-body.md:{one_percent[0]}), replaced by the 3% rule",
        "",
        f"> {issue_lines[one_percent[0] - 1][2:]}",
        "",
        f"Measured, two ways: package total within 1% in {total_ok} of {len(accepted)} (cached reads are "
        f"{cached:.0f}% of all tokens and dominate that sum); worst single model and token kind within 1% in "
        f"{worst_ok} of {len(accepted)}, the largest such shortfall being {max(worst.values()):.2f}%.",
        "",
        "### The frozen recorder rule (pass-rule.md)",
        "",
        "| Line | Outcome | Value |",
        "|---|---|---|",
        *[f"| {_cell(line)} | applied | {recorder}: {len(failed)} of {len(results)} sessions failed |"
          for line in _section(rule_text, "The rule")],
        "",
        "### The quoted lines of pass-rules.md",
        "",
        "| Source | Line | Outcome | Reason or value |",
        "|---|---|---|---|",
        *[f"| {key} | {_cell(text)} | {mark} | {reason} |" for key, text, mark, reason in quoted],
        *[f"| owner answer | {_cell(answer)} | not run | {CUT} |" for answer in answers],
        "",
        "## The issue's five acceptance criteria",
        "",
        "| Criterion | Outcome | Reason |",
        "|---|---|---|",
        *[f"| {_cell(text)} | {mark} | {reason} |" for text, (mark, reason) in zip(criteria, CRITERIA)],
        "",
        "## Hash check",
        "",
        f"Both freeze records were checked when this file was built: {named_count} named files, `walk.json` and "
        f"{len(frozen['copies'])} copies, and every saved hash still matches. sha256 of the verdict file, which was "
        f"written after the freeze: {sha256(artifacts / 'verdict.md')}.",
        "",
        "## Limits",
        "",
        *[f"- {line}" for line in NAMED_LIMITS],
        *_section(rule_text, "Limits"),
        f"- {sum('issueSummary' in row['package'] for row in accepted)} of the {len(accepted)} packages are issue "
        "summaries, so the cases are not a mix of kinds of work.",
        _recent_limit(sum(row["reason"] == "recent" for row in walk["rejected"])),
        "- Why the saved files fall short of the client's total was looked into on three earlier sessions only "
        "(exploration.md of `TASK-WF-exploreRecorderG-20261227-070122`): every gap found there stayed unexplained. "
        "It was not examined on these 12 packages.",
        "",
        "## Kept out of git",
        "",
        f"- `walk.json`, sha256 {frozen['walk.json']}.",
        f"- {len(frozen['copies'])} copied session files; the walk package's `freeze.md` lists each one's sha256, "
        f"and that file's sha256 is {sha256(artifacts / 'freeze.md')}.",
        *[f"- `{name}`, sha256 {digest}." for name, digest in sorted(frozen["named"].items())
          if name.startswith(".dev/issues/")],
    ]
    logs = sorted(
        path for package in (WALK, RULE) for path in (root / ".dev/evidence" / package).glob("*.log")
        if len(path.read_bytes().splitlines()) > 1000
    )
    out += [f"- log `{path.relative_to(root)}`, sha256 {sha256(path)}." for path in logs] or [
        "- No saved log of the two studies is over 1000 lines."
    ]
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) != 4:
        print("usage: result <repo root> <private folder> <test summary file> <out file>")
        return 2
    try:
        text = build(*argv[:3])
    except Refused as error:
        print(f"refused: {error}")
        return 1
    with open(argv[3], "x") as handle:
        handle.write(text)
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/tests/test_result.py
"""The result file built from the two frozen studies (issue 1666, part 10)."""

import json

import builders as b
import pytest
import test_eligibility as made
from expcost import eligibility, result, verdict

TODO = f".dev/tasks/to-do/{result.WALK}/artifacts"
RULE_TODO = f".dev/tasks/to-do/{result.RULE}/artifacts"
QUOTES = ["issue-body.md:52", "parts/05-cut1-state-file.md:7"]


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


def pass_rules(keys):
    blocks = "".join(f"> rule text {n}\n> (`.dev/issues/1666/{key}`)\n\n" for n, key in enumerate(keys))
    owner = 'Owner answer to that question, word for word: "{}". So.\n\n'
    return "# rules\n\n" + blocks + owner.format("A8 - part 06 -list price decides") + owner.format("Part 09 - baseline")


def study(tmp_path, monkeypatch, keys=QUOTES):
    """A made-up walked, frozen and scored study, laid out as the real one is after both packages were archived."""
    root, private = tmp_path / "repo", tmp_path / "private"
    done = root / ".dev/tasks/done"
    build = tmp_path / "build"
    for number in range(1, 12):
        made.make(build, number)
    made.make(build, 12, total=(4, 100, 0, 4))  # 25% short of the client's new input, no cached read recorded
    made.make(build, 0, sid="left-session")  # oldest, never reached
    made.make(build, 13, record=False)  # rejected: no-record
    left = made.make(build, 14)  # left out by name
    done.parent.mkdir(parents=True)
    (build / "done").rename(done)
    monkeypatch.chdir(root)
    eligibility.walk(done, build / "projects", private, leave_out_names=[left, "TASK-WF-not-there-1"],
                     leave_out_ids=["left-session"])
    issue = root / ".dev/issues/1666"
    issue.mkdir(parents=True)
    criteria = "".join(f"- [ ] criterion {n}\n" for n in range(1, 6))
    (issue / "issue-body.md").write_text("- Recorder: within 1% of the session total.\n\n" + criteria)
    for folder in (TODO, RULE_TODO):
        (root / folder).mkdir(parents=True)
    (root / TODO / "pass-rules.md").write_text(pass_rules(keys))
    (root / RULE_TODO / "pass-rule.md").write_text("## The rule\n\nEach session is checked.\n\n## Limits\n\n- A small loss passes.\n")
    verdict.freeze(private, f"{TODO}/freeze.md", [f"{TODO}/pass-rules.md", ".dev/issues/1666/issue-body.md"])
    verdict.score(private, f"{TODO}/freeze.md", f"{TODO}/verdict.md")
    rule_file = f"{RULE_TODO}/pass-rule.md"
    (root / RULE_TODO / "freeze.md").write_text(f"| File | sha256 |\n|---|---|\n| `{rule_file}` | {eligibility.sha256(rule_file)} |\n")
    for package in (result.WALK, result.RULE):
        (root / ".dev/tasks/to-do" / package).rename(done / package)
    (tmp_path / "tests.md").write_text("result: pass\n")
    return root, private


def build(tmp_path, root, private):
    out = tmp_path / "result.md"
    code = result.main([str(root), str(private), str(tmp_path / "tests.md"), str(out)])
    return code, out


def walked_file(root, name):
    return root / ".dev/tasks/done" / result.WALK / "artifacts" / name


def test_the_made_up_study_reports_fail_five_not_run_the_spread_and_both_1_percent_figures(tmp_path, monkeypatch):
    root, private = study(tmp_path, monkeypatch)
    log = root / ".dev/evidence" / result.WALK / "long.log"
    log.parent.mkdir(parents=True)
    log.write_text("line\n" * 1001)
    code, out = build(tmp_path, root, private)
    text = out.read_text()
    assert code == 0
    assert "| new input | 3 | 3 | 4 | 25.00 |" in text  # summed over models, two decimals
    assert "| owner answer | A8 - part 06 -list price decides | not run |" in text
    assert "| owner answer | Part 09 - baseline | not run |" in text
    assert "`.dev/issues/1666/issue-body.md`, sha256 " in text
    assert f"- log `.dev/evidence/{result.WALK}/long.log`, sha256 " in text
    assert "| criterion 5 | met |" in text and "| Each session is checked. | applied |" in text
    assert "- A small loss passes." in text and "0 packages were rejected as `recent`" in text
    assert f"| {made.name(12)} | 10 | " in text  # elapsed seconds of the task rows
    assert "| Recorder | FAIL |" in text
    assert "## In plain words" in text and "the recorder is FAIL (1 of 12 sessions failed)" in text
    assert f"| issue-body.md:52 | rule text 0 | applied | {result.OUTCOMES['issue-body.md:52'][1]} |" in text
    assert f"| parts/05-cut1-state-file.md:7 | rule text 1 | not run | {result.CUT} |" in text
    assert "| TASK-WF-not-there-1 | left out on purpose: work of issue 1666; never a candidate, " in text
    assert "2 named files" not in text and "3 named files, `walk.json` and 12 copies" in text
    assert ("\n- Why the saved files fall short of the client's total was looked into on three earlier sessions "
            "only (exploration.md of `TASK-WF-exploreRecorderG-20261227-070122`): every gap found there stayed "
            "unexplained. It was not examined on these 12 packages.\n") in text
    for saving in result.SAVINGS:
        assert f"| {saving} | not run | {result.CUT} |" in text
    assert "| new input, T | 3 | 3 | 4 |" in text  # lowest, middle, highest over the 12
    assert "| new input, shortfall % | 0.00 | 0.00 | 25.00 |" in text
    assert "| elapsed seconds | 10 | 10 | 10 |" in text and "| working seconds | " in text
    assert f"| {made.name(12)} | s12 | fail | model-a | T | 4 | 100 | 0 | 4 |" in text  # copied per-model row
    failed = text.split("## Failed runs")[1].split("## Every line")[0]
    assert f"| {made.name(12)} | s12 | model-a tokens_in: " in failed
    assert text.index("## Left-out runs") < text.index("## Failed runs")
    assert all(f"- {line}" in text for line in result.NAMED_LIMITS)
    assert "- 0 of the 12 packages are issue summaries" in text
    artifacts = root / ".dev/tasks/done" / result.WALK / "artifacts"
    assert f"`walk.json`, sha256 {eligibility.sha256(private / 'walk.json')}." in text
    assert "- 12 copied session files;" in text and eligibility.sha256(artifacts / "freeze.md") in text
    assert eligibility.sha256(root / ".dev/tasks/done" / made.name(12) / "progress.md") in text
    assert "task rows only" in text and "decide nothing" in text
    for n, mark in enumerate(("not met", "met", "met", "not met", "met"), 1):
        assert f"| criterion {n} | {mark} |" in text
    assert ("### The issue's 1% line for the recorder (issue-body.md:1), replaced by the 3% rule\n\n"
            "> Recorder: within 1% of the session total.\n\n"
            "Measured, two ways: package total within 1% in 11 of 12 (cached reads are 57% of all tokens and "
            "dominate that sum); worst single model and token kind within 1% in 11 of 12, the largest such "
            "shortfall being 100.00%.\n") in text
    assert f"| {made.name(14)} | left out on purpose" in text and "| left-session | left out on purpose" in text
    assert "no-record" in text and "every saved hash still matches" in text
    assert b.MARKER not in text


def test_seconds_are_those_of_task_rows_only():
    rows = [
        {"kind": "task", "wall_s": 10.0, "work_s": 4.0},
        {"kind": "round", "wall_s": 10.0, "work_s": 4.0},
        {"kind": "review", "wall_s": 7.0, "work_s": 7.0},
        {"kind": "outside", "wall_s": 3.0, "work_s": 3.0, "incomplete": True},
    ]
    assert result.seconds(rows) == (10.0, 4.0, True)


def refused(tmp_path, root, private, capsys, word):
    code, out = build(tmp_path, root, private)
    assert code == 1 and not out.exists()
    assert word in capsys.readouterr().out


def test_a_missing_verdict_file_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    walked_file(root, "verdict.md").unlink()
    refused(tmp_path, root, private, capsys, "verdict")


def test_a_session_absent_from_the_verdict_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    path = walked_file(root, "verdict.md")
    path.write_text("\n".join(line for line in path.read_text().splitlines() if "| s5 |" not in line))
    refused(tmp_path, root, private, capsys, "sessions")


def test_a_session_without_token_figures_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    path = walked_file(root, "verdict.md")
    lines = [line for line in path.read_text().splitlines() if "| s5 |" not in line or not line.startswith("| ")]
    at = next(n for n, line in enumerate(lines) if "| s4 |" in line)
    lines.insert(at, f"| {made.name(5)} | s5 | fail | - | - | - | - | - | - |")
    path.write_text("\n".join(lines))
    refused(tmp_path, root, private, capsys, "no token figures")


def test_a_quote_left_open_at_the_end_of_the_rules_is_refused():
    with pytest.raises(result.Refused):
        result._quoted("text\n> a rule with no source\n")


def test_the_recent_limit_states_how_many_were_never_checked():
    assert "the other 38 were never checked" in result._recent_limit(41)
    assert "checked" not in result._recent_limit(0)


def test_a_quoted_line_without_an_outcome_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch, keys=[*QUOTES, "parts/99-new.md:1"])
    refused(tmp_path, root, private, capsys, "no outcome")


def test_a_not_run_outcome_without_a_reason_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    monkeypatch.setitem(result.OUTCOMES, "parts/05-cut1-state-file.md:7", ("not run", ""))
    refused(tmp_path, root, private, capsys, "no reason")


@pytest.mark.parametrize("change", ["frozen", "extra", "missing", "walk"])
def test_a_difference_from_a_freeze_is_refused(tmp_path, monkeypatch, capsys, change):
    root, private = study(tmp_path, monkeypatch)
    copy = sorted((private / "copies").rglob("*.jsonl"))[0]
    if change == "frozen":
        walked_file(root, "pass-rules.md").write_text(pass_rules(QUOTES) + "more\n")
    elif change == "extra":
        (copy.parent / "extra.jsonl").write_text("{}\n")
    elif change == "missing":
        copy.unlink()
    else:
        walk = json.loads((private / "walk.json").read_text())
        (private / "walk.json").write_text(json.dumps(walk, indent=3))
    refused(tmp_path, root, private, capsys, "differs from a freeze")


def test_a_failing_test_summary_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    (tmp_path / "tests.md").write_text("result: fail\n")
    refused(tmp_path, root, private, capsys, "test summary")

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1666Part10T-20261227-142124/artifacts/t1-red.md
argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests/test_result.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1666Part10T-20261227-142124/t1-red-20261227T143043Z-167d8444.log sha256=167d8444559a17ded5eb0babc807cb32b2be20df74a12c021cdf487b9fa3c54c bytes=1208 lines=16 redactions=0
@@ raw 2-16 sha256=14eb434aca5b41f70cba1527dbeb44bfb17c4b49df38229acb0a891058d3b81d
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-cost-recording/tests/test_result.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_result.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:8: in <module>
    from expcost import eligibility, result, verdict
E   ImportError: cannot import name 'result' from 'expcost' (/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-cost-recording/tests/test_result.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.16s

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issue1666Part10T-20261227-142124/artifacts/t1-tests-5.md
argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=6 truncated=no
raw: .dev/evidence/TASK-WF-issue1666Part10T-20261227-142124/t1-tests-5-20261227T144227Z-d8379f1c.log sha256=d8379f1c79f4c203eab718d8e6da80d8607e1a89e0a04d4db13c1925db106f08 bytes=420 lines=6 redactions=0
@@ raw 6-6 sha256=d6aa0a09816add86bd8c9853e0d4019b00cb99284b6e7dbf384bb41d540e624b
349 passed in 2.55s

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Context from the implementer (facts to check, not conclusions):
- The coordinator approved the plan with one change (use `git diff --name-only --merge-base origin/integration` in Task 2) and two notes to add while building: test every content item of the result file, and save the untracked file list before Task 1 (artifacts/t0-untracked.md). The plan file is not edited.
- Test evidence: artifacts/t1-red.md (before the module), artifacts/t1-tests-5.md (final), artifacts/t1-lint-4.md.
- Session files under ~/.claude and the private copies are private: do not read them.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:389 anchor=.dev/tasks/done/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:46 chk=n,y,n,n family=false-limit fix=Say the cause was looked into on three sessions and stayed unexplained. first=A2 origin=new: The file said the cause was not examined, which is false.
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:378 anchor=.dev/tasks/done/TASK-WF-recorderWalk-20261227-103651/artifacts/freeze.md:791 chk=n,y,n,n family=named-file-count fix=Count distinct file names. first=A2 origin=new: Files in both freeze records were counted twice.
F3.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:390 anchor=.dev/tasks/done/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:112 chk=n,y,n,n family=false-limit fix=Say every gap stayed unexplained; if compaction is mentioned, say that call is not saved in the file and that whether the client's total counts it is not shown. first=A2 origin=fix-induced: The file would say part of the cause is known.
F3.2 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:111 anchor="test every content item of the result file" chk=n,n,n,y family=test-content fix=Assert the quoted 1% line under its heading and the sentence that cached reads dominate the summed figure. first=A1 origin=late: What remains of F1.5.
F1.5 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:69 anchor="test every content item of the result file" chk=n,n,n,y family=test-content fix=Assert the missing items. first=A1 origin=new: Several content items had no assertion.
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
