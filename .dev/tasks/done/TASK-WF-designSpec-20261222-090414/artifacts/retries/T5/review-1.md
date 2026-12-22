6d359a57e3c449a49848047c3b81089072ab4420 tree=3c3310231c63a3f836a010d4eb9186cc7d3fde86
**Earlier blocking findings:** none (first review).

**AC status**

- T5.AC1: met on a static read only. I have no shell and could not run `uv run pytest`. Six new tests exist, and `exit_for("store_size_limit") == 0` is added at `tests/issue_watch/test_cycle.py:1220`. The "1055 passed" line comes from the author's note in the diff context, and I did not verify it. Cite `T5.AC1@tests/issue_watch/test_cycle.py:10601`, `:10616`, `:10634`, `:10656`, `:10672`, `:10681`.
- T5.AC2: unmet, finding F1.1.
  - The over-the-limit half is met. `tests/issue_watch/test_cycle.py:10601-10613` reads `audit.jsonl` through `_lines_of`, which checks it against the reason table. It requires exactly one `store_size_limit` line. It checks `store_bytes` and `trimmed_entries`, and that the cycle line follows (`lines[-2] == warning and lines[-1]["kind"] == "cycle"`).
  - The failed-discovery half has no test. The production path does behave as the AC says (`src/superclaude/cli/issue_watch/cycle.py:2163`, where the trim and warning sit inside `if changed:`).
- T5.AC3: met.
  - The test at `tests/issue_watch/test_cycle.py:10616-10631` seeds 12 discovered issues. `eligibility_order` sorts never-examined issues ascending and `[:MAX_CANDIDATES]` cuts at 10 (`src/superclaude/cli/issue_watch/predicates.py:619`, `cycle.py:1260`). So 11 and 12 are discovered but not examined, and they survive.
  - A trim keyed on examined issues would remove them, so the test can fail.
  - The empty-read test (`tests/issue_watch/test_cycle.py:10634-10653`) keeps claimed, exhausted and in-backoff entries byte-equal and trims the 2 eligible ones.
- T5.AC4: met. `tests/issue_watch/test_cycle.py:10656-10669` seeds a claimed and an exhausted entry, over the limit. It asserts exit 0 and `cycle_complete`, saved size above the limit, `trimmed_entries == 0`, and entries equal to before. See note F1.2.
- T5.AC5: met. `tests/issue_watch/test_cycle.py:10672-10678` runs `dry_run=True`, compares the bytes of `dispatch.json`, and asserts no `store_size_limit` line. The dry-run path (`_commit_shadow`, `cycle.py:2181`) never reaches the trim.
- T5.AC6: met. `tests/issue_watch/test_cycle.py:10681-10698` patches `superclaude.cli.swarm.atomic.write_prepared_bytes`. That patch takes effect because `record.py:462` imports the function inside `save`. The test asserts `(6, "state_dir_unwritable")` and unchanged old bytes. It also asserts `_audit_lines == []`, `_warnings_of(res.lines, "store_size_limit") == []` and the stderr fallback reason. It makes no rollback claim for a later `chmod` or directory-sync failure.

**Findings**

F1.1 ac=T5.AC2 at=tests/issue_watch/test_cycle.py:10552-10698 anchor="A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6)." chk=amiss=y,false=n,harm=n,constraint=n family=ac2-failed-discovery-no-warning fix=add a test in the W13 section that seeds a clean store, runs a cycle whose discovery fails, and asserts `dispatch.json` is byte-identical and `_warnings_of(res.lines, "store_size_limit") == []` covers="A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6)": None of the six new tests runs a failed-discovery cycle. The task text asks for exactly those six tests. I searched `tests/` for `store_size_limit` and `__w13` and found no other test that does this. The AC clause therefore has no test behind it.

F1.2 ac=T5.AC4 at=tests/issue_watch/test_cycle.py:10663 anchor="returns the same exit code as the untrimmed store" chk=amiss=n,false=n,harm=n,constraint=n family=ac4-exit-compare fix=optional: run the same cycle on the same store without the padding and assert the two exit codes are equal: The test only asserts a fixed `exit_code == 0` and never compares it with an untrimmed run. This is a weak assertion, not a missing outcome, because 0 is the clean-store exit.

**Checks with no finding**

- Scope: only `tests/issue_watch/test_cycle.py` changed.
- Stores are seeded in `tmp_state` temp folders; no live store is touched.
- The `exit_for` assertion is beside line 1219.
- No new lock test was added.

**Not checked:** I did not run the suite, `make lint` or `make test`, and I did not check the Task 1 to 4 production code beyond the lines cited above.

F1.1 sev=blocking trigger=B1 ac=T5.AC2 at=tests/issue_watch/test_cycle.py:10552-10698 anchor="A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6)." chk=amiss=y,false=n,harm=n,constraint=n family=ac2-failed-discovery-no-warning fix=add a test in the W13 section that seeds a clean store, runs a cycle whose discovery fails, and asserts dispatch.json is byte-identical and no store_size_limit warning covers="A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6)" first=start origin=new: None of the six new tests runs a failed-discovery cycle, so this AC clause has no test behind it. Parent Read-back: the clause is byte-present at plan line 94.
F1.1 resolved
