16f7fa363cf70ac054cdf4a81b3eefb66f168fdb
## family inverted-skip-condition (from review r1-1, finding F1.1)

- defect form: a sentence in `./artifacts/pr-notes.md` says when a skipped test is skipped, and states the condition the wrong way round.
- search command: `grep -n -F -e "skips" -e "skipped" -- .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md`
- before-output (each line cut after its first clause):

```
pr-notes.md:8:- The real-tmux test of Task 1 (...) ran on the building machine and passed (`./artifacts/t1-pass.md` line 26). On a machine without tmux it is skipped.
pr-notes.md:70:| 1 | `./artifacts/t1-fail.md` (3 failed, 1 passed) | `./artifacts/t1-pass.md` (122 passed, 2 skipped) |
pr-notes.md:71:| 2 | `./artifacts/t2-fail.md` (3 failed) | `./artifacts/t2-pass.md` (80 passed, 2 skipped) |
pr-notes.md:77:The two skips in Tasks 1 and 2 are declared in `tests/swarm/test_tmux_detached.py` (lines 117 and 130) and fire only when tmux is absent or patched away.
```

- coupled sites: line 8 says the real-tmux test is skipped on a machine without the program; that test carries the `requires_tmux` mark (`tests/swarm/test_kill_cmd.py`), so the sentence is right and stays. Lines 70 and 71 only quote the counts. Line 77 is the only wrong one.

- after: pr-notes.md:77 now reads "The two skipped tests in Tasks 1 and 2 are declared in `tests/swarm/test_tmux_detached.py` (lines 117 and 130). They cover the paths for a machine without tmux and are skipped here because tmux is installed on the building machine; they run only when tmux is absent." Lines 8, 70 and 71 are unchanged.
