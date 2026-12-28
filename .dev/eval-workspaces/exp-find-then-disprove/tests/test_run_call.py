"""One unit run through the supervisor (`run_call` of `ftd/calls.py`), with a fake process and proxy."""

import importlib.util
import json
from pathlib import Path

import pytest
from ftd import calls, formats
from test_calls import MODEL, STAMP, USAGE, served, stream
from test_verdict import baseline

from superclaude.cli.review.decide.eval.runner_env import Deps, RunnerError
from superclaude.cli.review.decide.eval.runner_supervisor import Supervisor

MODELS_PY = Path(__file__).resolve().parents[4] / "src/superclaude/skills/ccsession-tag/models.py"


class Fake:
    """The process and the proxy: each launch takes the next item of `script`, the last one repeating."""

    def __init__(self, *script):
        self.script, self.launches, self.envs, self.logs, self.sleeps = list(script) or [{}], 0, [], {}, []

    def proxy_start(self, slot, **kwargs):
        self.envs.append(kwargs["env"])
        self.logs[slot] = Path(kwargs["logfile"])
        return f"http://fake-{slot}", self.logs[slot]

    def process(self, **kwargs):
        fake = self

        class Process:
            def start(self):
                self.how = how = fake.script[min(fake.launches, len(fake.script) - 1)]
                fake.launches += 1
                if how.get("no_program"):  # the real class opens its output before it starts
                    Path(kwargs["output_file"]).write_text(how.get("stream", ""))
                    fake.logs[1].write_text(how.get("log", ""))
                    raise FileNotFoundError("no program")
                fake.logs[1].write_text(how.get("log", served()))
                Path(kwargs["output_file"]).write_text(how.get("stream", stream()))
                Path(kwargs["error_file"]).write_text(how.get("stderr", ""))
                return self

            def wait(self):
                if self.how.get("stop"):
                    raise KeyboardInterrupt
                return self.how.get("rc", 0)

            def terminate(self):
                pass

        return Process()

    def deps(self, tmp_path):
        return calls.call_deps(
            Deps(
                process_cls=self.process,
                proxy_start=self.proxy_start,
                proxy_stop=lambda slot, child=None: None,
                sleep=self.sleeps.append,
                environ={},
                settings_path=tmp_path / "no-settings.json",
            )
        )


def run(tmp_path, fake, before=None, prompt="the prompt"):
    private = tmp_path / "private"
    with Supervisor(
        private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
        slots=1, echo=False,
    ) as supervisor:
        if before:
            before(supervisor)
        return calls.run_call(
            supervisor, private=private, case="c1", arm="A", repeat=1, step="review", ask=1,
            prompt=prompt, model=MODEL, effort="high",
        )


def test_a_call_with_one_served_line_is_valid(tmp_path):
    found = run(tmp_path, Fake())
    assert (found.reply, found.valid, found.reason) == ("reply", True, None)
    assert [entry["served_model"] for entry in found.calls] == [MODEL]


def test_a_call_past_the_time_limit_has_one_attempt(tmp_path):
    fake = Fake({"rc": 124, "stream": stream(result=False), "log": ""})
    found = run(tmp_path, fake)
    assert (found.valid, found.reason, fake.launches, len(found.calls)) == (False, "time_limit", 1, 1)
    assert found.calls[0]["timed_out"] is True


@pytest.mark.parametrize(
    ("how", "reason"),
    [
        ({"log": served("other")}, "other_model"),
        ({"log": ""}, "model_not_proven"),
        ({"log": served() + served()}, "model_not_proven"),
        ({"rc": 1}, "error_exit"),
        ({"rc": 1, "stream": stream(error="API Error: 429 slow down")}, "rate_limit"),
        ({"rc": 1, "stream": stream(error="API Error: 503")}, "gateway_error"),
        ({"rc": 1, "stream": "", "stderr": "Connection error"}, "connection_fault"),
        ({"rc": 1, "stream": stream(error="gateway unreachable (502)")}, "connection_fault"),
        ({"rc": 1, "stream": ""}, "error_no_reply"),
    ],
)
def test_an_invalid_call_is_given_its_reason(tmp_path, how, reason):
    found = run(tmp_path, Fake(how))
    assert (found.valid, found.reason) == (False, reason)


def test_a_retried_call_returns_every_attempt_with_its_own_counters(tmp_path):
    short = {key: value for key, value in USAGE.items() if key != "output_tokens"}
    fake = Fake({"stream": stream(usage=short)}, {"stream": stream(usage=None)}, {})
    found = run(tmp_path, fake)
    assert (found.valid, found.reason, fake.launches, fake.sleeps) == (True, None, 3, [60, 300])
    assert [(entry["attempt"], entry["tokens"]["input"], entry["tokens"]["output"]) for entry in found.calls] == [
        (1, 2, None),
        (2, None, None),
        (3, 2, 7),
    ]
    row = baseline().records()[1][0]
    formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": found.calls}])


def test_a_counter_missing_three_times_ends_the_call(tmp_path):
    found = run(tmp_path, Fake({"stream": stream(usage=None)}))
    assert (found.valid, found.reason, len(found.calls)) == (False, "missing_counter", 3)


def test_a_proxy_that_does_not_start_gives_its_reason(tmp_path):
    fake = Fake()

    def no_proxy(slot, **kwargs):
        raise OSError("no proxy")

    fake.proxy_start = no_proxy
    found = run(tmp_path, fake)
    assert (found.reason, fake.launches, len(found.calls)) == ("proxy_not_started", 0, 3)


