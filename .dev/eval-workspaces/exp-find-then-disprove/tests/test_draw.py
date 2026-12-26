"""The seeded draw (`ftd/draw.py`): slots, roles, the second case of a package, rejections and notes."""

import hashlib
from collections import Counter
from pathlib import Path

import pytest
from ftd import casecheck, draw, formats

SEED = 11
REASON = "the snapshot is gone"


def candidate(package, task="T1"):
    record = {"format": "ftd-candidate/1", "package": package, "task": task, "start_snapshot": "a" * 40}
    return {**record, "end_snapshot": "b" * 40, "changed_lines": 30, "files": ["src/a.py"]}


def many(packages, per=1, doubled=0):
    """`packages` packages of `per` candidates each; the first `doubled` of them hold one more."""
    return [candidate(f"pkg-{p:02d}", f"T{t}") for p in range(packages) for t in range(1, per + 1 + (p < doubled))]


def key(record):
    return record["package"], record["task"]


def reject(record, reason=REASON):
    return {"format": "ftd-rejection/1", "package": record["package"], "task": record["task"], "reason": reason}


def slots(records):
    return [record for record in records if record["id"]]


def per_package(records):
    return Counter(record["package"] for record in slots(records))


def seeded(record, seed=SEED):
    return hashlib.sha256(f"{seed}\ncandidate\n{record['package']}\n{record['task']}".encode()).hexdigest()


def test_forty_candidates_of_forty_packages_fill_the_33_slots_and_leave_seven_spares():
    records = draw.assign(many(40), SEED)
    filled = records[:33]
    assert [record["id"] for record in filled] == list(draw.SLOTS) == [record["id"] for record in slots(records)]
    assert len(per_package(records)) == 33
    pilots = sorted((record["use"], record["kind"]) for record in filled if record["use"] != "scored")
    assert pilots == [("pilot", "clean"), ("pilot", "planted"), ("spare-pilot", "planted")]
    for batch, safety in ((1, 2), (2, 2), (3, 1)):
        scored = [record for record in filled if record["batch"] == batch]
        assert Counter(record["kind"] for record in scored) == {"planted": 5, "clean": 5}
        assert [record["kind"] for record in scored if record["safety"]] == ["planted"] * safety
    spares = records[33:]
    assert [record["use"] for record in spares] == ["spare"] * 7
    assert [seeded(record) for record in spares] == sorted(seeded(record) for record in spares)
    assert all(record["seed"] == SEED and record["note"] is None for record in records)
    assert all(formats.validate("ftd-draw/1", record, index) for index, record in enumerate(records))


def test_the_draw_depends_only_on_the_candidates_the_seed_and_the_rejections():
    found = many(40)
    first = draw.assign(found, SEED)
    assert draw.assign(found, SEED) == first == draw.assign(found[::-1], SEED)
    other = draw.assign(found, SEED + 1)
    assert [key(record) for record in other[:33]] != [key(record) for record in first[:33]]
    rejections = [reject(first[4]), reject(first[35])]
    assert draw.assign(found, SEED, rejections) == draw.assign(found[::-1], SEED, rejections) != first


def test_planted_and_clean_names_are_mixed_by_the_seed():
    scored = draw.SLOTS[3:]
    kinds = {name: set() for name in scored}
    for seed in range(1, 51):
        for name, (_, kind, _, _) in draw.roles(seed).items():
            if name in kinds:
                kinds[name].add(kind)
    assert all(found == {"planted", "clean"} for found in kinds.values())
    planted = sorted(record["id"] for record in draw.assign(many(40), SEED) if record["batch"] == 1 and record["kind"] == "planted")
    assert len(planted) == 5 and planted != ["c01", "c02", "c03", "c04", "c05"]


def test_two_cases_go_to_one_package_only_when_no_spare_is_left_and_the_reason_is_recorded():
    """The draw gives two cases to one package only when no spare is left, and records the reason."""
    enough = draw.assign(many(33, doubled=1), SEED)
    assert max(per_package(enough).values()) == 1 and all(record["note"] is None for record in enough)
    short = draw.assign(many(32, doubled=1), SEED)
    assert {package for package, number in per_package(short).items() if number == 2} == {"pkg-00"}
    noted = {record["id"]: record["note"] for record in short if record["note"] is not None}
    assert noted == {record["id"]: draw.SECOND for record in short if record["package"] == "pkg-00"} and len(noted) == 2


