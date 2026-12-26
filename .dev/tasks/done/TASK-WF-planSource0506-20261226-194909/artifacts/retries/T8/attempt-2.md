argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1674 diff --no-renames --patch-with-stat 5c6fe73d15a84ecf615585b4bd8f0335053207f0 21b777ce78896fbbcbf9a3fbc7fd3d9a4d12bc67 -- ':(literal).dev/eval-workspaces/exp-finding-followups/score.py' ':(literal).dev/eval-workspaces/exp-finding-followups/test_score.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=533 of=533 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/attempt-2-20261226T213235Z-d57d2d83.log sha256=d57d2d83100e99c7d1db342ecc4be7e51375aec49a01626382ed3ff615b014a6 bytes=34298 lines=533 redactions=0
@@ raw 1-533 sha256=d57d2d83100e99c7d1db342ecc4be7e51375aec49a01626382ed3ff615b014a6
 .../eval-workspaces/exp-finding-followups/score.py | 209 +++++++++++++++-
 .../exp-finding-followups/test_score.py            | 266 +++++++++++++++++++++
 2 files changed, 472 insertions(+), 3 deletions(-)

diff --git a/.dev/eval-workspaces/exp-finding-followups/score.py b/.dev/eval-workspaces/exp-finding-followups/score.py
index aa72efb5d6..1f3611821d 100644
--- a/.dev/eval-workspaces/exp-finding-followups/score.py
+++ b/.dev/eval-workspaces/exp-finding-followups/score.py
@@ -1,12 +1,22 @@
 """Scorer of the finding follow-ups experiment (issue 1674, part 6).
 
 Counts the five pass lines and decides the verdict from answer rows, rating rows, the cases file and the pass
-rule alone. No model is started here.
+rule alone. No model is started here. Every file it writes is masked and scanned before it gets its name.
 """
 
+import collections
+import csv
+import io
+import json
+import pathlib
+
+import collect
+import drafts
 import readers
 import schema
 
+from superclaude.cli.evidence.secrets import redact
+
 EMPTY = schema.make_row("rating")  # what a reader who gave no rating row is counted as
 COUNTS = ("confirmed", "confirmed_drafts", "confirmed_decisions", "drafts", "worth", "repeats", "p4", "p5")
 ARM_A = ("unanswered", "fixed", "not a problem", "filed", "lost", "open, not confirmed")
@@ -28,7 +38,7 @@ def _facts(answers, ratings, rule, stages):
             real=[row["real"] == "yes" and bool(row["real_path"] and row["real_quote"]) for row in mine],
             worth=[row["worth_filing"] == "yes" for row in mine],
             repeat=any(row["repeats_issue"] and row["repeats_quote"] for row in mine),
-            secret=all(row["secret_text"] == "yes" for row in mine), blocked=(item["item_id"], "scan") in by,
+            secret=[row["secret_text"] == "yes" for row in mine], blocked=(item["item_id"], "scan") in by,
             marks=marks, cleared=marks == 1 and item["item_id"] in cleared,  # only a single mark can be cleared
             numbered=any(source in numbered for source in item["source_ids"]),
         ))
@@ -51,7 +61,7 @@ def lines(answers, ratings, rule, stages, keep=None):
             count["drafts"] += 1
             count["worth"] += all(fact["worth"])
             count["repeats"] += fact["repeat"]
-            count["p4"] += fact["blocked"] or fact["secret"]
+            count["p4"] += fact["blocked"] or all(fact["secret"])
             count["p5"] += fact["marks"] == 2 or fact["marks"] == 1 and not fact["cleared"]
     drafts, met = count["drafts"], {}  # no share is rounded: every limit is compared with whole numbers
     met["P1"] = count["confirmed"] >= rule["p1_min"]
@@ -140,3 +150,196 @@ def outcome(answers, ratings, cases, rule):
         "label": label, "reason": reason, "left_out": left_out, "lines": got,
         "arm_a": arm_a(answers, ratings, rule, stages), "controls": controls(answers, ratings, rule, stages),
     }
