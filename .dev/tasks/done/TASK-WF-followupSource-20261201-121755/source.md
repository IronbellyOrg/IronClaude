# Issue 790 follow-up pass: the coordinator's own brief, closeout and the post-merge audit

Branch `ironbelly/issue-790-brief`, cut from `origin/integration` (which already holds pull request 1017). Issue 790 is item C9 of coordinator issue 716. Pull request 1017 delivered only the launched-agent prompt part (`src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, its renderer `scripts/orca_worktree.py`, the `Secrets:` line in `src/superclaude/core/WORKER-CONTRACT.md` section 5, golden tests in `tests/skills/test_launch_prompt_handoff.py`). Read `.dev/issues/790/issue-summary.md`, `.dev/issues/790/design.md` and the merged design under `.dev/brainstorms/20261201-c9-handoff-prompt-template/` for the earlier decisions. The plan must cover the three items below and nothing else.

## Item 1: the coordinator's own worker brief

Files: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/cli/issue_pipeline/brief.py`. The brief template must carry, in a fixed and test-pinned order:

- the Fixes or Refs rule: the pull request body names the issue on one line, `Fixes <repo>#<N>` only when the pull request delivers every acceptance criterion of the issue, otherwise `Refs <repo>#<N>`;
- the secrets line (equal in wording to the `Secrets:` line already in `WORKER-CONTRACT.md` section 5 and in `launch-prompt.md`);
- the regression gate line: run the repository's own checks before any commit or push, fail closed, report the result in the worker's result;
- the hand-back round block: round number, the earlier pull request numbers, the remaining items (fixed path, no quoted issue text), reusing the wording of the `round` block of `launch-prompt.md`.

Constraints known from the code: slots are only `{N}`, `{STAGE}` and `{NONCE}`; no issue text may reach the brief; the five fixed lines of the template are copied from section 5 of `WORKER-CONTRACT.md` and a test keeps the two equal, so edits to both must move together; the four level-none rows run no `/sc:implement`, `/task`, commit or push; the debug row has no `--fix`; the `launch` row has no `Command:` line. Existing tests: `tests/issue_pipeline/test_brief.py` and the worker-contract tests in `tests/skills/test_worker_contract.py`. Golden tests are required for: part-done (`Refs`), full-scope (`Fixes`), section order, and round 1 versus round 2.

## Item 2: closeout reports `already_closed`

Code: `src/superclaude/skills/sc-closeout-protocol/` (`scripts/settle.sh`, `refs/settle.md`, `refs/result.md`, `SKILL.md`) and `tests/skills/test_closeout_protocol.py` (test `test_issue_closed_is_already_final_and_never_closed_twice` expects `how="already_closed"`). Find out what already works and what does not: when GitHub closed the issue at merge because of a `Fixes` line, closeout must report `already_closed` and never close it twice. Add only what is missing, with a test. If the behaviour already exists and is tested, the plan says so and adds no code (record the evidence).

## Item 3: an audit after merge

After a pull request merges, flag a `Fixes` line on a pull request whose issue still has remaining items (acceptance criteria not delivered). No home for this check is known in code; the plan must first find where it belongs (likely the closeout skill's done-check, `refs/settle.md`) and choose the smallest place. It only reports; it never reopens an issue, edits an issue or writes to GitHub outside what closeout already does. Golden test: a merged pull request with `Fixes` and remaining items is flagged; with `Refs`, or with nothing remaining, it is not.

## Constraints

- Edit sources under `src/superclaude/` only, then run `make sync-dev` and `make verify-sync`; never stage `.claude/`.
- Never hardcode `src/superclaude/` paths in installed primitives (commands, skills, agents, core, hooks).
- UV only for Python (`uv run pytest`).
- No commit, push or pull request in this plan's tasks: the owner opens the pull request after approving the plan.
- Never touch `SuperClaude-Org`; origin is `IronbellyOrg/IronClaude`; no Orca link flags.
- Do not change the launched-agent prompt (`launch-prompt.md`) or the `launch` subcommand: they shipped in pull request 1017.
- Deferred elsewhere, out of scope: the `worker_done` gate field (issue 792), the unattended mode of `/sc:implement` (issue 733), the hand-back round loop and launch side (issue 799), text hygiene and a secrets redactor (issue 802).

## Revision 1: blocking findings of the first plan review to fix (regenerate)

The first plan (package TASK-WF-followupSource-20261201-120109, archived) was reviewed with 9 blocking findings. The new plan must fix each one. The review report is `.dev/reflect/pre-followupSource-20261201120400/REPORT.md`.

- B1: adding `Secrets:` to the brief head also needs the `HEAD` golden constant of `tests/issue_pipeline/test_brief.py` (lines 21 to 30, compared for equality at line 65) updated.
- B2: adding parameters to `brief.build` needs the exact-parameter-list assertion at `tests/issue_pipeline/test_brief.py` line 234 updated.
- B3: the audit must take an evidence directory (`--dir`), because `verdict_load` in `settle.sh` (line 544) refuses without `--dir` and a matching `evidence.md`.
- B4: the audit's lookup failures must print `AUDIT` lines, but `find_issue` and `read_issue` print through `issue_out`, whose prefix is the fixed word `ISSUE` (`settle.sh` lines 211 to 221). The plan must say how the prefix changes.
- B5: a new `audit` result field needs `test_result_template_holds_every_field_and_parses` (`tests/skills/test_closeout_protocol.py` line 3301 on), the header rule of `templates/result.md` and `refs/result.md` updated together.
- B6: an open or reopened issue with a merged `Fixes` pull request and remaining items must be flagged too; the audit must not run only after `already_closed`.
- B7: a failed audit must have a reported reason in the result field, not only `flagged`, `clear` or `not_run`.
- B8: the "no commit, no push, no pull request" check must use a saved baseline hash and separate checks for a commit, a push and a pull request, not an unchanged HEAD alone.
- B9: the pull request draft must list exactly the limits it is checked against, with a count that matches the list.

Defects of the first plan that the new plan must not repeat (these were graded Medium or Note and counted toward the route): the order of the four brief rules differs from the source and was pinned only in part (state the deliberate order and pin the whole sequence); the `Issue line:` and `Regression gate:` lines were given to governed levels that open no pull request; duplicate prior pull requests were not refused although the launch prompt renderer refuses them; the new slots `{ROUND}` and `{PRS}` widened the slot constraint without updating the template header and the module docstring; the audit's branch order and `unclear` outcome were not specified; `links=` is computed in `find_issue` (`settle.sh` lines 285 to 292), not near line 217; the `settle.sh` usage text must list the new subcommand; the `audit: not_run` check is a text check, not a run.

## Revision 2

- Replaces package: TASK-WF-followupSource-20261201-120808 (archived under .dev/tasks/archive/TASK-WF-followupSource-20261201-120808/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/reflect/pre-followupSource-20261201120400/REPORT-rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