def attempts(tmp_path):
    folder = tmp_path / "private/runs/A/c1/r1/review-1/eval"
    return sorted(path.name for path in folder.iterdir() if path.is_dir())


def test_a_program_that_did_not_start_is_launched_again_as_the_same_attempt(tmp_path):
    first = run(tmp_path, Fake({"no_program": True}))
    assert (first.reply, first.valid, first.reason, len(first.calls)) == (None, False, "program_not_started", 1)
    fake = Fake()
    found = run(tmp_path, fake)
    assert (found.valid, fake.launches, [entry["attempt"] for entry in found.calls]) == (True, 1, [1])


def test_a_repaired_step_keeps_all_its_retries(tmp_path):
    run(tmp_path, Fake({"no_program": True}))
    limited = {"rc": 1, "stream": stream(error="429")}
    fake = Fake(limited, limited, {})
    assert (run(tmp_path, fake).valid, fake.launches) == (True, 3)


def test_each_run_without_a_program_launches_once(tmp_path):
    for number in range(1, 6):
        fake = Fake({"no_program": True})
        found = run(tmp_path, fake)
        assert (found.reason, fake.launches) == ("program_not_started", 1)
        assert attempts(tmp_path) == [f"not-started-{k}" for k in range(1, number + 1)]


def test_a_stop_with_nothing_written_is_not_launched_again(tmp_path):
    with pytest.raises(KeyboardInterrupt):
        run(tmp_path, Fake({"stop": True, "stream": "", "log": ""}))
    fake = Fake()
    assert (run(tmp_path, fake).reason, fake.launches) == ("reply_not_recorded", 0)


@pytest.mark.parametrize("wrote", [{"stream": "x"}, {"log": f"{STAMP} REQUEST alias=m"}])
def test_a_launch_error_after_something_was_written_keeps_the_attempt(tmp_path, wrote):
    run(tmp_path, Fake({"no_program": True, **wrote}))
    fake = Fake()
    assert (run(tmp_path, fake).reason, fake.launches, attempts(tmp_path)) == ("reply_not_recorded", 0, ["attempt-1"])


def test_a_prompt_with_carriage_returns_runs_and_is_read_again(tmp_path):
    first = run(tmp_path, Fake(), prompt="one\r\ntwo\rthree")
    fake = Fake()
    assert first.valid and run(tmp_path, fake, prompt="one\r\ntwo\rthree") == first and fake.launches == 0


def test_another_refusal_of_the_supervisor_goes_on(tmp_path):
    run(tmp_path, Fake())
    (tmp_path / "private/runs/A/c1/r1/review-1/eval/prompt.txt").write_text("another prompt")
    with pytest.raises(RunnerError):
        run(tmp_path, Fake())


def test_a_finished_unit_returns_the_same_entries_and_launches_nothing(tmp_path):
    first, fake = run(tmp_path, Fake()), Fake()
    assert run(tmp_path, fake) == first
    assert fake.launches == 0


def test_a_reply_without_a_completion_record_is_not_launched_again(tmp_path):
    with pytest.raises(KeyboardInterrupt):
        run(tmp_path, Fake({"stop": True}))
    fake = Fake()
    found = run(tmp_path, fake)
    assert (found.reply, found.valid, found.reason, fake.launches) == (None, False, "reply_not_recorded", 0)


def test_a_second_stop_after_the_retry_finished_launches_no_third_call(tmp_path):
    with pytest.raises(KeyboardInterrupt):
        run(tmp_path, Fake({"stop": True}))
    # a killed run: no reply had arrived
    (tmp_path / "private/runs/A/c1/r1/review-1/eval/attempt-1/stdout.jsonl").unlink()

    def stop_before_the_unit_record(supervisor):
        def stop(*args):
            raise KeyboardInterrupt

        supervisor._finalize = stop

    with pytest.raises(KeyboardInterrupt):
        run(tmp_path, Fake(), before=stop_before_the_unit_record)
    fake = Fake()
    found = run(tmp_path, fake)
    assert (found.reply, found.valid, fake.launches) == ("reply", True, 0)
    assert [entry["attempt"] for entry in found.calls] == [1, 2]
    state = json.loads((tmp_path / "private/run-state.json").read_text())
    assert [entry["state"] for entry in state["calls"]] == ["interrupted", "complete-valid"]


def test_the_proxy_gets_an_empty_cache_folder(tmp_path, monkeypatch):
    user = tmp_path / "user-cache"
    spec = importlib.util.spec_from_file_location("models_under_test", MODELS_PY)
    models = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(models)
    newer = json.loads(models.BUNDLED.read_text()) | {"version": "9999-01-01.1"}
    monkeypatch.setenv("XDG_CACHE_HOME", str(user))
    models.cache_dir().mkdir(parents=True)
    (models.cache_dir() / "models.json").write_text(json.dumps(newer))
    assert models.load()[1] != "bundled"  # the user's list wins in the user's environment
    fake = Fake()
    run(tmp_path, fake)
    cache = Path(fake.envs[0]["XDG_CACHE_HOME"])
    assert cache.is_dir() and list(cache.iterdir()) == []
    monkeypatch.setenv("XDG_CACHE_HOME", str(cache))
    assert models.load()[1] == "bundled"
