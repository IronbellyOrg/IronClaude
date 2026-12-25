**Priority:** High

## In plain words

Background: The evaluation harness (`superclaude eval`) reports success for evals it never ran, ignores several of its own options (`--timeout-mult`, `--no-mcp`) and has 18 medium defects in its runner, loader and expect checks. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: report it as SKIPPED with the reason `no executor`, and mark the summary files as not authoritative.
- `D1-b`: report it as ERRORED, so the run exits non-zero.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: `superclaude eval run` reports PASS and exit code 0 for evals that never ran, so a documented gate gives a false result. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The evaluation harness (`superclaude eval`) reports success for evals it never ran, ignores several of its own options (`--timeout-mult`, `--no-mcp`) and has 18 medium defects in its runner, loader and expect checks. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: `superclaude eval run` reports PASS and exit code 0 for evals that never ran, so a documented gate gives a false result.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Until a real executor is wired, how should an eval that did not run be reported? | `D1-a`: report it as SKIPPED with the reason `no executor`, and mark the summary files as not authoritative. `D1-b`: report it as ERRORED, so the run exits non-zero. `D1-c`: leave it as it is. | `D1-a`, because a skipped eval is the true state and does not break runs that are known to be stubs (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `superclaude eval run` never records PASS for an eval that was not executed.
- G2: Each medium finding in the list is fixed or has a recorded reason why not.
- N1: Do not change the coverage gate here: open issue 562 owns that question.
- N2: Do not build a new executor.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/eval/commands.py:1478` passes `expect_callables=()` and lines 1383-1389 return exit code 0 with empty output. | VERIFIED | `sed -n '1380,1392p;1474,1482p' src/superclaude/cli/eval/commands.py` |
| F2 | `src/superclaude/cli/eval/runner.py:419` returns PASS when every expect passed, which is true for an empty list. | VERIFIED | `sed -n '415,421p' src/superclaude/cli/eval/runner.py` |
| F3 | `tests/cli/eval/test_panel_slots.py:27` imports `superclaude.cli.review.panel`, not the eval package. | VERIFIED | `sed -n '20,32p' tests/cli/eval/test_panel_slots.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: large: 41 code review findings in one package (1 high, 18 medium) plus 8 cleanup items; about 2 to 3 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1, then change `_run_one` in `src/superclaude/cli/eval/commands.py` and the summary writers so an unexecuted eval is never PASS.
  - Step 2: Fix the option findings (`--timeout-mult`, `--no-mcp`, manifest `requires`) in `src/superclaude/cli/eval/commands.py`.
  - Step 3: Fix the runner, loader, expect, PTY and disk-budget findings, one commit per file, each with a test under `tests/cli/eval/`.
  - Step 4: Move `tests/cli/eval/test_panel_slots.py` beside the code it tests after searching for its name; update `tests/ci_support/timings.json`.
  - Step 5: Decide the look-at items (`src/superclaude/cli/eval/pty/CHECKLIST.md`, `PROVENANCE.md`, the absolute path in `suites/frontier_vs_cheap_combo.yaml:31`, the schema path at `artifact_layout.py:109`).

## Test plan

- Run before and after the change: `uv run pytest tests/cli/eval -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/eval/**`, `tests/cli/eval/**`, `tests/cli/reflect/test_panel_slots.py` (new place of the moved test), `tests/ci_support/timings.json`, `docs/eval/**`, `NOTICE`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/01-eval-harness.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/01-eval-harness.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #562 open (coverage gate question; the high finding C-0380 was added there, not here); #924 open (eval pipeline for new models, uses this harness); #1665 open (one stale sentence in `tests/cli/eval/test_claude_process_adapter.py`).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/cli/eval -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `uv run superclaude eval run --suite eval_smoke --json` no longer prints a PASS row for an eval that had no executor (show the summary.json).
- [ ] Tests, lint and sync pass: `uv run pytest tests/cli/eval -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '1380,1392p;1474,1482p' src/superclaude/cli/eval/commands.py`: must still show fact F1.
3. `sed -n '415,421p' src/superclaude/cli/eval/runner.py`: must still show fact F2.
4. `sed -n '20,32p' tests/cli/eval/test_panel_slots.py`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the coverage gate here: open issue 562 owns that question. Do not build a new executor.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All medium and low findings (read by one reviewer and one checker, not by this report); the schema path at `artifact_layout.py:109`.

## Findings

56 statements about 28 files or subjects (audit 1, the cleanup audit of 2026-12-23: 3; audit 2, the code review of 2026-12-25: 45; audit 3, the three-pass cleanup audit of 2026-12-25: 8). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/01-eval-harness.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/01-eval-harness.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/eval/commands.py` (strongest grade: high; the code review and the cleanup audit name different faults here; no conflict)
  - C-0379 · audit 2 · high · `src/superclaude/cli/eval/commands.py:1478` · eval run records PASS and exits 0 for evals that never ran and whose expects were never checked Evidence: `expect_callables=(),` [VERIFIED]
  - C-0419 · audit 2 · medium · `src/superclaude/cli/eval/commands.py:629` · A corrupt settings.json fails the coverage gate with an empty list and, in doctor, after printing 'passed' Evidence: `if not result.matchers:` [NOT RE-READ]
  - C-0420 · audit 2 · medium · `src/superclaude/cli/eval/commands.py:1467` · --timeout-mult has no effect and suite default timeouts are never applied Evidence: `default_timeout = float(spec_timeout) * float(timeout_mult)` [NOT RE-READ]
  - C-0421 · audit 2 · medium · `src/superclaude/cli/eval/commands.py:1855` · --no-mcp and the manifest's requires, required_binaries and optional_capabilities have no effect in eval run Evidence: `del _gates # construction is the wiring; instance unused at M2.` [NOT RE-READ]
  - C-0670 · audit 2 · medium · The real execution stack is built and exported but not connected to eval run [NOT RE-READ]
  - C-0514 · audit 2 · low · `src/superclaude/cli/eval/commands.py:1781` · manifest_n is the expanded count, not the pre-expansion row count it is documented to be Evidence: `manifest_n = len(parsed.evals)` [NOT RE-READ]
  - C-1234 · audit 3 · low · FLAG: STALE: the file must stay, but three statements in it are wrong or describe unbuilt parts. (1) The header (lines 19-21) says `--check-coverage` is "a deferred marker; the actual FR-G5 coverage gate lands in M4"; the gate is called at line 884 and again ... [NOT RE-READ]
  - C-0654 · audit 2 · nit · `src/superclaude/cli/eval/commands.py:662` · Stale comments in commands.py describe an earlier milestone Evidence: `only ships ''suite.schema.json'' and an ''__init__.py''; built-in` [NOT RE-READ]
- `tests/cli/eval/test_validation_commands.py` (strongest grade: high; only audit 3 names this file)
  - Re-read (UNVERIFIED): Line 27 defines `EVIDENCE_ROOT`. The dead links in the document it guards were not checked.
  - C-1539 · audit 3 · high · FLAG: BROKEN REFS: the test is live but guards a document whose four evidence links and one artifact link are dead and whose setup command does not exist. Action: fix the document (remove or restore the evidence links, replace `make dev` with `make install`), ... [UNVERIFIED]
- `tests/cli/eval/test_panel_slots.py` (strongest grade: move; only audit 3 names this file)
  - Re-read (VERIFIED): Line 27 imports `superclaude.cli.review.panel` and line 30 reads a design file under `.dev/designs/`. One other file names it: `tests/ci_support/timings.json`. The target folder `tests/cli/review/` does not exist; `tests/cli/reflect/` does.
  - C-1537 · audit 3 · move · MOVE: MISPLACED: target `tests/cli/review/test_panel_slots.py` (the code under test is `superclaude.cli.review.panel`, not the eval package; note `tests/cli/review/` does not exist yet, so the alternative is `tests/cli/reflect/`, which already holds ... [VERIFIED]
- `src/superclaude/cli/eval/claude_process.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0418 · audit 2 · medium · `src/superclaude/cli/eval/claude_process.py:365` · ClaudeProcessAdapter.spawn changes the process-wide working directory although workers run in parallel Evidence: `os.chdir(str(self._cwd))` [NOT RE-READ]
  - C-1202 · audit 3 · medium · FLAG: UNWIRED_DECLARATION: production never constructs the adapter: `eval/commands.py:1392-1411` returns a do-nothing executor and its comment says the adapter "lands in M5 / M6". The three hook parameters have no caller at all, test or production. Action: ... [NOT RE-READ]
  - C-0513 · audit 2 · low · `src/superclaude/cli/eval/claude_process.py:253` · Eval harness imports a model constant from the review decide eval package Evidence: `from superclaude.cli.review.decide.eval import case_audit # loads fcntl` [NOT RE-READ]
  - C-1254 · audit 3 · note · `src/superclaude/cli/eval/claude_process.py:253,286` · FLAG `src/superclaude/cli/eval/claude_process.py:253,286`: general harness imports a study module; duplicated block. [NOT RE-READ]
- `src/superclaude/cli/eval/config.py` (strongest grade: medium; only audit 2 names this file)
  - C-0422 · audit 2 · medium · `src/superclaude/cli/eval/config.py:48` · Scratch-root policy text and --output-dir help describe behaviour the code does not have Evidence: `" 3. --output-dir <path> -- extends the allowlist for the current\n"` [NOT RE-READ]
  - C-0423 · audit 2 · medium · `src/superclaude/cli/eval/config.py:162` · Allowlist roots are resolved through symlinks, so a symlinked /tmp/eval-runs or .dev/eval-runs redirects all harness writes Evidence: `return Path(prefix).expanduser().resolve(strict=False)` [NOT RE-READ]
- `src/superclaude/cli/eval/disk_budget.py` (strongest grade: medium; only audit 2 names this file)
  - C-0424 · audit 2 · medium · `src/superclaude/cli/eval/disk_budget.py:435` · Disk budget poller thread can die silently when a per-eval HOME is deleted during its directory walk Evidence: `for entry in root.rglob("*"):` [NOT RE-READ]
  - C-0515 · audit 2 · low · `src/superclaude/cli/eval/disk_budget.py:155` · Disk budget advice tells operators to pass '--keep-home False', which the CLI rejects Evidence: `"--keep-home False on the next invocation; see docs/eval/retention.md "` [NOT RE-READ]
- `src/superclaude/cli/eval/expect.py` (strongest grade: medium; only audit 2 names this file)
  - C-0425 · audit 2 · medium · `src/superclaude/cli/eval/expect.py:229` · Expect.file passes when the file is missing and exists was not specified Evidence: `if not file_exists:` [NOT RE-READ]
  - C-0426 · audit 2 · medium · `src/superclaude/cli/eval/expect.py:797` · Expect.from_mapping silently discards a non-mapping value and asserts the default instead Evidence: `kwargs: Mapping[str, Any] = value if isinstance(value, Mapping) else {}` [NOT RE-READ]
- `src/superclaude/cli/eval/loader.py` (strongest grade: medium; only audit 2 names this file)
  - C-0427 · audit 2 · medium · `src/superclaude/cli/eval/loader.py:546` · Loader accepts duplicate eval ids, including a static id that collides with an expanded one Evidence: `for entry in raw_evals:` [NOT RE-READ]
  - C-0671 · audit 2 · medium · Manifest fields are validated by the schema but ignored at run time [NOT RE-READ]
- `src/superclaude/cli/eval/orchestrator.py` (strongest grade: medium; only audit 2 names this file)
  - C-0428 · audit 2 · medium · `src/superclaude/cli/eval/orchestrator.py:250` · Disk budget breach cannot stop queued evals because every spec is submitted to the pool before the first poll Evidence: `future = pool.submit(self._invoke_worker, spec)` [NOT RE-READ]
- `src/superclaude/cli/eval/pty_driver.py` (strongest grade: medium; only audit 2 names this file)
  - C-0429 · audit 2 · medium · `src/superclaude/cli/eval/pty_driver.py:183` · PtyDriver documents env as an overlay but pexpect replaces the whole environment Evidence: `env=self._env,` [NOT RE-READ]
  - C-0517 · audit 2 · low · `src/superclaude/cli/eval/pty_driver.py:321` · PtyDriver.read_stdout is documented as non-blocking but waits up to the default 30 seconds Evidence: `wait = self._default_timeout if timeout is None else float(timeout)` [NOT RE-READ]
- `src/superclaude/cli/eval/pty_stream.py` (strongest grade: medium; only audit 2 names this file)
  - C-0430 · audit 2 · medium · `src/superclaude/cli/eval/pty_stream.py:234` · ANSI escape sequences split across two PTY chunks leak fragments into the text Evidence: `chunk = ANSI_ESCAPE_RE.sub("", chunk)` [NOT RE-READ]
  - C-0518 · audit 2 · low · `src/superclaude/cli/eval/pty_stream.py:231` · busy loop in PtyStream.read_line after the child has exited Evidence: `if not chunk:` [NOT RE-READ]
- `src/superclaude/cli/eval/runner.py` (strongest grade: medium; only audit 2 names this file)
  - C-0431 · audit 2 · medium · `src/superclaude/cli/eval/runner.py:417` · Harness failure message and traceback are thrown away; only the exception class name survives Evidence: `return "ERRORED", f"{cls.__module__}.{cls.__qualname__}"` [NOT RE-READ]
  - C-0432 · audit 2 · medium · `src/superclaude/cli/eval/runner.py:965` · Ctrl-C never reaches an eval that is already running, and later signals are swallowed Evidence: `thread.join(timeout=timeout_sec)` [NOT RE-READ]
  - C-0433 · audit 2 · medium · `src/superclaude/cli/eval/runner.py:968` · After a timeout the worker thread keeps running and can set up a HOME and spawn a process that nobody cleans up Evidence: `return self._handle_timeout(spec=spec, log=log, timeout_sec=timeout_sec)` [NOT RE-READ]
  - C-0434 · audit 2 · medium · `src/superclaude/cli/eval/runner.py:1249` · Per-eval JSONL log is never written when a real HomeIsolation is used Evidence: `return Path(self._home.home_path)` [NOT RE-READ]
  - C-0672 · audit 2 · low · Docstrings carry roadmap history and promises that the code no longer matches [NOT RE-READ]
- `tests/cli/eval/test_no_mcp_skip.py` (strongest grade: medium; only audit 2 names this file)
  - C-1036 · audit 2 · medium · `tests/cli/eval/test_no_mcp_skip.py:506` · The end-to-end --no-mcp test always skips, and its probe looks for text the product does not contain Evidence: `if not _no_mcp_runtime_wired():` [NOT RE-READ]
- `src/superclaude/cli/eval/artifact_layout.py` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - C-1257 · audit 3 · broken reference · `src/superclaude/cli/eval/artifact_layout.py:109` · `src/superclaude/cli/eval/artifact_layout.py:109` -> `schemas/suite.schema.json`. The file is `src/superclaude/cli/eval/suites/suite.schema.json`; `eval/schemas/` holds only `__init__.py` and `summary.schema.json` (Glob). [NOT RE-READ]
  - C-0511 · audit 2 · low · `src/superclaude/cli/eval/artifact_layout.py:101` · Layout path-safety guard accepts '.' and '..' as eval ids Evidence: `_EVAL_ID_PATH_SAFETY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")` [NOT RE-READ]
  - C-0512 · audit 2 · low · `src/superclaude/cli/eval/artifact_layout.py:171` · Run id has one-second resolution, so two runs of the same suite started in the same second share one run directory Evidence: `return f"{time_segment}-{digest}"` [NOT RE-READ]
- `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml` (strongest grade: broken reference; only audit 3 names this file)
  - C-1259 · audit 3 · broken reference · `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml:31` · `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml:31`: comment carries an absolute path from another machine (`/config/workspace/IronClaude/...`). [NOT RE-READ]
- `docs/eval/validation-commands.md` (strongest grade: low; only audit 2 names this file)
  - C-1110 · audit 2 · low · `docs/eval/validation-commands.md:175` · Canonical eval validation sequence starts with a make target that does not exist Evidence: `make dev` [NOT RE-READ]
- `src/superclaude/cli/eval/models.py` (strongest grade: low; only audit 2 names this file)
  - C-0516 · audit 2 · low · `src/superclaude/cli/eval/models.py:467` · EvalResult cannot parse the 'Z' timestamps the harness produces on Python 3.10, and the class is unused Evidence: `datetime.fromisoformat(self.end) - datetime.fromisoformat(self.start)` [NOT RE-READ]
- `src/superclaude/cli/eval/pty/CHECKLIST.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1235 · audit 3 · low · FLAG: STALE: this document describes things that do not exist. Claims checked: (1) "the vendored `ptytest` fork under `src/superclaude/cli/eval/pty/`" (line 10): FALSE, the folder holds only this file and `PROVENANCE.md`, and `PROVENANCE.md:24-27,40` still ... [NOT RE-READ]
  - C-0234 · audit 1 · look at · review checklist for vendored code absent from its folder; required by `tests/unit/test_cli_install.py:73`; first review (2026-08-20) unrecorded. [NOT RE-READ]
- `src/superclaude/cli/eval/run_report.py` (strongest grade: low; only audit 2 names this file)
  - C-0519 · audit 2 · low · `src/superclaude/cli/eval/run_report.py:254` · Unused constant _JUNIT_FAILURE_STATUSES Evidence: `_JUNIT_FAILURE_STATUSES: frozenset[str] = frozenset(` [NOT RE-READ]
  - C-0520 · audit 2 · low · `src/superclaude/cli/eval/run_report.py:284` · JUnit suite totals disagree with the testcase elements for TIMEOUT Evidence: `"failures": str(totals.failed + totals.timeout),` [NOT RE-READ]
- `src/superclaude/cli/eval/signal_handler.py` (strongest grade: low; only audit 2 names this file)
  - C-0521 · audit 2 · low · `src/superclaude/cli/eval/signal_handler.py:99` · Signal handler takes a non-reentrant lock that the interrupted code may already hold Evidence: `with self._signum_lock:` [NOT RE-READ]
- `src/superclaude/cli/eval/suites/README.md` (strongest grade: low; only audit 2 names this file)
  - C-0522 · audit 2 · low · `src/superclaude/cli/eval/suites/README.md:31` · Suites README is out of date: wrong line references, 'sole shipped suite', and a callbacks feature that does not exist Evidence: `glob ('suites_dir.glob("*.yaml")' at 'commands.py:606').` [NOT RE-READ]
- `src/superclaude/cli/eval/suites/eval_smoke.yaml` (strongest grade: low; only audit 2 names this file)
  - C-0523 · audit 2 · low · `src/superclaude/cli/eval/suites/eval_smoke.yaml:65` · eval_smoke ES1 asserts a JSON key that eval doctor --json never emits Evidence: `contains: '"capabilities"'` [NOT RE-READ]
- `tests/cli/eval/test_exit_codes.py` (strongest grade: low; only audit 2 names this file)
  - C-1044 · audit 2 · low · `tests/cli/eval/test_exit_codes.py:78` · A module-level pytest.skip without allow_module_level turns a missing console script into a collection error Evidence: `pytest.skip(` [NOT RE-READ]
  - C-1045 · audit 2 · low · `tests/cli/eval/test_exit_codes.py:224` · The process-level test for exit code 1 is skipped forever because it waits for a function that does not exist Evidence: `if not hasattr(_commands_mod, "_build_expects_from_spec"):` [NOT RE-READ]
  - C-1046 · audit 2 · low · `tests/cli/eval/test_exit_codes.py:391` · The exit code 3 test and the disk-budget breach test always skip because the product only ever returns the null executor Evidence: `if type(_executor_sample).__name__ == "_NullLifecycleExecutor":` [NOT RE-READ]
  - C-1089 · audit 2 · low · Guards that wait for task T04.10 are dead: every name they wait for already exists [NOT RE-READ]
  - C-1087 · audit 2 · nit · `tests/cli/eval/test_exit_codes.py:138` · Helper docstring says it runs python -m superclaude while the code runs the console script Evidence: `Uses ''sys.executable -m superclaude'' to avoid depending on the` [NOT RE-READ]
- `tests/cli/eval/test_hard_guard_real_home.py` (strongest grade: low; only audit 2 names this file)
  - C-1047 · audit 2 · low · `tests/cli/eval/test_hard_guard_real_home.py:272` · Hard-guard tests point the code under test at the developer's real ~/.claude folder, and the module text contradicts what the tests now assert Evidence: `home_root=real_claude_dir,` [NOT RE-READ]
- `tests/cli/eval/test_perf_home_setup.py` (strongest grade: low; only audit 2 names this file)
  - C-1048 · audit 2 · low · `tests/cli/eval/test_perf_home_setup.py:257` · Performance budget assertion is unreachable when the budget is exceeded Evidence: `if p50 > BUDGET_SEC:` [NOT RE-READ]
- `tests/cli/eval/test_single_command.py` (strongest grade: low; only audit 2 names this file)
  - C-1049 · audit 2 · low · `tests/cli/eval/test_single_command.py:224` · Smoke test writes a run folder under /tmp/eval-runs and never removes it, which can also break the write-leak tests of parallel workers Evidence: `output_dir = Path("/tmp/eval-runs") / f"t04_11_{os.getpid()}_{id(tmp_path):x}"` [NOT RE-READ]
- `src/superclaude/cli/eval/pty/PROVENANCE.md` (strongest grade: look at; only audit 1 names this file)
  - C-0235 · audit 1 · look at · describes never-landed vendored `ptytest` code and licence (folder holds only two documents); cited by `NOTICE:22`. [NOT RE-READ]
- `tests/cli/eval/fixtures/__init__.py` (strongest grade: look at; only audit 1 names this file)
  - C-0311 · audit 1 · look at · Docstring-only package marker; no import of this package found. Harmless, but need unproven. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
