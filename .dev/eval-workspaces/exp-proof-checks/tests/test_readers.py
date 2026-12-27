"""The blind readers, with a fake caller only: no model call."""

import json
import re

import common
import pytest

RULE = common.load_rule(common.ROOT / "rules" / "shared.json")
FIRST, SECOND, THIRD, STAND_IN = (RULE["readers"][s] for s in ("first", "second", "third", "stand_in"))
FIELDS = ("shown", "description", "meaning", "history")


@pytest.fixture
def readers():
    import readers

    return readers


def item(name, control=None, history="we saw it   in review", **more):
    return {"id": f"id-{name}", "case": f"hook@{name}", "shown": f"diff {name}", "description": "a change",
            "meaning": "a real problem", "history": history, "control": control, **more}


CONTROLS = [item(f"yes{n}", "real") for n in range(5)] + [item(f"no{n}", "harmless") for n in range(5)]


class Fake:
    """Answers every item by its name; `plan[(model, name)]` changes an answer, `spoil` the whole reply."""

    def __init__(self, plan=None, spoil=None, usd=0.0):
        self.plan, self.spoil, self.usd, self.calls = plan or {}, spoil or (lambda m, names, reply: reply), usd, []

    def __call__(self, model, prompt):
        names = re.findall(r"^diff (\S+)", prompt, re.M)
        self.calls.append((model, names, prompt))
        items = [{"n": n, "real": "no" if name.startswith("no") else "yes", "caught": "no", "quote": "",
                  "reason": "r", **self.plan.get((model, name), {})} for n, name in enumerate(names, 1)]
        reply = {"text": json.dumps({"items": items}), "served": model, "tokens_in": 1, "tokens_out": 2, "usd": self.usd}
        return self.spoil(model, names, reply)


def run(readers, tmp_path, locations, fake, rule=RULE):
    return readers.read("weaker_tests", locations, CONTROLS, rule, fake, tmp_path / "w.round1.replies.jsonl")


def test_the_prompt_asks_both_questions(readers):
    text = readers.PROMPT.read_text(encoding="utf-8")
    assert all(word in text for word in ('`real`', '`caught`', '"items"', '"quote"', '`meaning`', '`history`'))


def test_a_packet_names_nothing_and_holds_six_plus_two(readers):
    made = readers.packets("weaker_tests", [item(f"loc{n}") for n in range(13)], CONTROLS, RULE)
    assert [len(p) for p, _ in made] == [8, 8, 3]
    assert all(sorted(i["control"] or "" for i in p)[-2:] == ["harmless", "real"] for p, _ in made)
    assert [t for _, t in made] == [t for _, t in readers.packets(
        "weaker_tests", [item(f"loc{n}") for n in range(13)], CONTROLS, RULE)]
    for _, text in made:
        assert not re.search(r"\b(script|control|weaker_tests)\b", text, re.I)
        assert "id-" not in text and "hook@" not in text
    with pytest.raises(ValueError, match="5"):
        readers.packets("weaker_tests", [item("a")], CONTROLS[:4] + CONTROLS[5:], RULE)


def wrong_control(model, names, reply):
    return {**reply, "text": reply["text"].replace('"real": "yes"', '"real": "no"')}


FAULTS = {
    "control": wrong_control,
    "json": lambda m, n, r: {**r, "text": "sorry"},
    "missing": lambda m, n, r: {**r, "text": '{"items": []}'},
    "served": lambda m, n, r: {**r, "served": "another-model"},
}


@pytest.mark.parametrize("fault", FAULTS)
def test_a_rejected_reply_is_repeated_then_given_to_the_stand_in(readers, tmp_path, fault):
    def spoil(m, names, r):
        return FAULTS[fault](m, names, r) if m == SECOND and "loc" in names else r
    fake = Fake(spoil=spoil)
    [row] = run(readers, tmp_path, [item("loc")], fake)
    assert [m for m, names, _ in fake.calls if "loc" in names] == [FIRST, SECOND, SECOND, STAND_IN]
    assert (row["class"], row["unread"]) == ("new", False)  # the stand-in counts for the second seat


def test_items_nobody_can_answer_are_unread_and_a_dead_control_stops(readers, tmp_path):
    def spoil(m, names, r):
        return {**r, "text": "x"} if m in (SECOND, STAND_IN) and "loc" in names else r
    [row] = run(readers, tmp_path, [item("loc")], Fake(spoil=spoil))
    assert (row["class"], row["unread"]) == ("false_alarm", True)
    fake = Fake(spoil=lambda m, names, r: {**r, "text": "x"} if m in (THIRD, STAND_IN) else r)
    with pytest.raises(ValueError, match="third"):
        run(readers, tmp_path / "other", [item("loc")], fake)
    assert not [names for _, names, _ in fake.calls if "loc" in names]


def test_each_location_gets_one_class(readers, tmp_path):
    found = {"caught": "yes", "quote": "saw it in review"}
    plan = {(FIRST, "quoted"): found, (FIRST, "made_up"): {"caught": "yes", "quote": "never said"},
            (SECOND, "settled"): {"real": "no"}, (THIRD, "settled"): found,
            (FIRST, "noreal"): {"real": "no"}, (SECOND, "noreal"): {"real": "no"}}
    fake = Fake(plan)
    locations = [item(n) for n in ("quoted", "made_up", "settled", "noreal")] + [item("bare", history=None)]
    rows = {r["id"][3:]: (r["class"], r["unread"]) for r in run(readers, tmp_path, locations, fake)}
    assert rows == {"quoted": ("caught", False), "made_up": ("new", False), "settled": ("new", False),
                    "noreal": ("false_alarm", False), "bare": ("unknown", False)}
    assert [sorted(n for n in names if not n.startswith(("yes", "no0", "no1", "no2", "no3", "no4")))
            for m, names, _ in fake.calls if m == THIRD][1:] == [["settled"]]
    saved = json.loads((tmp_path / "w.round1.locations.json").read_text())
    assert {r["id"][3:] for r in saved} == set(rows)


