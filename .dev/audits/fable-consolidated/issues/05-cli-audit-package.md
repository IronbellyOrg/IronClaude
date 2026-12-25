**Priority:** Medium

## In plain words

Background: The code package `src/superclaude/cli/audit` (43 files) is imported only by its own tests. The code review found 23 medium and 24 low defects in it, and both cleanup audits ask whether it should exist. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: no: retire the package and the tests that test only it, after a reference search.
- `D1-b`: yes: wire it to a command, then fix the 47 defects.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: 43 modules that no command reaches carry 47 code review defects and their own test folder; a planned feature decision, nothing is broken for users. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The code package `src/superclaude/cli/audit` (43 files) is imported only by its own tests. The code review found 23 medium and 24 low defects in it, and both cleanup audits ask whether it should exist. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: 43 modules that no command reaches carry 47 code review defects and their own test folder; a planned feature decision, nothing is broken for users.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Is a `superclaude audit` command planned? | `D1-a`: no: retire the package and the tests that test only it, after a reference search. `D1-b`: yes: wire it to a command, then fix the 47 defects. `D1-c`: leave it as it is. | `D1-a`, because no command, skill or script imports it, and the `/sc:cleanup-audit` skill does its work with agents instead (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One recorded decision for the package.
- G2: After the change, no test fails and no module is left that only tests use.
- N1: Do not remove tests in `tests/audit/` that test something else (for example `test_hidden_input_guard.py` and `test_evidence_bound_tb_add_8.py`).
- N2: Do not touch `src/superclaude/cli/pipeline/models.py` here; two modules of this package import it and the pipeline sub-issue decides it.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | No source file outside the package imports `superclaude.cli.audit`. | VERIFIED | `git grep -n -E 'superclaude\.cli\.audit\|cli\.audit' -- src scripts \| grep -v '^src/superclaude/cli/audit/'` |
| F2 | `src/superclaude/cli/audit/reachability.py` has no importer and no test. | VERIFIED | `git grep -l reachability -- src tests` |
| F3 | `tests/audit/fixtures/broken_registry.py` and `consumer.py` are loaded by no test. | VERIFIED | `git grep -n -E 'broken_registry\|fixtures[./]consumer' -- tests` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: large if kept (47 defects to fix), small if retired (remove one package and its tests after a reference search). Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1.
  - Step 2: If retire: list every file of `tests/audit/` by what it imports, remove the package and only the tests that import it, remove `src/superclaude/cli/audit/wiring_whitelist.yaml` from the package list in `tests/unit/test_cli_install.py`, run the suite.
  - Step 3: If keep: add the command, then fix the findings file by file, each with a test.
  - Step 4: Either way: remove the two unused fixtures and fix the stale citations in `tests/audit/test_evidence_bound_tb_add_8.py:11-13`.

## Test plan

- Run before and after the change: `uv run pytest tests/audit tests/audit-trail tests/unit/test_cli_install.py -q`.
- Run before and after the change: `uv run pytest -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/audit/**`, `tests/audit/**`, `tests/audit-trail/**`, `tests/unit/test_cli_install.py` (the package file list only), `tests/ci_support/timings.json`, `pyproject.toml` (the lint exclusion of `tests/audit/fixtures/syntax_error.py` only); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/05-cli-audit-package.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/05-cli-audit-package.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). The pipeline sub-issue (two modules here import `pipeline/models.py`); #313 open (tests that depend on `.dev/`, some under `tests/audit/`); release test rows #1507 and #1508 (audit).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/audit tests/audit-trail tests/unit/test_cli_install.py -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] The pull request names the decision and, for a retirement, shows the output of the reference search for `cli.audit` with 0 hits left.
- [ ] Tests, lint and sync pass: `uv run pytest tests/audit tests/audit-trail tests/unit/test_cli_install.py -q`, `uv run pytest -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n -E 'superclaude\.cli\.audit|cli\.audit' -- src scripts | grep -v '^src/superclaude/cli/audit/'`: must still show fact F1.
3. `git grep -l reachability -- src tests`: must still show fact F2.
4. `git grep -n -E 'broken_registry|fixtures[./]consumer' -- tests`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not remove tests in `tests/audit/` that test something else (for example `test_hidden_input_guard.py` and `test_evidence_bound_tb_add_8.py`). Do not touch `src/superclaude/cli/pipeline/models.py` here; two modules of this package import it and the pipeline sub-issue decides it.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All 47 code review findings in this package (one reviewer, one checker); whether git history shows a planned command.

