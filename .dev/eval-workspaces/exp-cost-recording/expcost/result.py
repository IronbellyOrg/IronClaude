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
    ("not met", "the plan files, the recorder rule, code and inputs were hashed before the score and still match; no "
                "cases, arms or scorer were written for the savings"),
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
