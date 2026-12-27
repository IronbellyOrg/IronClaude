"""`run.py schedule` (issue 1667, part 06): exit 0 finished, 3 after three broken attempts in a row, 2 refused."""

import json
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import freeze
import score

SUITE = Path(__file__).resolve().parent
RETRY_DELAYS = (60, 300)  # after the first and the second broken attempt in a row
MOST_BROKEN = 6
SCORED = ("scored-1", "scored-2")
SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)


def cells(name):
    """The cells of a set, each (arm, job, fault, repeat)."""
    def normal(jobs, repeat):
        return [("C1", job, None, repeat) for job in jobs]

    def faulty(repeat):
        return [("B", score.fault(f)["job"], f, repeat) for f in score.FAULTS]
    return {
        "proof": normal(score.JOBS[:1], 1),
        "calibration": faulty(1) + normal(score.JOBS[1:], 1),
        "scored-1": normal(score.JOBS, 1) + faulty(1),
        "scored-2": [cell for n in (2, 3) for cell in normal(score.JOBS, n) + faulty(n)],
    }[name]


def _records(results):
    text = results.read_text(encoding="utf-8") if results.is_file() else ""
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def attempts(results, cell, live):
    """(whether the cell is finished, its broken attempts) for this freeze and this kind of run."""
    arm, job, fault, repeat = cell
    mine = {
        r.get("run_id"): r for r in _records(results)  # the judge appends on every call: one record a run
        if (r.get("arm"), r.get("job"), r.get("fault"), r.get("repeat")) == (arm, job, fault, repeat)
        and r.get("freeze") == freeze.manifest_hash() and r.get("live") is live and not r.get("seeded")
    }.values()  # fmt: skip
    broken = sum(r.get("outcome") == "BROKEN" for r in mine)
    return broken < len(mine) or broken >= MOST_BROKEN, broken


def unjudged(runs, cell, live, held):
    """Folders of this cell and launch that ended with no record: judged, never run again."""
    arm, job, fault, repeat = cell
    lock = runs / "locks" / f"{job}-{arm}-{repeat}.lock"
    if lock.is_file() and held(lock):
        return []
    known = {r.get("run_id") for r in _records(runs / "results.jsonl")}
    found = []
    for folder in sorted(runs.glob(f"{job}-{arm}-{repeat}-*")):
        try:
            started = json.loads((folder / "started.json").read_text(encoding="utf-8"))
            planted = Path(started["fault"]).parent.name if started["fault"] else None
            same = (started["manifest_sha256"], started["live"], planted) == (freeze.manifest_hash(), live, fault)
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if same and not started.get("seeded") and folder.name not in known:
            found.append(folder)
    return found


def _judge(run_dir, fault_json, results):
    argv = [sys.executable, str(SUITE / "judge.py"), str(run_dir), "--results", str(results)]
    argv += ["--fault", str(fault_json)] if fault_json else []
    subprocess.run(argv, check=True, stdout=subprocess.DEVNULL)


def _command(cell, live, slot, attempt, parallel):
    arm, job, fault, repeat = cell
    argv = [sys.executable, str(SUITE / "run.py"), "job", "--job", job, "--arm", arm, "--repeat", str(repeat)]
    argv += ["--slot", str(slot), "--attempt", str(attempt), "--parallel", str(parallel)]
    argv += ["--patch", str(SUITE / "faults" / fault / "fault.patch")] if fault else []
    return argv + (["--live"] if live else [])


def run(name, live, parallel, runs, lock, *, launch=None, judge=_judge, sleep=time.sleep, clock=time.monotonic):
    """Run one set. `lock` is the runner's lock class; `launch` and `judge` are replaced in tests."""
    launch = launch or (lambda argv, stdout: subprocess.Popen(argv, stdout=stdout))
    scored, frozen = name in SCORED, freeze.manifest_hash() is not None
    if scored and not (live and frozen):
        raise freeze.Refused("not-frozen", "a scored set needs --live and a manifest")
    if not scored and live and frozen:
        raise freeze.Refused("already-frozen", f"a live {name} set would fill cells of the scored runs")
    results = runs / "results.jsonl"
    own = lock(runs / "locks" / "schedule.lock")
    running, ready, in_a_row, code = {}, {}, {}, 0  # running: slot -> (cell, process, its output)

    def judge_folder(cell, folder):
        if scored:
            freeze.verify()  # a changed judge never writes a record
        judge(folder, SUITE / "faults" / cell[2] / "fault.json" if cell[2] else None, results)

    try:
        waiting = cells(name)
        while True:
            for cell in list(waiting):
                slot = next((n for n in range(1, parallel + 1) if n not in running), None)
                if code or not slot:
                    break
                if ready.get(cell, 0) > clock():
                    continue
                for folder in unjudged(runs, cell, live, lock.held):
                    judge_folder(cell, folder)
                finished, broken = attempts(results, cell, live)
                waiting.remove(cell)
                if finished:
                    continue
                if scored:
                    freeze.verify()
                output, got = tempfile.TemporaryFile(), []
                # a signal between the start and the note of a job would leave it running, so it waits
                old = [(n, signal.signal(n, lambda number, _: got.append(number))) for n in SIGNALS]
                running[slot] = (cell, launch(_command(cell, live, slot, broken + 1, parallel), output), output)
                for number, handler in old:
                    signal.signal(number, handler)
                if got:
                    signal.raise_signal(got[0])
            ended = [(slot, s) for slot, (_, process, _) in running.items() if (s := process.poll()) is not None]
            if not ended:
                if not running and (code or not waiting):
                    return code
                sleep(1)
                continue
            for slot, status in ended:
                cell, _, output = running.pop(slot)
                output.seek(0)
                folder = Path((output.read().decode(errors="replace").strip().split("\n"))[-1])
                found = [folder] if (folder / "started.json").is_file() else unjudged(runs, cell, live, lock.held)
                if status == 2 or not found:  # a job that crashed may have left a folder and printed nothing
                    print(f"schedule: the job of {cell} ended with {status} and no run", file=sys.stderr)
                    code = 2
                    continue
                before = attempts(results, cell, live)[1]
                for folder in found:
                    judge_folder(cell, folder)
                finished, broken = attempts(results, cell, live)
                if broken == before:  # a run, not a broken attempt
                    continue
                in_a_row[cell] = in_a_row.get(cell, 0) + 1
                if in_a_row[cell] > len(RETRY_DELAYS):  # also when this attempt was the sixth in all
                    code = code or 3
                elif not finished:
                    ready[cell] = clock() + RETRY_DELAYS[in_a_row[cell] - 1]
                    waiting.insert(0, cell)
    finally:
        for _, process, _ in running.values():  # `run.py` turns this into its own clean-up
            process.terminate()
        for _, process, _ in running.values():
            process.wait()
        own.release()
