"""Runs the code for each statement of the section "The repeat rows" of LEFT-OUT-RULES.md."""

import hashlib
import json
import tempfile
from pathlib import Path

from ftd import disprove, rows
from sample import DIFF, TASK
from test_calls import served
from test_rows import FOUND, GUARDED, KEPT, script, sent, two_step
from test_rows_review import BLOCKS, FINDING, build, case
from test_run_call import Fake
from test_run_step import answer


def fresh():
    return Path(tempfile.mkdtemp(dir="/tmp/ic1671"))


def saved(folder, arm):
    return json.loads((folder / f"private/findings/s1-{arm}-r1.json").read_text())


def one_step(text):
    folder = fresh()
    return folder, build(folder, Fake(answer("m1", text)))[0]


# P2: the attempt used is listed; other attempts are summed, null when unknown
row = build(fresh(), Fake(answer("m1", BLOCKS)))[0]
assert (len(row["calls"]), row["invalid_attempt_tokens"]) == (1, 0)
row = build(fresh(), Fake(answer("m1", "junk"), answer("m2", "junk")))[0]
assert [c["ask"] for c in row["calls"]] == [1, 2]
assert len(build(fresh(), Fake(answer("m1", rc=124)))[0]["calls"]) == 1
outside = build(fresh(), Fake(answer("m1", BLOCKS, log=served("other"))))[0]
assert outside["calls"] == [] and outside["invalid_attempt_tokens"] > 0
assert build(fresh(), Fake({"no_program": True}))[0]["invalid_attempt_tokens"] is None

# P3: null results and no findings, except after a failed disprove step
assert (outside["outcome"], outside["blocked"], outside["place_match"], outside["findings"]) == (None, None, None, [])
row = two_step(fresh(), script(f"{FOUND}\n{GUARDED}", "junk", "junk"))[0]
assert row["status"]["state"] == "failed" and row["outcome"] is None
assert [(f["id"], f["outcome"]) for f in row["findings"]] == [("F1.1", None), ("F1.2", None)]

# P4: the start time of the first call, and the same row when built again
folder = fresh()
first = two_step(folder, script(FOUND, KEPT))[0]
timing = json.loads((folder / "private/runs/B/s1/r1/find-1/eval/timing.json").read_text())
assert first["started"] == timing["started_at"]
again = Fake()
assert two_step(folder, again)[0] == first and again.launches == 0

# P5, P6, P7
_, row = one_step(f"T1.AC1 unmet src/a.py:2 F1.1\n{FINDING}\n{FINDING.replace('boom', 'bang')}")
assert [f["id"] for f in row["findings"]] == ["F1.1", "F1.2"]
folder, row = one_step(BLOCKS)
assert row["findings"][0]["claim_sha256"] == hashlib.sha256(b"boom\nsrc/a.py:2").hexdigest()
assert saved(folder, "A") == {"F1.1": {"claim": "boom", "place": "src/a.py:2", "fix": "mend it"}}

# P8: the disprove step gets the criteria of the brief
folder = fresh()
two_step(folder, script(FOUND, KEPT))
assert "Acceptance criteria:\n- AC1: The second line is upper case." in sent(folder)

# P9: a protected finding is refused by the prompt builder, and the row function does not catch the refusal
protected = {"id": "F1.1", "raw": "safety=y", "safety_tag": True}
try:
    disprove.build_prompt("{findings}{blocks}{criteria}", [protected], DIFF, "c", ["x"])
    raise AssertionError("P9: not refused")
except disprove.DisproveError:
    pass
real = disprove.build_prompt


def refuse(*_):
    raise disprove.DisproveError("made up")


disprove.build_prompt = refuse
try:
    two_step(fresh(), script(FOUND, KEPT))
    raise AssertionError("P9: the run went on")
except disprove.DisproveError:
    pass
finally:
    disprove.build_prompt = real

# P10: seen identifiers are used, returned and left unchanged
seen = {"old"}
assert two_step(fresh(), script(FOUND, KEPT), seen=seen)[1] == {"m1", "m2"} and seen == {"old"}
assert two_step(fresh(), script(FOUND, KEPT), seen={"m2"})[0]["status"]["reason"] == "repeated_id"


# P11: later lines belong to the claim, up to a finding line, a mark line or wrapped finding ids
def claim(*lines):
    folder, _ = one_step("\n".join([f"T1.AC1 unmet src/a.py:2 F1.1\n{FINDING}", *lines]))
    return saved(folder, "A")["F1.1"]["claim"]


assert claim("and more") == "boom and more"
assert claim(FINDING.replace("F1.1", "F1.2").replace("boom", "bang"), "after") == "boom"
assert claim("T1.AC2 met src/a.py:1", "after") == "boom"
assert claim("F1.1", "after") == "boom"

# P12: the tag is removed before the claim is hashed and saved
folder, row = one_step(f"{BLOCKS} safety=y")
assert saved(folder, "A")["F1.1"]["claim"] == "boom"
assert row["findings"][0]["claim_sha256"] == hashlib.sha256(b"boom\nsrc/a.py:2").hexdigest()

# known limits
assert claim("thread safety: no lock is held") == "boom thread lock is held"
assert claim('safety="y"') == 'boom safety="y"' and claim("safety=<y>") == "boom safety=<y>"
assert claim("That is all.") == "boom That is all."
assert claim("two  spaces") == "boom two spaces"
folder = fresh()
task = TASK.replace("Make the second", "See Acceptance criteria: below. Make the second")
two_step(folder, script(FOUND, KEPT), rows.Case(case().record, task, DIFF))
assert "Criteria of the task: \nAcceptance criteria: below. Make the second" in sent(folder)

print("every statement holds")