## Findings

115 statements about 65 files or subjects (audit 1, the cleanup audit of 2026-12-23: 7; audit 2, the code review of 2026-12-25: 51; audit 3, the three-pass cleanup audit of 2026-12-25: 57). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/05-cli-audit-package.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/05-cli-audit-package.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `tests/audit/test_evidence_bound_tb_add_8.py` (strongest grade: high; only audit 3 names this file)
  - Re-read (VERIFIED): Lines 12-13 cite `src/superclaude/skills/task-builder/SKILL.md`, a folder that does not exist.
  - C-1538 · audit 3 · high · FLAG: BROKEN REFS: the docstring cites `src/superclaude/skills/task-builder/SKILL.md:1073` and `:1826` (lines 12-13), a folder that no longer exists, and `rf-qa.md:310` (lines 11, 122) while the rule now sits at `src/superclaude/agents/rf-qa.md:368`. Action: ... [VERIFIED]
- `tests/audit/fixtures/broken_registry.py` (strongest grade: delete candidate; only audit 3 names this file)
  - Re-read (VERIFIED): The only 2 hits are test method names in `tests/audit/test_eval_wiring_multifile.py:239` and `tests/audit/test_wiring_gate.py:375`; both tests build their own file in a temporary folder.
  - C-1534 · audit 3 · delete candidate · DELETE: ORPHAN_PROVIDER: unused fixture with an inline successor. Evidence: patterns and scope above, count 0. Dynamic loading ruled out: the only folder-level loader, `FIXTURES` (`test_wiring_gate.py:43`), is used solely with the `project_with_providers` ... [VERIFIED]