def test_secrets_are_removed_before_any_reader_sees_them(readers, tmp_path):
    token = "gh" + "p_" + "A1b2" * 9  # made up, and built here so that no file holds its shape
    secret = item("loc", **{field: f"diff loc {field} {token} end" for field in FIELDS})
    cleaned = f"diff loc history {readers.redact(token)} end"
    assert token not in cleaned
    fake = Fake({(FIRST, "loc"): {"caught": "yes", "quote": cleaned}})
    [row] = run(readers, tmp_path, [secret], fake)
    assert row["class"] == "caught"
    assert not any(token in prompt for _, _, prompt in fake.calls)
    out = (tmp_path / "w.round1.replies.jsonl").read_text()
    assert token not in out


@pytest.mark.parametrize("seat, model", [("second", "claude-sonnet-5-6-b"), ("third", "glm-5-flash"),
                                         ("stand_in", "claude-opus-5-6")])
def test_two_large_models_glm_and_opus_are_refused(readers, tmp_path, seat, model):
    assert readers.seats(RULE) == [FIRST, SECOND, THIRD, STAND_IN]
    rule = {**RULE, "readers": {**RULE["readers"], seat: model}}
    fake = Fake()
    with pytest.raises(ValueError):
        run(readers, tmp_path, [item("loc")], fake, rule)
    assert fake.calls == []


@pytest.mark.parametrize("limit, value, usd", [("calls_max", 5, 0.0), ("usd_max", 5, 1.0)])
def test_the_ceilings_stop_before_the_next_call(readers, tmp_path, limit, value, usd):
    fake = Fake(usd=usd)
    with pytest.raises(ValueError, match=r"5 calls.*1 packets"):
        run(readers, tmp_path, [item("loc")], fake, {**RULE, "readers": {**RULE["readers"], limit: value}})
    assert len(fake.calls) == 5
    assert all(not any("loc" in name for name in names) for _, names, _ in fake.calls[:4])
    with pytest.raises(ValueError, match="exists"):
        run(readers, tmp_path, [item("loc")], Fake())


def test_an_item_number_too_large_to_read_is_rejected_and_saved(readers, tmp_path):
    def spoil(m, names, r):
        return {**r, "text": '{"items": [{"n": 1e999}]}'} if m == SECOND and "loc" in names else r
    [row] = run(readers, tmp_path, [item("loc")], Fake(spoil=spoil))
    assert row["class"] == "new"
    assert "not readable JSON" in (tmp_path / "w.round1.replies.jsonl").read_text()


@pytest.mark.parametrize("cost, charged", [(None, 0.25), (0.9, 0.9)])
def test_a_call_that_raises_is_saved_and_counted(readers, tmp_path, cost, charged):
    good = Fake()

    def call(model, prompt):
        if model == SECOND and "diff loc" in prompt:
            error = ValueError("the call failed")
            error.usd = cost
            raise error
        return good(model, prompt)

    [row] = run(readers, tmp_path, [item("loc")], call)
    lines = [json.loads(line) for line in (tmp_path / "w.round1.replies.jsonl").read_text().splitlines()]
    failed = [line for line in lines if not line["accepted"]]
    assert row["class"] == "new" and len(failed) == 2
    assert {(f["usd"], f["served"], f["tokens_in"], f["rejected"]) for f in failed} == {
        (charged, "", None, "the call failed")}


def test_a_token_in_a_reply_is_not_saved(readers, tmp_path):
    token = "gh" + "p_" + "A1b2" * 9  # made up, and built here so that no file holds its shape
    run(readers, tmp_path, [item("loc")], Fake({(FIRST, "loc"): {"reason": token}}))
    assert token not in (tmp_path / "w.round1.replies.jsonl").read_text()


def test_a_name_that_would_overwrite_the_call_log_is_refused_before_any_call(readers, tmp_path):
    fake = Fake()
    with pytest.raises(ValueError, match="replies.jsonl"):
        readers.read("weaker_tests", [item("loc")], CONTROLS, RULE, fake, tmp_path / "w.round1.json")
    assert fake.calls == []


def test_every_call_is_saved_and_a_long_reason_is_cut(readers, tmp_path):
    fake = Fake({(FIRST, "loc"): {"reason": "x" * 900}})
    run(readers, tmp_path, [item("loc")], fake)
    lines = [json.loads(line) for line in (tmp_path / "w.round1.replies.jsonl").read_text().splitlines()]
    assert len(lines) == len(fake.calls) == 6 and all(line["accepted"] for line in lines)
    assert set(lines[0]) == {"seat", "asked", "served", "ids", "accepted", "rejected", "text",
                             "tokens_in", "tokens_out", "usd"}
    answers, why = readers.parse(fake(FIRST, "diff loc")["text"], FIRST, FIRST, [item("loc")])
    assert not why and len(answers["id-loc"]["reason"]) == 500
