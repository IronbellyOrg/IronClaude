**Priority:** Medium

## In plain words

Background: The small Python packages (`pm_agent`, `execution`, `contracts`, `tools`, the pytest plugin and the package root) have three medium and 15 low defects, two modules that are never called, and a second version file that says 0.4.0. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: three medium defects: the self-check accepts failing test output as passing, and every test marked `confidence_check` is always skipped; there are workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The small Python packages (`pm_agent`, `execution`, `contracts`, `tools`, the pytest plugin and the package root) have three medium and 15 low defects, two modules that are never called, and a second version file that says 0.4.0. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: three medium defects: the self-check accepts failing test output as passing, and every test marked `confidence_check` is always skipped; there are workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each finding in the list is fixed or has a recorded reason why not.
- G2: One version number in the package.
- N1: Do not rewrite the pm_agent package.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/__version__.py` holds `0.4.0` and nothing imports it; `src/superclaude/__init__.py:8` holds `6.5.0`. | VERIFIED | `cat src/superclaude/__version__.py; git grep -n -E '__version__\.py\|from \.__version__\|from superclaude\.__version__' -- . ':!.dev' ':!.claude-audit'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: 18 code review findings (3 medium) and 3 cleanup items; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `pm_agent/self_check.py:127` and `pytest_plugin.py:168, 220`, each with a test.
  - Step 2: Remove `src/superclaude/__version__.py` after the reference search, and run the suite.
  - Step 3: Decide `execution/reflection.py` and `execution/self_correction.py` (never called): wire or remove.
  - Step 4: Fix the low findings; fix `tests/unit/test_reflexion.py:65`, which passes a string where a dict is expected.

## Test plan

- Run before and after the change: `uv run pytest tests/unit tests/integration -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/pm_agent/**`, `src/superclaude/execution/**`, `src/superclaude/contracts/**`, `src/superclaude/tools/**`, `src/superclaude/*.py`, `tests/unit/**` (without the three installer tests), `tests/integration/**`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/14-small-python-packages.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/14-small-python-packages.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #602 open (refactor confidence-check); #1112 open (confidence eval).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/unit tests/integration -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `uv run python -c 'import superclaude; print(superclaude.__version__)'` prints the version of `pyproject.toml`.
- [ ] Tests, lint and sync pass: `uv run pytest tests/unit tests/integration -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `cat src/superclaude/__version__.py; git grep -n -E '__version__\.py|from \.__version__|from superclaude\.__version__' -- . ':!.dev' ':!.claude-audit'`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not rewrite the pm_agent package.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All code review findings here.

## Findings

27 statements about 14 files or subjects (audit 1, the cleanup audit of 2026-12-23: 1; audit 2, the code review of 2026-12-25: 23; audit 3, the three-pass cleanup audit of 2026-12-25: 3). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/14-small-python-packages.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/14-small-python-packages.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/__version__.py` (strongest grade: delete candidate; audits 1 and 3 agree (delete); the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays)
  - Re-read (VERIFIED): The file holds `0.4.0`; `src/superclaude/__init__.py:8` holds `6.5.0` and `pyproject.toml:7` holds a fixed version. A search for imports of this module outside `.dev/`, `.claude-audit/` and `docs/testing/` gives 0; the 3 hits for `superclaude.__version__` ...
  - C-0004 · audit 1 · delete candidate · stale 0.4.0, superseded by __init__.py:8 (grep: 0 references outside .dev, pattern: "from superclaude\.__version__|__version__\.py"); dynamic loading checked [VERIFIED]
  - C-1163 · audit 3 · delete candidate · stale `__version__ = "0.4.0"`; grep `__version__\.py|from \.__version__|from superclaude\.__version__|superclaude\.__version__ import` over all non-hidden paths: 0 matches. Successor: `src/superclaude/__init__.py:8` (6.5.0); `pyproject.toml:7` version is ... [VERIFIED]
  - C-0737 · audit 2 · low · `src/superclaude/__version__.py:3` · Stale second version file reports 0.4.0 while the package is 6.5.0 Evidence: `__version__ = "0.4.0"` [NOT RE-READ]
- `src/superclaude/execution/reflection.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1221 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the module is loaded on every swarm import but none of its functions is ever called and it has no test. Action: remove it together with `self_correction.py` and cut `execution/__init__.py` down to the `parallel` exports, in one change. ... [NOT RE-READ]
  - C-0744 · audit 2 · low · `src/superclaude/execution/reflection.py:265` · Reflection reads a field that the mistake writer never stores Evidence: `for mistake in similar_mistakes[:3]: # Show max 3` [NOT RE-READ]
  - C-0745 · audit 2 · low · `src/superclaude/execution/reflection.py:382` · Engine singletons ignore the repository path on every call after the first Evidence: `if _reflection_engine is None:` [NOT RE-READ]
