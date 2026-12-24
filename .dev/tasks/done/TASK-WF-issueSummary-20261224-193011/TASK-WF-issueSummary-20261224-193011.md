---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-193011
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Issue 1701: check summary headers, reuse the named capture, remove very large login tokens

Source: ./source.md
Goal: A broken evidence summary cannot be committed or silently wrapped, rebuilding the retry diff reuses its saved copy, and a very large signed login token (JWT) on a very long line is no longer written to saved output.

## Constraints

- Only the three checklist items of issue 1701. The comment's worktree suggestion is a separate issue: `scripts/worktree_cleanup.py` is not touched.
- The header rule follows the coordinator direction in the Source (Decide's recommendation, not an owner decision): it applies only in package `artifacts` folders and `.dev/implement/`, and skips planning documents and code fences.
- A file under `plugins/superclaude/` that copies a changed `src/superclaude/` file stays byte-identical to it.
- Tests use made-up tokens only, never a real secret.
- Never run `superclaude install` and never copy files into `~/.claude`. The installed copy of the commit rules is loaded first, so try the new rule by loading the module from this checkout.
- While building, run only the affected test files. The full suite runs once, right before the commit.

## Phase 1: A broken summary header is refused

## Task 1: Call the summary header checker from the commit rules

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its copy `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`), make `decide` call the existing `parse_summary_header` and refuse with a new rule `H1`, listed in `RULE_IDS`. Try it after the deleted, spool, unchanged-move and fixture-log exits and before the `E1` size checks (N1). The module stays standard library only.

Which files are checked:
- only a path under `.dev/implement/`, or under `.dev/tasks/` with a folder named `artifacts`;
- never a source file (`SOURCE_NAMES`) or a planning document (the same `PLANNING_NAMES` and `PLANNING_DIRS` test that `is_generated_artifact` uses, shared by both);
- always: `extras-<k>.md`, `extras-<k>-<j>.md` and `attempt-<k>.md` inside a `retries` folder, which only `superclaude evidence capture` writes;
- otherwise: a file with any line outside a code fence that starts with `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, so a damaged header is refused even when its `raw:` line is gone.

A deleted file, a file moved unchanged with its whole package and the `.dev/releases/` fixture log stay allowed, as now. The refusal has its own line, naming the path and the checker's reason and never file content: `EVIDENCE-H1: <path> summary header: <reason>; leave this file and report it; never wrap it with --from or a copy` (N2).

`superclaude evidence check` (`src/superclaude/cli/evidence/cli.py`) and the `/sc:git` commit planner (`vcs_plan.py`, function `_bulky_lines`) both call `decide` and `refusal_line`, so they need no code change.

One existing test sample breaks under this rule: `test_a_summary_and_an_elided_prompt_are_planned` in `tests/vcs/test_stage_plan_bulky_evidence.py` stages `result: pass` followed by a `@@ raw 1-2` line in `t1.md` with no header. Replace that sample with a complete valid summary (every header line through `raw:`, then a kept block), and keep the test's assertions.

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` has `H1` rows in its rule table and shows these refused: a wrong header line; a header whose `raw:` line is gone; a broken file that holds only one sign, one case each for `raw: .dev/evidence/`, `summary: kind=` and `@@ raw `; and a file with no header at all named `extras-<k>.md`, `extras-<k>-<j>.md` and `attempt-<k>.md` in a `retries` folder, one case each. It also shows an oversized damaged `attempt-<k>.md` refused as `H1`, not `E1` (N1).
- The same file shows these allowed: a `not run` note (`LC-<n> result: not run`, `argv:`, `issue: pending coordinator`), a planning document that quotes a header, a header quoted inside a code fence, a broken header outside the two checked places, and an unchanged whole-package move of a broken summary.
- A test in `tests/evidence/test_check.py` stages a summary with a damaged header and `superclaude evidence check --staged` exits 1 with the `EVIDENCE-H1:` line, and exits 0 for the summary that `capture` wrote.
- The new rule, loaded from this checkout, refuses none of the files tracked under `.dev/` at the start of the task; the count of files checked and refused is recorded in ./artifacts/t1-tracked-files.md.
- Dependents keep working: `tests/evidence/`, `tests/vcs/test_evidence_policy.py`, `tests/vcs/test_stage_plan_bulky_evidence.py` and `tests/skills/test_implement_evidence.py` pass, and the plugin copy stays byte-identical.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:547

## Phase 2: The rule, its limit and its repair are written down

## Task 2: Describe the header rule and stop the old repair steps from wrapping a broken summary

Depends on: Task 1

In `src/superclaude/cli/evidence/cli.py`, extend the help text of the `check` command (the docstring of `check_command`): it also refuses a missing or wrong summary header in package `artifacts` folders and `.dev/implement/`. State the limit: a summary is not noticed when it has no header line at all and is not a retry `extras` or `attempt` file, or when it carries a planning document's name.

