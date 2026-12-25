**Priority:** Low

## In plain words

Background: Shared test code is copied instead of shared (a state-home fixture three times, a no-subprocess guard twice, 29 private git helpers, the same script loader in 79 files), a few tests check their own stand-in, and `tests/ci_support/lanes.yaml:14` names a missing folder. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: test helpers written several times, a few tests that cannot fail, and a test lane that names a folder that does not exist; no user-facing effect. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** Shared test code is copied instead of shared (a state-home fixture three times, a no-subprocess guard twice, 29 private git helpers, the same script loader in 79 files), a few tests check their own stand-in, and `tests/ci_support/lanes.yaml:14` names a missing folder. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Low: test helpers written several times, a few tests that cannot fail, and a test lane that names a folder that does not exist; no user-facing effect.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One shared fixture or helper per repeated family.
- G2: No test lane names a path that does not exist.
- N1: Do not remove tests that depend on `.dev/` here (open issue 313 owns them).
- N2: Do not move the three installer tests (the installer sub-issue lists them).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `tests/ci_support/lanes.yaml:14` names `tests/sprint/test_property_based.py`; `tests/sprint/` does not exist. | VERIFIED | `sed -n '14p' tests/ci_support/lanes.yaml; ls tests/sprint` |
| F2 | 92 uses of `spec_from_file_location` under `tests/`. | VERIFIED | `git grep -c 'spec_from_file_location' -- tests \| awk -F: '{s+=$2} END {print s}'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: 10 code review findings (1 medium) and 8 cleanup items; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `tests/ci_support/lanes.yaml:14` and the comment at `tests/conftest.py:17-18`.
  - Step 2: Add one shared `_state_home` fixture, one `no_subprocess` guard and one script loader in a helper module; switch the copies over family by family.
  - Step 3: Move the five fixtures at `tests/conftest.py:213-318` beside their only users in `tests/unit/`.
  - Step 4: Fix the code review findings (tests that check their own stand-in or compare the tree with itself).

## Test plan

- Run before and after the change: `uv run pytest -q`.
- Run before and after the change: `make lint`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `tests/**` without the folders that belong to a package sub-issue (`tests/audit`, `tests/pipeline`, `tests/swarm`, `tests/cli/eval`, `tests/cli/reflect`, `tests/review`, `tests/pr_submit`, `tests/hooks`, `tests/sweep`, `tests/troubleshoot`), except for replacing a copied helper by the shared one; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/30-tests.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/30-tests.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #313 open (tests that depend on `.dev/`); every package sub-issue edits its own test folder.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] The number of collected tests is the same before and after, apart from tests the pull request names: `uv run pytest --collect-only -q | tail -1`.
- [ ] Tests, lint and sync pass: `uv run pytest -q`, `make lint`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '14p' tests/ci_support/lanes.yaml; ls tests/sprint`: must still show fact F1.
3. `git grep -c 'spec_from_file_location' -- tests | awk -F: '{s+=$2} END {print s}'`: must still show fact F2.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not remove tests that depend on `.dev/` here (open issue 313 owns them). Do not move the three installer tests (the installer sub-issue lists them).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The code review sampled the tests (61 of 1,725 files read in full); findings here are a sample, not a census.

## Findings

20 statements about 16 files or subjects (audit 1, the cleanup audit of 2026-12-23: 1; audit 2, the code review of 2026-12-25: 11; audit 3, the three-pass cleanup audit of 2026-12-25: 8). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/30-tests.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/30-tests.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `tests/skills/test_implement_severity_replay.py` (strongest grade: medium; only audit 3 names this file)
  - C-1550 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: a test that tests only itself. A developer should decide whether it stays as a worked example of the spec (then say so in the docstring and in `G02-plan-implement.md`), or is tied to the shipped protocol, or is removed. What would ... [NOT RE-READ]
- `tests/unit/test_reflexion.py` (strongest grade: medium; only audit 2 names this file)
  - C-1038 · audit 2 · medium · `tests/unit/test_reflexion.py:65` · Reflexion lookup tests pass a string to a function that takes a dict, so the lookup can never match Evidence: `solution = reflexion.get_solution(error_signature) # Note: Actual implementation ...` [NOT RE-READ]
  - C-1084 · audit 2 · low · `tests/unit/test_reflexion.py:35` · Reflexion tests with no assertion, and one that asserts True Evidence: `reflexion.record_error(error_info)` [NOT RE-READ]
  - C-1095 · audit 2 · low · The oldest test files (pm_agent and early pipeline) hold most of the tests that cannot fail [NOT RE-READ]
- `tests/ci_support/lanes.yaml` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 14 names `tests/sprint/test_property_based.py`; `tests/sprint/` does not exist.
  - C-1591 · audit 3 · broken reference · `tests/ci_support/lanes.yaml:14` · `tests/ci_support/lanes.yaml:14` -> `tests/sprint/test_property_based.py` (folder `tests/sprint/` does not exist; also named in the comment at `tests/conftest.py:18`). [NOT RE-READ]
  - C-1043 · audit 2 · low · `tests/ci_support/lanes.yaml:14` · Stale exclusion entry makes every load of the lane table emit a warning Evidence: `- path: tests/sprint/test_property_based.py` [NOT RE-READ]
- `tests/integration/test_pytest_plugin.py` (strongest grade: low; only audit 2 names this file)
  - C-1055 · audit 2 · low · `tests/integration/test_pytest_plugin.py:184` · Plugin tests with an empty body or `assert True` Evidence: `pass` [NOT RE-READ]
  - C-1056 · audit 2 · low · `tests/integration/test_pytest_plugin.py:206` · Assertion ends in `or True`, so the auto-marker test can never fail Evidence: `assert "integration" in markers or True # Auto-marker should be applied` [NOT RE-READ]
- `tests/org_rulesets/test_page.py` (strongest grade: low; only audit 2 names this file)
  - C-1058 · audit 2 · low · `tests/org_rulesets/test_page.py:137` · Privacy check depends on an untracked file and never runs in a clean checkout Evidence: `@pytest.mark.skipif(` [NOT RE-READ]
- `tests/skills/test_implement_unattended.py` (strongest grade: low; only audit 2 names this file)
  - C-1068 · audit 2 · low · `tests/skills/test_implement_unattended.py:876` · Seven guard tests for the unattended feature now skip forever because the feature is already merged Evidence: `pytest.skip("the unattended feature is already in the merge base")` [NOT RE-READ]
- `tests/skills/test_issue_jev_trial.py` (strongest grade: low; only audit 2 names this file)
  - C-1069 · audit 2 · low · `tests/skills/test_issue_jev_trial.py:283` · Lock test asserts a wall-clock window of 1.5 to 4 seconds Evidence: `assert 1.5 < time.monotonic() - start < 4` [NOT RE-READ]
- `tests/unit/test_reflexion_pollution_guard.py` (strongest grade: low; only audit 2 names this file)
  - C-1085 · audit 2 · low · `tests/unit/test_reflexion_pollution_guard.py:50` · Pollution fingerprint test depends on the local date and on test order Evidence: `today = datetime.now().strftime("%Y-%m-%d")` [NOT RE-READ]
- `tests/unit/test_token_budget.py` (strongest grade: low; only audit 2 names this file)
  - C-1086 · audit 2 · low · `tests/unit/test_token_budget.py:55` · Usage tracking test asserts only if the attribute exists Evidence: `if hasattr(manager, "used"):` [NOT RE-READ]
- `tests/skills/test_issue_research_runner.py` (strongest grade: look at; only audit 1 names this file)
  - C-0317 · audit 1 · look at · pytest runs it (pyproject.toml:103), but it only tests one-off research scripts in `.dev/issues/1104/research`. [NOT RE-READ]
- `tests/` (strongest grade: note; only audit 3 names this file)
  - C-1585 · audit 3 · note · `spec_from_file_location` · **FLAG 6** Script loading by file path is written out in 79 test files (92 hits for `spec_from_file_location` in `tests/`), with identical `_load` / `load_script` bodies. Action: one shared loader. [NOT RE-READ]
- `tests/asks/conftest.py` (strongest grade: note; only audit 3 names this file)
  - C-1582 · audit 3 · note · `_state_home` · **FLAG 3** `_state_home` written three times (`tests/asks/conftest.py:19`, `tests/observe/conftest.py:52`, `tests/worktree_cleanup/conftest.py:40`). Action: one shared fixture in a helper module that the three folders import, or in `tests/conftest.py` if ... [NOT RE-READ]
- `tests/commands/` (strongest grade: note; only audit 3 names this file)
  - C-1586 · audit 3 · note · `tests/commands` · **FLAG 7** `tests/commands`: 13 private frontmatter parsers in 3 variants; `tests/pr_submit`: one fixture written twice. Action: one helper per folder `conftest.py` (neither `tests/commands` nor a shared helper exists today). [NOT RE-READ]
- `tests/conftest.py` (strongest grade: note; only audit 3 names this file)
  - C-1587 · audit 3 · note · `tests/conftest.py:213-318` · **FLAG 8** `tests/conftest.py:213-318`: 5 fixtures used only by `tests/unit`; move them beside their users and fix the comment at lines 17-18. [NOT RE-READ]
- `tests/observe/conftest.py` (strongest grade: note; only audit 3 names this file)
  - C-1583 · audit 3 · note · `no_subprocess` · **FLAG 4** `no_subprocess` written twice, with a third variant in `tests/observe/conftest.py:38`. Action: one shared guard that takes the marker name. [NOT RE-READ]
- `tests/vcs/conftest.py` (strongest grade: note; only audit 3 names this file)
  - C-1584 · audit 3 · note · `git_in` · **FLAG 5** Git test helpers: `git_in` and the identity fixture twice (`tests/vcs/conftest.py:42-78`, `tests/worktree_cleanup/conftest.py:50-174`), plus 29 private `git` / `_git` functions in test modules (grep `^def _?git\(` in `tests/`: 16 in `tests/skills`, ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
