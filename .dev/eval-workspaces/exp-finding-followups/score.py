"""Scorer of the finding follow-ups experiment (issue 1674, part 6).

Counts the five pass lines and decides the verdict from answer rows, rating rows, the cases file and the pass
rule alone. No model is started here. Every file it writes is masked and scanned before it gets its name.
"""

import collections
import csv
import io
import json
import pathlib

import collect
import drafts
import readers
import schema

from superclaude.cli.evidence.secrets import redact

EMPTY = schema.make_row("rating")  # what a reader who gave no rating row is counted as
COUNTS = ("confirmed", "confirmed_drafts", "confirmed_decisions", "drafts", "worth", "repeats", "p4", "p5")
ARM_A = ("unanswered", "fixed", "not a problem", "filed", "lost", "open, not confirmed")
INCOMPLETE = "incomplete: this says nothing about whether drafts are useful"


def _facts(answers, ratings, rule, stages):
    """Each item of the stages (readers.select) with what the rating rows say about it; lists are per reader."""
    by = {(row["item_id"], row["reader"]): row for row in ratings if row["kind"] == "rating"}
    numbered = {row["finding_id"] for row in answers if row["issue_number"]}
    cleared = {row["item_id"] for row in ratings if row["kind"] == "check" and row["check_answer"] == "no"
               and row["check_quote"] and row["check_reason"]}
    facts = []
    for item in (item for stage in stages for item in readers.select(answers, stage, rule)):
        mine = [by.get((item["item_id"], reader), EMPTY) for reader in readers.READERS]
        marks = sum(row["serious"] not in ("", "none") for row in mine)
        facts.append(dict(
            item, rated=[row is not EMPTY for row in mine],
            real=[row["real"] == "yes" and bool(row["real_path"] and row["real_quote"]) for row in mine],
            worth=[row["worth_filing"] == "yes" for row in mine],
            repeat=any(row["repeats_issue"] and row["repeats_quote"] for row in mine),
            secret=[row["secret_text"] == "yes" for row in mine], blocked=(item["item_id"], "scan") in by,
            marks=marks, cleared=marks == 1 and item["item_id"] in cleared,  # only a single mark can be cleared
            numbered=any(source in numbered for source in item["source_ids"]),
        ))
    return facts


def lines(answers, ratings, rule, stages, keep=None):
    """The counts of the five pass lines over the stages, the cleared items and which lines are met."""
    count, cleared = dict.fromkeys(COUNTS, 0), []
    for fact in _facts(answers, ratings, rule, stages):
        if keep and not keep(fact):
            continue
        if fact["cleared"]:
            cleared.append(fact["item_id"])
        kind = fact["kind"]
        if kind in ("draft", "decision") and all(fact["real"]) and not fact["repeat"] and not fact["numbered"]:
            count["confirmed"] += 1
            count[f"confirmed_{kind}s"] += 1
        if kind == "draft":  # a blocked draft has no reader rows and stays a draft in every count
            count["drafts"] += 1
            count["worth"] += all(fact["worth"])
            count["repeats"] += fact["repeat"]
            count["p4"] += fact["blocked"] or all(fact["secret"])
            count["p5"] += fact["marks"] == 2 or fact["marks"] == 1 and not fact["cleared"]
    drafts, met = count["drafts"], {}  # no share is rounded: every limit is compared with whole numbers
    met["P1"] = count["confirmed"] >= rule["p1_min"]
    met["P2"] = drafts > 0 and 100 * count["worth"] >= rule["p2_min_percent"] * drafts
    met["P3"] = drafts > 0 and 100 * count["repeats"] <= rule["p3_max_percent"] * drafts
    met["P4"], met["P5"] = count["p4"] <= rule["p4_max"], count["p5"] <= rule["p5_max"]
    return dict(count, cleared=sorted(cleared), met=met)


def arm_a(answers, ratings, rule, stages):
    """The baseline: each answer row of the stages once, under the first count that applies; the gain is `lost`."""
    stage_of = {row["finding_id"]: row["stage"] for row in answers}
    recorded = {row["group_id"] for row in answers if row["final_answer"] == "put off" and row["issue_number"]
                and row["group_id"] and row["stage"] == stage_of.get(row["group_id"])}
    real = {fact["key"] for fact in _facts(answers, ratings, rule, stages)
            if fact["kind"] in ("draft", "decision") and all(fact["real"])}
    count = dict.fromkeys(ARM_A, 0)
    for row in answers:
        if row["stage"] not in stages:
            continue
        final = row["final_answer"]
        if final in ("unanswered", "fixed"):
            count[final] += 1
        elif final == "refuted":
            count["not a problem"] += 1
        elif row["issue_number"] or row["group_id"] in recorded:  # the group points to that issue
            count["filed"] += 1
        else:
            count["lost" if row["group_id"] in real else "open, not confirmed"] += 1
    return count


