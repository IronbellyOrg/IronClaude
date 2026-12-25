**Priority:** Medium

## In plain words

Background: The same few lines are written again in each package: a safe file writer (about 29 copies, some without a flush to disk or with a fixed temporary name), a folder-sync helper (5), timestamp and hash one-liners, two git runners and the project-folder key. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: about 29 copies of a 'write a file safely' helper differ in behaviour, and some skip the flush to disk, which can lose a record in a crash; there is a workaround (rerun). If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The same few lines are written again in each package: a safe file writer (about 29 copies, some without a flush to disk or with a fixed temporary name), a folder-sync helper (5), timestamp and hash one-liners, two git runners and the project-folder key. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: about 29 copies of a 'write a file safely' helper differ in behaviour, and some skip the flush to disk, which can lose a record in a crash; there is a workaround (rerun).

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One shared safe writer beside `src/superclaude/cli/engine/state.py`, used by the copies.
- G2: No writer renames a temporary file it has not flushed to disk.
- N1: Do not replace a copy that a test pins on purpose without reading that test first.
- N2: Do not change what any writer writes.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | 36 files under `src/superclaude/cli/` rename or replace a temporary file. | VERIFIED | `git grep -l -E 'os\.replace\(\|os\.rename\(' -- src/superclaude/cli \| wc -l` |
| F2 | `src/superclaude/cli/review/manifest.py:150-162` renames without a flush to disk. | VERIFIED | `sed -n '150,162p' src/superclaude/cli/review/manifest.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: one shared helper, then replace the copies family by family; about 1 to 2 days, touches many packages. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix the unsafe writers first: `review/manifest.py:156`, `review/decide/eval/cases.py:800`, `calls.py:287`, `score.py:147`, `report.py:467`, `issue_watch/dispatch.py:190-200`, `pr_submit/contract_setup/writer.py:184-190`.
  - Step 2: Move `src/superclaude/cli/swarm/atomic.py` to a neutral module and make the copies call it, one family per commit.
  - Step 3: Do the same for `_fsync_dir`, the timestamp string, the hash helpers and `_now`.
  - Step 4: Route `review/decide/invoke/shadow.py:53` through the guarded git runner in `_proc.py`.

## Test plan

- Run before and after the change: `uv run pytest -q`.
- Run before and after the change: `make lint`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: any file under `src/superclaude/cli/**` and `src/superclaude/pr_submit/**` that holds one of the listed copies, the new shared module, and the tests of those files; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/11-shared-helpers.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/11-shared-helpers.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). Every package sub-issue touches files this one edits: land this one last, or rebase it. Decide evaluation files may be frozen (see the Decide sub-issue).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `git grep -n 'def _atomic_write\|def atomic_write\|def _write_atomic' -- src/superclaude` lists only the shared helper and the copies the pull request names as deliberate.
- [ ] Tests, lint and sync pass: `uv run pytest -q`, `make lint`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -l -E 'os\.replace\(|os\.rename\(' -- src/superclaude/cli | wc -l`: must still show fact F1.
3. `sed -n '150,162p' src/superclaude/cli/review/manifest.py`: must still show fact F2.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not replace a copy that a test pins on purpose without reading that test first. Do not change what any writer writes.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The exact number of copies (the audit says about 29; this report counted 36 files with a rename); the line number of the unsafe writer in `score.py`.

## Findings

9 statements about 6 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 0; audit 3, the three-pass cleanup audit of 2026-12-25: 9). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/11-shared-helpers.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/11-shared-helpers.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/engine/clock.py` (strongest grade: note; only audit 3 names this file)
  - C-1601 · audit 3 · note · `_now` · **FLAG (low) `_now` copies**: four one-line copies of `engine/clock.utc_now`. [NOT RE-READ]
- `src/superclaude/cli/issue_watch/launch.py` (strongest grade: note; only audit 3 names this file)
  - C-1600 · audit 3 · note · `asks/relay.py:307` · **FLAG (low) origin read**: `asks/relay.py:307`, `coord_watch/target.py:45`, `asks/decision_store.py:657`. [NOT RE-READ]
- `src/superclaude/cli/review/` (strongest grade: note; only audit 3 names this file)
  - C-1250 · audit 3 · note · `review/` · FLAG timestamp format: one string defined 8 times across `review/` and `swarm/`; `_now` x3 in `review/decide/pipeline/`. [NOT RE-READ]
  - C-1251 · audit 3 · note · `review/` · FLAG hash helpers: 11 one-line copies in `review/`. [NOT RE-READ]
- `src/superclaude/cli/review/decide/invoke/shadow.py` (strongest grade: note; only audit 3 names this file)
  - C-1252 · audit 3 · note · `git` · FLAG `git` runners in `review/decide/`: two near-identical wrappers, and `invoke/shadow.py:53` bypasses the guard in `_proc.py`. [NOT RE-READ]
- `src/superclaude/cli/swarm/atomic.py` (strongest grade: note; only audit 3 names this file)
  - Re-read (UNVERIFIED): 36 files under `src/superclaude/cli/` rename or replace a temporary file. Of the five writers the audit calls unsafe, four show a rename with no flush to disk in the cited lines (`review/manifest.py:150-162`, `review/decide/eval/cases.py:796-806`, ...
  - C-1248 · audit 3 · note · `path:line` · FLAG file-writer family (20 copies in this group; `path:line` in the matrix): move `swarm/atomic.py` to a neutral module and use it. Unsafe variants: `review/manifest.py:156`, `review/decide/eval/cases.py:800`, `calls.py:287`, `score.py:147`, `report.py:467` ... [NOT RE-READ]
  - C-1596 · audit 3 · note · `cli/contract.py:45` · **FLAG atomic-write family**: nine copies in this group (listed in the matrix), eight more outside it found by grep (`cli/contract.py:45`, `cli/init_lite.py:221`, `cli/install_hooks.py:516`, `cli/observe/export.py:276`, `cli/review/decide/contract.py:604`, ... [NOT RE-READ]
  - C-1597 · audit 3 · note · `_fsync_dir` · **FLAG `_fsync_dir`**: five copies, two of them in `cli/issue_watch` itself. [NOT RE-READ]
- `src/superclaude/cli/swarm/recipes/_primitives.py` (strongest grade: note; only audit 3 names this file)
  - C-1249 · audit 3 · note · `iso_now` · FLAG swarm recipe helpers: `iso_now` x4 and truncate x3 identical; `recipes/_primitives.py` is the home. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
