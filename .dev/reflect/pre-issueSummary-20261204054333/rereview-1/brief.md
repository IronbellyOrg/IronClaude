# Re-review brief (review 2 of 3), read-only

Roles are fixed; never infer a role from reading order.

| ROLE | FILE | sha256 |
|---|---|---|
| CANDIDATE (the revised plan under review) | `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061509/TASK-WF-issueSummary-20261204-061509.md` | 23d01e72f8e5ef8929efe8aa4a2f5d20052cc8d1d6e31a40731e5a1a691b747d |
| BASELINE (the plan before the revision) | `.dev/tasks/archive/TASK-WF-issueSummary-20261204-053833/TASK-WF-issueSummary-20261204-053833.md` | 3384e94a280d38bc1d0651b19286368af4ad818cb7e498710a3eea74db69db2d |
| PRIOR (the previous review report, review 1 of 3) | `.dev/reflect/pre-issueSummary-20261204054333/REPORT.md` | 7a2e3a4eef3ac61e1a8f55a4682466a867d24180304e6fd0716acf448c7b927b |

Working tree root: `/home/coder/workspaces/worktrees/IronClaude/issue-1102`. The spec both plans answer to: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061509/source.md` (same text as the archived original's). You are read-only (Read, Grep, Glob only): you run no command; the coordinator ran `diff -w BASELINE CANDIDATE` and its output is below, standing in for the "Run diff -w" step.

Review the revised candidate against the baseline, using the prior report, review 2 of 3. Do Step 1, the evidence block, before any finding: copy the changed lines verbatim under `BEFORE (baseline)` (lines starting `<`) and `AFTER (candidate)` (lines starting `>`). Re-check each prior blocking finding as resolved, open or regressed against the revised candidate by comparing its defect with the AFTER text only. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Self-check before the verdict: Grep each quoted AFTER line (without its `>`) in the CANDIDATE and each quoted BEFORE line (without its `<`) in the BASELINE; if a quote is not found you swapped roles, redo Step 1. Do not edit anything and do not start another review. State what you covered.

Grading: Blocking (Decision) = correcting the text would change a named decision, required behaviour, acceptance check or quoted number the plan rests on, or the stated reason is false. Blocking (Missing) = a deliverable, behaviour or step the spec names is absent in substance. Blocking (Safety) = following the text would lose or expose data, break a safety boundary or act outside the declared scope. Medium = a real defect in substance that nothing named rests on. Note = form only. A prior finding graded Blocking stays open if its defect is still present in the AFTER text.

## Prior blocking findings (ids as in PRIOR, section "Findings")

- A5 Blocking (Decision): Task 13's staging sentence and `git status --short` check limited staging to `src/`, `docs/` and `tests/`, contradicting `CLAUDE.md:37` (`.dev/tasks/` is always staged, package and artifacts included).
- M-Q2 Blocking (Decision): Tasks 10 and 11 claimed that a six-round execution case fails if the hard cap stays 5; only the parser reads the cap (`src/superclaude/pr_submit/fsm.py:136`), `run_skill` gates on `config.max_rounds` (`src/superclaude/pr_submit/fsm.py:1136`).
- A2 Blocking (Missing): Task 14 had no step that makes or proves the live session load the new default; the installed copies under the user's `.claude` folder still say default 2 and cap 5 (`/home/coder/.claude/commands/sc/pr-submit.md:47`, `/home/coder/.claude/skills/sc-pr-submit-protocol/SKILL.md:235`) and `CLAUDE.md:96` puts `~/.claude/skills/` before the project `.claude/skills/`. The original finding is marked [INFERRED] for which copy wins at run time. Decide whether the repair (the new paragraph and acceptance bullet in Task 14) closes the defect or only checks a copy the session may not load.

## Output of `diff -w BASELINE CANDIDATE` (coordinator-run)

```text
6c6
< slug: TASK-WF-issueSummary-20261204-053833
---
> slug: TASK-WF-issueSummary-20261204-061509
136c136
< - The default-budget case fails if the default is 2 (counter would stop at 2) and the six-round row fails if the cap is 5.
---
> - The default-budget case fails if the default is 2 (counter would stop at 2); the six-round row checks six-round execution, and Task 9's parser test is the check that 6 is accepted and 7 rejected.
146,147c146,147
< - `uv run pytest tests/pr_submit/test_edge_cases.py -v` passes and the upper-bound case covers the new cap of 6.
< - The case fails if `HARD_CAP_MAX_ROUNDS` stays at 5 or the gate stops at 5 pushes.
---
> - `uv run pytest tests/pr_submit/test_edge_cases.py -v` passes and the upper-bound case runs six rounds.
> - The case fails if the gate stops at 5 pushes; Task 9's parser test is the check that 6 is accepted and 7 rejected.
166c166
< Run `make sync-dev` so the gitignored development copies under `.claude/` of the edited command file, protocol skill and loop-guard reference match `src/superclaude/`. Then run `make verify-sync`, `make lint` and `make test`. Fix any failure that the change caused in a file this plan edits; a failure that exists on `origin/integration` without this change is reported, not fixed. Leave everything under `.claude/` unstaged; only the `src/`, `docs/` and `tests/` edits are staged.
---
> Run `make sync-dev` so the gitignored development copies under `.claude/` of the edited command file, protocol skill and loop-guard reference match `src/superclaude/`. Then run `make verify-sync`, `make lint` and `make test`. Fix any failure that the change caused in a file this plan edits; a failure that exists on `origin/integration` without this change is reported, not fixed. Leave everything under `.claude/` unstaged; stage the `src/`, `docs/` and `tests/` edits and `.dev/tasks` (the task package and its `artifacts/`) with `git add .dev/tasks`.
171c171
< - `git status --short` lists no path under `.claude/` as staged and no file outside `src/superclaude/pr_submit/`, `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/`, `docs/user-guide/`, `docs/testing/v5.0.0/user/D07-pr-submit.md` and `tests/pr_submit/` as modified by this plan.
---
> - `git status --short` lists no path under `.claude/` as staged and no file outside `src/superclaude/pr_submit/`, `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/`, `docs/user-guide/`, `docs/testing/v5.0.0/user/D07-pr-submit.md`, `tests/pr_submit/` and `.dev/tasks` as modified by this plan.
178a179,180
> Before the PR is opened, in the live session launched from this worktree, Read the command file and the protocol skill that session loads (the worktree copies under `.claude/commands/sc/` and `.claude/skills/sc-pr-submit-protocol/` that Task 13 synchronized; do not run `superclaude install` or edit any installed copy outside the worktree) and confirm they say default 4 and hard cap 6. Record which copy was read and the line that was read. If the copy the session follows still says default 2 and hard cap 5, write `outcome: blocked` with that reason and do not open the PR.
> 
184a187
> - The record names the copy of the command file and protocol skill that was read before the PR was opened and the line showing default 4 and hard cap 6; if that line shows 2 and 5, the record is `outcome: blocked` and no PR was opened.
```

## Return format

Your final message must end with `## Findings block`: one fenced code block whose info string is `findings-v1`, one JSON object per line and nothing else. Finding line: `{"id": "R1", "severity": "CRITICAL|MAJOR|MINOR", "blocking": true|false, "category": "contradiction|unpassable-check|data-loss|safety|missing-requirement|other", "anchor": "<12 to 200 characters copied exactly from the candidate>", "refs": [], "claim": "<one sentence naming the wrong outcome>"}`. One prior line per prior blocking finding: `{"prior": "A5", "status": "resolved|open|regressed"}`. Start the report with the line `review: 2 of 3`.
