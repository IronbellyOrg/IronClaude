**Priority:** Medium

## In plain words

Background: The product uses only `process.py` and `frontmatter.py` of `src/superclaude/cli/pipeline` (plus `models.py` through the test-only audit package), yet `__init__.py` loads every module. The code review found 38 defects in the unused part, and two files in the delete list of the first audit sit here. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: no: keep `process.py`, `frontmatter.py` and what they import, retire the rest with their tests after a reference search.
- `D1-b`: yes: keep everything and fix the 38 defects.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: most of a 28-file package has no caller in the product and is loaded on every import; a planned feature decision, nothing is broken for users. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The product uses only `process.py` and `frontmatter.py` of `src/superclaude/cli/pipeline` (plus `models.py` through the test-only audit package), yet `__init__.py` loads every module. The code review found 38 defects in the unused part, and two files in the delete list of the first audit sit here. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: most of a 28-file package has no caller in the product and is loaded on every import; a planned feature decision, nothing is broken for users.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Will the removed roadmap and sprint runners come back? | `D1-a`: no: keep `process.py`, `frontmatter.py` and what they import, retire the rest with their tests after a reference search. `D1-b`: yes: keep everything and fix the 38 defects. `D1-c`: leave it as it is. | `D1-a`, because the runners were removed in 6.0.0 and nothing imports the other modules (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Importing `superclaude.cli.pipeline.process` no longer loads unused modules.
- G2: The always-skipped test and the crash reproduction are settled.
- N1: Do not change the behaviour of `process.py` beyond the listed findings; reflect, eval and Decide use it.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | Outside the package only `pipeline.process`, `pipeline.frontmatter` and `pipeline.models` are imported. | VERIFIED | `git grep -n -E 'superclaude\.cli\.pipeline' -- src \| grep -v '^src/superclaude/cli/pipeline/'` |
| F2 | `src/superclaude/cli/vocabulary.py` and `src/superclaude/cli/pipeline/validation_text.py` have no importer. | VERIFIED | `git grep -n -E '(from\|import)\s+[A-Za-z_.]*\bvocabulary\b\|pipeline\.validation_text\|import validation_text' -- src tests` |
| F3 | `tests/pipeline/test_release_gate_validation.py:123-135` always skips: it needs a folder on another machine. | VERIFIED | `sed -n '123,135p' tests/pipeline/test_release_gate_validation.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: one decision, then remove or fix about 26 modules and 33 test files; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1.
  - Step 2: If retire: map each module to its importers, keep the live set, remove the rest with the matching files in `tests/pipeline/`, slim `__init__.py`, run the suite.
  - Step 3: Fix the medium finding in `process.py:231` (the blocking write to the child's input) and the low findings in the modules that stay.
  - Step 4: Remove the always-skipped test method; decide `repro/boundary_fork_repro.py` once `process.py:213` is fixed or confirmed safe.

## Test plan

- Run before and after the change: `uv run pytest tests/pipeline tests/cli/reflect tests/cli/eval -q`.
- Run before and after the change: `uv run pytest -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/pipeline/**`, `src/superclaude/cli/vocabulary.py`, `tests/pipeline/**`, `repro/**`, `tests/ci_support/timings.json`, `tests/ci_support/lanes.yaml`, `PROJECT_INDEX.json` (the one line that names `vocabulary.py`); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/06-cli-pipeline-package.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/06-cli-pipeline-package.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). The audit sub-issue (imports `pipeline/models.py`); the reflect, eval and Decide sub-issues import `pipeline/process.py`.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/pipeline tests/cli/reflect tests/cli/eval -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `uv run python -c "import superclaude.cli.pipeline.process, sys; print(sorted(m for m in sys.modules if m.startswith('superclaude.cli.pipeline')))"` lists only the modules the decision keeps.
- [ ] Tests, lint and sync pass: `uv run pytest tests/pipeline tests/cli/reflect tests/cli/eval -q`, `uv run pytest -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n -E 'superclaude\.cli\.pipeline' -- src | grep -v '^src/superclaude/cli/pipeline/'`: must still show fact F1.
3. `git grep -n -E '(from|import)\s+[A-Za-z_.]*\bvocabulary\b|pipeline\.validation_text|import validation_text' -- src tests`: must still show fact F2.
4. `sed -n '123,135p' tests/pipeline/test_release_gate_validation.py`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the behaviour of `process.py` beyond the listed findings; reflect, eval and Decide use it.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The 37 low findings; whether the crash that `repro/boundary_fork_repro.py` reproduces still happens (nothing was run).

## Findings

86 statements about 34 files or subjects (audit 1, the cleanup audit of 2026-12-23: 25; audit 2, the code review of 2026-12-25: 42; audit 3, the three-pass cleanup audit of 2026-12-25: 19). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/06-cli-pipeline-package.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/06-cli-pipeline-package.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/pipeline/validation_text.py` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at)
  - Re-read (VERIFIED): Search for `validation_text`: the only hits are another function, `render_validation_text`, in `cli/audit/validation_output.py` and its test.
  - C-0005 · audit 1 · delete candidate · no callers; v6.0.0 PROCESS-LOG.md:173 calls it dead code (grep: 0 references outside `.dev/`, pattern: "\bvalidation_text\b") [VERIFIED]
  - C-1216 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: no importer anywhere, tests included. It is the strongest delete candidate of this batch, but there is no successor and no proof it is transient, so the rule forbids DELETE here. Action: a developer deletes the file after one `git log` ... [NOT RE-READ]
- `src/superclaude/cli/vocabulary.py` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays)
  - Re-read (VERIFIED): Search for an import of `vocabulary` or the path `cli/vocabulary`: 0 hits. Audit 1 says delete, audit 3 says look at; the facts are the same.
  - C-0007 · audit 1 · delete candidate · Word lists for a removed scanner; 0 imports (pattern `(from|import)\s+[\w.]*\bvocabulary\b`), no dynamic loading; `PROJECT_INDEX.json:93` lists it. [VERIFIED]
  - C-0649 · audit 2 · low · `src/superclaude/cli/vocabulary.py:4` · Vocabulary module names users that do not import it Evidence: `- obligation_scanner.py: detection patterns for scaffold/discharge matching` [NOT RE-READ]
  - C-1236 · audit 3 · low · FLAG: STALE: the module's stated consumers no longer exist and nothing imports it. Action: confirm with `git log --follow` when `obligation_scanner.py` was removed, then delete this file in the same spirit. I did not mark DELETE because I have no successor ... [NOT RE-READ]
- `src/superclaude/cli/pipeline/__init__.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Outside `cli/pipeline/`, the source imports only `pipeline.process` (eval, reflect, review/decide), `pipeline.frontmatter` (reflect) and `pipeline.models` (the two `cli/audit` modules `wiring_gate.py:1022` and `reachability.py:700`).
  - C-0686 · audit 2 · medium · Most of the pipeline package is used only by its tests [NOT RE-READ]
  - C-1247 · audit 3 · note · `src/superclaude/cli/pipeline/` · FLAG `src/superclaude/cli/pipeline/` (package): production uses only `process.py` and `frontmatter.py`; `__init__.py:23-89` loads everything else on every import. Action: separate the two live modules, then decide the rest with `tests/pipeline/`. Evidence: ... [NOT RE-READ]
- `src/superclaude/cli/pipeline/combined_m2_pass.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1204 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by the package `__init__` and its own test; no production code path reaches `run_combined_m2_pass`. See the group note under Summary for the single decision that covers this and nine sibling files. (full profile: ... [NOT RE-READ]
  - C-0554 · audit 2 · low · `src/superclaude/cli/pipeline/combined_m2_pass.py:185` · The combined section prints the registry table before the FMEA links are added to it Evidence: `lines.append(invariant_output.section_markdown)` [NOT RE-READ]
  - C-0684 · audit 2 · low · The roadmap analysis passes have no caller in the product, only in tests [NOT RE-READ]
  - C-0208 · audit 1 · look at · planning analysis step; no production caller, only package re-export and tests [NOT RE-READ]
- `src/superclaude/cli/pipeline/conflict_detector.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1205 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: its only caller, `dataflow_pass.py`, has no production caller, so this is test-only code. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0555 · audit 2 · low · `src/superclaude/cli/pipeline/conflict_detector.py:209` · detect_conflicts takes and documents an FMEA severity map that it never uses Evidence: `fmea_severity_map: dict[str, str] | None = None,` [NOT RE-READ]
  - C-0556 · audit 2 · low · `src/superclaude/cli/pipeline/conflict_detector.py:254` · Comment says the unspecified-reader case is skipped, but the code reports it as an unspecified writer Evidence: `# Skip if reader is also unspecified (already flagged via needs_human_review)` [NOT RE-READ]
  - C-0209 · audit 1 · look at · writer/reader mismatch detector; reached only through analysis steps with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/conflict_review.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1206 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: `review_conflicts` and `detect_file_overlap` have no caller outside this file and its test. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0210 · audit 1 · look at · file-overlap check; only package re-export (`__init__.py:25`) and tests use it [NOT RE-READ]
- `src/superclaude/cli/pipeline/contract_extractor.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1207 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: used only inside a chain (`dataflow_pass`) that no production code calls. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0211 · audit 1 · look at · assumption extractor; reached only through analysis steps with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/dataflow_graph.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1208 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: used only inside the `dataflow_pass` chain, which has no production caller. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0557 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_graph.py:58` · Flat deliverable IDs (D-0015) are each treated as their own milestone Evidence: `m = re.match(r"D-(\d+)", self.deliverable_id)` [NOT RE-READ]
  - C-0558 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_graph.py:129` · Cycle detection can never find a cycle in the graph this module builds Evidence: `def detect_cycles(self) -> list[list[DataFlowNode]]:` [NOT RE-READ]
  - C-0559 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_graph.py:242` · build_dataflow_graph documents a milestone_map parameter and never reads it Evidence: `milestone_map: dict[str, str] | None = None,` [NOT RE-READ]
  - C-0560 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_graph.py:348` · Read detection matches indicator words anywhere as substrings, and a false read can abort the whole pass Evidence: `if indicator in desc_lower:` [NOT RE-READ]
  - C-0685 · audit 2 · low · All detection in these passes rests on loose word and substring matching of free text [NOT RE-READ]
  - C-0212 · audit 1 · look at · data-flow graph builder; reached only through analysis steps with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/dataflow_pass.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1209 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: `run_dataflow_tracing_pass` (line 150) has no caller outside its own file and its test. The docstring cites a `--dataflow-threshold` option (line 10) that no CLI command in `main.py` offers. (full profile: ... [NOT RE-READ]
  - C-0561 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_pass.py:112` · The highest-risk contract loop can never emit a deliverable Evidence: `if contract.highest_risk and not any(` [NOT RE-READ]
  - C-0562 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_pass.py:192` · The data flow pass reads its own earlier contract test deliverables as new readers Evidence: `graph = build_dataflow_graph(detections, inventory_results, deliverables)` [NOT RE-READ]
  - C-0563 · audit 2 · low · `src/superclaude/cli/pipeline/dataflow_pass.py:237` · Pass output and warnings tell the user to use command-line flags that do not exist Evidence: `"Use '--force-dataflow' to enable full data flow tracing regardless of milestone ...` [NOT RE-READ]
  - C-0213 · audit 1 · look at · data-flow analysis step; only package re-export and tests use it [NOT RE-READ]
- `src/superclaude/cli/pipeline/deliverables.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1210 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: `decompose_deliverables` (line 146) has no production caller, and `is_behavioral` is used only by `fmea_domains.py`, itself part of the same test-only chain. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0564 · audit 2 · low · `src/superclaude/cli/pipeline/deliverables.py:119` · Documentation verbs are matched as substrings Evidence: `doc_signals = sum(1 for v in _DOC_VERBS if v in lower)` [NOT RE-READ]
  - C-0214 · audit 1 · look at · work-item splitter; used only by the uncalled analysis modules, package re-export and tests [NOT RE-READ]
- `src/superclaude/cli/pipeline/diagnostic_chain.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1211 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: `run_diagnostic_chain` (line 161) has no caller outside its file and its test. Its docstring refers to a "TurnLedger" budget (line 12). (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0565 · audit 2 · low · `src/superclaude/cli/pipeline/diagnostic_chain.py:93` · Diagnostic chain stages ignore the output of the stage before Evidence: `troubleshoot_output: str,` [NOT RE-READ]
  - C-0215 · audit 1 · look at · failure analysis; only package re-export (`__init__.py:41`) and tests use it [NOT RE-READ]
- `src/superclaude/cli/pipeline/executor.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1212 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: `execute_pipeline` (line 63) has no production caller; `gates.py:43` still calls it a "live caller", which is no longer true. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0566 · audit 2 · low · `src/superclaude/cli/pipeline/executor.py:181` · Trailing gate failures are logged and the step stays passed Evidence: `if not tr.passed:` [NOT RE-READ]
  - C-0567 · audit 2 · low · `src/superclaude/cli/pipeline/executor.py:246` · A step the runner reported as failed can be turned into a pass by the gate Evidence: `if result.status in (StepStatus.TIMEOUT, StepStatus.CANCELLED):` [NOT RE-READ]
  - C-0568 · audit 2 · low · `src/superclaude/cli/pipeline/executor.py:309` · Remediation path and gate disagree on what a failing semantic check returns Evidence: `else bool(sc_result)` [NOT RE-READ]
  - C-0216 · audit 1 · look at · step runner; no production caller found, only package re-export (`__init__.py:47`) and tests [NOT RE-READ]
- `src/superclaude/cli/pipeline/fmea_classifier.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1213 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: used only by `combined_m2_pass.py` and `fmea_promotion.py`, a chain with no production caller. (full profile: `.claude-audit/pass2/batch-12.md`) [NOT RE-READ]
  - C-0569 · audit 2 · low · `src/superclaude/cli/pipeline/fmea_classifier.py:343` · Every silent result is raised to wrong_state, so plain wording alone produces blocking release gate violations Evidence: `if result.detection_difficulty == DetectionDifficulty.SILENT:` [NOT RE-READ]
  - C-0217 · audit 1 · look at · silent-failure classifier; used only by analysis steps with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/models.py` (strongest grade: medium; only audit 3 names this file)
  - C-1214 · audit 3 · medium · FLAG: UNWIRED_DECLARATION: keep the file, but `PipelineConfig.cosmetic_remediator` is never given a value by any code in `src/`, `tests/`, `scripts/` or `plugins/`, and its only reader (`executor.py`) has no production caller. The class docstring (lines ... [NOT RE-READ]
- `src/superclaude/cli/pipeline/process.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0445 · audit 2 · medium · `src/superclaude/cli/pipeline/process.py:231` · Prompt is written to the child's stdin in a blocking loop before start returns Evidence: `self._write_prompt_to_stdin(self._prompt_bytes)` [NOT RE-READ]
  - C-1215 · audit 3 · medium · FLAG: UNWIRED_DECLARATION: keep the file (heavily used), but the three lifecycle hooks `on_spawn`, `on_signal`, `on_exit` are never supplied by production code. Action: either remove the hooks and their pass-through in the eval wrapper, or record them as an ... [NOT RE-READ]
  - C-0579 · audit 2 · low · `src/superclaude/cli/pipeline/process.py:213` · Process group setup uses preexec_fn while steps run in threads Evidence: `popen_kwargs["preexec_fn"] = os.setpgrp` [NOT RE-READ]
  - C-0580 · audit 2 · low · `src/superclaude/cli/pipeline/process.py:218` · Output file handles leak when the child fails to start Evidence: `self._process = subprocess.Popen(self.build_command(), **popen_kwargs)` [NOT RE-READ]
- `tests/pipeline/test_release_gate_validation.py` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Lines 123-135: the test skips unless a folder under `/config/workspace/` on another machine exists.
  - C-1592 · audit 3 · broken reference · `tests/pipeline/test_release_gate_validation.py:130` · `tests/pipeline/test_release_gate_validation.py:130` -> `/config/workspace/[the public parent repository]/.dev/releases/complete/v.2.11-roadmap-v4/tasklist/artifacts` (absolute path outside this repository). [NOT RE-READ]
  - C-1061 · audit 2 · low · `tests/pipeline/test_release_gate_validation.py:40` · Release gate tests assert only inside an if, so they pass when nothing is detected Evidence: `if output.has_blocking_violations: # Verify blocking condition for v in ...` [NOT RE-READ]
  - C-1062 · audit 2 · low · `tests/pipeline/test_release_gate_validation.py:132` · Exit-criteria test reads a hardcoded absolute path of another machine and always skips Evidence: `if not os.path.isdir(base):` [NOT RE-READ]
  - C-1580 · audit 3 · note · `tests/pipeline/test_release_gate_validation.py:123-139` · **FLAG 1** `tests/pipeline/test_release_gate_validation.py:123-139`: a test that is always skipped because it looks for a folder on another machine. Action: delete the method. Evidence: lines 130-135. [NOT RE-READ]
- `repro/boundary_fork_repro.py` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1231 · audit 3 · low · FLAG: STALE: the bug it targets is still live at `src/superclaude/cli/pipeline/process.py:213`. A developer should either apply the `start_new_session=True` change and then delete this file, or file an issue that links it. Its line citations are out of date ... [NOT RE-READ]
  - C-0200 · audit 1 · look at · crash reproduction, no live referrers; `src/superclaude/cli/pipeline/process.py:213` still uses the reproduced pattern. [NOT RE-READ]
- `src/superclaude/cli/pipeline/fmea_domains.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0570 · audit 2 · low · `src/superclaude/cli/pipeline/fmea_domains.py:136` · Domain lists start with the normal case, so a low cap drops the degenerate cases first Evidence: `categories = categories[:max_domains]` [NOT RE-READ]
  - C-0218 · audit 1 · look at · edge-case input lister; used only by the uncalled failure analysis and tests [NOT RE-READ]
- `src/superclaude/cli/pipeline/frontmatter.py` (strongest grade: low; only audit 2 names this file)
  - C-0571 · audit 2 · low · `src/superclaude/cli/pipeline/frontmatter.py:106` · Frontmatter scan can consume the real opening delimiter after a rejected block Evidence: `for match in _FRONTMATTER_RE.finditer(content):` [NOT RE-READ]
- `src/superclaude/cli/pipeline/gates.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0572 · audit 2 · low · `src/superclaude/cli/pipeline/gates.py:60` · Gate check crashes on output that is not valid UTF-8 Evidence: `content = output_file.read_text(encoding="utf-8")` [NOT RE-READ]
  - C-0220 · audit 1 · look at · output checker; production importers are only the uncalled step runner and background checker [NOT RE-READ]
- `src/superclaude/cli/pipeline/guard_pass.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0573 · audit 2 · low · `src/superclaude/cli/pipeline/guard_pass.py:147` · Guard elevation compares against severity words the FMEA pass never produces Evidence: `high_severities = {"high", "critical"}` [NOT RE-READ]
  - C-0222 · audit 1 · look at · conditional-logic analysis step; only package re-export and tests use it [NOT RE-READ]
- `src/superclaude/cli/pipeline/guard_resolution.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0574 · audit 2 · low · `src/superclaude/cli/pipeline/guard_resolution.py:54` · Guard resolution counts as complete without a review date Evidence: `return bool(self.owner and self.owner.strip()) or self.accepted_risk is not None` [NOT RE-READ]
  - C-0223 · audit 1 · look at · conditional-logic follow-up; used only by the uncalled analysis step and tests [NOT RE-READ]
- `src/superclaude/cli/pipeline/invariant_pass.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0575 · audit 2 · low · `src/superclaude/cli/pipeline/invariant_pass.py:92` · A rejected invariant entry is dropped silently although the comment promises a warning Evidence: `except ValueError:` [NOT RE-READ]
  - C-0224 · audit 1 · look at · state-rule analysis step; used only by the uncalled combined step and re-export [NOT RE-READ]
- `src/superclaude/cli/pipeline/invariants.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0576 · audit 2 · low · `src/superclaude/cli/pipeline/invariants.py:50` · Predicate validator accepts ordinary English sentences although it promises to reject free-form text Evidence: `r"^(.+?)\s+(==|!=|<=|>=|<|>|is\s+not|is|not\s+in|in)\s+(.+)$",` [NOT RE-READ]
  - C-0225 · audit 1 · look at · state-rule records; imported only by analysis modules with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/mutation_inventory.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0577 · audit 2 · low · `src/superclaude/cli/pipeline/mutation_inventory.py:31` · The assignment pattern also matches an equality comparison Evidence: `(re.compile(r"\b(\w+)\s*(?:\+=|-=|\*=|/=|=)", re.IGNORECASE), "assignment_op"),` [NOT RE-READ]
  - C-0578 · audit 2 · low · `src/superclaude/cli/pipeline/mutation_inventory.py:48` · Ambiguous mutation sites are collected and then never shown or used Evidence: `ambiguous_sites: list[MutationSite]` [NOT RE-READ]
  - C-0226 · audit 1 · look at · lists state writes; imported only by analysis modules with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/trailing_gate.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0581 · audit 2 · low · `src/superclaude/cli/pipeline/trailing_gate.py:58` · Pending counter is set and never read Evidence: `self._pending = 0` [NOT RE-READ]
  - C-0582 · audit 2 · low · `src/superclaude/cli/pipeline/trailing_gate.py:583` · Resume log is written in place with no handling for a cut-off file Evidence: `self._persist_path.write_text(self.serialize(), encoding="utf-8")` [NOT RE-READ]
  - C-0228 · audit 1 · look at · background output checks; used only by the uncalled step runner, package re-export and tests [NOT RE-READ]
- `src/superclaude/cli/pipeline/verification_emitter.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0583 · audit 2 · low · `src/superclaude/cli/pipeline/verification_emitter.py:70` · Invariant check deliverables get duplicate IDs when two variables share a milestone Evidence: `deliverable_id = f"D{milestone}.{seq}.inv"` [NOT RE-READ]
  - C-0584 · audit 2 · low · `src/superclaude/cli/pipeline/verification_emitter.py:125` · The milestone helper is copied three times and its fallback strips characters, not a prefix Evidence: `return deliverable_id.lstrip("D-")` [NOT RE-READ]
  - C-0229 · audit 1 · look at · creates check work items; used only by the uncalled analysis step and tests [NOT RE-READ]
- `tests/pipeline/test_dataflow_pass.py` (strongest grade: low; only audit 2 names this file)
  - C-1059 · audit 2 · low · `tests/pipeline/test_dataflow_pass.py:169` · Conflict detection test asserts a length is at least zero Evidence: `assert len(output.contracts) >= 1 or len(output.conflicts) >= 0` [NOT RE-READ]
- `tests/pipeline/test_gate_performance.py` (strongest grade: low; only audit 2 names this file)
  - C-1060 · audit 2 · low · `tests/pipeline/test_gate_performance.py:95` · Performance tests fail on a 50 ms wall-clock limit measured on a shared runner Evidence: `assert median < 50.0, (` [NOT RE-READ]
  - C-1097 · audit 2 · low · Short wall-clock limits in tests that run four processes at a time [NOT RE-READ]
- `tests/pipeline/test_trailing_gate.py` (strongest grade: low; only audit 2 names this file)
  - C-1063 · audit 2 · low · `tests/pipeline/test_trailing_gate.py:551` · Runtime-checkable test is true for every Protocol class Evidence: `assert hasattr(TrailingGatePolicy, "__protocol_attrs__") or hasattr(` [NOT RE-READ]
- `src/superclaude/cli/pipeline/fmea_promotion.py` (strongest grade: look at; only audit 1 names this file)
  - C-0219 · audit 1 · look at · turns failure findings into tests; used only by the uncalled analysis step [NOT RE-READ]
- `src/superclaude/cli/pipeline/guard_analyzer.py` (strongest grade: look at; only audit 1 names this file)
  - C-0221 · audit 1 · look at · conditional-logic detector; used only by analysis steps with no production caller [NOT RE-READ]
- `src/superclaude/cli/pipeline/state_detector.py` (strongest grade: look at; only audit 1 names this file)
  - C-0227 · audit 1 · look at · finds state variables; imported only by analysis modules with no production caller [NOT RE-READ]
- `tests/pipeline/` (strongest grade: note; only audit 3 names this file)
  - C-1581 · audit 3 · note · `tests/pipeline/**` · **FLAG 2** `tests/pipeline/**` (33 test files): decide together with Group 10's verdict on `src/superclaude/cli/pipeline/`. Evidence: grep `superclaude\.cli\.pipeline|from \.+pipeline` in `src/` gives importers outside the package for only `process` ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