- `tests/audit/fixtures/consumer.py` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete)
  - Re-read (VERIFIED): It imports `.unwired_callable`. `tests/audit/test_wiring_gate.py:273` writes its own `consumer.py` into a temporary folder; no test loads this file. `tests/audit/fixtures/unwired_callable.py:19` names it in a comment.
  - C-1535 · audit 3 · delete candidate · DELETE: ORPHAN_PROVIDER: unused fixture with an inline successor; same loader evidence as `broken_registry.py` (0 hits, `FIXTURES` used only for `project_with_providers`, no directory walk, not under `src/`). (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0308 · audit 1 · look at · Sample caller of `unwired_callable.py`; no test or loader reading it found. [NOT RE-READ]
- `src/superclaude/cli/audit/__init__.py` (strongest grade: medium; only audit 2 names this file)
  - C-0665 · audit 2 · medium · The whole cli/audit package is imported only by tests [NOT RE-READ]
- `src/superclaude/cli/audit/already_tracked.py` (strongest grade: medium; only audit 3 names this file)
  - C-1164 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own test; no production path reaches it. Action: decide the package-level question above; evidence that settles it is a caller added in `cli/main.py` or the skill. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/anti_lazy.py` (strongest grade: medium; only audit 3 names this file)
  - C-1165 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only module, unreachable from any command. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/artifact_emitter.py` (strongest grade: medium; only audit 3 names this file)
  - C-1166 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, unreachable. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/auto_config.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1167 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only; the config file it writes has no reader. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0477 · audit 2 · low · `src/superclaude/cli/audit/auto_config.py:28` · Generated config uses report mode and depth words the report module rejects Evidence: `report_mode: str = "full" # "summary", "full", "verbose"` [NOT RE-READ]
- `src/superclaude/cli/audit/batch_decomposer.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1168 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reached only by tests and by `dry_run.py`, which is itself tests-only. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0478 · audit 2 · low · `src/superclaude/cli/audit/batch_decomposer.py:176` · Negative batch size silently drops every file Evidence: `for i in range(0, len(seg_files), max_batch_size):` [NOT RE-READ]
- `src/superclaude/cli/audit/batch_retry.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0394 · audit 2 · medium · `src/superclaude/cli/audit/batch_retry.py:110` · An exception from the batch function skips both the retry and the FAILED checkpoint Evidence: `result = execute_fn(batch_id)` [NOT RE-READ]
  - C-1169 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, unreachable; no caller supplies the `execute_fn` callable. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0479 · audit 2 · low · `src/superclaude/cli/audit/batch_retry.py:108` · max_retries is the attempt count, and zero means the batch never runs and None is returned Evidence: `for attempt in range(1, self._max_retries + 1):` [NOT RE-READ]
- `src/superclaude/cli/audit/budget.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0395 · audit 2 · medium · `src/superclaude/cli/audit/budget.py:197` · Every recorded usage inside the degrade band switches off one more capability Evidence: `self._degradation_handler.activate_next(self.utilization)` [NOT RE-READ]
  - C-1170 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only; the degradation switches are consulted by no module. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0480 · audit 2 · low · `src/superclaude/cli/audit/budget.py:181` · Per-phase limits are stored but never enforced, and re-registering a phase loses its count Evidence: `self._phases[phase] = PhaseConsumption(phase=phase, limit=phase_limit)` [NOT RE-READ]
  - C-0481 · audit 2 · low · `src/superclaude/cli/audit/budget.py:332` · activate_up_to with a protected target activates every remaining level Evidence: `for level in self._effective_order:` [NOT RE-READ]
- `src/superclaude/cli/audit/budget_caveat.py` (strongest grade: medium; only audit 3 names this file)
  - C-1171 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only; `dry_run.py` does not even call it. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/checkpoint.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1172 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reached only by tests and two tests-only siblings. Same package-level action; if kept, make the skill's `progress.json` use this schema or rename one. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0482 · audit 2 · low · `src/superclaude/cli/audit/checkpoint.py:80` · Checkpoint write renames without flushing to disk Evidence: `with os.fdopen(fd, "w") as f:` [NOT RE-READ]
- `src/superclaude/cli/audit/classification.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0396 · audit 2 · medium · `src/superclaude/cli/audit/classification.py:139` · Test and config files with no references are classified DELETE, and the INVESTIGATE branch is unreachable Evidence: `elif not has_references:` [NOT RE-READ]
  - C-1173 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: every importer chain ends in tests; plus dead branch at 151-154. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/consolidation.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0397 · audit 2 · medium · `src/superclaude/cli/audit/consolidation.py:147` · Highest-confidence-wins always picks DELETE over a KEEP that has references Evidence: `winner = max(group, key=lambda pf: pf.result.confidence)` [NOT RE-READ]
  - C-1174 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reached only through tests-only siblings. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/coverage.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1175 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only chain; plus the always-zero property. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0483 · audit 2 · low · `src/superclaude/cli/audit/coverage.py:26` · Property that always returns zero with a comment saying it is set later Evidence: `return 0.0 # Set by CoverageTracker after totals known` [NOT RE-READ]
- `src/superclaude/cli/audit/credential_scanner.py` (strongest grade: medium; only audit 2 names this file)
  - C-0398 · audit 2 · medium · `src/superclaude/cli/audit/credential_scanner.py:119` · Credential scanner prints a real secret unredacted when the same line looks like a placeholder Evidence: `if pat.search(line):` [NOT RE-READ]
  - C-0399 · audit 2 · medium · `src/superclaude/cli/audit/credential_scanner.py:138` · Redacted line hides only its own match, so other secrets on the same line stay visible Evidence: `match = pattern.search(line)` [NOT RE-READ]
  - C-0484 · audit 2 · low · `src/superclaude/cli/audit/credential_scanner.py:24` · Third, weaker copy of the token patterns misses several GitHub and API key forms Evidence: `("github_token", re.compile(r"gh[ps]_[A-Za-z0-9_]{36,}")),` [NOT RE-READ]
- `src/superclaude/cli/audit/dead_code.py` (strongest grade: medium; only audit 3 names this file)
  - C-1176 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only. By its own rule this module would list itself as dead: it has exports and no importer except tests. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/dependency_graph.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0400 · audit 2 · medium · `src/superclaude/cli/audit/dependency_graph.py:245` · Dependency graph build rescans the whole edge list inside a files-by-files loop Evidence: `already_tier_a = any(` [NOT RE-READ]
  - C-1177 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reached only via tests and the tests-only `dead_code.py`. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/dir_assessment.py` (strongest grade: medium; only audit 3 names this file)
  - C-1178 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reached only via tests and `report_depth.py`, which S1 shows has no production importer either. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/duplication.py` (strongest grade: medium; only audit 3 names this file)
  - C-1179 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, unreachable. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/dynamic_imports.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0401 · audit 2 · medium · `src/superclaude/cli/audit/dynamic_imports.py:136` · Files loaded by dynamic import are never protected, only the files that contain the import call Evidence: `is_dynamic = classification.file_path in dynamic_report.dynamically_loaded_files` [NOT RE-READ]
  - C-1180 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, and the core behaviour (protecting loaded files) is not built. Same package-level action; if kept, implement target resolution or narrow the docstring. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/env_matrix.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0402 · audit 2 · medium · `src/superclaude/cli/audit/env_matrix.py:45` · Env drift only recognises sources named exactly .env and .env.example Evidence: `in_env = self.present_in.get(".env", False)` [NOT RE-READ]
  - C-1181 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, unreachable. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/escalation.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0403 · audit 2 · medium · `src/superclaude/cli/audit/escalation.py:190` · Evidence that says 'no references' is counted as having references Evidence: `has_refs = any("ref" in e.lower() or "import" in e.lower() for e in new_evidence)` [NOT RE-READ]
  - C-0667 · audit 2 · medium · Heuristics across the audit package rely on bare substring tests [NOT RE-READ]
  - C-1182 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only; content read is cosmetic. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/filetype_rules.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1183 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, unreachable. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0486 · audit 2 · low · `src/superclaude/cli/audit/filetype_rules.py:117` · A file named .env is classified as source, not config Evidence: `ext = os.path.splitext(base)[1].lower()` [NOT RE-READ]
- `src/superclaude/cli/audit/gitignore_checker.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0404 · audit 2 · medium · `src/superclaude/cli/audit/gitignore_checker.py:90` · Gitignore check reimplements ignore matching and gets negation, anchors and nested files wrong Evidence: `if fnmatch.fnmatch(filename, clean):` [NOT RE-READ]
  - C-1184 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only; hand-written matcher that mishandles negation. Same package-level action; if kept, replace the matcher with the one git command above. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/known_issues.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0405 · audit 2 · medium · `src/superclaude/cli/audit/known_issues.py:12` · Docstring says entries expire on load, but loading never expires anything Evidence: `- Expires entries exceeding TTL on registry load` [NOT RE-READ]
  - C-0406 · audit 2 · medium · `src/superclaude/cli/audit/known_issues.py:275` · Known-issues registry is saved with a plain overwrite Evidence: `p.write_text(` [NOT RE-READ]
  - C-1185 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reached only via tests and the tests-only `already_tracked.py`; no registry file is ever supplied. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/profile_generator.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1186 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only, unreachable; name collides with the skill's audit profile. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
  - C-0487 · audit 2 · low · `src/superclaude/cli/audit/profile_generator.py:175` · Coupling counts any import line that contains the file stem as a substring Evidence: `if stem in imp or base_name in imp:` [NOT RE-READ]
- `src/superclaude/cli/audit/profiler.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0407 · audit 2 · medium · `src/superclaude/cli/audit/profiler.py:234` · Domain rules match substrings anywhere in the path, and the suffix branch can never run Evidence: `if pat_lower in lower:` [NOT RE-READ]
  - C-1187 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: used by two sibling modules, but the package has no production entry (E1, E2); a developer should decide for the package as a whole whether to wire it to a command or remove it with `tests/audit/`. Evidence that settles it: a planned ... [NOT RE-READ]
- `src/superclaude/cli/audit/reachability.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0408 · audit 2 · medium · `src/superclaude/cli/audit/reachability.py:301` · Reachability graph names methods without their class Evidence: `fqn = f"{self.module_name}.{node.name}"` [NOT RE-READ]
  - C-0409 · audit 2 · medium · `src/superclaude/cli/audit/reachability.py:653` · Suffix match lets any unresolved call with the same bare name count as reaching the target Evidence: `return candidate.endswith(target) or target.endswith(candidate)` [NOT RE-READ]
  - C-1188 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: 856 lines with zero importers and zero tests; not marked DELETE only because there is no successor file and no proof it is a leftover. Action: confirm with the owner that the "FR-4.2 wiring manifest" feature was dropped, then delete. ... [NOT RE-READ]
  - C-0488 · audit 2 · low · `src/superclaude/cli/audit/reachability.py:265` · TYPE_CHECKING flag is read but never set Evidence: `if self._in_type_checking:` [NOT RE-READ]
  - C-0489 · audit 2 · low · `src/superclaude/cli/audit/reachability.py:415` · modules_parsed counts modules that were not found or failed to parse Evidence: `modules_parsed=len(self._parsed_modules),` [NOT RE-READ]
  - C-0490 · audit 2 · low · `src/superclaude/cli/audit/reachability.py:777` · Reachability report frontmatter is written without YAML escaping Evidence: `lines.append(f"{key}: {value}")` [NOT RE-READ]
  - C-0206 · audit 1 · look at · no import or test found; only mention is docs/memory/solutions_learned.jsonl:2; 37 .dev mentions, possibly unfinished feature [NOT RE-READ]
- `src/superclaude/cli/audit/report_completeness.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1189 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own tests; no CLI command, entry point, skill script or hook reaches it (E1, E2). Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
  - C-0491 · audit 2 · low · `src/superclaude/cli/audit/report_completeness.py:13` · No renderer produces any of the sections the completeness check requires Evidence: `MANDATED_SECTIONS = [` [NOT RE-READ]
- `src/superclaude/cli/audit/report_depth.py` (strongest grade: medium; only audit 3 names this file)
  - C-1190 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own tests; no production path reaches it. Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/report_limitations.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-1191 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own test; no production path reaches it. Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
  - C-0492 · audit 2 · low · `src/superclaude/cli/audit/report_limitations.py:72` · Limitations text states edge weights that differ from the code Evidence: `"Tier-C weighted at 40% vs Tier-A 100%, dead code detection "` [NOT RE-READ]
- `src/superclaude/cli/audit/resume.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0666 · audit 2 · medium · Audit modules were written one by one and do not agree with each other [NOT RE-READ]
  - C-1192 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own tests; nothing ever resumes a run with it. Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
  - C-0493 · audit 2 · low · `src/superclaude/cli/audit/resume.py:101` · Resume treats a phase as done by batch-id prefix, which the decomposer's ids never have Evidence: `phase_batches = [b for b in all_batch_ids if b.startswith(phase)]` [NOT RE-READ]
- `src/superclaude/cli/audit/scanner_schema.py` (strongest grade: medium; only audit 3 names this file)
  - C-1193 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: used by one sibling, but that sibling is also unreached by production (E1). Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/spot_check.py` (strongest grade: medium; only audit 3 names this file)
  - C-1194 · audit 3 · medium · FLAG: UNWIRED_DECLARATION: the function `spot_check_validate` is called only from tests, so the injectable re-classifier never receives a value in production; in addition the file duplicates `validation.py`. Action: with the package decision, keep one of the ... [NOT RE-READ]
- `src/superclaude/cli/audit/tiered_keep.py` (strongest grade: medium; only audit 3 names this file)
  - C-1195 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own test; no production path reaches it. Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/tool_orchestrator.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0410 · audit 2 · medium · `src/superclaude/cli/audit/tool_orchestrator.py:196` · Analysis cache keyed only by content returns another file's result for identical content Evidence: `cached = self._cache.get(content_hash)` [NOT RE-READ]
  - C-1196 · audit 3 · medium · FLAG: UNWIRED_DECLARATION: the custom analyzer slot and the add-on list are filled only by tests; the one in-package constructor (`profile_generator.py:226`) passes nothing, so the AST analyzer written for this slot (`wiring_analyzer.py`) is never used. ... [NOT RE-READ]
  - C-0494 · audit 2 · low · `src/superclaude/cli/audit/tool_orchestrator.py:124` · Unreachable JS import branch in the default analyzer Evidence: `elif stripped.startswith("import "):` [NOT RE-READ]
- `src/superclaude/cli/audit/validation.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0411 · audit 2 · medium · `src/superclaude/cli/audit/validation.py:120` · Consistency validation re-derives its input from the original answer, so it measures nothing Evidence: `has_refs = original.action not in (V2Action.DELETE, V2Action.ARCHIVE)` [NOT RE-READ]
  - C-1197 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only module that repeats `spot_check.py`; if the package stays, fold it into `spot_check.py` (Pass 3 consolidation candidate). Evidence that settles it: a caller that needs the `ClassificationResult`-list input and cannot use a ... [NOT RE-READ]
- `src/superclaude/cli/audit/validation_output.py` (strongest grade: medium; only audit 3 names this file)
  - C-1198 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: one sibling uses two constants; the two functions are tests-only; the package has no production entry. Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/wiring_analyzer.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0412 · audit 2 · medium · `src/superclaude/cli/audit/wiring_analyzer.py:103` · Relative import level is dropped, so relative imports resolve as top-level modules or not at all Evidence: `module = node.module or ""` [NOT RE-READ]
  - C-1199 · audit 3 · medium · FLAG: ORPHAN_PROVIDER: it exports two functions built for a slot in `tool_orchestrator.py`, and no code other than its own test passes them in (see the `tool_orchestrator.py` wiring path). Decide with the package. (full profile: ... [NOT RE-READ]
- `src/superclaude/cli/audit/wiring_config.py` (strongest grade: medium; only audit 3 names this file)
  - C-1200 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: used by one sibling (`wiring_gate.py`), which itself is tests-only. Decide with the package. (full profile: `.claude-audit/pass2/batch-11.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/wiring_gate.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0413 · audit 2 · medium · `src/superclaude/cli/audit/wiring_gate.py:253` · Unwired-callable check misses 'Callable[...] | None' and keyword-only parameters Evidence: `isinstance(left, ast.Name)` [NOT RE-READ]
  - C-0414 · audit 2 · medium · `src/superclaude/cli/audit/wiring_gate.py:480` · Orphan-module check uses substring matching, so short module names are never orphans Evidence: `if module_dotpath in imp or module_stem in imp:` [NOT RE-READ]
  - C-0415 · audit 2 · medium · `src/superclaude/cli/audit/wiring_gate.py:551` · Registry check flags every handler imported with 'from x import name' as unresolvable Evidence: `if name in all_imports:` [NOT RE-READ]
  - C-0416 · audit 2 · medium · `src/superclaude/cli/audit/wiring_gate.py:798` · The zero-files failure never reaches the written report, which then passes every check Evidence: `"analysis_complete": True,` [NOT RE-READ]
  - C-1201 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: tests-only gate with a false statement in its own header: line 13 says "This module has zero imports from pipeline/*", and line 1022 is `from superclaude.cli.pipeline.models import GateCriteria, SemanticCheck`. Action: with the package ... [NOT RE-READ]
  - C-0495 · audit 2 · low · `src/superclaude/cli/audit/wiring_gate.py:591` · Registry check ignores annotated assignments Evidence: `if not isinstance(node, ast.Assign):` [NOT RE-READ]
  - C-0496 · audit 2 · low · `src/superclaude/cli/audit/wiring_gate.py:694` · files_analyzed counts collected files, not parsed ones, and the tree is collected and parsed several times Evidence: `files_analyzed = len(files)` [NOT RE-READ]
- `tests/audit-trail/__init__.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1541 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: part of a four-file island (see `audit_writer.py` below); decide all four together. (full profile: `.claude-audit/pass2/batch-16.md`) [NOT RE-READ]
  - C-0306 · audit 1 · look at · Empty package marker, no references found; removing it could change how pytest names modules in this hyphenated folder. [NOT RE-READ]
- `tests/audit-trail/audit_writer.py` (strongest grade: medium; only audit 3 names this file)
  - C-1542 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: a helper built so other tests could record audit lines, but no other test uses it. Action: delete the four files and the `timings.json:120` entry, or name the tests that should record through it. Evidence that settles it: whether the ... [NOT RE-READ]
- `tests/audit-trail/conftest.py` (strongest grade: medium; only audit 3 names this file)
  - C-1543 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the fixture is placed where only its own self-test can see it, so the "audit trail for other tests" purpose cannot work as placed; same island decision. (full profile: `.claude-audit/pass2/batch-16.md`) [NOT RE-READ]
- `tests/audit-trail/test_audit_writer.py` (strongest grade: medium; only audit 3 names this file)
  - C-1544 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: its import target exists and it runs, but it is the only user of the thing it tests; same island decision. (full profile: `.claude-audit/pass2/batch-16.md`) [NOT RE-READ]
- `tests/audit/fixtures/unwired_callable.py` (strongest grade: medium; only audit 3 names this file)
  - C-1545 · audit 3 · medium · FLAG: UNWIRED_DECLARATION (test fixture, so low impact): an unused fixture pair; delete `unwired_callable.py` and `consumer.py` together, or load them from a test. Evidence that would settle it: `uv run pytest tests/audit -q` green after removal. (full ... [NOT RE-READ]
- `src/superclaude/cli/audit/docs_audit.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0485 · audit 2 · low · `src/superclaude/cli/audit/docs_audit.py:105` · Broken-link check has an unused base_dir and misreads links with titles or absolute paths Evidence: `base_dir: str = "",` [NOT RE-READ]
  - C-1232 · audit 3 · low · FLAG: STALE: tests-only, and its docstrings describe a `--pass-docs` flag that does not exist. Action: package-level decision; if kept, correct the three docstrings or add the flag. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `src/superclaude/cli/audit/dry_run.py` (strongest grade: low; only audit 3 names this file)
  - C-1233 · audit 3 · low · FLAG: STALE: tests-only; describes a dry-run mode no command offers. Same package-level action. (full profile: `.claude-audit/pass2/batch-10.md`) [NOT RE-READ]
- `tests/audit/fixtures/syntax_error.py` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1559 · audit 3 · low · FLAG: STALE: unused fixture; a developer should either delete it together with `pyproject.toml:176`, or point `test_syntax_error_returns_empty_analysis` at it. Evidence that would settle it: one run of `uv run pytest tests/audit -q` after removal. Not DELETE ... [NOT RE-READ]
  - C-0310 · audit 1 · look at · Deliberately broken sample; only lint exclusion `pyproject.toml:176` names it, and no test reading it found. [NOT RE-READ]
- `tests/audit/fixtures/valid_registry.py` (strongest grade: low; only audit 3 names this file)
  - C-1560 · audit 3 · low · FLAG: STALE: unused duplicate of an inline test source; delete it with `broken_registry.py`, or load both from the registry tests. Evidence that would settle it: `uv run pytest tests/audit -q` green after removal. (full profile: ... [NOT RE-READ]
- `tests/audit/test_eval_wiring_multifile.py` (strongest grade: low; only audit 2 names this file)
  - C-1039 · audit 2 · low · `tests/audit/test_eval_wiring_multifile.py:235` · Orphan-module detection test skips instead of failing when nothing is detected Evidence: `pytest.skip(` [NOT RE-READ]
- `tests/audit/test_execution_context_full.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-1040 · audit 2 · low · `tests/audit/test_execution_context_full.py:66` · Execution Context tests assert only on a hand-written fixture file, not on anything the product generates Evidence: `block = _extract_header_range(FIXTURE.read_text(encoding="utf-8"))` [NOT RE-READ]
  - C-1561 · audit 3 · low · FLAG: STALE: fixture-only test whose producer (the task-builder skill) was removed in 6.1.0 (`src/superclaude/rules/core/ib_agent_core.md:460`). The block format is still referenced by a shipped rule (`src/superclaude/agents/rf-qa.md:351-352`). Action: the ... [NOT RE-READ]
- `tests/audit/test_execution_context_minimal_buildrequest.py` (strongest grade: low; only audit 3 names this file)
  - C-1562 · audit 3 · low · FLAG: STALE: fixture-only test of a removed producer; same owner decision as `test_execution_context_full.py`. (full profile: `.claude-audit/pass2/batch-17.md`) [NOT RE-READ]
- `tests/audit/test_execution_context_no_file_paths.py` (strongest grade: low; only audit 3 names this file)
  - C-1563 · audit 3 · low · FLAG: STALE: fixture-only test of a removed producer and partly duplicated by `test_hidden_input_guard.py`; same owner decision as the two files above. (full profile: `.claude-audit/pass2/batch-17.md`) [NOT RE-READ]
- `tests/audit/test_hidden_input_guard.py` (strongest grade: low; only audit 3 names this file)
  - C-1564 · audit 3 · low · FLAG: STALE: after the removal of its rule-file layer the test no longer guards any shipped file. Action: owner decides to delete it with its three fixtures in `fixtures/hidden_input_guard/`, or to restore a check against a shipped file. (full profile: ... [NOT RE-READ]
- `tests/audit/test_inherited_verdict_freshness_inv_002.py` (strongest grade: low; only audit 3 names this file)
  - C-1565 · audit 3 · low · FLAG: STALE: models a procedure of the removed task-builder skill (`SKILL.md §A.10.5`, cited at lines 4-5, 96, 125, 151, 160). The phrase "Inherited Structural Verdict" still appears in shipped agent text (`src/superclaude/agents/rf-qa-qualitative.md`, 11 ... [NOT RE-READ]
- `tests/audit/test_monotonicity_halt_F_5_5_5.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-1041 · audit 2 · low · `tests/audit/test_monotonicity_halt_F_5_5_5.py:50` · Three halt-rule test modules test a re-implementation that lives in the tests folder, and the promised check against the skill text is missing Evidence: `from _halt_emitter import ( # noqa: E402` [NOT RE-READ]
  - C-1566 · audit 3 · low · FLAG: STALE: tests a test-only model of the removed task-builder `SKILL.md §A.9` rule, and its promised check against shipped text is missing. The halt string does still appear in shipped agent and template text (grep `HALT-MONOTONICITY` group: ... [NOT RE-READ]
- `tests/audit/test_regression_halt_pass1_fail2.py` (strongest grade: low; only audit 3 names this file)
  - C-1567 · audit 3 · low · FLAG: STALE: same finding and same action as `test_monotonicity_halt_F_5_5_5.py`; decide both together with `_halt_emitter.py`. (full profile: `.claude-audit/pass2/batch-17.md`) [NOT RE-READ]
- `tests/audit/test_wiring_gate.py` (strongest grade: low; only audit 2 names this file)
  - C-1042 · audit 2 · low · `tests/audit/test_wiring_gate.py:985` · Import-boundary test reads its source through a path relative to the current directory and skips when it is not found Evidence: `wiring_gate_path = Path("src/superclaude/cli/audit/wiring_gate.py")` [NOT RE-READ]
- `src/superclaude/cli/audit/wiring_whitelist.yaml` (strongest grade: look at; only audit 1 names this file)
  - C-0233 · audit 1 · look at · empty lists; packaged (tests/unit/test_cli_install.py:73), but no production code sets whitelist_path to load it [NOT RE-READ]
- `tests/audit/fixtures/__init__.py` (strongest grade: look at; only audit 1 names this file)
  - C-0307 · audit 1 · look at · Package marker; only dependent found is the relative import in `consumer.py`, itself unused. [NOT RE-READ]
- `tests/audit/fixtures/execution_context/__init__.py` (strongest grade: look at; only audit 1 names this file)
  - C-0309 · audit 1 · look at · Empty marker in a folder of Markdown samples read by file path; no import found. [NOT RE-READ]
- `tests/audit/test_credential_scanner.py` (strongest grade: nit; only audit 2 names this file)
  - C-1091 · audit 2 · nit · Credential-shaped strings in a scanner test (location only, values not copied) [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
