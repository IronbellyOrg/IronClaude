1e69c83c1abd4532f86b71e466d8468cd3c93353
# Task 3 spec compliance review (one session of check 2)

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672`. There are no earlier blocking findings, so there are no status lines.

## Acceptance criteria

| AC | What it asks, in short | Mark | Citation |
|---|---|---|---|
| T3.AC1 | `python` and `pytest` import from the session folder; no parent token in a fake run | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:181`, `T3.AC1@.../tests/test_repro_first.py:291` |
| T3.AC2 | The two prompts differ by one paragraph | met | `.../repro_first/arm_b.md:3`, `.../repro_first/session.py:110` |
| T3.AC3 | Clean second session, edits caught, missing answer, process group killed, plain kill handled | met | `.../repro_first/session.py:205`, `:223-225`, `:122-123`, `:81`, `:105-106`, `.../tests/test_repro_first.py:448` |
| T3.AC4 | Limits and broken rules, including the `.venv` exception | unmet (F1.1) | `.../repro_first/session.py:155` |
| T3.AC5 | Saved outputs hold no gateway value and no linked file | unmet (F1.2) | `.../repro_first/session.py:226`, `:238-239` |
| T3.AC6 | Live path with a stubbed proxy | met | `.../repro_first/session.py:88-106`, `.../tests/test_repro_first.py:433-445` |
| T3.AC7 | Reads no runtime id at start | met | `.../repro_first/session.py:190-191`, `.../proof.py:192` |

In the table, `...` stands for `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks`.

## Findings

F1.1 ac=T3.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:155 anchor="every other path under the checkout still marks broken" chk=y,n,n,n family=venv-exemption-prefix fix=Exempt only a real path inside `.venv`, for example `re.sub(re.escape(str(host / ".venv")) + r"""(?![\w-]|\.\w)(?![^\s"'\\]*/\.\.)""", "", stream)`, and add fake transcripts for `.venv-old/x` and `.venv/../src/x.py` covers="every other path under the checkout still marks broken": the code deletes the text `<checkout>/.venv` wherever it appears. So `<checkout>/.venv-old/x` and `<checkout>/.venv/../src/superclaude/calc.py` (the host copy that holds the fix) are not marked broken. The test at test_repro_first.py:386 covers only the allowed case.

F1.2 ac=T3.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:226 anchor="Saved outputs hold no planted gateway value and no linked file"; /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:255 chk=y,n,y,n family=followed-link fix=Make `plain_all` return "" for a symbolic link (a shortcut file pointing elsewhere), and add a test in which the fake session runs `ln -sfn <host file> ../streams/B.jsonl` covers="no linked file": `plain()` refuses links, but the transcript is read by `plain_all`, which follows them. The session can write next to its own folder, so it can replace its transcript file with a link to any file this user can read. `save` then copies that file into `results/`. Only the gateway value and text that looks like a credential are removed, so other secrets in it would be saved.

F1.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:205 anchor="Before a session box is removed, `results/repro_first_sessions/<round>/<id>-<arm>-<attempt>/` gets the answer" chk=n,n,n,y family=save-order fix=Pass the target folder to `run_session` and call `save` inside the `with common.box()` block covers=source decisions D2 and D3 (`source.md` lines 48-49): the temporary session folder is removed when `run_session` returns, and `save` runs afterwards (`repro_first/check.py:181`). I found no difference in outcome, because everything that gets saved is already held in memory.

F1.4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:133 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-autonomy-suite/run.py:299 chk=n,n,n,n family=read-result-not-reused fix=none needed: the task says to reuse `read_result`, and the code parses the result record itself. This departure is necessary, because `read_result` returns only cost, turns and permission refusals, not the error type or token counts that the limit and broken rules need.

## Correctness gaps (advisory, non-gating)

| # | Gap | Location | Disagreement | Evidence |
|---|-----|----------|--------------|----------|
| 1 | The edit check reads every file, including new ones the session made. An unreadable new file would raise an error after a paid session and lose its figures and outputs. Fix: hash only the names recorded before the session. | `session.py:117` | `edited()` compares only the earlier names | `session.py:117`, `session.py:123` |
| 2 | A live session has `claude` on its search path and the gateway token in its environment. A nested `claude` call would be spend outside the per-session and total money limits. The plan requires reusing the helper that does this. | `session.py:179` | `--max-budget-usd` caps only the outer session | `exp-autonomy-suite/sandbox.py:37`, `sandbox.py:142-146` |

## Notes

- **Spec units:** 7 audited, 5 met, 2 unmet.
- **Edit detection:** the code compares file hashes taken right after the first commit, not the commit id as decision D4 words it. I see no behaviour difference.
- **Bare `pytest`:** the test runs `python -m pytest`, never the `pytest` program. The search path setting should cover it, but no test shows it.
- **Moving files:** `repro_first/check.py` grew from 115 to 260 lines while I was reviewing (later task's work). The recorded run of 71 passing tests in `t3-test-2.md` may not cover the current tree.

I ran nothing (no shell), so F1.1 and F1.2 come from reading the code. I also could not check that the forbidden files are unchanged, or whether the real `claude` starts tool commands outside the process group that gets killed.