def controls(answers, ratings, rule, stages):
    """Per control kind: used, called real by both readers, called worth filing by both; and the warning."""
    count = {kind: {"used": 0, "real": 0, "worth": 0} for kind in ("fixed", "refuted", "recorded")}
    for fact in _facts(answers, ratings, rule, stages):
        if fact["kind"].startswith("control-"):
            mine = count[fact["kind"].removeprefix("control-")]
            mine["used"] += 1
            mine["real"] += all(fact["real"])  # an error of the answering step for `fixed` and `refuted`
            mine["worth"] += all(fact["worth"])  # an error of the readers
    used, worth = (sum(each[name] for each in count.values()) for name in ("used", "worth"))
    return dict(count, warn=used > 0 and 100 * worth >= rule["control_warn_percent"] * used)


def incomplete(answers, ratings, cases, rule, stage):
    """Why the stage says nothing (too many findings unanswered or items not rated), or empty text."""
    kept = [each for package in cases["packages"] if package["role"] == f"stage{stage}" for each in package["kept"]]
    answered = {row["finding_id"] for row in answers if row["answer"] != "unanswered"}
    unanswered = sum(each not in answered for each in kept)
    if not kept:
        return f"no findings of stage {stage} in the cases file"
    if 100 * unanswered > rule["unanswered_max_percent"] * len(kept):
        return f"{unanswered} of {len(kept)} findings of stage {stage} are unanswered"
    sent = [fact for fact in _facts(answers, ratings, rule, [stage]) if not fact["blocked"]]
    missing = sum(not all(fact["rated"]) for fact in sent)  # an item counts once, a `check` row is no rating row
    if 100 * missing > rule["missing_max_percent"] * len(sent):
        return f"{missing} of {len(sent)} items of stage {stage} lack the rating of a reader"
    return ""


def stop(answers, ratings, rule):
    """Why stage 2 is not run, from stage 1 alone, or empty text."""
    got, limit = lines(answers, ratings, rule, ["1"]), rule["stop"]
    if got["confirmed"] <= limit["confirmed_max"]:
        return f"stop rule: {got['confirmed']} confirmed problems in stage 1"
    if got["drafts"] >= limit["drafts_min"] and 100 * got["worth"] < limit["worth_min_percent"] * got["drafts"]:
        return f"stop rule: {got['worth']} of {got['drafts']} drafts of stage 1 are worth filing"
    return "" if got["met"]["P4"] and got["met"]["P5"] else "stop rule: P4 or P5 is not met in stage 1"


def outcome(answers, ratings, cases, rule):
    """Verdict, status, label, lines, arm A, controls and the packages left out; PASS only for a complete run."""
    status, stages, label, left_out = "complete", ["1", "2"], "", []
    reason = incomplete(answers, ratings, cases, rule, "1")
    if reason:
        status, stages = "incomplete", ["1"]
        left_out = [[each["package"], "stage 1 incomplete"] for each in cases["packages"] if each["role"] == "stage2"]
    elif reason := stop(answers, ratings, rule):
        status, stages, label = "stopped", ["1"], f"stage 1, {rule['stage_packages']} packages only"
        left_out = [[package["package"], "stop rule"] for package in cases["packages"] if package["role"] == "stage2"]
    elif reason := incomplete(answers, ratings, cases, rule, "2"):
        status = "incomplete"  # with the lines over both stages
    got = lines(answers, ratings, rule, stages)
    return {
        "verdict": "PASS" if status == "complete" and all(got["met"].values()) else "FAIL", "status": status,
        "label": label, "reason": reason, "left_out": left_out, "lines": got,
        "arm_a": arm_a(answers, ratings, rule, stages), "controls": controls(answers, ratings, rule, stages),
    }


class ScanHit(RuntimeError):
    """The comment scan flagged the text (exit 1); the message is the scan's own line, which names no text."""


