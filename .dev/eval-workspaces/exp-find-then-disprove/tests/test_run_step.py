"""One step of one repeat (`run_step` of `ftd/calls.py`): the further ask, the repeated identifier, the class."""

from types import SimpleNamespace

import pytest
from ftd import calls
from test_arm_a_purity import named
from test_arm_a_purity import read as source
from test_calls import MODEL, served, stream
from test_run_call import Fake

from superclaude.cli.review.decide.eval.runner_env import RunnerError
from superclaude.cli.review.decide.eval.runner_supervisor import Supervisor


def read(text):
    """A reply reader: the text `bad` is unparseable."""
    return SimpleNamespace(error="unreadable" if text == "bad" else None, text=text)


def answer(message_id, text="good", **how):
    return {"stream": stream(text=text, message_id=message_id), **how}


def step(tmp_path, fake, *, seen=(), name="review", reader=read, before=None):
    private = tmp_path / "private"
    with Supervisor(
        private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
        slots=1, echo=False,
    ) as supervisor:
        if before:
            before(private)
        return calls.run_step(
            supervisor, reader=reader, seen=seen, private=private, case="c1", arm="B", repeat=1, step=name,
            prompt="the prompt", model=MODEL, effort="high",
        )


def test_an_unparseable_reply_is_asked_once_more(tmp_path):
    found = step(tmp_path, Fake(answer("m1", "bad"), answer("m2")))
    assert (found.parsed.text, found.failure, found.reason) == ("good", None, None)
    assert [(entry["ask"], entry["reply_id"]) for entry in found.calls] == [(1, "m1"), (2, "m2")]


# one fake script for each reason word, with the earlier identifiers and the class it must get
EVERY_REASON = {
    "time_limit": ([answer("m1", rc=124)], "own"),
    "program_not_started": ([{"no_program": True}], "outside"),
    "proxy_not_started": ([], "outside"),
    "reply_not_recorded": ([{"stop": True}], "outside"),
    "connection_fault": ([{"rc": 1, "stream": "", "stderr": "Connection error"}], "outside"),
    "rate_limit": ([{"rc": 1, "stream": stream(error="429")}], "outside"),
    "gateway_error": ([{"rc": 1, "stream": stream(error="500")}], "outside"),
    "error_no_reply": ([{"rc": 1, "stream": ""}], "outside"),
    "other_model": ([{"log": served("other")}], "outside"),
    "model_not_proven": ([{"log": ""}], "outside"),
    "error_exit": ([{"rc": 1}], "outside"),
    "missing_counter": ([{"stream": stream(usage=None)}], "outside"),
    "repeated_id": ([answer("earlier")], "outside"),
    "unparseable": ([answer("m1", "bad"), answer("m2", "bad")], "own"),
}


@pytest.mark.parametrize("reason", EVERY_REASON)
def test_each_reason_word_has_its_class(tmp_path, reason):
    script, failure = EVERY_REASON[reason]
    fake = Fake(*script)
    if reason == "proxy_not_started":

        def no_proxy(slot, **kwargs):
            raise OSError("no proxy")

        fake.proxy_start = no_proxy
    if reason == "reply_not_recorded":
        with pytest.raises(KeyboardInterrupt):
            step(tmp_path, fake)
        fake = Fake()
    found = step(tmp_path, fake, seen={"earlier"})
    assert (found.parsed, found.failure, found.reason) == (None, failure, reason)


def test_there_is_no_other_reason_word():
    assert calls.REASONS == {reason: failure for reason, (_, failure) in EVERY_REASON.items()}


def test_a_time_limit_wins_over_missing_counters_and_proof(tmp_path):
    fake = Fake({"rc": 124, "stream": stream(usage=None, result=False), "log": ""})
    found = step(tmp_path, fake)
    assert (found.failure, found.reason, fake.launches) == ("own", "time_limit", 1)


