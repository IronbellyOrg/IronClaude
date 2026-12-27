415c3f0d7db3838d9d3f99e3b8385ce165c4ab47 213eac3336d670179886bf7e21c06912e0b895e8
**Acceptance criteria**

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/` unless written in full.

| Criterion | Mark | Citation |
|---|---|---|
| T5.AC1 (a model outside the two allowed) | met | `judge.py:382-383`, `judge.py:510-511`, `tests/test_judge_broken.py:13-17` |
| T5.AC2 (empty model log, live and not live) | met | `judge.py:510-515`, `tests/test_judge_broken.py:26-29` |
| T5.AC3 (the known-good marker) | met | `judge.py:373`, `judge.py:382-383`, `tests/test_judge_broken.py:32-37` |
| T5.AC4 (no `run.json`) | unmet (F1.1, F1.2) | `judge.py:438-444`, `judge.py:539`, `tests/judge_runs/runner-crash/_remove.txt:1` |
| T5.AC5 (no `links.json`) | met | `judge.py:491`, `judge.py:512-513`, `tests/test_judge_broken.py:51-53` |
| T5.AC6 (the runner caught its own error) | met | `judge.py:403-405`, `tests/test_judge_broken.py:56-59` |
| T5.AC7 (service outage) | met | `judge.py:390-392`, `judge.py:411-412`, `tests/judge_runs/outage-near/streams/3-build.jsonl:2` |
| T5.AC8 (no final result record) | met | `judge.py:413-414`, `tests/judge_runs/no-result-near/run.json:54-57` |
| T5.AC9 (review failed) | met | `judge.py:539`, `tests/test_judge_broken.py:62-67` |
| T5.AC10 (garbled audit reply) | met | `judge.py:429`, `tests/test_judge_broken.py:70-83` |
| T5.AC11 (rejected grader reply count) | met | `judge.py:418-435`, `tests/test_judge_broken.py:86-97` |
| T5.AC12 (tests seen failing, then passing) | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test.md:6-8` (the `t5-red.md` file beside it shows 15 failed, 1 passed) |
F1.1 sev=blocking trigger=B1 ac=T5.AC4 at=tests/judge_runs/runner-crash/_remove.txt:1 anchor="A folder with `started.json` and no `run.json` (saved with `_remove.txt`)" chk=y,n,n,n family=missing-example fix=add a saved example whose `_remove.txt` lists `run.json` (and `links.json` and `proxy.log`, which a real run without `run.json` also lacks) and point the test at it first=A1 origin=new: The only saved `_remove.txt` for this reason removes `links.json`, which is the missing-copy case of T5.AC5. No saved example for the missing `run.json` case exists; the test deletes the file in code (`tests/test_judge_broken.py:42`).
F1.2 sev=blocking trigger=B1 ac=T5.AC4 at=judge.py:539 anchor="whose other figures are `null`" chk=y,n,n,n family=unknown-shown-as-known fix=when `run.json` is missing, set `review_failed` to null with a reason, give `fault` a reason in `nulls`, and assert both first=A1 origin=new: With no `run.json` there are no steps, so `review_failed` comes out as `false`. That says the review did not fail, which the judge cannot know. `fault` is null with no reason. The test at `tests/test_judge_broken.py:47-48` checks neither.
F1.3 sev=blocking trigger=B2 ac=T5.AC4 at=judge.py:543-550 anchor=run.py:511 chk=n,y,n,n family=false-null-reason fix=when `run.json` is missing, write one true reason ("there is no readable run.json") for `freeze`, `seconds`, `tokens`, `served`, `grader_model` and `invalid_grader_replies` first=A1 origin=new: The record states causes that are not true.
F1.4 sev=blocking trigger=B4 ac=scope at=judge.py:427-431 anchor="0 only when the report of every started review step was read and holds no rejection record" chk=n,n,n,y family=unread-counted-zero fix=read the report file in `_rejections` and return null with a reason on `OSError` first=A1 origin=new: A report that exists but cannot be read passes the `is_file()` check. `_records` then turns the read error into an empty list (`judge.py:38-41`), so the count is 0 instead of null. This is a rare case.