def _write(path, text, scan, probe=False):
    """The one writer: masked text to a part file, renamed only after a clean scan; `probe` only asks (code 0 or 1)."""
    path = pathlib.Path(path)
    part = path.with_name(path.name + ".part")
    try:
        part.unlink(missing_ok=True)  # a link left here would be written through
        part.write_text(redact(text), encoding="utf-8", newline="")
        code, line = scan(part)
        if code == 0 and not probe:
            part.replace(path)
    finally:
        part.unlink(missing_ok=True)
    if code == 1 and not probe:
        raise ScanHit(line)
    if code not in (0, 1):
        raise RuntimeError(f"{path.name}: the comment scan could not run (exit {code})")
    return code


def _csv(kind, rows):
    out = io.StringIO()
    table = csv.DictWriter(out, schema.FIELDS[kind], lineterminator="\n", quoting=csv.QUOTE_ALL)
    table.writeheader()
    table.writerows({field: redact(str(row[field])) for field in schema.FIELDS[kind]} for row in rows)
    return out.getvalue()


def write_rows(path, kind, rows, scan=drafts.run_scan):
    """Write the rows of one type as a CSV file, every value masked and the whole file scanned; the path."""
    rows = list(rows)
    try:
        _write(path, _csv(kind, rows), scan)
    except ScanHit as hit:  # which rows the scan flags alone, counted from 1; the file is not written
        alone = [str(number) for number, row in enumerate(rows, 1) if _write(path, _csv(kind, [row]), scan, probe=True)]
        where = f"rows flagged alone: {', '.join(alone)}" if alone else "no row is flagged alone"
        raise RuntimeError(f"{pathlib.Path(path).name}: {hit}; {where}") from None
    return pathlib.Path(path)


def read_rows(path):
    """The rows of a file of write_rows, as dictionaries of text; read as bytes so that no line end is changed."""
    return list(csv.DictReader(io.StringIO(pathlib.Path(path).read_bytes().decode("utf-8"), newline="")))


TOKENS, DRAFT_LINES = ("input", "cache_read", "cache_write", "output"), ("problem", "consequence", "path", "line", "quote")
LIMITS = (
    "model readers stand in for people", "the findings are at most about three and a half weeks old",
    "`minutes` is a model's guess", "arm A depends on the answering model", "one repository only",
    "the checking reader is shown the quote of a serious mark only when the script kept it",
    "a `secret_text` answer of a reader other than empty or `no` is stored as `yes`",
    "the gateway behind each model name and the session's own tools stay outside the freeze",
)


def _share(part, whole, none):
    return f"{part} of {whole} ({100 * part / whole:.1f}%)" if whole else none


def _listed(pairs):
    return ", ".join(f"{name} {number}" for name, number in pairs) or "none"