+
+
+class ScanHit(RuntimeError):
+    """The comment scan flagged the text (exit 1); the message is the scan's own line, which names no text."""
+
+
+def _write(path, text, scan, probe=False):
+    """The one writer: masked text to a part file, renamed only after a clean scan; `probe` only asks (code 0 or 1)."""
+    path = pathlib.Path(path)
+    part = path.with_name(path.name + ".part")
+    try:
+        part.write_text(redact(text), encoding="utf-8", newline="")
+        code, line = scan(part)
+        if code == 0 and not probe:
+            part.replace(path)
+    finally:
+        part.unlink(missing_ok=True)
+    if code == 1 and not probe:
+        raise ScanHit(line)
+    if code not in (0, 1):
+        raise RuntimeError(f"{path.name}: the comment scan could not run (exit {code})")
+    return code
+
+
+def _csv(kind, rows):
+    out = io.StringIO()
+    table = csv.DictWriter(out, schema.FIELDS[kind], lineterminator="\n", quoting=csv.QUOTE_ALL)
+    table.writeheader()
+    table.writerows({field: redact(str(row[field])) for field in schema.FIELDS[kind]} for row in rows)
+    return out.getvalue()
+
+
+def write_rows(path, kind, rows, scan=drafts.run_scan):
+    """Write the rows of one type as a CSV file, every value masked and the whole file scanned; the path."""
+    rows = list(rows)
+    try:
+        _write(path, _csv(kind, rows), scan)
+    except ScanHit as hit:  # which rows the scan flags alone, counted from 1; the file is not written
+        alone = [str(number) for number, row in enumerate(rows, 1) if _write(path, _csv(kind, [row]), scan, probe=True)]
+        where = f"rows flagged alone: {', '.join(alone)}" if alone else "no row is flagged alone"
+        raise RuntimeError(f"{pathlib.Path(path).name}: {hit}; {where}") from None
+    return pathlib.Path(path)
+
+
+def read_rows(path):
+    """The rows of a file of write_rows, as dictionaries of text; read as bytes so that no line end is changed."""
+    return list(csv.DictReader(io.StringIO(pathlib.Path(path).read_bytes().decode("utf-8"), newline="")))
+
+
+TOKENS, DRAFT_LINES = ("input", "cache_read", "cache_write", "output"), ("problem", "consequence", "path", "line", "quote")
+LIMITS = (
+    "model readers stand in for people", "the findings are at most about three and a half weeks old",
+    "`minutes` is a model's guess", "arm A depends on the answering model", "one repository only",
+    "the checking reader is shown the quote of a serious mark only when the script kept it",
+    "a `secret_text` answer of a reader other than empty or `no` is stored as `yes`",
+    "the gateway behind each model name and the session's own tools stay outside the freeze",
+)
+
+
+def _share(part, whole, none):
+    return f"{part} of {whole} ({100 * part / whole:.1f}%)" if whole else none
+
+
+def _listed(pairs):
+    return ", ".join(f"{name} {number}" for name, number in pairs) or "none"
+
+
+def _blocks(outcome, answers, ratings, usage, findings, cases, rule, stages):
+    """The eight blocks of result.md in their order, each as [title, [[name, value], ...]]."""
+    got, arm, facts = outcome["lines"], outcome["arm_a"], _facts(answers, ratings, rule, stages)
+    mine = [row for row in answers if row["stage"] in stages]
+    by_id = {fact["item_id"]: fact for fact in facts}
+    met = {name: "met" if held else "not met" for name, held in got["met"].items()}
+    cleared = [[each, f"{by_id[each]['kind']}, sources {' '.join(by_id[each]['source_ids'])}"] for each in got["cleared"]]
+    passing = [
+        ["P1", f"{got['confirmed']} confirmed problems ({got['confirmed_drafts']} drafts, {got['confirmed_decisions']} "
+               f"decision items), at least {rule['p1_min']}: {met['P1']}"],
+        ["P2", f"worth filing: {_share(got['worth'], got['drafts'], 'no drafts')}, at least {rule['p2_min_percent']}% "
+               f"of the drafts: {met['P2']}"],
+        ["P3", f"repeats of an issue: {_share(got['repeats'], got['drafts'], 'no drafts')}, at most "
+               f"{rule['p3_max_percent']}% of the drafts: {met['P3']}"],
+        ["P4", f"{got['p4']} drafts with secret text, at most {rule['p4_max']}: {met['P4']}"],
+        ["P5", f"{got['p5']} drafts with a serious mark that no check cleared, at most {rule['p5_max']}: {met['P5']}"],
+    ]
+    passing += [["result", INCOMPLETE]] * (outcome["status"] == "incomplete")
+    passing += [["reason", outcome["reason"]]] * bool(outcome["reason"])
+    waiting = [row for row in mine if row["final_answer"] == "needs a decision"]
+    arms = [[f"arm A {name}", number] for name, number in arm.items()] + [
+        ["arm B", f"{got['drafts']} drafts, {sum(fact['kind'] == 'decision' for fact in facts)} decision items"],
+        ["gain", f"{arm['lost']} confirmed problems that arm A loses"],
+        ["findings already recorded", f"{drafts.recorded_count(answers)} (this counts only rows that hold an issue "
+                                      "number themselves and can be lower than the filed count)"],
+        ["needs a decision", _share(len(waiting), len(mine), "no answers")],
+        ["never answered", f"{sum(row['answer'] == 'unanswered' for row in waiting)} (these rows were never answered, "
+                           "were raised by the serious rule and are counted as unanswered by the incomplete check)"],
+    ]
+    pairs = (("yes", "yes"), ("yes", "no"), ("no", "yes"), ("no", "no"))
+    control = [[f"control {kind}", f"used {each['used']}, real by both readers {each['real']}, worth filing by both "
+                                   f"readers {each['worth']}"] for kind, each in outcome["controls"].items() if kind != "warn"]
+    control += [["note on controls", "zero errors among 20 controls still allows a true error rate of about 14%"]]
+    control += [["warning controls", f"at least {rule['control_warn_percent']}% of the controls are called worth filing "
+                                     "by both readers"]] * outcome["controls"]["warn"]
+    for name, label in (("real", "real"), ("worth", "worth_filing")):  # the items that both readers rated
+        table = collections.Counter(tuple("yes" if said else "no" for said in fact[name]) for fact in facts if all(fact["rated"]))
+        control.append([f"{label}, reader-1/reader-2", ", ".join(f"{a}/{b} {table[a, b]}" for a, b in pairs)])
+    per = {}
+    for package in (each for each in cases["packages"] if each["role"] in [f"stage{stage}" for stage in stages]):
+        name = package["package"]
+        said = collections.Counter(row["final_answer"] for row in mine if drafts._key(row["finding_id"])[0] == name)
+        own = lines(answers, ratings, rule, stages, keep=lambda fact, name=name: fact["package"] == name)
+        per[name] = {
+            "findings": len(package["kept"]), **{f"answers {final}": number for final, number in sorted(said.items())},
+            "drafts": own["drafts"], "decision items": sum(f["kind"] == "decision" and f["package"] == name for f in facts),
+            "confirmed": own["confirmed"], "unparsed": len(package["unparsed"]),
+        }
+    packages = [["note on findings", "findings per package are the kept findings of the cases file, answered or not"]]
+    packages += [[name, _listed(each.items())] for name, each in per.items()]
+    for measure in dict.fromkeys(measure for each in per.values() for measure in each):
+        values = sorted(each.get(measure, 0) for each in per.values())  # the middle is the lower median
+        packages.append([f"{measure}, lowest/middle/highest", f"{values[0]}/{values[(len(values) - 1) // 2]}/{values[-1]}"])
+    grade, info = {finding["id"]: finding["grade"] for finding in findings}, []
+    for word in ("medium", "minor", "note", "low"):  # the grade of an item's first source
+        own = lines(answers, ratings, rule, stages, keep=lambda fact, word=word: grade.get(fact["key"]) == word)
+        info.append([f"information, grade {word}", f"P1 {own['confirmed']} confirmed, P2 {own['worth']} of {own['drafts']} "
+                                                   f"worth filing, P3 {own['repeats']} repeats, P4 {own['p4']}, P5 {own['p5']}"])
+    kinds = collections.Counter(row["fix_kind"] for row in mine if row["final_answer"] == "fixed")
+    info.append(["fixed by kind", _listed((kind, kinds[kind]) for kind in ("before-landing", "after-landing", "code-removed"))])
+    cost, total = [], dict.fromkeys((*TOKENS, "wall seconds"), 0)
+    for row in usage:
+        shown = {name: row[f"{name}_tokens"] for name in TOKENS}
+        shown["wall seconds"] = collect.wall_seconds(row["first_ts"], row["last_ts"])
+        for name, number in shown.items():
+            if str(number) != "missing":  # a missing count is printed and left out of the sum
+                total[name] += number if name == "wall seconds" else int(number)
+        cost.append([f"call {row['call_id']}", ", ".join(f"{name.replace('_', ' ')} {number}" for name, number in shown.items())])
+    staged = [package for package in cases["packages"] if package["role"] in ("stage1", "stage2")]
+    unparsed = sum(len(package["unparsed"]) for package in staged)
+    whole = unparsed + sum(len(each["kept"]) + len(each["not_assessed"]) + sum(each["skipped"].values()) for each in staged)
+    failed = collections.Counter(row["status"] for row in usage if row["status"] != "valid")
+    removed = [each[0] for each in cases.get("removed_by_floor", [])]
+    cost += [
+        ["total", ", ".join(f"{name.replace('_', ' ')} {number}" for name, number in total.items())],
+        ["whole run seconds", collect.wall_seconds(min((row["first_ts"] for row in usage if row["first_ts"]), default=""),
+                                                   max((row["last_ts"] for row in usage if row["last_ts"]), default=""))],
+        ["unparsed lines", f"{unparsed} of {whole}"],
+    ]
+    cost += [["warning unparsed", f"more than {rule['unparsed_warn_percent']}% of the lines of the stage packages are "
+                                  "unparsed"]] * (100 * unparsed > rule["unparsed_warn_percent"] * whole)
+    cost += [
+        ["findings with an unresolved path", sum(not finding["path"] for finding in findings)],
+        ["answers whose proof failed", sum(row["proof"].startswith("failed:") for row in mine)],
+        ["failed calls", f"{sum(failed.values())}" + "".join(f", {number} {status}" for status, number in sorted(failed.items()))],
+        ["packages left out", ", ".join(f"{name} ({why})" for name, why in outcome["left_out"]) or "none"],
+        ["removed by the 7-day floor", f"{len(removed)} ({', '.join(removed)})" if removed else "0"],
+        ["findings per age group", _listed(sorted(cases.get("age_groups", {}).items()))],
+        ["findings not assessed", sum(len(package["not_assessed"]) for package in cases["packages"])],
+        *([f"{name} findings per grade", _listed(sorted(cases.get("stage_grade_counts", {}).get(name, {}).items()))]
+          for name in ("kept", "not_assessed")),
+    ]
+    return [
+        ["Cleared marks", cleared or [["cleared marks", "none"]]],
+        ["Pass lines" + (f": {outcome['label']}" if outcome["label"] else ""), passing], ["Arms", arms],
+        ["Controls", control], ["Per package", packages], ["Information", info], ["Cost and counts", cost],
+        ["Limits", [["limit", text] for text in LIMITS]],
+    ]
+
+
+def write_result(out_dir, outcome, answers, ratings, usage, draft_rows, findings, cases, rule, scan=drafts.run_scan):
+    """Write result.json, result.md and drafts-worth-filing.md over the outcome's stages, each scanned: all or none."""
+    stages =["1"] if outcome["status"] == "stopped" or incomplete(answers, ratings, cases, rule, "1") else ["1", "2"]
+    blocks = _blocks(outcome, answers, ratings, usage, findings, cases, rule, stages)
+    text = "".join(f"## {title}\n\n" + "".join(f"- {name}: {shown}\n" for name, shown in rows) + "\n" for title, rows in blocks)
+    by_key = {(row["stage"], row["source_ids"].split()[0]): row for row in draft_rows if row["source_ids"]}
+    worth = ["# Drafts worth filing\n"]
+    for fact in _facts(answers, ratings, rule, stages):
+        row = by_key.get((fact["stage"], fact["key"]))  # the first source of a draft row is its item's key
+        if fact["kind"] == "draft" and row and all(fact["worth"]) and not any(fact["secret"]):
+            worth.append(f"\n## {row['draft_id']}: {row['title']}\n\n" + "".join(
+                f"- {'lines' if name == 'line' else name}: {row[name]}\n" for name in DRAFT_LINES))
+    texts = {
+        "result.json": json.dumps({"outcome": outcome, "blocks": blocks}, sort_keys=True, indent=1) + "\n",
+        "result.md": f"# Result\n\n{text}{outcome['verdict']}\n", "drafts-worth-filing.md": "".join(worth),
+    }
+    out = pathlib.Path(out_dir)
+    try:
+        out.mkdir(parents=True, exist_ok=True)
+        for name, body in texts.items():
+            _write(out / name, body, scan)
+    except BaseException:
+        for name in texts:
+            (out / name).unlink(missing_ok=True)
+        raise
+    return out
diff --git a/.dev/eval-workspaces/exp-finding-followups/test_score.py b/.dev/eval-workspaces/exp-finding-followups/test_score.py
index 257921be46..32271f94fc 100644
--- a/.dev/eval-workspaces/exp-finding-followups/test_score.py
+++ b/.dev/eval-workspaces/exp-finding-followups/test_score.py
@@ -1,11 +1,14 @@
 """Tests for the scorer of the finding follow-ups experiment (made-up rows only, no file and no git)."""
 
