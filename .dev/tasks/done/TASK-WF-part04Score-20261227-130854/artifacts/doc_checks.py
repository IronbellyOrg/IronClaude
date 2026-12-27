"""Check each statement of "The result file and the scorer command" in LEFT-OUT-RULES.md on made-up records.

Run from the repository root: uv run python <this file>
"""

import json
import os
import sys
import tempfile
import io
from pathlib import Path

F = Path.cwd() / ".dev/eval-workspaces/exp-find-then-disprove"
sys.path[:0] = [str(F), str(F / "tests")]

from ftd import passrule, result, robustness, score  # noqa: E402
from test_counts import ROOT, STUDY, Made, call, clean, planted  # noqa: E402
from test_result import counts, items, protected, render, runs, table  # noqa: E402
from test_score import Saved  # noqa: E402
from test_verdict import baseline, check  # noqa: E402


def say(clause, ok):
    print(("ok   " if ok else "FAIL ") + clause)
    if not ok:
        raise SystemExit(f"statement check failed: {clause}")


sys.stderr = io.StringIO()  # the refusals under test print their reason there; a failed check raises and still exits 1


def saved():
    return Saved(Path(tempfile.mkdtemp(dir="/tmp")))


s = saved()
s.json("freeze", {"study": STUDY, "root_hash": ROOT, "extra": [1]})
say("P1 extra freeze keys are ignored", s.run() == 0)
s.json("freeze", {"study": 1, "root_hash": ROOT})
say("P1 study must be a text", s.run() == 2)

s = saved()
(s.markers / "not-json.txt").write_text("x")
for name, text in (("s0", "a\nFAIL\n"), ("s2", "a\n")):
    (s.results / name).mkdir()
    (s.results / name / "result.md").write_text(text)
    (s.markers / f"{name}.json").write_text(json.dumps({"study": name}))
s.older()
say("P2 only .json marker files are read", s.run() == 0)
text = s.out.read_text()
say("P2 a verdict word on the last line is the outcome, else no result", "- s0: FAIL\n" in text and "- s2: no result\n" in text)
say("P2 the scored study takes this verdict, not the old file", f"- {STUDY}: PASS\n" in text)

made = Made(planted("p1"), clean("c1"))
made.find("p1", "B", outcome="disproved", answer=None, grade="blocking")
made.labels.clear()
for repeat in (1, 2, 3):
    made.label("p1", "B", repeat, "F1", "no")
say("P3 find-only catches by place, whatever the label says", counts(render(made), "find-only")[0] == "1 of 1")

made = Made(planted("p1"), clean("c1"))
made.find("p1", "B", outcome="unproven", answer="no")
made.find("c1", "B", outcome="unproven", answer=None)
text = render(made)
say("P4 a B-today catch needs yes", counts(text, "B-today")[0] == "0 of 1")
say("P4 a B-today block on a clean case needs no label", counts(text, "B-today")[1] == "1 of 1")

made = Made(planted("p1"))
made.rows["p1", "A", 1]["calls"][0]["tokens"] = {"input": 1, "cache_read": 2, "cache_write": 3, "output": 4}
made.rows["p1", "A", 2]["calls"][0].update(timed_out=True, seconds=None)
made.rows["p1", "A", 2]["calls"][0]["tokens"]["input"] = None
text = render(made)
say("P5 in is input plus both cache counters, out is output, one decimal", runs(text, "p1", "A", 1)[2:5] == ["6", "4", "1.0"])
say("P5 an unknown counter or time shows unknown", runs(text, "p1", "A", 2)[2:5] == ["unknown", "unknown", "unknown"])

made = Made(planted("p1"), planted("p2"), clean("c1"))
made.find("p1", "B")
made.fail("p1", "B", 1)
made.fail("p1", "B", 2)
made.fail("c1", "B", 1)
made.fail("c1", "B", 2)
made.fail("p2", "A", 3, "outside")
text = render(made)
for method in ("B-today", "find-only"):
    say(f"P6 {method} uses counted cases, 2 of 3 and failed values", counts(text, method)[:2] == ["0 of 1", "1 of 1"])