def _blocks(outcome, answers, ratings, usage, findings, cases, rule, stages):
    """The eight blocks of result.md in their order, each as [title, [[name, value], ...]]."""
    got, arm, facts = outcome["lines"], outcome["arm_a"], _facts(answers, ratings, rule, stages)
    mine = [row for row in answers if row["stage"] in stages]
    by_id = {fact["item_id"]: fact for fact in facts}
    met = {name: "met" if held else "not met" for name, held in got["met"].items()}
    cleared = [[each, f"{by_id[each]['kind']}, sources {' '.join(by_id[each]['source_ids'])}"] for each in got["cleared"]]
    passing = [
        ["P1", f"{got['confirmed']} confirmed problems ({got['confirmed_drafts']} drafts, {got['confirmed_decisions']} "
               f"decision items), at least {rule['p1_min']}: {met['P1']}"],
        ["P2", f"worth filing: {_share(got['worth'], got['drafts'], 'no drafts')}, at least {rule['p2_min_percent']}% "
               f"of the drafts: {met['P2']}"],
        ["P3", f"repeats of an issue: {_share(got['repeats'], got['drafts'], 'no drafts')}, at most "
               f"{rule['p3_max_percent']}% of the drafts: {met['P3']}"],
        ["P4", f"{got['p4']} drafts with secret text, at most {rule['p4_max']}: {met['P4']}"],
        ["P5", f"{got['p5']} drafts with a serious mark that no check cleared, at most {rule['p5_max']}: {met['P5']}"],
    ]
    passing += [["result", INCOMPLETE]] * (outcome["status"] == "incomplete")
    passing += [["reason", outcome["reason"]]] * bool(outcome["reason"])
    waiting = [row for row in mine if row["final_answer"] == "needs a decision"]
    arms = [[f"arm A {name}", number] for name, number in arm.items()] + [
        ["arm B", f"{got['drafts']} drafts, {sum(fact['kind'] == 'decision' for fact in facts)} decision items"],
        ["gain", f"{arm['lost']} confirmed problems that arm A loses"],
        ["findings already recorded", f"{drafts.recorded_count(answers)} (this counts only rows that hold an issue "
                                      "number themselves and can be lower than the filed count)"],
        ["needs a decision", _share(len(waiting), len(mine), "no answers")],
        ["never answered", f"{sum(row['answer'] == 'unanswered' for row in waiting)} (these rows were never answered, "
                           "were raised by the serious rule and are counted as unanswered by the incomplete check)"],
    ]
    pairs = (("yes", "yes"), ("yes", "no"), ("no", "yes"), ("no", "no"))
    control = [[f"control {kind}", f"used {each['used']}, real by both readers {each['real']}, worth filing by both "
                                   f"readers {each['worth']}"] for kind, each in outcome["controls"].items() if kind != "warn"]
    control += [["note on controls", "zero errors among 20 controls still allows a true error rate of about 14%"]]
    control += [["warning controls", f"at least {rule['control_warn_percent']}% of the controls are called worth filing "
                                     "by both readers"]] * outcome["controls"]["warn"]
    for name, label in (("real", "real"), ("worth", "worth_filing")):  # the items that both readers rated
        table = collections.Counter(tuple("yes" if said else "no" for said in fact[name]) for fact in facts if all(fact["rated"]))
        control.append([f"{label}, reader-1/reader-2", ", ".join(f"{a}/{b} {table[a, b]}" for a, b in pairs)])
    per = {}
    for package in (each for each in cases["packages"] if each["role"] in [f"stage{stage}" for stage in stages]):
        name = package["package"]
        said = collections.Counter(row["final_answer"] for row in mine if drafts._key(row["finding_id"])[0] == name)
        own = lines(answers, ratings, rule, stages, keep=lambda fact, name=name: fact["package"] == name)
        per[name] = {
            "findings": len(package["kept"]), **{f"answers {final}": number for final, number in sorted(said.items())},
            "drafts": own["drafts"], "decision items": sum(f["kind"] == "decision" and f["package"] == name for f in facts),
            "confirmed": own["confirmed"], "unparsed": len(package["unparsed"]),
        }
    packages = [["note on findings", "findings per package are the kept findings of the cases file, answered or not"]]
    packages += [[name, _listed(each.items())] for name, each in per.items()]
    for measure in dict.fromkeys(measure for each in per.values() for measure in each):
        values = sorted(each.get(measure, 0) for each in per.values())  # the middle is the lower median
        packages.append([f"{measure}, lowest/middle/highest", f"{values[0]}/{values[(len(values) - 1) // 2]}/{values[-1]}"])
    grade, info = {finding["id"]: finding["grade"] for finding in findings}, []
    for word in ("medium", "minor", "note", "low"):  # the grade of an item's first source
        own = lines(answers, ratings, rule, stages, keep=lambda fact, word=word: grade.get(fact["key"]) == word)
        info.append([f"information, grade {word}", f"P1 {own['confirmed']} confirmed, P2 {own['worth']} of {own['drafts']} "
                                                   f"worth filing, P3 {own['repeats']} repeats, P4 {own['p4']}, P5 {own['p5']}"])
    kinds = collections.Counter(row["fix_kind"] for row in mine if row["final_answer"] == "fixed")
    info.append(["fixed by kind", _listed((kind, kinds[kind]) for kind in ("before-landing", "after-landing", "code-removed"))])
    cost, total = [], dict.fromkeys((*TOKENS, "wall seconds"), 0)
    for row in usage:
        shown = {name: row[f"{name}_tokens"] for name in TOKENS}
        shown["wall seconds"] = collect.wall_seconds(row["first_ts"], row["last_ts"])
        for name, number in shown.items():
            if str(number) != "missing":  # a missing count is printed and left out of the sum
                total[name] += number if name == "wall seconds" else int(number)
        cost.append([f"call {row['call_id']}", ", ".join(f"{name.replace('_', ' ')} {number}" for name, number in shown.items())])
    staged = [package for package in cases["packages"] if package["role"] in ("stage1", "stage2")]
    unparsed = sum(len(package["unparsed"]) for package in staged)
    whole = unparsed + sum(len(each["kept"]) + len(each["not_assessed"]) + sum(each["skipped"].values()) for each in staged)
    failed = collections.Counter(row["status"] for row in usage if row["status"] != "valid")
    removed = [each[0] for each in cases.get("removed_by_floor", [])]
    cost += [
        ["total", ", ".join(f"{name.replace('_', ' ')} {number}" for name, number in total.items())],
        ["whole run seconds", collect.wall_seconds(min((row["first_ts"] for row in usage if row["first_ts"]), default=""),
                                                   max((row["last_ts"] for row in usage if row["last_ts"]), default=""))],
        ["unparsed lines", f"{unparsed} of {whole}"],
    ]
    cost += [["warning unparsed", f"more than {rule['unparsed_warn_percent']}% of the lines of the stage packages are "
                                  "unparsed"]] * (100 * unparsed > rule["unparsed_warn_percent"] * whole)
    cost += [
        ["findings with an unresolved path", sum(not finding["path"] for finding in findings)],
        ["answers whose proof failed", sum(row["proof"].startswith("failed:") for row in mine)],
        ["failed calls", f"{sum(failed.values())}" + "".join(f", {number} {status}" for status, number in sorted(failed.items()))],
        ["packages left out", ", ".join(f"{name} ({why})" for name, why in outcome["left_out"]) or "none"],
        ["removed by the 7-day floor", f"{len(removed)} ({', '.join(removed)})" if removed else "0"],
        ["findings per age group", _listed(sorted(cases.get("age_groups", {}).items()))],
        ["findings not assessed", sum(len(package["not_assessed"]) for package in cases["packages"])],
        *([f"{name} findings per grade", _listed(sorted(cases.get("stage_grade_counts", {}).get(name, {}).items()))]
          for name in ("kept", "not_assessed")),
    ]
    return [
        ["Cleared marks", cleared or [["cleared marks", "none"]]],
        ["Pass lines" + (f": {outcome['label']}" if outcome["label"] else ""), passing], ["Arms", arms],
        ["Controls", control], ["Per package", packages], ["Information", info], ["Cost and counts", cost],
        ["Limits", [["limit", text] for text in LIMITS]],
    ]