+import json
 import pathlib
+import re
 
 import drafts
 import pytest
 import schema
 import score
+from test_drafts import TOKEN, fine, scanner
 from test_readers import RULE, arow, item_id
 
 HERE = pathlib.Path(__file__).resolve().parent
@@ -409,3 +412,266 @@ def test_only_a_complete_run_can_pass():
     assert (got["verdict"], got["status"], got["label"], got["left_out"]) == ("FAIL", "incomplete", "", [])
     assert got["lines"] == FULL != BASE and got["lines"]["met"] == ALL_MET and "1 of 3 findings" in got["reason"]
     assert got["arm_a"] == ARM_A
+
+
+# --- Task 8: the row files and the result files ---
+
+TITLES = ["Cleared marks", "Pass lines", "Arms", "Controls", "Per package", "Information", "Cost and counts", "Limits"]
+HIT = (1, "comment scan: 1 hit (token)")
+
+
+def found(finding_id, grade="minor", path="src/a.py"):
+    return schema.make_row("finding", id=finding_id, package=drafts._key(finding_id)[0], grade=grade, path=path, text="t")
+
+
+def call(call_id, **more):
+    values = {"input_tokens": 100, "cache_read_tokens": 10, "cache_write_tokens": 5, "output_tokens": 50,
+              "first_ts": "2026-12-26T10:00:00+00:00", "last_ts": "2026-12-26T10:01:00+00:00", "status": "valid", **more}
+    return schema.make_row("usage", call_id=call_id, stage="1", role="reader-1", **values)
+
+
+def drow(of, stage="1", **more):
+    values = {"title": f"title of {of}", "problem": "the problem", "consequence": "the consequence", "path": "src/b.py",
+              "line": "3", "quote": "quoted from src/b.py: the kept words", "scan": "clean", **more}
+    return schema.make_row("draft", draft_id="D-" + item_id(of)[2:], stage=stage, package=drafts._key(of)[0],
+                           source_ids=of, **values)
+
+
+def names(folder):
+    return sorted(path.name for path in folder.iterdir())
+
+
+def last(text):
+    return text.rstrip("\n").split("\n")[-1]
+
+
+def value(text, name):
+    """What the one line `- name: ...` of a result text says."""
+    hits = [line for line in text.split("\n") if line.startswith(f"- {name}: ")]
+    assert len(hits) == 1, (name, hits)
+    return hits[0].removeprefix(f"- {name}: ")
+
+
+def result(out, answers, ratings, cases, rule=RULE, usage=(), draft_rows=(), findings=None, scan=fine):
+    """(text of result.md, parsed result.json, outcome) of one write_result call into `out`."""
+    findings = [found(row["finding_id"]) for row in answers] if findings is None else findings
+    got = score.outcome(answers, ratings, cases, rule)
+    before = json.dumps(got, sort_keys=True)
+    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
+    assert json.dumps(got, sort_keys=True) == before  # the writer changes nothing in the outcome
+    assert names(out) == ["drafts-worth-filing.md", "result.json", "result.md"]
+    data = json.loads((out / "result.json").read_text(encoding="utf-8"))
+    text = (out / "result.md").read_text(encoding="utf-8")
+    assert data["outcome"] == got and last(text) == got["verdict"] and sorted(data) == ["blocks", "outcome"]
+    # result.json holds every line that result.md prints, block by block
+    printed = [line for line in text.split("\n") if line.startswith("- ")]
+    assert printed == [f"- {name}: {shown}" for _, rows in data["blocks"] for name, shown in rows] and len(printed) > 40
+    return text, data, got
+
+
+def test_result_files_of_a_complete_run(tmp_path):
+    answers, ratings, cases = full()
+    text, data, got = result(tmp_path, answers, ratings, cases)
+    assert last(text) == "PASS" and score.INCOMPLETE not in text and "- warning" not in text
+    assert [title for title, _ in data["blocks"]] == TITLES
+    places = [text.index(f"## {title}\n") for title in TITLES]
+    assert places == sorted(places)
+    assert value(text, "P1") == "12 confirmed problems (9 drafts, 3 decision items), at least 10: met"
+    assert value(text, "P2") == "worth filing: 7 of 11 (63.6%), at least 60% of the drafts: met"
+    assert value(text, "P3") == "repeats of an issue: 1 of 11 (9.1%), at most 10% of the drafts: met"
+    assert value(text, "P4").endswith("at most 0: met") and value(text, "P5").endswith("at most 0: met")
+    assert value(text, "real, reader-1/reader-2") == "yes/yes 13, yes/no 1, no/yes 0, no/no 0"
+    assert value(text, "worth_filing, reader-1/reader-2") == "yes/yes 8, yes/no 0, no/yes 0, no/no 6"
+    assert value(text, "arm A lost") == "13" and value(text, "gain").startswith("13 ")
+    assert value(text, "arm B") == "11 drafts, 3 decision items"
+    assert "about 14%" in value(text, "note on controls") and "stored as `yes`" in text  # the limit of `secret_text`
+    assert value(text, "findings, lowest/middle/highest") == "2/2/12"
+    assert value(text, "drafts, lowest/middle/highest") == "1/1/10"
+    assert value(text, "pB") == ("findings 2, answers needs a decision 1, answers put off 1, drafts 1, decision items 1, "
+                                 "confirmed 2, unparsed 0")
+    assert value(text, "cleared marks") == "none" and value(text, "packages left out") == "none"
+
+
+def test_result_files_of_runs_that_cannot_pass(tmp_path):
+    answers, ratings, _ = full()
+    cases = cases_for(answers, extra=[("pC", "stage2", ["pC/T1:1"])])
+    text, data, got = result(tmp_path / "stopped", answers, real_only(ratings, key(1)), cases)
+    assert (last(text), got["status"]) == ("FAIL", "stopped") and data["blocks"][1][0] == f"Pass lines: {STAGE_1_ONLY}"
+    head, _, rest = text.partition(f"## Pass lines: {STAGE_1_ONLY}\n")
+    assert all(f"\n- P{n}: " in rest.partition("\n## ")[0] for n in range(1, 6)) and "- P1" not in head
+    assert value(text, "packages left out") == "pB (stop rule), pC (stop rule)" and "- pB: " not in text
+    # no drafts: a complete run of decision items only
+    only = [decision(n) for n in range(1, 12)] + [decision(32, "2", "pB")]
+    rows = [row for each in only for row in both(each["finding_id"], each["stage"])]
+    text, _, got = result(tmp_path / "none", only, rows, cases_for(only))
+    assert (last(text), got["status"]) == ("FAIL", "complete")
+    assert "no drafts" in value(text, "P2") and "no drafts" in value(text, "P3")
+    # incomplete: 2 of 14 findings of stage 1 have no answer
+    short = cases_for(answers, extra=[("pZ", "stage1", ["pZ/T1:1", "pZ/T1:2"])])
+    text, _, got = result(tmp_path / "short", answers, ratings, short)
+    assert last(text) == "FAIL" and value(text, "result") == score.INCOMPLETE and "2 of 14 findings" in value(text, "reason")
+    # the warning of the controls
+    controls = [arow("pA/T2:1", "refuted"), arow("pA/T2:2", "refuted")]
+    more = ratings + both("pA/T2:1") + both("pA/T2:2")
+    text, _, got = result(tmp_path / "warn", answers + controls, more, cases_for(answers + controls))
+    assert got["controls"]["warn"] and "- warning controls: " in text
+    assert value(text, "control refuted") == "used 2, real by both readers 2, worth filing by both readers 2"
+
+
+def test_grades_are_information_only(tmp_path):
+    answers, ratings, cases = full()
+    seen = {}
+    for word in ("medium", "note"):
+        findings = [found(row["finding_id"], word) for row in answers]
+        text, _, got = result(tmp_path / word, answers, ratings, cases, findings=findings)
+        seen[word] = (last(text), got, value(text, "information, grade medium"), value(text, "information, grade note"))
+        assert all(f"- information, grade {each}: " in text for each in ("medium", "minor", "note", "low"))
+    assert seen["medium"][:2] == seen["note"][:2] and seen["medium"][0] == "PASS"
+    assert seen["medium"][2] == seen["note"][3] == "P1 12 confirmed, P2 7 of 11 worth filing, P3 1 repeats, P4 0, P5 0"
+    assert seen["medium"][3] == seen["note"][2] == "P1 0 confirmed, P2 0 of 0 worth filing, P3 0 repeats, P4 0, P5 0"
+
+
+def test_the_counts_beside_the_lines(tmp_path):
+    answers, ratings, _ = full()
+    more = [arow(key(70), "fixed", fix_kind="after-landing"),
+            arow(key(71), "needs a decision", group=key(71), fix_kind="before-landing"),  # raised: no count of `fixed`
+            draft(72, issue_number="7", issue_quote="q"), decision(73, answer="unanswered"),
+            arow(key(74), "needs a decision", group=key(74), proof="failed:quote")]
+    answers = answers + more
+    ratings = ratings + [row for each in more for row in both(each["finding_id"])]
+    cases = cases_for(answers)
+    cases.update(removed_by_floor=[["pOld", 3], ["pOlder", 5]], age_groups={"7-13": 5, "14-20": 2},
+                 stage_grade_counts={"kept": {"medium": 4, "note": 9}, "not_assessed": {"minor": 1}})
+    cases["packages"][0]["not_assessed"] = ["pA/T9:1"]
+    findings = [found(row["finding_id"]) for row in answers[:-1]] + [found(key(74), path="")]
+    text, _, got = result(tmp_path, answers, ratings, cases, findings=findings)
+    assert got["status"] == "complete"
+    assert value(text, "fixed by kind") == "before-landing 0, after-landing 1, code-removed 0"
+    assert drafts.recorded_count(answers) == 1 and value(text, "findings already recorded").startswith("1 (")
+    whole, first, second, _ = map(int, re.findall(r"\d+", value(text, "P1")))
+    assert whole == first + second == got["lines"]["confirmed"] == 15
+    assert value(text, "removed by the 7-day floor") == "2 (pOld, pOlder)"
+    assert value(text, "findings per age group") == "14-20 2, 7-13 5" and value(text, "findings not assessed") == "1"
+    assert value(text, "kept findings per grade") == "medium 4, note 9"
+    assert value(text, "not_assessed findings per grade") == "minor 1"
+    assert "kept findings of the cases file, answered or not" in value(text, "note on findings")
+    assert value(text, "needs a decision") == "6 of 19 (31.6%)" and value(text, "never answered").startswith("1 (")
+    assert value(text, "findings with an unresolved path") == "1" and value(text, "answers whose proof failed") == "1"
+    # no answer row at all raises nothing
+    text, _, got = result(tmp_path / "empty", [], [], {"packages": []})
+    assert value(text, "needs a decision") == "no answers" and last(text) == "FAIL" and "- warning unparsed" not in text
+
+
+def lined(unparsed):
+    """full() with made-up cases whose stage packages hold 100 lines in all, `unparsed` of them unparsed (2 in pB)."""
+    answers, ratings, cases = full()
+    first, second = cases["packages"]
+    first.update(not_assessed=[f"pA/T9:{n}" for n in range(84 - unparsed)], skipped={"dispute": 1, "superseded": 1},
+                 unparsed=[["notes.md", n] for n in range(unparsed - 2)])
+    second["unparsed"] = [["notes.md", 1], ["notes.md", 2]]
+    cases["packages"].append({"package": "pP", "role": "pilot", "kept": ["pP/T1:1"], "not_assessed": ["pP/T1:2"],
+                              "skipped": {"dispute": 3, "superseded": 0}, "unparsed": []})
+    return answers, ratings, cases
+
+
+def test_the_warning_of_unparsed_lines(tmp_path):
+    for folder, unparsed, percent, warned in (("six", 6, 5, True), ("five", 5, 5, False), ("rule", 6, 6, False)):
+        answers, ratings, cases = lined(unparsed)
+        rule = dict(RULE, unparsed_warn_percent=percent)
+        text, _, got = result(tmp_path / folder, answers, ratings, cases, rule=rule)
+        assert value(text, "unparsed lines") == f"{unparsed} of 100" and ("- warning unparsed: " in text) == warned
+        assert value(text, "pB").endswith("unparsed 2") and got["verdict"] == "PASS"
+    answers, ratings, cases = lined(6)
+    cases["packages"][-1]["unparsed"] = [["notes.md", n] for n in range(50)]  # a pilot package is in neither number
+    assert value(result(tmp_path / "pilot", answers, ratings, cases)[0], "unparsed lines") == "6 of 100"
+    text = result(tmp_path / "none", answers, ratings, {"packages": []})[0]
+    assert value(text, "unparsed lines") == "0 of 0" and "- warning unparsed" not in text
+
+
+def test_missing_usage_counts_are_printed_and_left_out(tmp_path):
+    answers, ratings, cases = full()
+    late = {"first_ts": "2026-12-26T10:00:30+00:00", "last_ts": "2026-12-26T10:02:00+00:00"}
+    rows = [call("c1"), call("c2", status="failed:not JSON", **late)]
+    text, _, got = result(tmp_path / "numbers", answers, ratings, cases, usage=rows)
+    assert value(text, "call c2") == "input 100, cache read 10, cache write 5, output 50, wall seconds 90.0"
+    assert value(text, "total") == "input 200, cache read 20, cache write 10, output 100, wall seconds 150.0"
+    assert value(text, "whole run seconds") == "120.0" and value(text, "failed calls") == "1, 1 failed:not JSON"
+    gone = dict.fromkeys(("input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens"), "missing")
+    rows[1] = call("c2", first_ts="", last_ts="", **gone)
+    text, _, other = result(tmp_path / "missing", answers, ratings, cases, usage=rows)
+    assert value(text, "call c2") == "input missing, cache read missing, cache write missing, output missing, wall seconds missing"
+    assert value(text, "total") == "input 100, cache read 10, cache write 5, output 50, wall seconds 60.0"
+    assert value(text, "whole run seconds") == "60.0" and value(text, "failed calls") == "0" and other == got
+    # the counts of a rows file that was read back are text
+    back = score.read_rows(score.write_rows(tmp_path / "usage.csv", "usage", rows, scan=fine))
+    assert value(result(tmp_path / "text", answers, ratings, cases, usage=back)[0], "total") == value(text, "total")
+
+
+def test_cleared_marks_stand_first(tmp_path):
+    answers, ratings, cases = full()
+    marked = change(ratings, key(2), "reader-1", serious="crash", concern="c")
+    marked = change(marked, key(11), "reader-2", serious="security", concern="c")
+    marked += [check(key(2)), check(key(11), reader="reader-1")]
+    text, _, got = result(tmp_path, answers, marked, cases)
+    block = text.partition("## Cleared marks\n")[2].partition("\n## Pass lines")[0]
+    want = {item_id(key(2)): f"draft, sources {key(2)}", item_id(key(11)): f"decision, sources {key(11)}"}
+    assert block.strip().split("\n") == [f"- {each}: {want[each]}" for each in sorted(want)]
+    assert got["verdict"] == "PASS" and got["lines"]["p5"] == 0
+
+
+def test_a_joined_draft_counts_to_the_package_of_its_first_source(tmp_path):
+    answers, ratings, _ = full()
+    answers = answers + [draft(80), arow("pQ/T1:1", "put off", group=key(80))]
+    text, _, _ = result(tmp_path, answers, ratings + both(key(80)), cases_for(answers))
+    assert "drafts 11, " in value(text, "pA") and "answers put off 1, drafts 0, " in value(text, "pQ")
+    assert value(text, "findings, lowest/middle/highest") == "1/2/13"  # the middle of three packages
+
+
+def test_row_files_are_masked_and_scanned(tmp_path):
+    rows = [draft(1, reason=f"it holds {TOKEN}"), draft(2, reason='a, b\nand "c"'), draft(3, reason="one\r\ntwo\rthree")]
+    path = tmp_path / "answers.csv"
+    assert score.write_rows(path, "answer", rows, scan=fine) == path and names(tmp_path) == ["answers.csv"]
+    back = score.read_rows(path)
+    assert TOKEN not in path.read_text(encoding="utf-8") and back[1:] == rows[1:]
+    assert [list(row) for row in back] == [list(schema.ANSWER_FIELDS)] * 3
+    assert back[0] == dict(rows[0], reason=back[0]["reason"]) and back[0]["reason"].startswith("it holds ")
+    path.unlink()
+    for replies, words in (([HIT, (0, ""), (0, ""), HIT], "rows flagged alone: 3"),
+                           ([HIT, (0, ""), (0, ""), (0, "")], "no row is flagged alone"), ([(2, "")], "exit 2")):
+        with pytest.raises(RuntimeError) as caught:
+            score.write_rows(path, "answer", rows, scan=scanner(*replies))
+        said = str(caught.value)
+        assert words in said and TOKEN not in said and names(tmp_path) == []
+        assert (HIT[1] in said) == (words != "exit 2")
+    score.write_rows(path, "answer", rows)  # the repository's own comment scan
+    assert score.read_rows(path) == back
+
+
+def test_result_files_are_all_written_or_none(tmp_path):
+    answers, ratings, cases = full()
+    got = score.outcome(answers, ratings, cases, RULE)
+    for scan in (lambda path: HIT, scanner((0, ""), HIT), scanner((0, ""), (0, ""), (2, ""))):
+        with pytest.raises(RuntimeError):
+            score.write_result(tmp_path, got, answers, ratings, [], [], [], cases, RULE, scan=scan)
+        assert names(tmp_path) == []
+    rows = [drow(key(1), problem=f"it prints {TOKEN}")]
+    score.write_result(tmp_path, got, answers, ratings, [], rows, [], cases, RULE)  # the repository's own comment scan
+    texts = [path.read_text(encoding="utf-8") for path in tmp_path.iterdir()]
+    assert len(texts) == 3 and not any(TOKEN in text for text in texts) and "it prints " in "".join(texts)
+
+
+def test_score_has_one_writer():
+    text = (HERE / "score.py").read_text(encoding="utf-8")
+    assert text.count(".write_text(") == 1 and ".write_bytes(" not in text and "open(" not in text
+
+
+def test_the_file_of_drafts_worth_filing(tmp_path):
+    answers, ratings, cases = full()
+    ratings = change(change(ratings, key(7), "reader-1", worth_filing="yes"), key(2), "reader-1", secret_text="yes")
+    rows = [drow(key(n)) for n in (1, 2, 7)] + [drow(key(31, "pB"), "2")]
+    result(tmp_path, answers, ratings, cases, draft_rows=rows)
+    text = (tmp_path / "drafts-worth-filing.md").read_text(encoding="utf-8")
+    assert f"title of {key(1)}" in text and rows[0]["draft_id"] in text and f"title of {key(31, 'pB')}" in text
+    assert "- quote: quoted from src/b.py: the kept words\n" in text
+    assert f"title of {key(2)}" not in text and f"title of {key(7)}" not in text  # a secret mark, one reader only
+    assert all(f"- {name}: " in text for name in ("problem", "consequence", "path", "lines"))
