# Task 7: mode checks after the cuts (URL, local diff, snapshot in worker mode)

Three small live reviews, run on 2026-12-26 between 08:16 and 08:31 UTC by the session's own model (claude-fable-5-2), quick depth, no second reviewer, nothing posted. All paths below are relative to the repository root `/home/coder/workspaces/worktrees/IronClaude/issue-1793`.

## Project-copy facts (the same for the three runs)

Taken at 08:15:59Z before the first run and again at 08:30:47Z after the last one; equal both times.

| File | sha256 |
|---|---|
| `.claude/commands/sc/auggie-review.md` (project copy, 143 lines) | `9788e2083d3969e43bfee63b0d7e0cc72962629cb674c54e8c0e80712dd5c6c2` |
| `src/superclaude/commands/auggie-review.md` (source) | `9788e2083d3969e43bfee63b0d7e0cc72962629cb674c54e8c0e80712dd5c6c2` |
| `.claude/skills/sc-auggie-review-protocol/SKILL.md` (project copy, 533 lines) | `06bc2ed62a72a6df22a9736d032b78f56d6c3b71d84c5f0c7b66db20cac4ecd4` |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (source) | `06bc2ed62a72a6df22a9736d032b78f56d6c3b71d84c5f0c7b66db20cac4ecd4` |

The two pairs are equal. Marker lines that only the cut texts have:

- Command copy, line 143: "The limits of this command are the `## Will Do` and `## Will Not Do` lists of the `sc:auggie-review-protocol` skill and, for merging, its Wave 4 step 1 (the human merges; the skill advises), and the command never activates from conversational keywords."
- Skill copy, line 199, last two sentences: "Any state other than `fresh` only means the lead and the agent use the local floor of Grep, Glob and Read. An empty answer from codegraph is not proof and is never reported as "no callers"."

Two searches in the project copies, each with no match (count 0), made with the Grep tool at 08:38 UTC, after the three runs. They were not made before run 1 of this task; the searches before that were those of Task 6 (07:36 and 07:58, `./artifacts/t6-after-run.md`), on files with the same four sha256 values as above, and the values were the same again at 08:38:56Z.

- `## MCP Integration` in `.claude/commands/sc/auggie-review.md`: no match.
- `The PR base branch is not the repo's default branch` in `.claude/skills/sc-auggie-review-protocol/SKILL.md`: no match.

The steps followed were those of the two project copies and of the three files under the project copy's `refs/` folder (`auggie-prompts.md`, `severity-rubric.md`, `remediation-handoff.md`). No step that only the installed copies have was carried out: the auggie program was not looked for, called or installed.

## Run 1: pull request by URL

| Fact | Value |
|---|---|
| Command | `/sc:auggie-review https://github.com/IronbellyOrg/IronClaude/pull/1723 --depth quick --no-post-pr --no-remediation-offer` |
| Output folder | `.dev/reviews/pr-1723-20261226081628/` |
| Evidence folder | `.dev/evidence/pr-1723-20261226081628/` |
| Status | `success` |
| Header line | `**Content source**: pull request head commit bd5b3b0001359db7719bb613768b9965a6198d96` |
| `audit.log` | `.dev/reviews/pr-1723-20261226081628/audit.log` (exists, 6042 bytes) |
| Pull request number, from `audit.log` | 1723 (`slug: pr-1723`; line `repository: IronbellyOrg/IronClaude (from origin) equals the repository of the URL; pull request 1723, state MERGED, same repository`) |
| Head commit, from `audit.log` | `bd5b3b0001359db7719bb613768b9965a6198d96` (line `head_commit:`; read again before the report: not moved) |
| `degraded` | `[]` (search worked: 2 calls on branch `integration`; no graph token) |
| Codegraph header line | `**Codegraph**: not used (checkout is not the reviewed commit)` |
| Fallback used | none. The index was `fresh`; codegraph was left unused by the rule of the two conditions (the checkout is not the reviewed commit), not by the fallback for a state other than `fresh` |
| `pr_review_url` | empty (nothing posted; `audit.log` line `posting: none (--no-post-pr), pr_review_url empty`) |
| Findings | 0 critical, 0 high, 2 medium, 5 low, 1 nit; 0 dropped; 2 passes (2 chunks) |