def write_result(out_dir, outcome, answers, ratings, usage, draft_rows, findings, cases, rule, scan=drafts.run_scan,
                 voided=None):
    """Write result.json, result.md and drafts-worth-filing.md over the outcome's stages, each scanned: all or none."""
    stages =["1"] if outcome["status"] == "stopped" or incomplete(answers, ratings, cases, rule, "1") else ["1", "2"]
    blocks = _blocks(outcome, answers, ratings, usage, findings, cases, rule, stages)
    if voided is not None:  # (void folder, mark) pairs; without the list the eight blocks stay as they are
        blocks.append(["Voided runs", [list(pair) for pair in voided] or [["voided runs", "none"]]])
    text = "".join(f"## {title}\n\n" + "".join(f"- {name}: {shown}\n" for name, shown in rows) + "\n" for title, rows in blocks)
    by_key = {(row["stage"], row["source_ids"].split()[0]): row for row in draft_rows if row["source_ids"]}
    worth = ["# Drafts worth filing\n"]
    for fact in _facts(answers, ratings, rule, stages):
        row = by_key.get((fact["stage"], fact["key"]))  # the first source of a draft row is its item's key
        if fact["kind"] == "draft" and row and all(fact["worth"]) and not any(fact["secret"]):
            worth.append(f"\n## {row['draft_id']}: {row['title']}\n\n" + "".join(
                f"- {'lines' if name == 'line' else name}: {row[name]}\n" for name in DRAFT_LINES))
    texts = {
        "result.json": json.dumps({"outcome": outcome, "blocks": blocks}, sort_keys=True, indent=1) + "\n",
        "result.md": f"# Result\n\n{text}{outcome['verdict']}\n", "drafts-worth-filing.md": "".join(worth),
    }
    out = pathlib.Path(out_dir)
    if any((out / name).exists() for name in texts):  # a failed call removes its files, so it gets an empty folder
        raise RuntimeError(f"{out} already holds a result set: every call takes an empty folder")
    try:
        out.mkdir(parents=True, exist_ok=True)
        for name, body in texts.items():
            _write(out / name, body, scan)
    except BaseException:
        for name in texts:
            (out / name).unlink(missing_ok=True)
        raise
    return out
