import hashlib
import json

import events
import pytest
import replay
from made_up import HEAD, NEXT, TRIGGER, at, checks, comment, pull, review, run, thread

END = "2026-12-02"
SECURITY = comment(
    f'<!-- codex-security-review:v1 {{"status":"completed","headSha":"{HEAD}"}} -->',
    2,
    "chatgpt-codex-connector",
)


# Codex has answered, so Augment's silence releases (one completed, one not).
CODEX = review("chatgpt-codex-connector", 1)
WAIT_END = at(10.1)  # the trigger at minute 0.1 plus 600 seconds


def judged(**fields):
    fields.setdefault("reviews", [CODEX])
    return replay.replay(events.commits(pull(**fields))[HEAD], END)


def test_a_late_answer_does_not_move_the_ready_moment():
    silent = judged(comments=[TRIGGER, SECURITY])
    answered_late = [CODEX, review("augmentcode", 50)]
    late = judged(comments=[TRIGGER, SECURITY], reviews=answered_late)
    assert silent["tA"] == late["tA"] == WAIT_END
    assert silent["a_says"] is True


def test_a_late_request_changes_nothing_and_an_early_one_extends():
    after = comment("auggie review", 30)
    before = comment("auggie review", 8)
    assert judged(comments=[TRIGGER, SECURITY, after])["tA"] == WAIT_END
    assert judged(comments=[TRIGGER, SECURITY, before])["tA"] == at(18)


def test_a_missing_security_answer_adds_ten_minutes():
    assert judged(comments=[TRIGGER])["tA"] == at(20.1)


def test_green_needs_a_run_and_every_run_finished():
    assert judged(runs=[run(end=None, conclusion=None)])["reason"] == "not green"
    failed = run("t", 0, 1, "FAILURE")
    assert judged(runs=[failed])["reason"] == "not green"
    again = run("t", 3, 4, "NEUTRAL")
    assert judged(runs=[failed, again], comments=[SECURITY])["g"] == at(4)
    skipped = judged(runs=[run(conclusion="SKIPPED")], comments=[SECURITY])
    assert skipped["eligible"]
    nothing = events.commits(pull())[HEAD]
    nothing["events"] = [e for e in nothing["events"] if e["kind"] != "check"]
    assert replay.replay(nothing, END)["reason"] == "not green"


def test_green_after_the_next_push_is_not_eligible():
    moved = {
        "__typename": "HeadRefForcePushedEvent",
        "createdAt": at(0.5),
        "beforeCommit": {"oid": HEAD},
        "afterCommit": {"oid": NEXT},
    }
    result = judged(
        events=[moved], extra={NEXT: {"checkSuites": checks(run(start=1, end=2))}}
    )
    assert result["reason"] == "not green and replied before the next push"


def test_an_open_thread_moves_the_moment_to_its_reply():
    said = [CODEX, review("augmentcode", 5)]
    asked = [TRIGGER, SECURITY]
    open_then = thread("augmentcode", 4, reply=40)
    assert judged(comments=asked, reviews=said, threads=[open_then])["tA"] == at(40)
    never = thread("augmentcode", 4)
    result = judged(comments=asked, reviews=said, threads=[never])
    assert result["reason"] == "a bot thread never got a reply"


def test_later_replies_and_reviews_are_invisible():
    base = judged(comments=[TRIGGER, SECURITY])
    more = judged(
        comments=[TRIGGER, SECURITY, comment("auggie review", 300)],
        reviews=[CODEX, review("augmentcode", 400)],
        threads=[thread("augmentcode", 200, reply=210)],
    )
    assert (base["g"], base["w"], base["tA"]) == (more["g"], more["w"], more["tA"])


def test_held_dropped_and_outside_the_window():
    active = comment("working on it", 1, "augmentcode")
    assert judged(comments=[TRIGGER, active], reviews=[])["reason"] == "held"
    assert judged(comments=[TRIGGER], merged=5)["reason"] == "dropped"
    record = events.commits(pull())[HEAD]
    assert replay.replay(record, "2027-06-01")["reason"] == "outside the window"


def test_a_first_request_after_the_wait_starts_nothing():
    base = judged(comments=[SECURITY])
    late = judged(comments=[SECURITY, comment("auggie review", 300)])
    assert (late["tA"], late["unanswered"]) == (base["tA"], {})


def test_an_old_codex_comment_still_counts_as_activity():
    old = comment("hello", 0, "chatgpt-codex-connector")
    asked = comment("@codex review", 0.2)
    result = judged(comments=[TRIGGER, asked, old], reviews=[])
    assert result["reason"] == "held"


def test_a_rerun_that_passes_removes_the_old_fail(tmp_path):
    run_main(tmp_path, [one(i) for i in range(1, 5)])
    _, count, out = run_main(tmp_path, [one(i) for i in range(1, 6)])
    assert count["verdict"] == "continue" and not (out / "result.md").exists()


def test_a_commit_github_lost_is_left_out_by_name(tmp_path):
    lost = pull()
    lost["missingCommits"] = ["c" * 40]
    _, count, _ = run_main(tmp_path, [lost])
    assert count["left_out"]["commit GitHub no longer has"] == 1


def test_a_review_asked_late_but_before_ready_is_unanswered():
    asked = comment("auggie review", 15)
    held_open = thread("chatgpt-codex-connector", 0.5, reply=30)
    result = judged(comments=[SECURITY, asked], threads=[held_open])
    assert (result["tA"], list(result["unanswered"])) == (at(30), ["augment"])