The head commit and the pull request number are the same as in the two runs by number (Task 2 and Task 6).

## Run 2: local diff

| Fact | Value |
|---|---|
| Command | `/sc:auggie-review --diff origin/integration...HEAD --depth quick --no-post-pr --no-remediation-offer` |
| Output folder | `.dev/reviews/diff-origin-integration-HEAD-20261226082520/` |
| Evidence folder | `.dev/evidence/diff-origin-integration-HEAD-20261226082520/` |
| Saved diff | `.dev/evidence/diff-origin-integration-HEAD-20261226082520/diff.patch` (exists, 868035 bytes, 8638 lines); taken again in Wave 3 as `diff-again.patch`, equal |
| Status | `partial`. Reason: the change is 7950 counted lines, over 5000, so the size step left `.dev/**` out (106 files, 7905 lines) and reviewed the 45 lines that remain |
| Header line | `**Content source**: working tree at 64727b3ee6d39b436532d0c6fd8963c96c50e747, uncommitted changes included (109 files)` |
| Branch point | `origin/integration` is `7e4b9b36263834f2ca9921e1b43b35e110ea6d9c`; its merge base with `HEAD` is `64727b3ee6d39b436532d0c6fd8963c96c50e747`, which is `HEAD` itself, so the diff is the staged and unstaged work of the working tree against the branch point |
| `audit.log` | `.dev/reviews/diff-origin-integration-HEAD-20261226082520/audit.log` (exists, 4130 bytes) |
| `degraded` | `[]` (search worked: 1 call on branch `integration`; no graph token) |
| Codegraph header line | `**Codegraph**: not used (no cited line needed a caller or definition check)` |
| Fallback used | none. The index was `fresh` |
| `pr_review_url` | empty (not a pull request) |
| Findings | 1 low, on a delivery file; none on files under `.dev/tasks/` (they were left out and not read) |

Finding on the three delivery files, with the cited line checked in the working tree after the findings file was written:

- L1, `src/superclaude/commands/auggie-review.md:143`: the command now names the skill's `## Will Not Do` list as its limits, and line 502 of the skill (`- Run on diffs > 5000 lines without `--force` (no useful signal at that scale; recommend scoping down)`) does not match the size step at line 168, which reviews the rest after leaving `.dev/**` out. Line 143 exists and holds the quoted text; lines 502 and 168 of the skill exist and hold the quoted text. Line 502 is not part of this deliverable's change (it belongs to the rejected items, whose text stays byte for byte); it is a follow-up candidate for the pull request text.

Findings on files under `.dev/tasks/`: none.

The file list of the saved diff is at the end of this record.

## Run 3: snapshot in worker mode

Fixture `.dev/evidence/d3-fixture/response_times.py` (ignored by git), written before the run and removed after it:

```text
 1  """Small helpers for response-time samples, in milliseconds."""
 2
 3
 4  def total(samples):
 5      """Sum of the samples."""
 6      result = 0
 7      for value in samples:
 8          result += value
 9      return result
10
11
12  def average(samples):
13      """Mean of the samples."""
14      return total(samples) / len(samples)
```

The planted fault is at line 14: a division by a length that can be zero.

