"""Runs the code for each sentence of the section "The repeat rows" of LEFT-OUT-RULES.md.

Every sentence is paired with its own run; text of the section with no pair fails the script.
"""

import hashlib
import json
import re
import tempfile
from pathlib import Path

from ftd import disprove, protect, rows
from sample import DIFF, TASK
from test_calls import served, stream
from test_rows import FOUND, GUARDED, KEPT, script, sent, two_step
from test_rows_review import BLOCKS, FINDING, build, case
from test_run_call import Fake
from test_run_step import answer

MARKED = "T1.AC1 unmet src/a.py:2 F1.1"
BROKEN = f"{FOUND}\n{GUARDED}"


def fresh():
    return Path(tempfile.mkdtemp())


def saved(folder, arm, repeat=1):
    return json.loads((folder / f"private/findings/s1-{arm}-r{repeat}.json").read_text())


def one_step(text, **how):
    folder = fresh()
    return folder, build(folder, Fake(answer("m1", text)), **how)[0]


def claim(*lines):
    """The saved claim when `lines` follow the finding line of today's review."""
    return saved(one_step("\n".join([MARKED, FINDING, *lines]))[0], "A")["F1.1"]["claim"]


def fix(text):
    folder = one_step(f"{MARKED}\n{FINDING.replace('mend it', text)}")[0]
    return saved(folder, "A")["F1.1"]["fix"]


def digest(text=b"boom\nsrc/a.py:2"):
    return hashlib.sha256(text).hexdigest()


def used_attempts():
    row = build(fresh(), Fake(answer("m1", BLOCKS)))[0]
    assert (len(row["calls"]), row["calls"][0]["attempt"]) == (1, 1)
    row = build(fresh(), Fake(answer("m1", "junk"), answer("m2", "junk")))[0]
    assert [c["ask"] for c in row["calls"]] == [1, 2]
    assert len(build(fresh(), Fake(answer("m1", rc=124)))[0]["calls"]) == 1


def other_attempts_are_summed():
    row, ids = build(fresh(), Fake(answer("m1", BLOCKS, log=served("other")), answer("m2", BLOCKS)))
    assert ([c["attempt"] for c in row["calls"]], row["invalid_attempt_tokens"], ids) == ([2], 5009, {"m1", "m2"})


def unknown_counter():
    fake = Fake({"stream": stream(usage=None, message_id="m1")}, answer("m2", BLOCKS))
    row = build(fresh(), fake)[0]
    assert ([c["attempt"] for c in row["calls"]], row["invalid_attempt_tokens"]) == ([2], None)


def failed_rows():
    return [
        build(fresh(), Fake(answer("m1", "junk"), answer("m2", "junk")))[0],
        two_step(fresh(), script("junk", "junk"))[0],
        two_step(fresh(), script(BROKEN, "junk", "junk"))[0],
    ]


def null_results():
    for row in failed_rows():
        assert row["status"]["state"] == "failed"
        assert (row["outcome"], row["blocked"], row["place_match"]) == (None, None, None)
        if row["arm"] == "B":
            assert row["b_today"] == {"blocked": None, "place_match": None}


def findings_of_failed_rows():
    today, find, second = failed_rows()
    assert today["findings"] == [] and find["findings"] == []
    assert [(f["id"], f["outcome"]) for f in second["findings"]] == [("F1.1", None), ("F1.2", None)]


def start_time():
    for arm, step, function, fake in (
        ("A", "review", build, Fake(answer("m1", BLOCKS))),
        ("B", "find", two_step, script(FOUND, KEPT)),
    ):
        folder = fresh()
        row = function(folder, fake)[0]
        timing = json.loads((folder / f"private/runs/{arm}/s1/r1/{step}-1/eval/timing.json").read_text())
        assert row["started"] == timing["started_at"]


def built_again():
    for function, fake in (
        (build, Fake(answer("m1", BLOCKS))),
        (two_step, script(FOUND, KEPT)),
        (build, Fake(answer("m1", "junk"), answer("m2", "junk"))),
    ):
        folder, again = fresh(), Fake()
        first = function(folder, fake)[0]
        assert function(folder, again)[0] == first and again.launches == 0


def three_of_one_group():
    text = "\n".join([MARKED, FINDING, FINDING.replace("boom", "bang"), FINDING.replace("F1.1", "F1.2")])
    return one_step(text)[1]["findings"]


def both_kept():
    assert len(three_of_one_group()) == 3


def later_number():
    assert [f["id"] for f in three_of_one_group()] == ["F1.1", "F1.3", "F1.2"]


def claim_hash():
    assert one_step(BLOCKS)[1]["findings"][0]["claim_sha256"] == digest()


def private_file():
    assert saved(one_step(BLOCKS)[0], "A") == {"F1.1": {"claim": "boom", "place": "src/a.py:2", "fix": "mend it"}}
    folder = fresh()
    two_step(folder, script(BROKEN, KEPT), repeat=2)
    assert sorted(saved(folder, "B", 2)) == ["F1.1", "F1.2"]


def criteria_sent():
    folder = fresh()
    two_step(folder, script(FOUND, KEPT))
    assert "Acceptance criteria:\n- AC1: The second line is upper case." in sent(folder)


def builder_refuses():
    finding = {"id": "F1.1", "raw": "F1.1 boom", "safety_tag": False, "file": "src/a.py", "line": 2, "fix": "mend it"}
    for text in ("boom chk=y,n,n,n", "boom safety=y"):
        given = {**finding, "text": text}
        assert protect.signals(given, []) == []
        try:
            disprove.build_prompt("{findings}{blocks}{criteria}", [given], DIFF, "c", [])
            raise AssertionError("not refused")
        except disprove.DisproveError as error:
            assert "would hold an answer or a safety tag" in str(error)


