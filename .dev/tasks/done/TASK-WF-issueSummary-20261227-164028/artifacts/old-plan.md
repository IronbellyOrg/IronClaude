---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-163604
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1777, Part 1: the four medium findings of the issue-skill scripts

Source: ./source.md
Goal: The four medium defects (C-0720, C-0721, C-0722, C-0723) are fixed, each with a test that fails without the fix, and the pull request records where every other listed finding goes.

## Constraints

- This plan is Part 1 of 4 inside issue 1777, one pull request per part. The other parts are not implemented here and no follow-up issue is filed for them.
- Part 2, input checks: C-0797, C-0798, C-0799, C-0800, C-0801, C-0806, C-0813, C-0815.
- Part 3, per-script correctness: C-0802, C-0803, C-0804, C-0805, C-0807, C-0808, C-0809, C-0810, C-0812, C-0814, C-0816, C-0817, C-0818.
- Part 4, cross-script cleanup: C-0856, C-0857, C-0858, C-0859, C-0860.
- C-0811 is already fixed by PR 1835 (commit 19739c3ac8).
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Open pull request 2025 also edits `orca_worktree.py` near line 1019; keep the change there small.

## Phase 1: A failed read keeps local data

## Task 1: Keep the candidate list and index parts when the issue read fails

In `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`, `main` (line 180 onward) turns a failed `read_issues` into an empty list, writes it over `candidates.json` and deletes the `index-*.txt` parts. On a failed read, print the line `check did not run: the issues could not be read`, write and delete nothing, and return 1. Update the test at `tests/skills/test_issue_fetch_candidates.py` lines 193-200, which asserts the defect.

Covers: REQ-1777002

Acceptance criteria:
- With an earlier `candidates.json` and `index-1.txt` in the output folder, a failed read (error exit, unreadable JSON, wrong JSON shape) leaves both byte-identical and exits 1; this test fails without the fix.
- With an empty output folder, a failed read creates no `candidates.json` and no index part.
- A repository with no issue still writes an empty list, prints the three counts and exits 0.
- The exit 1 line stays exactly as `refs/create.md` (line 22) and the `SKILL.md` stop row quote it.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:180
- `uv run pytest tests/skills/test_issue_fetch_candidates.py tests/skills/test_screen_injection_fixture.py -q` passes.

## Phase 2: A failed local write after remote writes is reported

## Task 2: Report an unwritable --out instead of crashing

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, `write_out` (line 1479) is called by `main` (line 1527) after the GitHub writes and its `OSError` is not caught. In `main`, run `write_out` before the print loop, catch `OSError` and give `report.note` (it adds `note:`) a text saying the file was not written and why, so `prepare: <state>` stays last (M1); the exit code stays what `report.issue_read` gives, because exit 1 is documented as "nothing written". `refs/prepare.md` already tells the orchestrator to print `note:` lines; check its `--out` wording and the reader of `prepare.json` in `refs/claim.md` (line 62) and `refs/create.md` (line 145), and correct any sentence the change makes false. In `refs/create.md`, the sentences of step 6d and step 8 that keep and print the lines of the priority-only run also keep and print its `note:` lines (M5).

Covers: REQ-1777002

Acceptance criteria:
- With `--out` pointing at a path that cannot be written, the run prints the note among its result lines with `prepare: <state>` last (M1), raises nothing and exits 0; this test (in `tests/skills/test_issue_prepare.py`) fails without the fix.
- A stale `--out` file left by an earlier run is not presented as this run's result: the note names that the file was not written.
- A writable `--out` behaves as before.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1527
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes.

## Phase 3: Forged and failed states are not reported as good

## Task 3: Refuse a piece id that forges a headline line

In `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `parse_piece` (line 360) accepts any token as piece id (`_TOKEN`, line 304), and `_piece_line` writes it at the start of a bullet, so the id `Complexity:` or `spec-route:brainstorm` creates a line that `_COMPLEXITY_LINE` or the spec-route pattern matches. Refuse a piece id that contains a colon, with a cause that names the line number. State that a piece id has no colon in the input grammar of that script's docstring (line 37) and in the grammar rule of `src/superclaude/agents/issue-estimator.md` (line 40) (M4).

Covers: REQ-1777002

Acceptance criteria:
- `parse_breakdown` reports invalid for the ids `Complexity:`, `spec-route:brainstorm` and `Type:` (M3); these tests (in `tests/skills/test_issue_estimate_lookup.py`) fail without the fix.
- Ids of the form used by `src/superclaude/agents/issue-estimator.md` (`p1`) stay valid.
- The `validate-breakdown` callers still pass: `tests/skills/test_issue_estimate_agent.py` and `tests/skills/test_issue_estimate_apply.py`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:360
- `uv run pytest tests/skills -q -k issue_estimate` passes.

## Task 4: Do not report the pre-push hook as owned when its exclude baseline was not written

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `check_enforcement` (line 2122) drops the answer of `install_l2(wt)` and reports only `l2_status(wt)`, which does not look at the baseline that `_l2_with_baseline` writes. When `l2_status` says `owned` but `install_l2` answered neither `installed` nor `owned` (the baseline was not written), give `W-L2-ABSENT` with the reason from `install_l2` and say that the hook is installed but will refuse this session's pushes; the note, its remedy text and the `L2 pre-push` layer line of this case do not say that the hook is not in effect or that only the L1 guard applies (M6). In step H6 of `src/superclaude/core/WORKER-CONTRACT.md` (line 500), add that on an `ok` result with the warning `W-L2-ABSENT` the coordinator reports it and its detail to the person, then goes on (M7).

Covers: REQ-1777002

Acceptance criteria:
- With the baseline write failing, the enforce result carries `W-L2-ABSENT` with "the exclude baseline could not be written", says that the hook is installed but will refuse pushes and nowhere that it is not in effect or that only the L1 guard applies (M6), and no line says the hook is owned; this test (in `tests/skills/test_issue_l2_install.py` or `tests/skills/test_issue_orca_worktree.py`) fails without the fix.
- With a successful write the result is unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2122
- `uv run pytest tests/skills/test_issue_l2_install.py tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_pre_push.py -q` passes.

## Phase 4: Record the outcomes

## Task 5: Write the finding dispositions for the pull request and run the checks

Depends on: Task 4

Write `./artifacts/t5-dispositions.md`: one line per C-number of the issue's Findings list (C-0720 to C-0723, C-0797 to C-0818, C-0856 to C-0860), saying fixed (Task 1 to 4, with the slot `<commit>`), already fixed (C-0811, commit 19739c3ac8) (M2), or open in Part 2, 3 or 4 of this issue as listed under Constraints. It is the text for the pull request body, which names the issue with `Refs`, not `Fixes`, and is opened by `/sc:pr-submit --monitor 3` against the fork `IronbellyOrg/IronClaude`. After `/sc:implement` and the regression gate, the launch step that makes the one commit puts its id in place of every `<commit>` in the body and checks none is left before `/sc:pr-submit`; fix commits from review rounds are added to the body (M2).

Covers: REQ-1777001, REQ-1777003, REQ-1777004, REQ-1777005

Acceptance criteria:
- The file has exactly 31 finding lines, one per C-number; each fixed line has the `<commit>` slot and C-0811 names 19739c3ac8 (M2).
- No file is removed, moved or merged, and the file says so.
- `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass, with the summaries recorded in the file.
- Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/`, `tests/hooks/` and `.dev/tasks/`, plus `src/superclaude/agents/issue-estimator.md` (M4) and `src/superclaude/core/WORKER-CONTRACT.md` (M7), are changed.