| Fact | Value |
|---|---|
| Command | `/sc:auggie-review --snapshot .dev/evidence/d3-fixture/ --depth quick --unattended --report-dir .dev/reviews/d3-worker-snapshot/` |
| Output folder (the report directory) | `.dev/reviews/d3-worker-snapshot/` |
| Evidence folder | `.dev/evidence/snapshot-dev-evidence-d3-fixture-20261226082856/` (empty: a snapshot makes no copies) |
| Status | `success` |
| Header line | `**Content source**: snapshot of the working tree at 64727b3ee6d39b436532d0c6fd8963c96c50e747 (135 files with uncommitted changes)` |
| `audit.log` | `.dev/reviews/d3-worker-snapshot/audit.log` (exists, 3279 bytes) |
| `degraded` | `[]` (search worked: 1 call on branch `integration`; no graph token) |
| Codegraph header line | `**Codegraph**: not used (the file is ignored by git and not in the index)` |
| Fallback used | none. The index was `fresh` |
| Contract | `.dev/reviews/d3-worker-snapshot/return-contract.yaml` |
| `worker_status` | `succeeded` |
| `report_path` | `/home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/reviews/d3-worker-snapshot/REVIEW.md` |
| `pr_review_url` | `""` (empty) |
| `remediation_offered` | `false` |
| Planted fault | reported as H1 at `.dev/evidence/d3-fixture/response_times.py:14`, evidence `return total(samples) / len(samples)`, the line the fixture copy above shows |
| Findings | 1 high (the planted fault), 1 nit (the loop repeats the built-in `sum`, line 7) |

The contract's `artifacts` list leaves out `audit.log`, because git ignores `*.log` files (worker rule WC-4); the file exists at the path above. Snapshot mode has no impact step, so there is no nested contract.

## What these runs prove and what they do not

- All four target modes were run live after the cuts: the pull request number in Task 6, and the pull request URL, the local diff and the snapshot here. Worker mode was run here with the snapshot.
- The missing-search fallback was checked by the tests of Task 1 only: no run met it, because the search tool answered every call.
- The codegraph fallback (the text Task 5 changed) was checked by the tests of Task 1 and Task 5 only: no run met it, because the index was `fresh` in every run.
- The same session led all three runs and wrote this record, so the review passes are not an independent check of the cut texts.

## Departures from the project copies

1. Run 1 only: the two Skill tool calls returned the installed, older copies; they were not followed. Runs 2 and 3 made no Skill tool call for the review command or its skill and read the project copies with the Read tool. The reviewer of this task found in the session log that the two project copies were last read at 08:24:50 to 08:24:51, before run 2, so run 3 used that reading and did not read them again; the lead did not look this up in the log itself. The files did not change in between, by the sha256 values.
2. Run 1: `tr` was used once to print the zero-separated file list; the start time was taken with `printf`.
3. Runs 1 and 2, impact step: the nested impact skill was the installed copy (it is not a text under test). It was shortened: of the first 30 changed files only the YAML files were looked up (2 in run 1, 3 in run 2), the other files of the first 30 were counted as not indexed without a lookup, the contract holds a field `changed_files_count` that its schema does not name and an empty `changed_files` list. Its readiness check used `printenv`, `codegraph --version` and `pgrep`, which are not on the review skill's own command list. Result both times: status `partial`, no dependents, `degraded` empty.
4. Run 1: the output folder of the Task 6 run was read as a pattern for the file forms before this run's own files were written.
5. Run 1: the name search was run with `-C 0` directly; the `-C 10` try was skipped because the Task 6 run on the same commit showed that it is over 256 KiB. `names.txt` holds 24 names and leaves out `_limits` and `record_time_command`.
6. Run 1: the six command and skill text files of the reviewed change (plugin and source copies) and `tests/skills/test_worker_contract.py` were read from the diff hunks only, not from their numbered copies.
7. Runs 1 to 3: `audit.log` was written once at the end of each run with the Write tool, not opened in Wave 0; the secrets check line was added after the check, with the Edit tool.
8. Run 2: the changed-file list was printed with the zero-separated form only for the three files outside `.dev/`; the 106 files under `.dev/tasks/` were taken from the numstat output. The untracked files were taken from the status list saved at 08:15:59Z (`t7-status-before.txt`), not from a new call. The line counts were summed with `git diff --shortstat`.
9. Run 2 and run 3: `refs/severity-rubric.md` was not read again; it was read in run 1 of the same session. Run 2 did not read `refs/auggie-prompts.md` again either; run 3 did.
10. Run 3: `~/.claude/WORKER-CONTRACT.md` was read to line 171 of 571 (terms, command-side rules, worker duties); the coordinator rules after that were not read.
11. Run 3: the header counts 135 files with uncommitted changes from one `git status --porcelain` call that includes untracked entries.
12. Wave 4 of each run: nothing was posted and no offer was made; `refs/remediation-handoff.md` was read to line 40 in run 1 only.

