review: 2 of 3 (the reviewer's header said 3 of 3; the brief gave the wrong number, this is the first re-review of the repaired plan)

Candidate: .dev/tasks/to-do/TASK-WF-designSpec-20261211-121955/TASK-WF-designSpec-20261211-121955.md (sha256 56dbaaf37796939dcb5790da048f296fdb1f59f76697dc05733e3d81c22210a4). Baseline: the archived plan TASK-WF-designSpec-20261211-050041 (sha256 55e98b1e...). Prior report: .dev/reflect/pre-designSpec-20261211050402/adversarial/merged-output.md.

F1: resolved. Task 9 now has a builder in `commands.py` that `run` and `gather` both call. `process` runs `classify_all`, `output` runs "from render on", and a gather-to-output test is added.
F2: resolved. Tasks 8 and 13 now say "a module that raises past its deadline" is `failed`, and "a worker or group kill writes nothing ... next tick records interrupted". The ignore-deadline test asserts `interrupted`.
F3: resolved. Gate G now adds "rerun once at every gate ... a different failure counts as a new failure".
F4: resolved. `_publish`, `_publish_latest`, `_trim_history`, `HISTORY_RETENTION_SECONDS`, `LATEST_LOCK_WAIT_S` and `_PublishError` stay in `commands.py`. The `_fail_in_commands` patches in `tests/sweep/test_cli_contract.py` (`os.link`, `unlink`, `write`, `makedirs`) only fire for calls made from `commands` frames, and those calls stay there.
F5: resolved. Tasks 3 and 10 set `SUPERCLAUDE_RUN_LEDGER`, `XDG_STATE_HOME` and `--ledger` under `tmp_path`. Both controls exist (`src/superclaude/cli/sweep/ledger.py:388`, `src/superclaude/cli/asks/commands.py:73`).

N1 origin=changed blocking (Decision, broken plan check): Task 11 says the "`interrupted` rewrite copy ... `failure_count` from the previous record". Task 13 says `failure_count` is "previous value plus 1 on ... `interrupted`". Both show up as Task 13 tests (the kill-point copy check and the +1 test), so they cannot both pass on the same interrupted record. The spec (`source.md:209`, "consecutive") does not settle it. Fix: pick one rule for the interrupted rewrite and state it in both tasks. Plan lines 184 and 211.
N2 origin=changed Medium: Task 9 does not say where `gather` gets window, `output_dir`, scope and runs on the tick path. `run` takes them from CLI args, and `ModuleContext` has only root and params. It also does not say which stage does the `dataclasses.replace` of ctx between collect and classify. Plan line 152.
N3 origin=unchanged Medium: Task 1 records only "whether it failed the same way again" (flakiness), not the failure form. Gate G's "same way as recorded" therefore has nothing to compare against. Plan line 36.

verdict: FAIL
No scoped PASS line, because N1 is open.

Covered: all `diff-w.txt` hunks; F1 to F5 checked against the AFTER text; cross-checks of Tasks 8, 9, 10, 11, 13 and 14, including the Task 14 to Task 10 edge against the Tasks 8-14 landing unit, which is consistent; `source.md:209`; `commands.py` lines 521-622; and the sweep test patches.
