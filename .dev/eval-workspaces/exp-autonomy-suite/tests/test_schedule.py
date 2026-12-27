"""The scheduler and the known-good command (issue 1667, part 06). Made-up jobs and a made-up clock."""

import fcntl
import json
import os
import signal
import threading

import freeze
import pytest
import run
import schedule
from test_baseline import World
from test_steps import options


class Made:
    """A launcher and a judge that start nothing: a job writes its folder, the judge a record."""

    def __init__(self, tmp_path, outcomes=()):
        self.runs, self.outcomes = tmp_path / "runs", list(outcomes)
        self.launched, self.judged, self.waits, self.running, self.most, self.clock = [], [], [], 0, 0, 0.0
        self.code, self.folders, self.ended, self.printed = 0, True, [], True

    def launch(self, argv, stdout):
        def value(flag):
            return argv[argv.index(flag) + 1] if flag in argv else None

        cell = (value("--arm"), value("--job"), value("--patch"), int(value("--repeat")))
        self.launched.append((*cell, int(value("--attempt")), int(value("--slot")), "--live" in argv))
        self.running += 1
        self.most = max(self.most, self.running)
        folder = self.runs / f"{cell[1]}-{cell[0]}-{cell[3]}-{len(self.launched):03}"
        if self.folders:
            self.folder(folder, live="--live" in argv, fault=cell[2], seeded=False)
        if self.folders and self.printed:
            stdout.write(f"{folder}\n".encode())
        made = self

        class Process:
            def poll(self):
                made.running -= 1
                return made.code

            def terminate(self):
                made.ended.append("terminate")

            def wait(self, timeout=None):
                made.ended.append("wait")
                return 0

        return Process()

    def folder(self, path, **launch):
        path.mkdir(parents=True)
        launch.setdefault("manifest_sha256", freeze.manifest_hash())
        (path / "started.json").write_text(json.dumps({"run_id": path.name, **launch}))

    def judge(self, run_dir, fault_json, results):
        started = json.loads((run_dir / "started.json").read_text())
        job, arm, repeat = run_dir.name.split("-")[:3]
        self.judged.append(run_dir.name)
        record = {
            "run_id": run_dir.name, "job": job, "arm": arm, "repeat": int(repeat),
            "fault": fault_json.parent.name if fault_json else None, "live": started["live"],
            "freeze": started["manifest_sha256"], "outcome": self.outcomes.pop(0) if self.outcomes else "PASS",
        }  # fmt: skip
        with results.open("a") as out:
            out.write(json.dumps(record) + "\n")

    def sleep(self, seconds):
        self.clock += seconds
        self.waits.append(seconds)

    def run(self, name, live=True, parallel=2):
        self.runs.mkdir(exist_ok=True)
        return schedule.run(
            name, live, parallel, self.runs, run.Lock, launch=self.launch, judge=self.judge,
            sleep=self.sleep, clock=lambda: self.clock,
        )  # fmt: skip


@pytest.fixture
def frozen(monkeypatch):
    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
    monkeypatch.setattr(freeze, "verify", lambda: None)


def _cells(made):
    return [(arm, job, patch and patch.split("/")[-2], repeat) for arm, job, patch, repeat, *_ in made.launched]


NORMAL = [("C1", job, None, 1) for job in ("J1", "J2", "J3", "J4", "J5", "J6")]
FAULTY = [("B", job, name, 1) for name, job in (("F1", "J1"), ("F2", "J2"), ("F3", "J4"), ("F4", "J3"))]


@pytest.mark.parametrize("name, cells", [("proof", NORMAL[:1]), ("calibration", FAULTY + NORMAL[1:])])
def test_an_unscored_set_runs_its_cells_in_order(tmp_path, name, cells):
    made = Made(tmp_path)
    assert made.run(name, live=False) == 0
    assert _cells(made) == cells and len(made.judged) == len(cells)


def test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing(tmp_path, frozen):
    made = Made(tmp_path)
    assert made.run("scored-1") == 0
    assert _cells(made) == NORMAL + FAULTY
    assert made.most == 2 and {entry[5] for entry in made.launched} == {1, 2}
    assert made.run("scored-1") == 0 and len(made.launched) == 10
    assert made.run("scored-2", parallel=1) == 0 and len(made.launched) == 30
    assert not list((made.runs / "locks").iterdir())


@pytest.mark.parametrize(
    "name, live, has_manifest",
    [("scored-1", False, True), ("scored-1", True, False), ("proof", True, True), ("calibration", True, True)],
)
def test_a_set_that_may_not_run_is_refused_with_no_job(tmp_path, monkeypatch, name, live, has_manifest):
    if has_manifest:
        freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
    monkeypatch.setattr(freeze, "verify", lambda: None)
    made = Made(tmp_path)
    with pytest.raises(freeze.Refused):
        made.run(name, live=live)
    assert not made.launched