def test_a_late_codex_answer_does_not_move_the_ready_moment():
    # Codex posts nothing before Augment answers, so it is silent at minute 3.
    asked = [TRIGGER, comment("@codex review", 0.2)]
    said = [review("augmentcode", 3)]
    silent = judged(comments=asked, reviews=said)
    late = judged(
        comments=asked, reviews=[*said, review("chatgpt-codex-connector", 50)]
    )
    # No security answer: ten minutes on top of the wait that ended at minute 3.
    assert silent["tA"] == late["tA"] == at(13)


def test_a_late_second_request_keeps_the_answer_that_came_in_time():
    asked = [TRIGGER, comment("auggie review", 15), comment("@codex review", 0.2)]
    said = [review("augmentcode", 5)]
    said_by_codex = comment("working", 1, "chatgpt-codex-connector")
    result = judged(comments=[*asked, said_by_codex], reviews=said)
    assert result["reason"] != "held" and "codex" in result["unanswered"]


def test_a_request_after_an_answer_is_unanswered_until_answered_again():
    asked = [TRIGGER, comment("auggie review", 3)]
    said = [CODEX, review("augmentcode", 2)]
    result = judged(comments=asked, reviews=said)
    assert list(result["unanswered"]) == ["augment"]
    again = judged(comments=asked, reviews=[*said, review("augmentcode", 4)])
    assert again["unanswered"] == {}


def test_a_codex_silent_at_five_minutes_stays_absent():
    asked = [TRIGGER, comment("@codex review", 0.2)]
    asked.append(comment("working", 1, "augmentcode"))
    said = [review("chatgpt-codex-connector", 8)]
    assert judged(comments=asked, reviews=said)["reason"] == "held"


def test_the_simulated_record_releases():
    assert replay.release(HEAD, unanswered=1, security="unobservable").name == "RELEASE"


def one(number, **fields):
    late = thread("augmentcode", 15, reply=None, number=number * 10)
    fields.setdefault("threads", [late])
    fields.setdefault("reviews", [CODEX])
    return pull(comments=[TRIGGER, SECURITY], number=number, **fields)


def run_main(tmp_path, pulls, *extra, collected="2026-12-05T00:00:00Z", unread=""):
    raw, out = tmp_path / "raw", tmp_path / "out"
    raw.mkdir(exist_ok=True)
    sums = []
    for data in pulls:
        name = f"pr-{data['number']}.json"
        body = json.dumps(data).encode()
        (raw / name).write_bytes(body)
        sums.append(f"{hashlib.sha256(body).hexdigest()}  {name}")
    (raw / "SHA256SUMS").write_text("\n".join(sums) + "\n")
    (tmp_path / "unread.txt").write_text(unread)
    argv = [str(raw), "--out", str(out), "--window-end", END]
    argv += ["--collected-at", collected, "--unread", str(tmp_path / "unread.txt")]
    code = replay.main([*argv, *extra], check=lambda: {"plan.md": "0"})
    path = out / "count.json"
    return code, (json.loads(path.read_text()) if path.exists() else None), out


@pytest.mark.parametrize("n, verdict", [(4, "FAIL"), (5, "continue")])
def test_four_fails_and_five_continues(tmp_path, n, verdict):
    code, count, out = run_main(tmp_path, [one(i) for i in range(1, n + 1)])
    assert (code, count["count"], count["verdict"]) == (0, n, verdict)
    assert (out / "result.md").exists() is (n == 4)
    row = count["counted"][0]
    assert row["evidence"] == ["pull request 1, comment 10"]


def test_held_and_recent_commits_are_not_counted(tmp_path):
    active = comment("working", 1, "augmentcode")
    held = pull(comments=[TRIGGER, active], threads=[thread("augmentcode", 15)])
    _, count, _ = run_main(tmp_path, [held])
    assert (count["count"], count["left_out"]["held"]) == (0, 1)
    other = tmp_path / "recent"
    other.mkdir()
    _, count, _ = run_main(other, [one(2)], collected="2026-12-01T12:00:00Z")
    assert count["count"] == 0 and count["left_out"]["ready under 24 hours ago"] == 1


def test_sample_writes_no_verdict(tmp_path):
    _, count, out = run_main(tmp_path, [one(1)], "--sample")
    assert "verdict" not in count and not (out / "result.md").exists()


def test_unread_entries(tmp_path):
    code, count, out = run_main(tmp_path, [one(1)], unread="pr 9: timeout\n")
    assert code == 0 and count["unread"] == ["pr 9: timeout"]
    assert "pr 9: timeout" in (out / "result.md").read_text()
    other = tmp_path / "r"
    other.mkdir()
    code, count, _ = run_main(other, [one(1)], unread="range a..b: failed\n")
    assert code == 1 and count is None


@pytest.mark.parametrize("damage", ["change", "remove"])
def test_a_damaged_file_writes_no_count(tmp_path, damage):
    run_main(tmp_path, [one(1)])
    (tmp_path / "out" / "count.json").unlink()
    target = tmp_path / "raw" / "pr-1.json"
    target.write_text("{}") if damage == "change" else target.unlink()
    argv = [str(tmp_path / "raw"), "--out", str(tmp_path / "out"), "--window-end", END]
    argv += ["--collected-at", "2026-12-05T00:00:00Z"]
    argv += ["--unread", str(tmp_path / "unread.txt")]
    assert replay.main(argv, check=lambda: {}) == 1
    assert not (tmp_path / "out" / "count.json").exists()


def test_without_recorded_hashes_nothing_is_read(tmp_path, monkeypatch):
    monkeypatch.setattr(replay, "HERE", tmp_path, raising=False)
    argv = [str(tmp_path), "--out", str(tmp_path), "--window-end", END]
    argv += ["--collected-at", "2026-12-05T00:00:00Z"]
    argv += ["--unread", str(tmp_path / "u")]
    assert replay.main(argv) == 1
