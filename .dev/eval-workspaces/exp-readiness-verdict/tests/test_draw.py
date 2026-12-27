"""The draw: which commits are eligible, which 40 are picked, what never got an answer."""

import hashlib
import json

import draw
from made_up import HEAD, TRIGGER, at, comment, pull, review, thread

LATE = "2026-12-27T12:17:35Z"


def saved(tmp_path, *pulls):
    raw = tmp_path / "raw"
    raw.mkdir(exist_ok=True)
    lines = []
    for item in pulls:
        name = f"pr-{item['number']}.json"
        body = json.dumps(item).encode()
        (raw / name).write_bytes(body)
        lines.append(f"{hashlib.sha256(body).hexdigest()}  {name}\n")
    (raw / "SHA256SUMS").write_text("".join(lines))
    return raw


def test_only_eligible_commits_are_listed():
    held = pull(number=2, comments=[TRIGGER, review_note()])
    dropped = pull(number=3, merged=5)
    gone = pull(number=4) | {"missingCommits": [HEAD]}
    pulls = [pull(number=1), held, dropped, gone]
    assert [row[:2] for row in draw.eligible(pulls, LATE)] == [(1, HEAD)]
    assert draw.eligible(pulls, "2026-12-01T12:00:00Z") == []


def review_note():
    """Augment posts something but never answers: the commit is held."""
    return {
        **TRIGGER,
        "id": "note",
        "author": {"login": "augmentcode"},
        "body": "on it",
    }


def rows(count, late=(), per_pull=1):
    return [(n // per_pull, f"{n:040x}", n in late) for n in range(count)]


def test_late_commits_that_sort_last_are_picked_first():
    everything = rows(80)
    last = sorted(everything, key=lambda r: draw.key(r[0], r[1]))[-12:]
    pool = [(n, sha, (n, sha, False) in last) for n, sha, _ in everything]
    picked = draw.choose(pool)
    assert len(picked) == 40
    assert sum(late for *_, late in picked) == 10
    assert picked == draw.choose(list(reversed(pool)))


def test_at_most_two_per_pull_request_and_no_extra_row():
    pool = rows(300, per_pull=5) + [(1596, "f" * 40, True)]
    picked = draw.choose(pool)
    numbers = [n for n, *_ in picked]
    assert max(numbers.count(n) for n in numbers) == 2
    assert 1596 not in numbers
    assert len(draw.choose(rows(5, late=(1,)))) == 5


def cases(tmp_path, pulls):
    raw = saved(tmp_path, *pulls)
    frozen = tmp_path / "frozen"
    assert draw.main(["eligible", str(raw), "--out", str(frozen)], check=dict) == 0
    out = tmp_path / "out"
    argv = ["cases", str(raw), "--out", str(out)]
    assert draw.main(argv, check=dict, frozen=frozen) == 0
    return (out / "cases.json").read_bytes()


def test_severity_changes_nothing_and_a_rerun_gives_the_same_bytes(tmp_path):
    def pulls(severity):
        late = thread("augmentcode", 30, severity=severity)
        return [pull(number=1, threads=[late]), pull(number=1596)]

    first = cases(tmp_path, pulls("high"))
    assert cases(tmp_path, pulls("high")) == first
    listed = json.loads(first)
    assert [c["pull_request"] for c in listed["cases"]] == [1]
    assert listed["cases"][0]["late_review"] is True
    assert [c["pull_request"] for c in listed["extra"]] == [1596]
    low = json.loads(cases(tmp_path, pulls("low")))
    assert low["cases"] == listed["cases"]


def test_a_held_commit_with_an_unanswered_review_is_listed():
    held = pull(number=2, comments=[TRIGGER, review_note()])
    answered = pull(number=3, comments=[TRIGGER], reviews=[review("augmentcode", 5)])
    found = draw.never_answered([held, answered], LATE)
    assert [(row["pull_request"], row["reviewer"]) for row in found] == [(2, "augment")]


def test_a_changed_saved_file_list_is_refused(tmp_path):
    raw = saved(tmp_path, pull(number=1))
    frozen = tmp_path / "frozen"
    assert draw.main(["eligible", str(raw), "--out", str(frozen)], check=dict) == 0
    saved(tmp_path, pull(number=1), pull(number=2))
    argv = ["cases", str(raw), "--out", str(tmp_path / "out")]
    assert draw.main(argv, check=dict, frozen=frozen) == 1
    assert not (tmp_path / "out" / "cases.json").exists()


def test_a_failed_hash_check_stops_both_commands(tmp_path):
    def broken():
        raise ValueError("manifest check failed")

    raw = saved(tmp_path, pull(number=1))
    for name in ("eligible", "cases"):
        out = tmp_path / name
        assert draw.main([name, str(raw), "--out", str(out)], check=broken) == 1
        assert not out.exists()


def test_a_request_after_an_answer_that_gets_none_is_listed():
    again = comment("auggie review", 20)
    item = pull(
        number=5,
        comments=[TRIGGER, again],
        reviews=[review("augmentcode", 5)],
    )
    found = draw.never_answered([item], LATE)
    assert [(row["pull_request"], row["started"]) for row in found] == [(5, [at(20)])]


def test_every_unanswered_request_is_listed():
    again = comment("auggie review", 20)
    item = pull(number=6, comments=[TRIGGER, again, review_note()])
    found = draw.never_answered([item], LATE)
    assert [row["started"] for row in found] == [[at(0.1), at(20)]]