## State after the runs

- The fixture folder `.dev/evidence/d3-fixture/` is gone (`ls` at 08:30:47Z: no such file or directory).
- `git status --short -- src tests` shows the same three changed delivery files as before the runs; none was touched.
- `git status --short` after the runs is saved as `./artifacts/t7-status-after.txt`; the comparison with `./artifacts/t7-status-before.txt` is below.

## Status before and after

`./artifacts/t7-status-before.txt` has 133 lines (08:15:59Z), `./artifacts/t7-status-after.txt` has 138 lines (08:31:53Z). No line of the before file is missing in the after file. The five lines that are new:

```text
?? .dev/reviews/d3-worker-snapshot/
?? .dev/reviews/diff-origin-integration-HEAD-20261226082520/
?? .dev/reviews/pr-1723-20261226081628/
?? .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-modes.md
?? .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t7-status-after.txt
```

Three lie under `.dev/reviews/` and two in this package; none lies anywhere else. The evidence folders under `.dev/evidence/` are ignored by git and show in neither file.

## File list of the saved diff (run 2)

The 109 `diff --git` header lines of `.dev/evidence/diff-origin-integration-HEAD-20261226082520/diff.patch`, new-side path of each:

```text
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-231314/TASK-WF-issue1793Deliver-20261225-231314.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-231314/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-231314/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-231314/return-contract.yaml
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-231314/source.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-235554/TASK-WF-issue1793Deliver-20261225-235554.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-235554/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-235554/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-235554/return-contract.yaml
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261225-235554/source.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/TASK-WF-issue1793Deliver-20261226-004335.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/artifacts/old-plan.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/artifacts/plan.diff
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/artifacts/prior-findings.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/artifacts/revision-log.md
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/return-contract.yaml
.dev/tasks/archive/TASK-WF-issue1793Deliver-20261226-004335/source.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/codegraph.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/old-plan.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/plan.diff
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/prior-findings.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/advice-3-a.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/advice-3-b.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/approach-2.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/artifacts-2/t1-baseline-test.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/artifacts-2/t1-frozen-behaviours.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/artifacts-2/t1-sync.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/attempt-2.diff
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/extras-2.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/notes.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/probe-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/probe-2-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/prompt-3-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/q0-head
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/revert-2.done
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/revert-2.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/review-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/review-2.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1_brief-3.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/advice-3-a.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/advice-3-b.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/approach-2.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/artifacts-2/t2-before-run.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/attempt-2.diff
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/extras-2.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/notes.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/probe-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/probe-2-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/probe-3-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/prompt-3-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/prompt-3-2.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/q0-head
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/repair-3-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/revert-2.done
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/revert-2.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/review-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/review-2.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/review-3.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2_brief-3.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T3/notes.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T3/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T3/q0-head
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T4/notes.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T4/probe-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T4/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T4/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T4/q0-head
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T4/review-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T5/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T5/q0-head
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T6/notes.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T6/probe-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T6/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T6/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T6/q0-head
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T6/review-1.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/revision-log.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-baseline-test.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-frozen-behaviours.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-named-tests.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-sync.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-test-names.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-test-quotes.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-step-table.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t3-inventory.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t3-test.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-inventory.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-items-1-5.patch
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-sync.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-test.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t5-full-run.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t5-note.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t5-sync.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t5-test.log
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/progress.md
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/return-contract.yaml
.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/source.md
src/superclaude/commands/auggie-review.md
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
tests/commands/test_auggie_review_engine.py
```