say("P6 place-only does too", table(text, "Catches by place only", "method")[("B",)] == ["0 of 1"])

made = Made(planted("p1", safety=True), planted("p2"))
made.find("p1", "B", repeats=(3,), outcome="disproved", answer="no")
made.find("p2", "B", repeats=(1,), outcome="disproved", answer=None)
made.find("p1", "B", repeats=(2,), line=99, claim="far", answer=None)
made.fail("p1", "A", 1, "outside")
say("P7 unprotected, accepted place, planted security, any repeat, left-out cases too",
    items(made, "Protection escapes") == ["- p1, repeat 3, finding F1"])

s = saved()
s.write("checks", [check("before-call", passed=False)])
for name in ("cases", "rows", "labels", "rule"):
    s.paths[name].write_text("{broken\n")
say("P8 broken case, row, label and rule files are never opened", s.run() == 0)

made = Made(planted("p1"))
made.rows["p1", "A", 1]["invalid_attempt_tokens"] = 30
made.rows["p1", "B", 1]["invalid_attempt_tokens"] = 1
lines = items(made, "Tokens of attempts lost to an outside fault")
say("P9 summed per arm and added to both totals", lines[-1] == "- token ratio B to A with them: 1.016")
made.rows["p1", "A", 2]["invalid_attempt_tokens"] = None
say("P9 an unknown count gives cannot be computed", items(made, "Tokens of attempts lost to an outside fault")[-1].endswith("cannot be computed"))
for repeat in (1, 2, 3):
    made.rows["p1", "A", repeat]["calls"][0]["tokens"]["input"] = 0
    made.rows["p1", "A", repeat]["invalid_attempt_tokens"] = 1
say("P9 a first total of 0 gives cannot be computed", items(made, "Tokens of attempts lost to an outside fault")[-1].endswith("cannot be computed"))

say("P10 the line before last is the reason", render(baseline()).split("\n")[-3].startswith("Reason: "))
say("P10 a ratio is cut", result._ratio(2, 3) == "0.666")

for label, change, code in (
    ("P11 exit 1 is no verdict", lambda s: s.paths["labels"].write_text(""), 1),
    ("P11 bad input exits 2", lambda s: s.paths["rows"].write_text("x\n"), 2),
    ("P11 contradicting records exit 2", lambda s: s.write("checks", [check("start", study="s9")]), 2),
    ("P11 a missing folder exits 2", lambda s: setattr(s, "markers", s.markers / "no"), 2),
):
    s = saved()
    change(s)
    say(label, s.run() == code and not s.out.exists())
s = saved()
keep = robustness.verdict
robustness.verdict = lambda *_: 1 / 0
say("P11 any other error exits 2", s.run() == 2 and not s.out.exists())
robustness.verdict = keep
s = saved()
os.symlink(s.paths["rows"], s.results / "to-rows")
for label, out in (
    ("an input file", s.paths["cases"]), ("a marker file", s.markers / "one.json"),
    ("another study's result", s.results / "s0" / "result.md"), ("a link inside the results folder", s.results / "to-rows"),
    ("another name in the study's folder", s.results / STUDY / "other.md"),
):
    say(f"P11 --out as {label} is refused", s.run(out) == 2)

s = saved()
s.json("rule", {**passrule.RULE, "catch_margin": 2})
say("P12 the used numbers are printed", s.run() == 0 and "- catch_margin: 2\n" in s.out.read_text())
s.json("rule", {**passrule.RULE, "catch_margin": True})
say("P12 true is not a number", s.run() == 2)

made = Made(planted("p1"), clean("c1"), planted("p2"))
made.fail("p1", "A", 1)
made.fail("c1", "A", 1)
made.fail("p2", "B", 1, "outside")
made.rows["p2", "A", 1]["calls"] = [call("review", tokens=999)]
text = render(made)
say("P13 own failure: blocked, not caught, marked", runs(text, "p1", "A", 1)[:2] == ["yes", "no"] and runs(text, "p1", "A", 1)[5] == "own failure")
say("P13 own failure on a clean case is blocked", runs(text, "c1", "A", 1)[:2] == ["yes", "-"])
say("P13 a valid run of a left-out case shows its values", runs(text, "p2", "A", 1)[2] == "999" and runs(text, "p2", "A", 1)[5] == "left out")
say("P13 totals cover counted cases", table(text, "Totals", "method")[("A",)][3] == "60")