def refusal_is_not_caught():
    real = disprove.build_prompt

    def refuse(*_):
        raise disprove.DisproveError("made up")

    disprove.build_prompt = refuse
    try:
        two_step(fresh(), script(FOUND, KEPT))
        raise AssertionError("a row came back")
    except disprove.DisproveError:
        pass
    finally:
        disprove.build_prompt = real


def seen_is_used():
    assert build(fresh(), Fake(answer("m1", BLOCKS)), seen={"m1"})[0]["status"]["reason"] == "repeated_id"
    assert two_step(fresh(), script(FOUND, KEPT), seen={"m2"})[0]["status"]["reason"] == "repeated_id"


def own_identifiers():
    assert build(fresh(), Fake(answer("m1", BLOCKS)), seen={"old"})[1] == {"m1"}
    assert two_step(fresh(), script(FOUND, KEPT), seen={"old"})[1] == {"m1", "m2"}


def later_lines():
    assert claim("and more") == "boom and more"
    assert claim(FINDING.replace("F1.1", "F1.2"), "after") == "boom"
    assert claim("F1.1 resolved", "after") == "boom"
    assert claim("T1.AC2 met src/a.py:1", "after") == "boom"
    assert claim("(F1.1)", "after") == "boom"


def tag_removed():
    for tail in ("safety=y", "**Safety:** Yes", "safety = `no`"):
        folder, row = one_step("\n".join([MARKED, FINDING, tail]))
        assert saved(folder, "A")["F1.1"]["claim"] == "boom"
        assert row["findings"][0]["claim_sha256"] == digest()
    assert fix("mend it safety=y") == "mend it"
    folder = fresh()
    two_step(folder, script(f"{FOUND}\nsafety=y", KEPT))
    assert saved(folder, "B")["F1.1"]["claim"] == "boom"


def ordinary_words_are_cut():
    assert claim("thread safety: no lock is held") == "boom thread lock is held"


def quoted_values_stay():
    for tail in ('safety="y"', "safety='y'", "safety=<y>"):
        assert claim(tail) == f"boom {tail}"


def closing_line_joins():
    assert claim("That is all.") == "boom That is all."


def spaces_collapse():
    assert claim("two  spaces") == "boom two spaces" and fix("mend  it") == "mend it"


def first_place_of_the_words():
    folder = fresh()
    task = TASK.replace("Make the second", "See Acceptance criteria: below. Make the second")
    two_step(folder, script(FOUND, KEPT), rows.Case(case().record, task, DIFF))
    assert "Acceptance criteria: below. Make the second" in sent(folder).partition("Criteria of the task:")[2]


PAIRS = [
    ("A row lists, for each ask, the attempt the repeat used: the last one of an ask that was valid, unreadable or lost to the time limit.", used_attempts),
    ("The tokens of every other attempt are summed in `invalid_attempt_tokens`.", other_attempts_are_summed),
    ("It is null when a counter of one of those attempts is unknown.", unknown_counter),
    ("A failed repeat stores null results.", null_results),
    ("Its findings are empty, except when the find reply was read and the disprove step then failed: the row keeps those findings with no ruling.", findings_of_failed_rows),
    ("`started` is the `started_at` of `eval/timing.json` of the repeat's first unit.", start_time),
    ("A row built again from the same finished calls is equal.", built_again),
    ("In today's review, two findings of one id are both kept.", both_kept),
    ("The later one gets the lowest number of that group that no finding of the reply uses.", later_number),
    ("`claim_sha256` is the sha256 of the claim text, a newline and the place.", claim_hash),
    ("The claim, place and fix of each finding of a row are saved in `findings/<case>-<arm>-r<repeat>.json` under the private study folder.", private_file),
    ("The disprove step gets the acceptance criteria of the task brief.", criteria_sent),
    ("`disprove.build_prompt` raises `DisproveError` when the findings section would hold an answer or a safety tag.", builder_refuses),
    ("`disprove_row` does not catch that error and returns no row.", refusal_is_not_caught),
    ("Each row function takes the reply identifiers already seen, and a used reply with one of them fails the repeat as `repeated_id`.", seen_is_used),
    ("It returns the identifiers of its own calls.", own_identifiers),
    ("In today's review, the lines after a finding line belong to its claim, up to the next line that starts with a finding id, is a mark line or is a line of wrapped finding ids.", later_lines),
    ("`safety`, then `=` or `:`, then `y`, `n`, `yes` or `no` as a whole word (any letter case, with spaces, bold or code marks) is removed from the claim before it is hashed, and from the claim and fix before they are saved.", tag_removed),
    ("Removing the tag also cuts ordinary words of the same shape, such as `thread safety: no lock is held`.", ordinary_words_are_cut),
    ("A tag whose value is in double quotes, single quotes or angle brackets is not removed.", quoted_values_stay),
    ("A plain line of closing text after the last finding of today's review becomes part of that claim.", closing_line_joins),
    ("Runs of spaces in a claim or fix are collapsed, also where there was no tag.", spaces_collapse),
    ("The criteria start at the first place the words `Acceptance criteria:` appear in the brief.", first_place_of_the_words),
]

text = (Path(rows.__file__).resolve().parents[1] / "LEFT-OUT-RULES.md").read_text()
left = text.partition("## The repeat rows")[2]
for sentence, check in PAIRS:
    assert left.count(sentence) == 1, sentence
    left = left.replace(sentence, "")
    check()
    print("holds:", check.__name__)
left = left.replace("These are the decisions P2 to P12 of the plan of part 10, second change. They are not owner rulings.", "")
left = re.sub(r"(?m)^-(?: P\d+:)?|Known limits:", "", left)
assert not left.strip(), f"text with no run: {left.strip()}"
print("every statement holds")