def test_changed_files_stop_a_scored_set_before_the_next_cell(tmp_path, frozen, monkeypatch):
    made = Made(tmp_path)

    def verify():
        if made.launched:
            raise freeze.Refused("frozen-changed", "run.py")

    monkeypatch.setattr(freeze, "verify", verify)
    with pytest.raises(freeze.Refused):
        made.run("scored-1")
    assert len(made.launched) == 1 and made.ended == ["terminate", "wait"]


def test_a_broken_cell_is_retried_after_60_and_300_seconds_and_then_stops(tmp_path):
    made = Made(tmp_path, ["BROKEN"] * 3)
    assert made.run("proof", live=False) == 3
    assert [(entry[1], entry[4]) for entry in made.launched] == [("J1", 1), ("J1", 2), ("J1", 3)]
    assert sum(made.waits) >= 360


def test_two_broken_attempts_then_a_run(tmp_path):
    made = Made(tmp_path, ["BROKEN", "BROKEN", "PASS"])
    assert made.run("proof", live=False) == 0 and [entry[4] for entry in made.launched] == [1, 2, 3]


def test_a_stand_in_record_does_not_finish_a_live_cell(tmp_path):
    made = Made(tmp_path)
    assert made.run("proof", live=False) == 0
    assert made.run("proof", live=True) == 0 and [entry[6] for entry in made.launched] == [False, True]


def test_an_ended_unjudged_run_is_judged_and_not_run_again(tmp_path):
    made = Made(tmp_path)
    made.folder(made.runs / "J1-C1-1-old", live=False, fault=None, seeded=False)
    assert made.run("proof", live=False) == 0
    assert made.judged == ["J1-C1-1-old"] and not made.launched


@pytest.mark.parametrize(
    "launch", [{"manifest_sha256": "other"}, {"live": True}, {"fault": "/x/F1/fault.patch"}, {"seeded": True}]
)
def test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell(tmp_path, launch):
    made = Made(tmp_path)
    made.folder(made.runs / "J1-C1-1-old", **{"live": False, "fault": None, "seeded": False, **launch})
    assert made.run("proof", live=False) == 0
    assert "J1-C1-1-old" not in made.judged and len(made.launched) == 1


@pytest.mark.parametrize("code", [2, 1])
def test_a_refused_job_or_one_with_no_folder_stops_the_schedule(tmp_path, code):
    made = Made(tmp_path)
    made.code, made.folders = code, False
    assert made.run("calibration", live=False, parallel=1) == 2 and len(made.launched) == 1


def test_an_interrupted_schedule_ends_its_jobs(tmp_path):
    made = Made(tmp_path)

    def stop(seconds):
        raise KeyboardInterrupt

    def launch(argv, stdout, real=made.launch):
        process = real(argv, stdout)
        process.poll = lambda: None
        return process

    made.launch, made.sleep = launch, stop
    with pytest.raises(KeyboardInterrupt):
        made.run("calibration", live=False)
    assert made.ended == ["terminate", "terminate", "wait", "wait"]


def test_a_second_schedule_is_refused(tmp_path):
    made = Made(tmp_path)
    (made.runs / "locks").mkdir(parents=True)
    (made.runs / "locks/schedule.lock").write_text(json.dumps({"runner": os.getpid(), "group": None}))
    with pytest.raises(run.Refused):
        made.run("proof", live=False)


def test_a_launch_waits_for_another_that_holds_the_locks_folder(tmp_path):
    folder = tmp_path / "locks"
    folder.mkdir()
    held = os.open(folder, os.O_RDONLY)
    fcntl.flock(held, fcntl.LOCK_EX)
    later = threading.Timer(0.3, lambda: os.close(held))
    later.start()
    run.Lock(folder / "a.lock").release()
    later.join()