The `/sc:implement` skill today repairs any refused file by moving it with `capture --from` or by copying it with `cat`. For a damaged summary that writes a valid header around the broken file, so the check passes and the real result is lost. In these files under `src/superclaude/skills/sc-implement-protocol/`, and in the same files under `plugins/superclaude/skills/sc-implement-protocol/`, add the exception:
- `refs/evidence.md`: in **Check (Q1b, Q6b)** replace the statement that only spool files and over-limit artifacts are refused with one that also names `EVIDENCE-H1`. In **Repair**, say that an `EVIDENCE-H1` file is never moved with `--from`, copied or written over by another capture (N2): leave the file, name it in no `evidence=` or `notes@` token and report it.
- `SKILL.md`: at the `Q1b CHECK` and `Q6b CHECK` lines, say that an `EVIDENCE-H1` refusal follows that exception. Keep the phrases that `tests/skills/test_implement_evidence.py` asserts.
- `refs/commit-step.md`: in the **Repair** bullet under **Bulky evidence**, say that an `EVIDENCE-H1` line follows that exception and is never repaired (N2).

`refs/retry.md` already defers to the Repair rule of `refs/evidence.md`, so it needs no change for this.

Acceptance criteria:
- `superclaude evidence check --help`, run from this checkout, shows the rule and the limit.
- A static test in `tests/skills/test_implement_evidence.py` shows that `refs/evidence.md`, `SKILL.md` and `refs/commit-step.md` each name `EVIDENCE-H1` with its no-repair rule (N2).
- `tests/skills/test_implement_evidence.py`, `tests/skills/test_task_workspace_lifecycle.py` and `tests/skills/test_implement_commit_rules.py` (N3) pass, and each changed skill file is byte-identical to its plugin copy.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:547

## Phase 3: A repeated capture reuses the saved copy

## Task 3: Pass --attempt on the retry diff capture

Depends on: Task 2

The `--attempt` option stays. The one capture a skill repeats on the same input is the retry diff: in `src/superclaude/skills/sc-implement-protocol/refs/retry.md` (and its `plugins/superclaude/` copy), procedure step 2, `attempt-<k>.md` is rebuilt on resume from the recorded tree. Add `--task-start "$start" --attempt "<k>"` to that `superclaude evidence capture --kind diff` command, after `--owner "<owner>"` and before `--` (`tests/skills/test_task_workspace_lifecycle.py` pins the start of the command). Say that they make the rebuild reuse the copy already saved.

A named capture that was interrupted, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` (`src/superclaude/cli/evidence/spool.py`, `publish` and `_recover`). State in the same step that such a failure is retried at once, once, without the two options, and only a second failure means the diff is absent. State also that reuse does not come back after that: a later named run fails the same way and takes the same retry.

The other captures a skill runs are not given `--attempt`: a test or review run again prints different output, which would fail as a conflict, and a `--from` move cannot be repeated.

Acceptance criteria:
- `test_retry_step_2_cites_the_summary_of_a_big_diff` in `tests/skills/test_implement_evidence.py` runs the worded diff command twice; both runs exit 0 and the spool holds one copy of the diff.
- `retry.md` names the retry without the two options; both copies are byte-identical.
- `tests/skills/test_implement_evidence.py`, `tests/skills/test_task_workspace_lifecycle.py` and `tests/evidence/test_capture.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:243

## Phase 4: A very large login token on a very long line is removed

## Task 4: Keep an unfinished login token whole across read pieces

In `src/superclaude/cli/evidence/secrets.py`, a line longer than 1 MiB is read in pieces, and `_cut_run` cuts a run longer than `_WINDOW` (64 KiB) even when a JWT in it has not yet matched because its later parts are in the next piece. Both halves are then written out. Fix it at that cut.

A JWT has three dot-separated parts, and its payload part usually starts with `eyJ` just as its header part does. So the candidate is the **earliest** `eyJ` anywhere in the last three dot-separated parts of the trailing run of token characters and dots that no `jwt` match already covers. Only a `jwt` match counts as covering it: a match of another pattern that runs into the candidate does not, and the cut then goes before the start of that match, so neither is split. When such a candidate starts before the cut, cut before it and carry it to the next piece.

Memory stays bounded: a carried candidate longer than a fixed cap (4 MiB) is redacted as a `jwt` at once, counted once, and the rest of its characters and dots are dropped. That can also redact a long run of token characters that only happens to hold `eyJ`; say so in the code comment. Replace the `shortcut:` comment that records the old limit. The token patterns themselves do not change (`scripts/worktree_cleanup.py` keeps a copy of them that a test compares).

`sanitize` is the only caller of `_pieces`; `redact`, `spool.Capture.sanitize` and every `_say` line of `cli.py` reach it through `sanitize`.

Acceptance criteria:
- A test in `tests/evidence/test_redaction.py` puts a made-up 70,000-character token, whose payload also starts with `eyJ`, across the 1 MiB piece edge of a line of about 1,052,642 characters and finds no part of it in the output, with one redaction counted.
- Tests with small `_CHUNK`, `_WINDOW` and cap values use tokens whose header and payload both start with `eyJ` and cover: a cut in the header; a cut after the payload's `eyJ` and before the second dot; a token longer than the cap (no part written, one redaction); `sk-` plus 20 characters running into such a token (no part of either written, QA3); and a long run holding `eyJ` with no dots, below the cap (written unchanged).
- The new token tests, except the no-dots one, fail on the unchanged `secrets.py` by a leaked part or a wrong count (QA2).
- `tests/evidence/test_redaction.py`, `tests/evidence/test_spool.py` and `tests/evidence/test_capture.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:243
