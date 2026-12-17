# Analyze (deep): stage flow through the issue watcher, #772

Scope: `src/superclaude/cli/issue_watch/`, `src/superclaude/cli/issue_pipeline/`, the `sc-issue-protocol` skill, `WORKER-CONTRACT.md`, `docs/designs/issue-watcher-status-pipelines.md`. Read against `origin/integration` at 1148b90fa. Method: Grep, Read and `git show`; codegraph and auggie were not used. Nothing was run or tested.

## Findings

1. Stage flow changed after the issue was written (issue 891, PRs #944 and #946).
   - `cycle.py` `_examine`: a `pending` entry still skips with `already_dispatched`. A `claimed` entry is now read once per cycle; only a person's move to Implement re-arms it (`_implement_gate`, `_rearm`), every other Status still skips.
   - `record.py:483` `_RESETTABLE` is still `abandoned` and `unknown`.
   - `complete.py:59` `END_STATUS` has five rows, all `In review`.
   - Chains exist: design section 14.4 and `claim.md` Wave 5 give, at levels full and full submit, research alone; spec, plan, implement; plan, implement; implement alone; debug alone. `WORKER-CONTRACT.md:363` has the coordinator walk `STAGE_MOVES` (Research to Spec, Spec to Plan, Plan to Implement, In review to each stage). Question (a) is therefore partly answered by code; whether the owner wants this is not recorded in the issue.
   - Question (b): a build step now exists at worktree and full. At level `none` Implement ends `implement_level_none` (`WORKER-CONTRACT.md:331`).

2. The relaunch sentence is wrong for most Statuses and still present in `worker-brief.txt:17`, and in the design at lines 66 and 80. It is gone from `WORKER-CONTRACT.md`. `tests/issue_pipeline/test_brief.py:313` pins the brief sentence. Impact: a person who moves a claimed issue back to Research, Spec, Plan or Debug waits for a run that does not start (the entry stays `claimed`).

3. Pipeline Full is described in four ways: `issue.md:43-45` (also implements; `--submit` commits, pushes, opens a PR), the design table (Research at full adds one local commit; Plan and Implement continue to the implement step), `launch-prompt.md` full block (no commit, no push, no PR), and `claim.md` Wave 5 (chains end in `/sc:implement`). Question (d) stays open.

4. Ship gate: `launch.py:49` `GOVERNED_LEVELS_ALLOWED = True`, opened by a reviewed commit (PR #851). The issue's Out of Scope item "Opening the ship gate" is out of date; `cycle.py` keeps the `level_gated` skip for a False value.

5. Code check of a stage claim (question c): `orca_worktree.py` has no reference to `next-steps.md`. `templates/next-steps.md` documents chain rules in prose; `tests/skills/test_issue_protocol.py:1032-1048` check the template text and wave order. No test builds a stage claim and inspects its `next-steps.md`. Still open.

6. Worktree with Plan conflict: `launch-prompt.md:25` and `:45` both remain, but the worktree block now has an exception paragraph for stage `plan`. Whether a rendered-prompt test pins it was not confirmed.

7. Base branch is `integration` (PR #824), not master.

## Risks for whoever takes this

- The tests named in the issue (`test_brief.py:313`, `test_worker_contract.py` duties test) pin the current wording; changing the sentence needs both updated.
- Edit installed primitives under `src/superclaude/` and run `make sync-dev`; never stage `.claude/`.
- The two UNVERIFIED items (a real stage claim's `next-steps.md`, the Pipeline field options on the Project) remain unverified.
