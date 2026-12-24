---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-063227
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Issue 1701: check summary headers, reuse the named capture, remove very large login tokens

Source: ./source.md
Goal: A broken evidence summary cannot be committed, rebuilding the retry diff reuses its saved copy, and a very large signed login token (JWT) on a very long line is no longer written to saved output.

## Constraints

- Only the three checklist items of issue 1701. The comment's worktree suggestion is a separate issue: `scripts/worktree_cleanup.py` is not touched.
- The header rule follows the coordinator's direction of 2026-12-24 (Decide's recommendation, not an owner decision): it applies only in package `artifacts` folders and `.dev/implement/`, and skips planning documents and code fences.
- A file under `plugins/superclaude/` that copies a changed `src/superclaude/` file stays byte-identical to it.
- Tests use made-up tokens only, never a real secret.
- Never run `superclaude install` and never copy files into `~/.claude`. The installed copy of the commit rules is loaded first, so try the new rule by loading the module from this checkout.

## Phase 1: A broken summary header is refused

## Task 1: Call the summary header checker from the commit rules

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its copy `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`), make `decide` call the existing `parse_summary_header` and refuse with a new rule `H1`, listed in `RULE_IDS`. The module stays standard library only.

Which files are checked:
- only a path under `.dev/implement/`, or under `.dev/tasks/` with a folder named `artifacts`;
- never a source file (`SOURCE_NAMES`) or a planning document (the same `PLANNING_NAMES` and `PLANNING_DIRS` test that `is_generated_artifact` uses, shared by both);
- always: `extras-<k>.md`, `extras-<k>-<j>.md` and `attempt-<k>.md` inside a `retries` folder, which only `superclaude evidence capture` writes;
- otherwise: a file with any line outside a code fence that starts with `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, so a damaged header is refused even when its `raw:` line is gone.

A deleted file, a file moved unchanged with its whole package and the `.dev/releases/` fixture log stay allowed, as now. The refusal has its own line, naming the path and the checker's reason and never file content: `EVIDENCE-H1: <path> summary header: <reason>; write the summary again with 'superclaude evidence capture'`.

`superclaude evidence check` (`src/superclaude/cli/evidence/cli.py`) and the `/sc:git` commit planner (`vcs_plan.py`, function `_bulky_lines`) both call `decide` and `refusal_line`, so they need no code change.

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` has `H1` rows in its rule table and shows these refused: a wrong header line, a header whose `raw:` line is missing, and a retry `extras` file with no header at all.
- The same file shows these allowed: a `not run` note (`LC-<n> result: not run`, `argv:`, `issue: pending coordinator`), a planning document that quotes a header, a header quoted inside a code fence, a broken header outside the two checked places, and an unchanged whole-package move of a broken summary.
- A test in `tests/evidence/test_check.py` stages a summary with a damaged header and `superclaude evidence check --staged` exits 1 with the `EVIDENCE-H1:` line, and exits 0 for the summary that `capture` wrote.
- The new rule, loaded from this checkout, refuses none of the files tracked under `.dev/` at the start of the task; the count of files checked and refused is recorded in ./artifacts/t1-tracked-files.md.
- Dependents keep working: `tests/evidence/`, `tests/vcs/test_evidence_policy.py`, `tests/vcs/test_stage_plan_bulky_evidence.py` and `tests/skills/test_implement_evidence.py` pass, and the plugin copy stays byte-identical.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:547

## Phase 2: The rule and its limit are written down

## Task 2: Describe the header rule and its limit where users of the check read it

Depends on: Task 1

In `src/superclaude/cli/evidence/cli.py`, extend the help text of the `check` command (the docstring of `check_command`): it also refuses a missing or wrong summary header in package `artifacts` folders and `.dev/implement/`, and it states the limit that a summary under any other name than the retry `extras` and `attempt` files, with no header line at all, is not noticed. In `src/superclaude/skills/sc-implement-protocol/refs/evidence.md` (and its `plugins/superclaude/` copy), section **Check (Q1b, Q6b)**, replace the statement that only spool files and over-limit artifacts are refused with one that also names the `EVIDENCE-H1` refusal and its repair: run the capture again so the summary is written whole.

Acceptance criteria:
- `superclaude evidence check --help`, run from this checkout, shows the rule and the limit.
- `refs/evidence.md` names the `EVIDENCE-H1` refusal and no longer says that only spool files and over-limit artifacts are refused; both copies are byte-identical.
- The command lines in `refs/evidence.md` that `tests/skills/test_implement_evidence.py` runs are unchanged and that test file passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:547

## Phase 3: A repeated capture reuses the saved copy

## Task 3: Pass --attempt on the retry diff capture

The `--attempt` option stays. The one capture a skill repeats on the same input is the retry diff: in `src/superclaude/skills/sc-implement-protocol/refs/retry.md` (and its `plugins/superclaude/` copy), procedure step 2, `attempt-<k>.md` is rebuilt on resume from the recorded tree. Add `--task-start "$start" --attempt "<k>"` to that `superclaude evidence capture --kind diff` command and say that they make the rebuild reuse the copy already saved.

A named capture that was interrupted, or whose output differs from the first, fails with `E-EVIDENCE-CAPTURE` (`src/superclaude/cli/evidence/spool.py`, `publish` and `_recover`). State in the same step that such a failure is retried once without the two options, and only a second failure means the diff is absent.

The other captures a skill runs are not given `--attempt`: a test or review run again prints different output, which would fail as a conflict, and a `--from` move cannot be repeated.

Acceptance criteria:
- `test_retry_step_2_cites_the_summary_of_a_big_diff` in `tests/skills/test_implement_evidence.py` runs the worded diff command twice; both runs exit 0 and the spool holds one copy of the diff.
- `retry.md` names the retry-without-the-options step; both copies are byte-identical.
- `tests/skills/test_implement_evidence.py` and `tests/evidence/test_capture.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:243

## Phase 4: A very large login token on a very long line is removed

## Task 4: Keep an unfinished login token whole across read pieces

In `src/superclaude/cli/evidence/secrets.py`, a line longer than 1 MiB is read in pieces, and `_cut_run` cuts a run longer than `_WINDOW` (64 KiB) even when a JWT in it has not yet matched because its later parts are in the next piece. Both halves are then written out. Fix it at that cut: when the trailing run of token characters and dots holds an `eyJ` start in its last three dot-separated parts that no pattern match covers yet, cut before it and carry it to the next piece. Memory stays bounded: a carried candidate longer than a fixed cap (4 MiB) is redacted as a `jwt` at once, counted, and the rest of its characters and dots are dropped. That can also redact a longer base64 value that starts with `eyJ`; say so in the code comment. Replace the `shortcut:` comment that records the old limit. The token patterns themselves do not change (`scripts/worktree_cleanup.py` keeps a copy of them that a test compares).

`sanitize` and `redact` are the callers of `_pieces`; `spool.Capture.sanitize` and every `_say` line of `cli.py` go through them.

Acceptance criteria:
- A test in `tests/evidence/test_redaction.py` puts a made-up 70,000-character token across the 1 MiB piece edge of a line of about 1,052,642 characters (the case that leaks today) and finds no part of it in the output, with one redaction counted.
- A test with small `_CHUNK`, `_WINDOW` and cap values covers a token cut before its second dot, a token longer than the cap (no part written, one redaction) and a long `eyJ` run with no dots below the cap (written unchanged).
- The new tests fail on the unchanged `secrets.py`.
- `tests/evidence/test_redaction.py`, `tests/evidence/test_spool.py` and `tests/evidence/test_capture.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:243
