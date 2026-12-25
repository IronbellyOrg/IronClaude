**Priority:** High

## In plain words

Background: The reflect command line (`superclaude reflect run`) has three high defects in its tmux path and in the contract it writes for the multi-reviewer route, plus four medium ones. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: the owner names the finished stages; each finished stage's script and its test are removed after a reference search.
- `D1-b`: keep all five scripts and only remove the dead default folder in `scripts/reflect_consumer_inventory.py:109`.
- `D1-c`: leave them as they are.

Risks: if nothing is done, this stays true: the reflect gate can return an earlier run's exit code, and `--dry-run` with `--tmux` starts a real audit that edits the task file. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The reflect command line (`superclaude reflect run`) has three high defects in its tmux path and in the contract it writes for the multi-reviewer route, plus four medium ones. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: the reflect gate can return an earlier run's exit code, and `--dry-run` with `--tmux` starts a real audit that edits the task file.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which rollout stages of the reflect panel are finished, so that their replay scripts (`scripts/reflect_*.py`) and tests can be removed? | `D1-a`: the owner names the finished stages; each finished stage's script and its test are removed after a reference search. `D1-b`: keep all five scripts and only remove the dead default folder in `scripts/reflect_consumer_inventory.py:109`. `D1-c`: leave them as they are. | `D1-b`, because git history was not read by any audit, so nobody knows which stages are closed (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `reflect run --tmux --dry-run` starts nothing and edits nothing.
- G2: The outer tmux process never reports the exit code of an earlier run.
- G3: The multi-reviewer route's contract carries the reviewers' findings.
- N1: Do not change the three behaviours of open issue 556.
- N2: Do not change the review panel defaults (issue 1086).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/reflect/commands.py:431-432` enters tmux before any dry-run check. | VERIFIED | `sed -n '429,433p' src/superclaude/cli/reflect/commands.py` |
| F2 | No line of `commands.py` removes `.reflect-exitcode` before a launch. | VERIFIED | `grep -n '_EXIT_SENTINEL_NAME\\|unlink' src/superclaude/cli/reflect/commands.py` |
| F3 | `src/superclaude/cli/reflect/ensemble.py:557-561` fills only the score, the report path and the status. | VERIFIED | `sed -n '556,562p' src/superclaude/cli/reflect/ensemble.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium to large: 17 code review findings (3 high, 4 medium) plus the five one-stage replay scripts; about 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Handle `--dry-run` and `--print-command` before the tmux branch and forward `--fix` in `_build_inner_command` (`src/superclaude/cli/reflect/commands.py`).
  - Step 2: Remove the exit-code file before each tmux launch and write it on every exit path.
  - Step 3: Carry the deviation counts and the three flags from the scorer's contract into the result (`src/superclaude/cli/reflect/ensemble.py`).
  - Step 4: Fix the four medium and the low findings, each with a test under `tests/cli/reflect/`.
  - Step 5: Apply the answer to D1 to `scripts/reflect_*.py`.

## Test plan

