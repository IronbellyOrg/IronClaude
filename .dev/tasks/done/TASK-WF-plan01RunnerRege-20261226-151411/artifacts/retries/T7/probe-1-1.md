4853be811d31b337a2fac96499dbf402f54c5946

## family: contract-check-crash

defect form: a path that a session named in a contract reaches a file-system call that can raise, so the step is not recorded as failed.
command: grep -n -E -e 'resolve\(\)|is_file\(\)|\.stat\(\)|copyfile' -- .dev/eval-workspaces/exp-autonomy-suite/run.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py
before:
.dev/eval-workspaces/exp-autonomy-suite/run.py:23:SUITE = Path(__file__).resolve().parent
.dev/eval-workspaces/exp-autonomy-suite/run.py:78:    path = (box.repo / name).resolve()
.dev/eval-workspaces/exp-autonomy-suite/run.py:79:    return path if path.is_file() and box.repo.resolve() in path.parents else None
.dev/eval-workspaces/exp-autonomy-suite/run.py:97:    if path.is_symlink() or not path.is_file():
.dev/eval-workspaces/exp-autonomy-suite/run.py:109:    if report.stat().st_mtime < started - 0.01:  # the file clock can lag the wall clock by a few milliseconds
.dev/eval-workspaces/exp-autonomy-suite/run.py:161:    verdict = _mapping(package) if package.is_file() else {}
.dev/eval-workspaces/exp-autonomy-suite/run.py:180:        shutil.copyfile(revised, plan_file)
coupled sites: run.py:78-79 only (`_inside`, the one place a name written by a session becomes a path; its four callers are the report path, the plan file, the revised copy and the saved copy). Line 23 is the suite's own path. Line 97 tests a path the runner builds itself from a fixed step name. Lines 109, 161 and 180 work on paths `_inside` already resolved to an existing file inside the job repository. Line 180 can still raise when the session made its own plan file unwritable; that is a different defect form (a write that fails) and is left as it is, recorded in notes.md.
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:23:SUITE = Path(__file__).resolve().parent
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:79:        path = (box.repo / name).resolve()
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:80:        return path if path.is_file() and box.repo.resolve() in path.parents else None
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:100:    if path.is_symlink() or not path.is_file():
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:112:    if report.stat().st_mtime < started - 0.01:  # the file clock can lag the wall clock by a few milliseconds
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:164:    verdict = _mapping(package) if package.is_file() else {}
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:183:        shutil.copyfile(revised, plan_file)

## family: size-limit

defect form: the suite folder passes 1,500 lines and the coordinator has not been told.
command: find .dev/eval-workspaces/exp-autonomy-suite -type f -not -path '*/__pycache__/*' -not -path '*/.pytest_cache/*' -not -path '*/.ruff_cache/*' -print0 | xargs -0 wc -l | tail -1
before:
 2097 total
coupled sites: none in code. The rule has one site, the plan's Constraints line 27, and one act that meets it: telling the coordinator. Told twice on 2026-12-26: a progress note on the task (recorded, not delivered as mail) and the question msg_88c5e5587266 (delivered; options "Go on" and "Stop after task 7"). The telling is late: the folder passed 1,500 lines during task 6. No task 8 file is written before the coordinator's answer.
answer: at 16:29 UTC the question came back with the automatic reply msg_2e28d5b5f91f ("Your coordinator stopped without answering your question ... Decide it yourself and say what you chose when you report."). It is not a plan approval, an owner-only or a reserved decision, so the executor chose "Go on": tasks 8 and 9 are built, and the gate report names the size rule as broken for part 01 before any commit.
after:  2111 total