def test_no_package_holds_three_slots_and_too_few_candidates_fail():
    assert max(per_package(draw.assign(many(17, per=3), SEED)).values()) == 2
    with pytest.raises(draw.DrawError):
        draw.assign(many(16, per=2), SEED)


def test_a_rejected_slot_takes_the_next_spare_and_no_other_slot_moves():
    found = many(40)
    base = draw.assign(found, SEED)
    gone, first_spare, second_spare = base[5], base[33], base[34]
    others = [key(record) for record in base[:5] + base[6:33]]
    one = draw.assign(found, SEED, [reject(gone, "reason one")])
    assert key(one[5]) == key(first_spare) and [key(record) for record in one[:5] + one[6:33]] == others
    assert one[5]["note"] == f"replaces {gone['package']} {gone['task']}: reason one"
    assert (one[-1]["use"], key(one[-1]), one[-1]["note"], one[-1]["id"]) == ("rejected", key(gone), "reason one", None)
    two = draw.assign(found, SEED, [reject(gone, "reason one"), reject(first_spare, "reason two")])
    assert key(two[5]) == key(second_spare) and [key(record) for record in two[:5] + two[6:33]] == others
    parts = (gone["package"], gone["task"], first_spare["package"], first_spare["task"])
    assert two[5]["note"] == "replaces {} {}: reason one; replaces {} {}: reason two".format(*parts)
    assert [record["note"] for record in two[-2:]] == ["reason one", "reason two"]
    spare_rejected = draw.assign(found, SEED, [reject(base[39])])
    assert spare_rejected[:33] == base[:33] and spare_rejected[-1]["use"] == "rejected"


def test_an_extra_key_of_a_candidate_record_changes_no_drawn_value():
    found = many(40)
    extra = [{**record, "seed": 999, "id": "zz", "kind": "clean", "batch": 3, "safety": True, "more": 1} for record in found]
    assert draw.assign(extra, SEED) == draw.assign(found, SEED)


def test_a_spare_rejected_before_the_line_whose_slot_it_would_fill_is_refused():
    found = many(40)
    base = draw.assign(found, SEED)
    lines = [reject(base[5]), reject(base[33])]  # the append order: the slot holder, then its replacement
    assert key(draw.assign(found, SEED, lines)[5]) == key(base[34])
    with pytest.raises(draw.DrawError, match="stands before"):
        draw.assign(found, SEED, lines[::-1])


# name: the candidates and the rejections of a draw that fails
FAILS = {
    "a rejection of an unknown key": (many(40), [reject(candidate("pkg-99"))]),
    "a key rejected twice": (many(40), [reject(candidate("pkg-03")), reject(candidate("pkg-03"), "again")]),
    "a candidate key given twice": (many(40) + [candidate("pkg-03")], []),
}


@pytest.mark.parametrize("name", sorted(FAILS))
def test_a_draw_that_cannot_be_made_raises(name):
    found, rejections = FAILS[name]
    with pytest.raises(draw.DrawError):
        draw.assign(found, SEED, rejections)


def test_after_any_one_rejection_the_notes_follow_the_final_slots_and_the_checker_accepts_them():
    found = many(32, doubled=4)  # 36 candidates in 32 packages
    refilled_earlier = back_to_one = 0
    for seed in range(1, 21):
        base = draw.assign(found, seed)
        doubled = {package for package, number in per_package(base).items() if number == 2}
        for index, name in enumerate(draw.SLOTS):
            run = draw.assign(found, seed, [reject(base[index])])
            filled, packages = run[:33], per_package(run)
            assert [record["id"] for record in filled] == list(draw.SLOTS)
            assert all((draw.SECOND in (record["note"] or "")) == (packages[record["package"]] == 2) for record in filled)
            assert f": {REASON}" in filled[index]["note"]
            scored = [(number, record, "", record["id"]) for number, record in enumerate(filled, 2) if record["use"] == "scored"]
            assert casecheck.task_rule(scored) == []
            twin = [at for at, record in enumerate(filled) if record["package"] == filled[index]["package"] and at != index]
            refilled_earlier += bool(twin and index < twin[0])
            kept = [record for record in filled if record["package"] == base[index]["package"]]
            back_to_one += base[index]["package"] in doubled and len(kept) == 1 and kept[0]["note"] is None
    assert refilled_earlier and back_to_one


def test_the_draw_opens_no_file_and_imports_neither_random_nor_subprocess():
    source = Path(draw.__file__).read_text(encoding="utf-8")
    assert "open(" not in source
    assert not [line for line in source.split("\n") if line.split()[:1] in (["import"], ["from"]) and line.split()[1] in ("random", "subprocess")]