def test_known_good_is_refused_while_a_job_runs(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
    (world.runs / "locks").mkdir(parents=True)
    (world.runs / "locks/J1-B-1.lock").write_text("{}")
    assert run.main(["known-good", "--workflow-commit", "HEAD"]) == 2
    assert "a job holds" in capsys.readouterr().err


@pytest.mark.usefixtures("no_workflow_copy")
def test_known_good_gives_six_pass_records(tmp_path, monkeypatch, capsys):
    build_options, real = options(tmp_path)[1], run.sandbox.build
    monkeypatch.setattr(run.sandbox, "build", lambda *args, **kwargs: real(*args, **{**kwargs, **build_options}))
    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
    assert run.main(["known-good", "--workflow-commit", "HEAD"]) == 0, capsys.readouterr().out
    rows = [json.loads(line) for line in (tmp_path / "runs/results.jsonl").read_text().splitlines()]
    assert [(r["job"], r["arm"], r["outcome"], r["live"]) for r in rows] == [
        (f"J{n}", "C2", "PASS", False) for n in range(1, 7)
    ]
    assert not list((tmp_path / "runs/locks").iterdir())


@pytest.mark.parametrize("action", ["known-good", "baseline"])
def test_changed_frozen_files_refuse_the_model_free_runs(tmp_path, monkeypatch, capsys, action):
    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")

    def changed():
        raise freeze.Refused("frozen-changed", "run.py")

    monkeypatch.setattr(freeze, "verify", changed)
    assert run.main([action]) == 2
    assert "frozen-changed" in capsys.readouterr().err and not (tmp_path / "runs").exists()


@pytest.mark.parametrize("lock", [{"runner": 4_000_000, "group": 4_000_001}, {"runner": 4_000_000, "group": None}])
def test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again(tmp_path, lock):
    made = Made(tmp_path)
    made.folder(made.runs / "J1-C1-1-old", live=False, fault=None, seeded=False)
    (made.runs / "locks").mkdir()
    (made.runs / "locks/J1-C1-1.lock").write_text(json.dumps(lock))
    assert made.run("proof", live=False) == 0
    assert made.judged == ["J1-C1-1-old"] and not made.launched


def test_a_half_written_lock_counts_as_held(tmp_path):
    made = Made(tmp_path)
    made.folder(made.runs / "J1-C1-1-old", live=False, fault=None, seeded=False)
    (made.runs / "locks").mkdir()
    (made.runs / "locks/J1-C1-1.lock").write_text("{")
    made.run("proof", live=False)
    assert "J1-C1-1-old" not in made.judged


def test_three_broken_in_a_row_stop_also_when_they_reach_six(tmp_path):
    made = Made(tmp_path, ["BROKEN"] * 6)
    assert made.run("proof", live=False) == 3
    made.outcomes = ["BROKEN"] * 3
    assert made.run("proof", live=False) == 3


def test_a_crashed_job_that_left_a_folder_is_judged_and_retried(tmp_path):
    made = Made(tmp_path, ["BROKEN", "PASS"])
    made.code, made.printed = 1, False
    assert made.run("proof", live=False) == 0
    assert len(made.judged) == 2 and [entry[4] for entry in made.launched] == [1, 2]


def test_changed_files_stop_a_scored_set_before_a_run_is_judged(tmp_path, frozen, monkeypatch):
    made = Made(tmp_path)

    def verify():
        if made.launched or not made.judged:
            raise freeze.Refused("frozen-changed", "judge.py")

    made.folder(made.runs / "J1-C1-1-old", live=True, fault=None, seeded=False)
    monkeypatch.setattr(freeze, "verify", verify)
    with pytest.raises(freeze.Refused):
        made.run("scored-1")
    assert not made.judged and not made.launched


def test_a_second_signal_does_not_cut_the_clean_up_short():
    before = {number: signal.getsignal(number) for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)}
    try:
        with pytest.raises(SystemExit):
            run._stop(signal.SIGINT, None)
        assert {signal.getsignal(number) for number in before} == {signal.SIG_IGN}
    finally:
        for number, handler in before.items():
            signal.signal(number, handler)


def test_copies_of_one_broken_record_are_one_attempt(tmp_path):
    made = Made(tmp_path, ["PASS"])
    made.runs.mkdir()
    record = {"run_id": "r", "arm": "C1", "job": "J1", "fault": None, "repeat": 1, "live": False, "freeze": None}
    (made.runs / "results.jsonl").write_text((json.dumps({**record, "outcome": "BROKEN"}) + "\n") * 6)
    assert made.run("proof", live=False) == 0
    assert [entry[4] for entry in made.launched] == [2]


def test_a_signal_while_a_job_is_started_still_ends_that_job(tmp_path):
    made = Made(tmp_path)

    def launch(argv, stdout, real=made.launch):
        process = real(argv, stdout)
        signal.raise_signal(signal.SIGTERM)
        return process

    def stop(number, frame):
        raise SystemExit(128 + number)

    made.launch, before = launch, signal.signal(signal.SIGTERM, stop)
    try:
        with pytest.raises(SystemExit):
            made.run("proof", live=False)
        assert signal.getsignal(signal.SIGTERM) is stop
    finally:
        signal.signal(signal.SIGTERM, before)
    assert made.ended == ["terminate", "wait"]


def test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer(tmp_path):
    made = Made(tmp_path)
    made.runs.mkdir()
    record = {"run_id": "r", "arm": "C1", "job": "J1", "fault": None, "repeat": 1, "live": False, "freeze": None}
    rows = [{**record, "outcome": outcome} for outcome in ("BROKEN", "PASS")]
    (made.runs / "results.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows))
    with pytest.raises(freeze.Refused, match="conflicting-records"):
        made.run("proof", live=False)
    assert not made.launched
