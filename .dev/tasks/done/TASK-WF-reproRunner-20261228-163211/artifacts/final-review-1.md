The code meets all 27 acceptance criteria as far as reading it can show, but I am returning **issues** for two reasons. I ran nothing; test and check results come from the saved logs.

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/`. `<pkg>` is `.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211`, and `<exp>` is `.dev/eval-workspaces/exp-proof-checks`.

**Issue 1: the saved review prompts are not what the reviewers were given (tasks 1, 2 and 3).**
- **Task 3 admits it.** `<pkg>/artifacts/retries/T3/notes.md:4` says: "The third review of this task was given a shortened brief; the saved prompt-3-1.md is the full template, not what was sent." That third review is the one that closed the task.
- **Tasks 1 and 2 show the same gap (my inference).** Each closing reviewer marks earlier findings resolved by number and describes them, but the saved prompt's "earlier findings" field is empty.
  - Task 1: `<pkg>/artifacts/retries/T1/prompt-3-1.md:9` against `review-3.md:4-5`.
  - Task 2: `<pkg>/artifacts/retries/T2/prompt-2-1.md:9` against `review-2.md:4`.
- **Why it matters.** The saved text matches the required template, but it is not an accurate record. Nothing shows these closing reviews used the full, unchanged criteria.
- **Fix.** Re-run the three reviews with the exact template, and save each under the next free number. Move the three old prompts to `<pkg>/artifacts/superseded-prompts/` with a README.

**Issue 2: three tests start the real `claude` program, which the plan forbids.**
- The plan says: "No paid model call, no real `claude`, no network in this part, in code or in tests."
- `<exp>/tests/test_repro_first.py:920` calls `common.freeze` without putting fake tools on the search path. Freezing runs `claude --version` (`<exp>/common.py:30`, `:40`, `:76`).
- No model is called, so nothing is spent. The other freeze tests in this folder avoid it with fake programs (`<exp>/tests/test_common_freeze.py:17-25`).
- **Fix (one line in the test helper `whole_run`):** `monkeypatch.setattr(common, "tool_version", lambda name: "stand-in")`.

**Minor notes, which do not fail the review**
- Each of the two control rows judges only its own bad test (`<exp>/repro_first/check.py:117`). The task 2 wording asks for "ok" only when both score wrong. Every user of the rows requires both to be ok, so the outcome is the same.
- The ruff (style check) result is in `t5-ruff.md`, not in `t5-test.md` as the plan says.
- `<pkg>/artifacts/t5-make.md` is untracked and `progress.md` is unstaged. Run `git add .dev/tasks`.
- The notes files hold no confirmed problem that is still open.

**Not checked**
- I could not compare against the start commit. That protected files are untouched rests only on file modification order and the clean git status for them.
- I found no record of the coordinator approving the plan before the build, or of who published the draft pull request. The hosted-check log does not name the commit it ran on.

FINAL: issues evidence=T1.AC1@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:59,T1.AC2@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:74,T1.AC3@.dev/eval-workspaces/exp-proof-checks/repro_first/symptom.py:14,T1.AC4@.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:50,T2.AC1@.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:18,T2.AC2@.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:39,T2.AC3@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:103,T3.AC1@.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:188,T3.AC2@.dev/eval-workspaces/exp-proof-checks/repro_first/arm_b.md:3,T3.AC3@.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:235,T3.AC4@.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:152,T3.AC5@.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:251,T3.AC6@.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:89,T3.AC7@.dev/eval-workspaces/exp-proof-checks/proof.py:192,T4.AC1@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:229,T4.AC2@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:225,T4.AC3@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:179,T4.AC4@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:177,T4.AC5@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:135,T5.AC1@.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:209,T5.AC2@.dev/eval-workspaces/exp-proof-checks/repro_first/judge.py:99,T5.AC3@.dev/eval-workspaces/exp-proof-checks/repro_first/judge.py:101,T5.AC4@.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:953,T5.AC5@.dev/eval-workspaces/exp-proof-checks/repro_first/judge.py:159,T5.AC6@.dev/eval-workspaces/exp-proof-checks/repro_first/PLAN.md:20,T5.AC7@.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t5-test-3.md:8,T5.AC8@.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t5-make.md:9 issues: (1) the saved prompts of the closing reviews are not what was sent: task 3 admitted at artifacts/retries/T3/notes.md:4 (retries/T3/prompt-3-1.md), tasks 1 and 2 inferred from empty earlier-findings fields (retries/T1/prompt-3-1.md:9, retries/T2/prompt-2-1.md:9); (2) plan constraint "no real claude in tests" is broken at .dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:920, where the freeze runs `claude --version`.