- `src/superclaude/execution/self_correction.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1222 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: same finding as `reflection.py`: imported at load time, never called, untested. Action: remove both in one change with the `__init__.py` trim described above. (full profile: `.claude-audit/pass2/batch-13.md`) [NOT RE-READ]
  - C-0746 · audit 2 · low · `src/superclaude/execution/self_correction.py:338` · Mistake memory file is rewritten in place and a damaged file crashes the error handler itself Evidence: `with open(self.reflexion_file, "w") as f:` [NOT RE-READ]
- `src/superclaude/pm_agent/self_check.py` (strongest grade: medium; only audit 2 names this file)
  - C-0704 · audit 2 · medium · `src/superclaude/pm_agent/self_check.py:127` · Self-check accepts failing test output as passing Evidence: `return any(indicator in test_output for indicator in passing_indicators)` [NOT RE-READ]
- `src/superclaude/pytest_plugin.py` (strongest grade: medium; only audit 2 names this file)
  - C-0707 · audit 2 · medium · `src/superclaude/pytest_plugin.py:168` · Every test marked confidence_check is always skipped Evidence: `if confidence < 0.7:` [NOT RE-READ]
  - C-0708 · audit 2 · medium · `src/superclaude/pytest_plugin.py:220` · Auto-loaded pytest plugin applies markers it never registers and matches them on the absolute path Evidence: `item.add_marker(pytest.mark.unit)` [NOT RE-READ]
- `src/superclaude/contracts/__init__.py` (strongest grade: low; only audit 2 names this file)
  - C-0738 · audit 2 · low · `src/superclaude/contracts/__init__.py:62` · The contracts constant registry has no consumer, yet a lint step guards it Evidence: `ID_PATTERNS: Final[dict[str, str]] = {` [NOT RE-READ]
- `src/superclaude/contracts/progress.py` (strongest grade: low; only audit 2 names this file)
  - C-0739 · audit 2 · low · `src/superclaude/contracts/progress.py:422` · Ledger with verdict lines but no start line skips the plan-changed check Evidence: `if ledger.started:` [NOT RE-READ]
- `src/superclaude/execution/__init__.py` (strongest grade: low; only audit 2 names this file)
  - C-0740 · audit 2 · low · `src/superclaude/execution/__init__.py:14` · The documented usage example of intelligent_execute is blocked by its own confidence gate Evidence: `context={"project_index": "...", "git_status": "..."},` [NOT RE-READ]
  - C-0741 · audit 2 · low · `src/superclaude/execution/__init__.py:134` · intelligent_execute treats a None return value as a failure and discards the real exception Evidence: `if result is None` [NOT RE-READ]
- `src/superclaude/execution/parallel.py` (strongest grade: low; only audit 2 names this file)
  - C-0742 · audit 2 · low · `src/superclaude/execution/parallel.py:203` · Executor divides by the measured run time, which can be zero Evidence: `actual_speedup = plan.sequential_time_estimate / total_time` [NOT RE-READ]
  - C-0743 · audit 2 · low · `src/superclaude/execution/parallel.py:241` · A failed task does not stop the tasks that depend on it Evidence: `results[task.id] = None` [NOT RE-READ]
- `src/superclaude/pm_agent/confidence.py` (strongest grade: low; only audit 2 names this file)
  - C-0756 · audit 2 · low · `src/superclaude/pm_agent/confidence.py:205` · Unused helpers and a constant in the PM agent classes Evidence: `def _has_existing_patterns(self, context: Dict[str, Any]) -> bool:` [NOT RE-READ]
  - C-0870 · audit 2 · low · Two overlapping 'confidence and reflexion' stacks, both mostly placeholders, one with no caller [NOT RE-READ]
- `src/superclaude/pm_agent/reflexion.py` (strongest grade: low; only audit 2 names this file)
  - C-0757 · audit 2 · low · `src/superclaude/pm_agent/reflexion.py:209` · get_solution reports a known solution for errors that were only recorded, never solved Evidence: `if self._signatures_match(error_signature, stored_signature):` [NOT RE-READ]
  - C-0758 · audit 2 · low · `src/superclaude/pm_agent/reflexion.py:266` · Mistake document file name is built from an unchecked test name Evidence: `filename = f"{test_name}-{date}.md"` [NOT RE-READ]
  - C-0871 · audit 2 · low · Library constructors and read paths create folders and files in the working directory [NOT RE-READ]
  - C-0873 · audit 2 · nit · Local naive timestamps in the memory files [NOT RE-READ]
- `src/superclaude/tools/arch_lint.py` (strongest grade: low; only audit 2 names this file)
  - C-0846 · audit 2 · low · `src/superclaude/tools/arch_lint.py:138` · Architecture lint silently passes files it cannot read or parse Evidence: `except SyntaxError:` [NOT RE-READ]
  - C-0847 · audit 2 · low · `src/superclaude/tools/arch_lint.py:214` · Architecture lint misses function redefinitions, tuple targets and the entity-family patterns it claims to own Evidence: `if isinstance(node, ast.ClassDef) and node.name in canonical_names:` [NOT RE-READ]
- `src/superclaude/skills` (strongest grade: nit; only audit 2 names this file)
  - C-0992 · audit 2 · nit · No forbidden src/superclaude read or run instruction found in the refs that were checked [NOT RE-READ]
- `src/superclaude/templates` (strongest grade: nit; only audit 2 names this file)
  - C-1002 · audit 2 · nit · No secrets were found [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
