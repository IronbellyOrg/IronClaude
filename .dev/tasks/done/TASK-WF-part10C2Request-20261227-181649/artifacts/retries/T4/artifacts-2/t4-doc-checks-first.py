"""Runs each code statement of the section "The repeat rows" of LEFT-OUT-RULES.md."""

import hashlib
import inspect

from ftd import calls, disprove, rows
from ftd.reply import parse_review
from sample import DIFF


def entry(ask, attempt, tokens=1):
    return {"ask": ask, "attempt": attempt, "tokens": {"input": tokens}}


def finding(claim):
    line = f"F1.1 ac=T1.AC1 at=src/a.py:2 anchor=x chk=y,n,n,n family=f fix=mend: {claim}"
    return parse_review(f"T1.AC1 unmet a.py:1 F1.1\n{line}").findings[0]


def claim(text):
    return rows.private_text(finding(text))["claim"]


step = calls.StepResult(None, [entry(1, 1), entry(1, 2)], None, None)
assert rows.split_calls(step) == ([entry(1, 2)], [entry(1, 1)]), "P2 used attempt"
assert rows.invalid_tokens([entry(1, 1, 3)]) == 3 and rows.invalid_tokens([entry(1, 1, None)]) is None, "P2 tokens"
source = inspect.getsource(rows)
assert 'dict.fromkeys(("outcome", "blocked", "place_match"))' in source, "P3 null results"
assert '"started_at"' in source, "P4"
assert [f["id"] for f in rows.renumber([{"id": "F1.1"}, {"id": "F1.1"}])] == ["F1.1", "F1.2"], "P5"
short = rows.short_finding(finding("boom"), "blocking", [], None, {})
assert short["claim_sha256"] == hashlib.sha256(b"boom\nsrc/a.py:2").hexdigest(), "P6"
assert 'Path(study.private) / "findings" / f"{case.record[\'id\']}-{arm}-r{repeat}.json"' in source, "P7"
assert 'brief[brief.index("Acceptance criteria:") :]' in source, "P8"
assert "raise DisproveError" in inspect.getsource(disprove.build_prompt), "P9"
assert "except disprove.DisproveError" not in source, "P9 not caught"
assert "seen.add" not in source and "seen.update" not in source, "P10"
assert claim("boom\nand more") == "boom and more", "P11"
assert claim("boom safety=y") == "boom", "P12"
assert claim("thread safety: no lock is held") == "thread lock is held", "limit: ordinary words"
assert claim('boom safety="y"') == 'boom safety="y"' and claim("boom safety=<y>") == "boom safety=<y>", "limit: quoted"
assert claim("boom\nThat is all.") == "boom That is all.", "limit: closing text"
assert claim("two  spaces") == "two spaces", "limit: spaces"
text = "see Acceptance criteria: below\n\nAcceptance criteria:\n- AC1: x"
assert text[text.index("Acceptance criteria:") :].startswith("Acceptance criteria: below"), "limit: criteria"
print("every statement holds")
