**Priority:** Medium

## In plain words

Background: The review engine (`src/superclaude/cli/review`, used by reflect, spec-panel and Decide) has two medium and eleven low defects, a subcommand list that names two modules that do not exist, and six packaged panel files that only tests name. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: two medium defects in the shared review engine (a blocking finding that can never be resolved, and a seat rule the code does not keep) with workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The review engine (`src/superclaude/cli/review`, used by reflect, spec-panel and Decide) has two medium and eleven low defects, a subcommand list that names two modules that do not exist, and six packaged panel files that only tests name. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: two medium defects in the shared review engine (a blocking finding that can never be resolved, and a seat rule the code does not keep) with workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each finding in the list is fixed or has a recorded reason why not.
- G2: The subcommand list names only modules that exist.
- N1: Do not change Decide (`src/superclaude/cli/review/decide`): it has its own sub-issue.
- N2: Do not merge the duplicated helper functions here (the shared-helpers sub-issue owns them).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/review/__init__.py:24-25` lists `lint_cmd` and `estimate_cmd`; no such module exists. | VERIFIED | `sed -n '20,28p' src/superclaude/cli/review/__init__.py; ls src/superclaude/cli/review \| grep -c 'lint\\|estimate'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: 13 code review findings and 2 cleanup items; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `ledger.py:371` (a blocking finding whose quote is not found can never be resolved) with a test.
  - Step 2: Make `panel.py:520` and its comment agree on how many seats a small model may hold (the owner's rule of 2026-12-24 allows only small models to hold two seats).
  - Step 3: Remove the two dead names from `__init__.py`; fix the low findings.
  - Step 4: Decide per packaged panel file under `src/superclaude/cli/review/data/` whether a skill selects it; keep the ones a test or a document names.

## Test plan

- Run before and after the change: `uv run pytest tests/review -q --ignore=tests/review/decide`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/review/**` without `decide/`, `tests/review/**` without `decide/`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/07-review-engine.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/07-review-engine.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1040, #1042, #1043 open (review engine phases); #1115 open; the owner's rule that only small models may hold two seats in a test panel (2026-12-24).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/review -q --ignore=tests/review/decide`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/review -q --ignore=tests/review/decide`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '20,28p' src/superclaude/cli/review/__init__.py; ls src/superclaude/cli/review | grep -c 'lint\|estimate'`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change Decide (`src/superclaude/cli/review/decide`): it has its own sub-issue. Do not merge the duplicated helper functions here (the shared-helpers sub-issue owns them).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here except the two dead names in `__init__.py`.

## Findings

24 statements about 18 files or subjects (audit 1, the cleanup audit of 2026-12-23: 6; audit 2, the code review of 2026-12-25: 16; audit 3, the three-pass cleanup audit of 2026-12-25: 2). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/07-review-engine.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/07-review-engine.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/review/ledger.py` (strongest grade: medium; only audit 2 names this file)
  - C-0460 · audit 2 · medium · `src/superclaude/cli/review/ledger.py:371` · A blocking finding whose anchor quote is not found in the document can never be resolved by a revision Evidence: `if fnd.hunks_touch(row.get("span"), ops) or fnd.hunks_touch(` [NOT RE-READ]
  - C-0623 · audit 2 · low · `src/superclaude/cli/review/ledger.py:478` · The stoprule import (about 180 lines) is called only by tests and has unguarded conversions Evidence: `def from_stoprule(report_text: str) -> dict:` [NOT RE-READ]
  - C-0683 · audit 2 · low · Five separate atomic-write helpers and several plain writes of state files [NOT RE-READ]
- `src/superclaude/cli/review/panel.py` (strongest grade: medium; only audit 2 names this file)
  - C-0461 · audit 2 · medium · `src/superclaude/cli/review/panel.py:520` · A small model can take three or four seats although the comment and the docstring say two Evidence: `# Small models that may hold two seats of one panel; every other model seats once.` [NOT RE-READ]
  - C-0626 · audit 2 · low · `src/superclaude/cli/review/panel.py:667` · A round_robin slot without --sequence resolves from today's local date, so the same run id gives another panel the next day Evidence: `(sequence if sequence is not None else date.today().toordinal())` [NOT RE-READ]
- `src/superclaude/cli/review/card_convert.py` (strongest grade: low; only audit 2 names this file)
  - C-0680 · audit 2 · low · Modules reach into each other's private names [NOT RE-READ]
- `src/superclaude/cli/review/findings.py` (strongest grade: low; only audit 2 names this file)
  - C-0620 · audit 2 · low · `src/superclaude/cli/review/findings.py:482` · Anchor line numbers count only \n while the diff and section code split on every line break character Evidence: `if ch == "\n":` [NOT RE-READ]
- `src/superclaude/cli/review/fixcheck.py` (strongest grade: low; only audit 2 names this file)
  - C-0621 · audit 2 · low · `src/superclaude/cli/review/fixcheck.py:79` · The quote check opens any path written in the checked document, including paths with ../ Evidence: `for candidate in (Path(cite), base.parent / cite):` [NOT RE-READ]
  - C-0622 · audit 2 · low · `src/superclaude/cli/review/fixcheck.py:143` · The row-count check fires on a table cell that says 'N rows' and compares it with its own table Evidence: `if counted and idx + 1 < len(lines) and lines[idx + 1].lstrip().startswith("|"):` [NOT RE-READ]
- `src/superclaude/cli/review/manifest_cmd.py` (strongest grade: low; only audit 2 names this file)
  - C-0624 · audit 2 · low · `src/superclaude/cli/review/manifest_cmd.py:224` · The manifest commands change a loaded manifest without validating it first Evidence: `manifest = mf.load(path)` [NOT RE-READ]
- `src/superclaude/cli/review/merge_cmd.py` (strongest grade: low; only audit 2 names this file)
  - C-0625 · audit 2 · low · `src/superclaude/cli/review/merge_cmd.py:114` · The merged report is written before the ledger is saved, and not atomically Evidence: `with open(out, "w", encoding="utf-8") as fh:` [NOT RE-READ]
- `src/superclaude/cli/review/panel_cmd.py` (strongest grade: low; only audit 2 names this file)
  - C-0627 · audit 2 · low · `src/superclaude/cli/review/panel_cmd.py:273` · The aggregate command crashes with a traceback on a seat file that is not a JSON object Evidence: `seats[seat] = json.loads(Path(name).read_text(encoding="utf-8"))` [NOT RE-READ]
- `src/superclaude/cli/review/telemetry.py` (strongest grade: low; only audit 2 names this file)
  - C-0628 · audit 2 · low · `src/superclaude/cli/review/telemetry.py:3` · The promise that no document text enters a telemetry record is enforced only for the context group Evidence: `No document text, quote, anchor or claim ever enters a record. Standard library only.` [NOT RE-READ]
  - C-0629 · audit 2 · low · `src/superclaude/cli/review/telemetry.py:22` · Patterns that end in $ accept a trailing newline, so a run id with a newline becomes a file name Evidence: `_RUN_ID = re.compile(r"^[A-Za-z0-9._-]{1,64}$")` [NOT RE-READ]
  - C-0630 · audit 2 · low · `src/superclaude/cli/review/telemetry.py:564` · The loader adds missing columns to reviewer_runs only, so an older outcomes table can make every load fail Evidence: `have = {row[1] for row in con.execute("PRAGMA table_info(reviewer_runs)")}` [NOT RE-READ]
- `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md` (strongest grade: low; only audit 3 names this file)
  - C-1569 · audit 3 · low · FLAG: STALE: the stated location could not be found. A developer should check whether the worktree was archived, then rewrite line 7 and line 11 to give the archive location, or to say the file must be rebuilt. An archive listing that contains `scores.json` ... [NOT RE-READ]
- `tests/review/test_review_manifest.py` (strongest grade: low; only audit 2 names this file)
  - C-1090 · audit 2 · low · Several tests check the checkout's own recorded data or git state and skip when it is absent [NOT RE-READ]
- `src/superclaude/cli/review/data/review-panel.decide-eval-small2.json` (strongest grade: look at; only audit 1 names this file)
  - C-0236 · audit 1 · look at · named only by `.dev/decide-eval` study files; `tests/review/decide/eval/test_freeze.py:117` copies it by wildcard. [Spot-check correction: files under .dev/tasks/ name it too, and it can be picked by name.] [NOT RE-READ]
- `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json` (strongest grade: look at; only audit 1 names this file)
  - C-0237 · audit 1 · look at · named only by `.dev/decide-eval` study files; `tests/review/decide/eval/test_freeze.py:117` copies it by wildcard. [NOT RE-READ]
- `src/superclaude/cli/review/data/review-panel.reflect-enterprise.json` (strongest grade: look at; only audit 1 names this file)
  - C-0238 · audit 1 · look at · only `tests/review/test_review_reflect_templates.py:17` names it; no skill or code selecting it found. [Spot-check correction: docs/testing/v6.4.0/user/D14-review-cli.md:142 also names it, and any packaged panel can be picked by name.] [NOT RE-READ]
- `src/superclaude/cli/review/data/review-panel.reflect-lite.json` (strongest grade: look at; only audit 1 names this file)
  - C-0239 · audit 1 · look at · only `tests/review/test_review_reflect_templates.py:18` names it; described as variant arm only. [NOT RE-READ]
- `src/superclaude/cli/review/data/review-panel.reflect-post-x2.json` (strongest grade: look at; only audit 1 names this file)
  - C-0240 · audit 1 · look at · only `tests/review/test_review_reflect_templates.py:20` names it; no skill or code selecting it found. [NOT RE-READ]
- `src/superclaude/cli/review/data/review-panel.reflect-post.json` (strongest grade: look at; only audit 1 names this file)
  - C-0241 · audit 1 · look at · only `tests/review/test_review_reflect_templates.py:19` names it; no skill or code selecting it found. [NOT RE-READ]
- `src/superclaude/cli/review/__init__.py` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Lines 24-25 list `lint_cmd` and `estimate_cmd`; `src/superclaude/cli/review/` has no file with either name.
  - C-1253 · audit 3 · note · `src/superclaude/cli/review/__init__.py:24-25` · FLAG `src/superclaude/cli/review/__init__.py:24-25`: `lint_cmd`, `estimate_cmd` name modules that do not exist. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