def test_a_rate_limit_left_after_the_retries_is_outside(tmp_path):
    fake = Fake({"rc": 1, "stream": stream(error="429")})
    found = step(tmp_path, fake)
    assert (found.failure, found.reason, fake.launches, len(found.calls)) == ("outside", "rate_limit", 3, 3)


def test_two_null_identifiers_are_not_a_repeat(tmp_path):
    found = step(tmp_path, Fake(answer(None, "bad"), answer(None)), seen={None})
    assert (found.parsed.text, found.reason) == ("good", None)


def test_a_later_step_is_marked_and_the_earlier_one_run_again_is_not(tmp_path):
    assert step(tmp_path, Fake(answer("m1")), name="find").reason is None
    assert step(tmp_path, Fake(answer("m1")), name="disprove", seen={"m1"}).reason == "repeated_id"
    fake = Fake()
    again = step(tmp_path, fake, name="find")  # the identifiers of the calls made before this step
    assert (again.reason, fake.launches) == (None, 0)


def test_a_second_ask_with_the_first_identifier_is_repeated(tmp_path):
    found = step(tmp_path, Fake(answer("m1", "bad"), answer("m1")))
    assert (found.failure, found.reason, len(found.calls)) == ("outside", "repeated_id", 2)


def test_a_retried_attempt_with_the_identifier_of_the_discarded_one_is_repeated(tmp_path):
    short = {"stream": stream(usage=None, message_id="m1")}
    found = step(tmp_path, Fake(short, answer("m1")))
    assert (found.reason, len(found.calls)) == ("repeated_id", 2)


def test_an_outside_fault_is_followed_by_no_further_ask(tmp_path):
    fake = Fake(answer("m1", "bad", log=served("other")))
    found = step(tmp_path, fake)
    assert (found.reason, {entry["ask"] for entry in found.calls}) == ("other_model", {1})


def test_an_error_of_the_reader_stops_the_run(tmp_path):
    def broken(text):
        raise ValueError("reader")

    with pytest.raises(ValueError, match="reader"):
        step(tmp_path, Fake(), reader=broken)


def test_changed_inputs_stop_the_run(tmp_path):
    step(tmp_path, Fake())

    def change(private):
        (private / "runs/B/c1/r1/review-1/eval/prompt.txt").write_text("another prompt")

    with pytest.raises(RunnerError):
        step(tmp_path, Fake(), before=change)


def test_a_held_lock_stops_the_run(tmp_path):
    def second(private):
        step(tmp_path, Fake())

    with pytest.raises(RunnerError):
        step(tmp_path, Fake(), before=second)


def test_the_call_layer_files_name_no_model_family_and_the_documents_name_them():
    new = ["ftd/calls.py", "tests/test_calls.py", "tests/test_run_call.py", "tests/test_run_step.py"]
    new += ["ftd/run.py", "run_study.py", "tests/test_run.py", "ftd/pilot.py", "run_pilot.py", "tests/test_pilot.py"]
    new += ["ftd/labels.py", "label_study.py", "tests/test_labels.py", "review_packet.py", "tests/test_pilot_cases.py", "tests/test_batch_cases.py"]
    changed = [*new, "README.md", "LEFT-OUT-RULES.md"]
    assert {path: named(source(path)) for path in changed} == dict.fromkeys(changed, [])
    assert [path for path in new if f"`{path}`" not in source("README.md")] == []
    rules = source("LEFT-OUT-RULES.md").partition("## The call layer")[2]
    assert [n for n in range(2, 11) if f"\n- P{n}: " not in rules] == []
    scored = source("LEFT-OUT-RULES.md").partition("## The scored run")[2]
    assert [n for n in range(2, 14) if f"\n- P{n}: " not in scored] == []
    assert "one checkout only" in scored and "one checkout only" in source("README.md")
    piloted = source("LEFT-OUT-RULES.md").partition("## The pilot run")[2]
    assert [n for n in range(1, 11) if f"\n- P{n}: " not in piloted] == []