- Run before and after the change: `uv run pytest tests/cli/reflect tests/review -q -k reflect`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/reflect/**`, `tests/cli/reflect/**`, `scripts/reflect_*.py`, `tests/review/test_reflect_*.py`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/02-reflect-cli.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/02-reflect-cli.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #556 open (three other reflect behaviours); #1086 open (reflect environment default); #974 and #1049 open (reflect matching); #1115 open (unify spec-panel and reflect).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/cli/reflect tests/review -q -k reflect`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test runs `reflect run --tmux --dry-run` with tmux stubbed and asserts that no inner command is launched.
- [ ] A test leaves a stale `.reflect-exitcode` holding 0, makes the inner run fail, and asserts a non-zero result.
- [ ] Tests, lint and sync pass: `uv run pytest tests/cli/reflect tests/review -q -k reflect`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '429,433p' src/superclaude/cli/reflect/commands.py`: must still show fact F1.
3. `grep -n '_EXIT_SENTINEL_NAME\|unlink' src/superclaude/cli/reflect/commands.py`: must still show fact F2.
4. `sed -n '556,562p' src/superclaude/cli/reflect/ensemble.py`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the three behaviours of open issue 556. Do not change the review panel defaults (issue 1086).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The medium and low findings; whether any of the five replay scripts is still rerun.

## Findings

21 statements about 10 files or subjects (audit 1, the cleanup audit of 2026-12-23: 1; audit 2, the code review of 2026-12-25: 18; audit 3, the three-pass cleanup audit of 2026-12-25: 2). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/02-reflect-cli.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/02-reflect-cli.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/reflect/commands.py` (strongest grade: high; only audit 2 names this file)
  - C-0382 · audit 2 · high · `src/superclaude/cli/reflect/commands.py:431` · Reflect run with --tmux and --dry-run launches a real audit and edits the task file Evidence: `if config.tmux and _is_tmux_available():` [VERIFIED]
  - C-0383 · audit 2 · high · `src/superclaude/cli/reflect/commands.py:597` · Tmux outer process can report a stale exit code from an earlier run as the gate result Evidence: `return int(sentinel.read_text(encoding="utf-8").strip())` [VERIFIED]
  - C-0591 · audit 2 · low · `src/superclaude/cli/reflect/commands.py:586` · Tmux launch crashes on a leftover session and assumes superclaude is on PATH Evidence: `["tmux", "new-session", "-d", "-s", name, "-x", "120", "-y", "40", *inner],` [NOT RE-READ]
- `src/superclaude/cli/reflect/ensemble.py` (strongest grade: high; only audit 2 names this file)
  - C-0384 · audit 2 · high · `src/superclaude/cli/reflect/ensemble.py:789` · Tier 2 route hardcodes a clean contract, so reviewer findings can never halt the gate Evidence: `"status": "success",` [VERIFIED]
  - C-0450 · audit 2 · medium · `src/superclaude/cli/reflect/ensemble.py:576` · Stale adversarial contract from an earlier run can be read as the new score Evidence: `parsed = parse_contract(candidate)` [NOT RE-READ]
  - C-0596 · audit 2 · low · `src/superclaude/cli/reflect/ensemble.py:542` · Scorer gets a fresh full timeout, so one run can last several times the --timeout value Evidence: `timeout_seconds=config.timeout_seconds,` [NOT RE-READ]
- `src/superclaude/cli/reflect/_diversity.py` (strongest grade: medium; only audit 2 names this file)
  - C-0449 · audit 2 · medium · `src/superclaude/cli/reflect/_diversity.py:61` · Unknown model ids each count as their own vendor, so the single-vendor check can pass wrongly Evidence: `return lowered.split("/", 1)[0].split(":", 1)[0] or "unknown"` [NOT RE-READ]
- `src/superclaude/cli/reflect/runner.py` (strongest grade: medium; only audit 2 names this file)
  - C-0451 · audit 2 · medium · `src/superclaude/cli/reflect/runner.py:605` · Production route is chosen by whether a test replaced a global, leaving --fix and other flags without effect Evidence: `return self.config.depth in _TIER2_DEPTHS and (` [NOT RE-READ]
  - C-0452 · audit 2 · medium · `src/superclaude/cli/reflect/runner.py:788` · --resume skips the audit when HEAD is unchanged even if uncommitted work changed Evidence: `and prior.get("head") == config.head` [NOT RE-READ]
  - C-0669 · audit 2 · medium · Reflect gate behaviour differs between the code path tests exercise and the one production runs [NOT RE-READ]
  - C-0597 · audit 2 · low · `src/superclaude/cli/reflect/runner.py:176` · Write-back finds the frontmatter with search, so a body block can be rewritten instead Evidence: `fm_match = _FRONTMATTER_RE.search(text)` [NOT RE-READ]
  - C-0598 · audit 2 · low · `src/superclaude/cli/reflect/runner.py:745` · Dry run discards the preflight result and exits 0 even when a blocker was found Evidence: `if config.print_command or config.dry_run:` [NOT RE-READ]
- `scripts/reflect_consumer_inventory.py` (strongest grade: low; only audit 3 names this file)
  - C-1148 · audit 3 · low · FLAG: STALE: its default output folder (line 109, `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912`) does not exist in this checkout, so a plain run writes to `./artifacts/consumer-inventory.md` in the current directory (lines 474-478). A developer ... [NOT RE-READ]
- `src/superclaude/cli/reflect/config.py` (strongest grade: low; only audit 2 names this file)
  - C-0592 · audit 2 · low · `src/superclaude/cli/reflect/config.py:74` · Ten second git timeout also applies to creating and removing the snapshot worktree Evidence: `timeout=10,` [NOT RE-READ]
  - C-0593 · audit 2 · low · `src/superclaude/cli/reflect/config.py:166` · Base ref from frontmatter or --base reaches git without an option guard Evidence: `repo_root, "diff", "--name-only", base, "--", "."` [NOT RE-READ]
  - C-0594 · audit 2 · low · `src/superclaude/cli/reflect/config.py:178` · Reviewer isolation treats untracked files as clean and snapshots a tree without them Evidence: `if status_code == "??":` [NOT RE-READ]
- `src/superclaude/cli/reflect/contract.py` (strongest grade: low; only audit 2 names this file)
  - C-0595 · audit 2 · low · `src/superclaude/cli/reflect/contract.py:98` · Infinity in a contract count raises an uncaught OverflowError Evidence: `out[key] = int(raw.get(key, 0) or 0)` [NOT RE-READ]
  - C-0657 · audit 2 · nit · `src/superclaude/cli/reflect/contract.py:173` · Unreachable branch in the missing-contract reason Evidence: `reason = "child-crash" if child_rc != 0 else "contract-missing"` [NOT RE-READ]
- `tests/cli/reflect/test_shadow_skill_contract.py` (strongest grade: low; only audit 2 names this file)
  - C-1050 · audit 2 · low · `tests/cli/reflect/test_shadow_skill_contract.py:54` · Two skill-contract tests compare the working tree with HEAD, so they check nothing on a clean checkout Evidence: `diff = git("diff", "HEAD", "-U0", "--", SKILL_REL)` [NOT RE-READ]
- `tests/cli/reflect/fixtures/__init__.py` (strongest grade: look at; only audit 1 names this file)
  - C-0312 · audit 1 · look at · empty package marker; only Python file under `fixtures`; no imports found outside `.dev/` records. [NOT RE-READ]
- `scripts/reflect_cluster_pairs.py` (strongest grade: note; only audit 3 names this file)
  - C-1154 · audit 3 · note · `scripts/reflect_cluster_pairs.py`, `reflect_shadow_exit.py`, `reflect_stage0a_replay.py`, `reflect_verdict_replay.py`: FLAG as one family with `reflect_consumer_inventory.py` (Pass 2). Each serves one named rollout stage of the reflect panel, reads recorded ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