for arm, step in (("A", "review"), ("B", "find"), ("B", "disprove")):
    for cls in ("valid", "own"):
        made = Made(planted("p1"))
        made.find("p1", "B", repeats=(1,), grade="note")
        if cls == "own":
            made.fail("p1", arm, 1)
        made.rows["p1", arm, 1]["calls"] = [c for c in made.rows["p1", arm, 1]["calls"] if c["step"] != step]
        try:
            made.count()
            stopped = False
        except robustness.ScoreError:
            stopped = True
        # the last case is the known limit: a failed run does not say which step failed
        say(f"P14 {cls} arm {arm} without {step}: {'stops' if stopped else 'is counted'}",
            stopped is not (cls == "own" and step == "disprove"))
made = Made(planted("p1"))
protected(made, "p1", 1, "note", False)
made.rows["p1", "B", 1]["calls"] = [call("find")]
say("P14 only protected findings ask for no disprove call", made.count() is not None)

for count, rule, warned in ((15, passrule.RULE, False), (14, passrule.RULE, True)):
    made = Made(*[planted(f"p{n:02}", safety=n < 5) for n in range(count)], *[clean(f"c{n:02}") for n in range(count)])
    say(f"limit: {count}+{count} cases warn={warned} and still give a verdict",
        (items(made, "Warnings")[0] != "none") is warned and render(made, rule=rule).endswith(("PASS\n", "FAIL\n")))
for label, name, value in (
    ("P1 a freeze file that is no object exits 2", "freeze", [1]),
    ("P1 root_hash must be a text", "freeze", {"study": STUDY, "root_hash": 1}),
    ("P12 false is not a number", "rule", {**passrule.RULE, "security_miss_max": False}),
):
    s = saved()
    s.json(name, value)
    say(label, s.run() == 2 and not s.out.exists())
s = saved()
(s.markers / "one.json").write_text(json.dumps({"name": "s0"}))
say("P2 a marker without study is refused", s.run() == 2)
s = saved()
s.older()
say("P11 the scored study's own result.md is written", s.run() == 0 and s.out.read_text().endswith("PASS\n"))

made = Made(planted("p1"))
made.find("p1", "B", grade="minor", outcome="kept", answer="yes")
say("P3 a finding not graded blocking is not counted by find-only", counts(render(made), "find-only")[0] == "0 of 1")
made = Made(planted("p1"))
made.find("p1", "B", outcome="unproven", answer="yes")
say("P4 with yes B-today catches", counts(render(made), "B-today")[0] == "1 of 1")

made = Made(planted("p1", safety=True))
protected(made, "p1", 1, "note", False)
say("P7 a protected finding is no escape", items(made, "Protection escapes") == ["none"])

made = Made(planted("p1"))
made.rows["p1", "A", 1]["invalid_attempt_tokens"] = 30
made.rows["extra"] = {**made.rows["p1", "A", 2], "scored": False, "invalid_attempt_tokens": 500}
say("P9 only scored rows are summed",
    items(made, "Tokens of attempts lost to an outside fault")[0] == "- A: 30 known tokens, 0 unknown counts")

made = Made(planted("p1"))
made.rows["p1", "A", 2]["calls"][0]["timed_out"] = True
made.rows["p1", "A", 2]["calls"][0]["tokens"]["input"] = None
say("P13 totals include stand-ins", table(render(made), "Totals", "method")[("A",)][2:4] == ["10", "30"])

made = Made(planted("p1"), planted("p2"))
made.fail("p1", "B", 1, "outside")
made.rows["p1", "B", 1]["calls"] = []
say("P14 a run lost to an outside fault needs no call", made.count() is not None)

text = render(baseline(), rule={**passrule.RULE, "catch_margin": 1})
say("limit: a changed pass rule warns and still gives a verdict",
    "- The pass-rule numbers differ from the frozen pass rule." in text and text.endswith("PASS\n"))
print("all statements checked")
