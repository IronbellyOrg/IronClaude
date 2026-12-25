# Validation Report — Pass 1 (sample group 2)

**Date**: 2026-12-25
**Findings validated**: 50 / 50 sampled (file `.claude-audit/validation/pass1-sample-2.tsv`)
**Sample rate**: 10% (per the orchestrator's sampling plan; the total finding count of the pass was not given to me)

## Validation Results

### Finding 1: `tests/pr_submit/fixtures/decline-twice.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/pr_submit/test_idempotency.py:107` calls `load_fixture("decline-twice.json")`.
- **Check 2 (Content)**: PASS — the file holds two "declined" rounds and expects the fallback review to run once.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — the cited path and line are exact.
- **Overall**: CONFIRMED

### Finding 2: `tests/pr_submit/fixtures/checks-pending.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/pr_submit/test_ci_classify.py:24` (and :32) loads it.
- **Check 2 (Content)**: PASS — one check in state `IN_PROGRESS`, overall state `polling`.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 3: `tests/pr_submit/fixtures/codex-findings-pr336.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/pr_submit/test_codex_reviews.py:94` loads it (also named at :4 and :650).
- **Check 2 (Content)**: PASS — a review record of pull request 336 with state `review_present`.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 4: `tests/pr_submit/fixtures/decline-initial-poll.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/pr_submit/test_detection_contract.py:367` loads it.
- **Check 2 (Content)**: PASS — one `augment-code[bot]` decline comment, expected state `declined`.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 5: `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-beta-private.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/merged_pr_log/test_merged_pr_log.py:68` loads `pulls/IronbellyOrg-beta-private.json`.
- **Check 2 (Content)**: PASS — one merged pull request (number 7) of the `beta-private` repo.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 6: `tests/review/grader_eval/record-grader-eval-1438-1/arms.py.txt`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `arms.py.txt` in src, tests, docs, scripts, plugins, .github has one hit, `record-grader-eval-1438-1/departures.md:22`.
- **Check 2 (Content)**: PASS — it is the text of `arms.py` with `STUDY_ID = "grader-eval-1438-1"`, where the live file now says `-2`.
- **Check 3 (Classification)**: PASS — no code loads it and `analysis-plan.md:20` says the folder is kept as a record, so a person's decision is the right call.
- **Check 4 (Evidence)**: PASS — specific and reproducible.
- **Overall**: CONFIRMED

### Finding 7: `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `raw-records` has one hit, `tests/review/grader_eval/comparison.md:19`.
- **Check 2 (Content)**: PASS — it lists `scores.json` with its sha256 and says it sits "in the `issue-1438` worktree", not in git.
- **Check 3 (Classification)**: PASS — a pointer to an uncommitted file in a worktree that may be gone needs a person.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 8: `tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `freeze.py:103` builds `base / "studies" / study_id`, `freeze.py:195` opens `freeze.json` there, and `arms.py:23` sets the study id to `grader-eval-1438-2`.
- **Check 2 (Content)**: PASS — schema `grader-eval-freeze/1`, study id `grader-eval-1438-2`.
- **Check 3 (Classification)**: PASS — loaded by folder convention of the current study.
- **Check 4 (Evidence)**: PASS — both cited lines are exact.
- **Overall**: CONFIRMED

### Finding 9: `tests/review/grader_eval/comparison.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `docs/reference/review-panel-live7.md:124` links to it.
- **Check 2 (Content)**: PASS — its title names study `grader-eval-1438-2`.
- **Check 3 (Classification)**: PASS — a live reference doc links to it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 10: `tests/pr_submit/fixtures/finding-medium.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/pr_submit/test_severity_router.py:73` names it in a test parameter list.
- **Check 2 (Content)**: PASS — one finding with `severity_hint: medium`.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 11: `tests/run_ledger/fixtures/run_create_stdout.json`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `run_create_stdout` in src, tests, docs, scripts, plugins, .github gives 0 hits, and no test in `tests/run_ledger` globs the fixtures folder.
- **Check 2 (Content)**: PASS — a `run-create` reply dated 2026-11-26 whose run id `run_e97be8837462` also appears inside `posttooluse_run_create.json:13`.
- **Check 3 (Classification)**: PASS — unloaded, but a plausible source record of the loaded fixture, so REVIEW rather than DELETE is right.
- **Check 4 (Evidence)**: PASS — pattern, scope and count are given.
- **Overall**: CONFIRMED

### Finding 12: `tests/skills/fixtures/api_error_halt/PROVENANCE.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_api_error_detection_run.py:24` sets the folder, and no code opens this file by name, as the finding says.
- **Check 2 (Content)**: PASS — it describes the origin of five capture files (three `.pty`, two `.jsonl`).
- **Check 3 (Classification)**: PASS — a companion note for fixtures that are in use.
- **Check 4 (Evidence)**: PASS — the finding states truthfully that the reference is to the folder.
- **Overall**: CONFIRMED

### Finding 13: `tests/swarm/fixtures/bare_review_v1/basic_findings.raw.txt`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/swarm/test_bare_review_parity.py:163` loads it.
- **Check 2 (Content)**: PASS — sample reviewer output with a findings table.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 14: `tests/skills/iteration_clickup/fixtures/config/team-example.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/iteration_clickup/test_config.py:10` names it (also `kit.py:40`, `test_items.py:33`).
- **Check 2 (Content)**: PASS — a sample config with schema `iteration-clickup/1`.
- **Check 3 (Classification)**: PASS — live tests load it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 15: `tests/skills/fixtures/api_error_halt/halt-before.pty`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_api_error_detection_run.py:27` reads its bytes.
- **Check 2 (Content)**: PASS — I did not open the binary file, but `PROVENANCE.md` beside it describes it as raw terminal bytes of the API error screen.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 16: `tests/sweep/fixtures/captured-tab-map-4.json`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `captured-tab-map` in the live tree hits only `tests/sweep/fixtures/SOURCES.md` (line 40 for this file), and no `.py` or `.sh` file builds the name.
- **Check 2 (Content)**: PASS — a wrapped 3-line tab-map capture, as described.
- **Check 3 (Classification)**: PASS — no loader, documented as a capture, so REVIEW is right.
- **Check 4 (Evidence)**: PASS — pattern and hit are given.
- **Overall**: CONFIRMED

### Finding 17: `tests/sweep/fixtures/captured-worktree-list.json`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `captured-worktree-list` hits only `SOURCES.md:12` and `:33`.
- **Check 2 (Content)**: PASS — a sanitized `worktree list` reply envelope.
- **Check 3 (Classification)**: PASS — no test reads it.
- **Check 4 (Evidence)**: PASS — pattern and both lines are exact.
- **Overall**: CONFIRMED

### Finding 18: `tests/sweep/fixtures/captured-worktree-ps.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/sweep/test_probes_allowlist.py:409` and `tests/lifecycle/conftest.py:568` both name it.
- **Check 2 (Content)**: PASS — a captured worktree process list envelope.
- **Check 3 (Classification)**: PASS — two live loaders.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 19: `tests/swarm/fixtures/verdict_only_v1/canonical_yes.raw.txt`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/swarm/test_recipe_verdict_only.py:136` reads it.
- **Check 2 (Content)**: PASS — a 4-line sample whose verdict is "yes".
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 20: `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-02-m.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/swarm/test_bare_review_parity.py:297` globs `bare-review-*.md` in each scenario folder, and `salvage-promoted` is a listed scenario (:216).
- **Check 2 (Content)**: PASS — a frozen reference body with the `<<TARGET>>` placeholder.
- **Check 3 (Classification)**: PASS — loaded by folder glob.
- **Check 4 (Evidence)**: PASS — exact line, loader named as a glob.
- **Overall**: CONFIRMED

### Finding 21: `tests/troubleshoot/e2e-backtest-scenarios.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `e2e-backtest-scenarios` gives 0 hits outside `.dev/` and the audit folder.
- **Check 2 (Content)**: PASS — lines 4-8 say the replay suite is deferred to milestone M5, while `tests/troubleshoot/backtest/test_backtest_e1.py` to `_e5.py` and `test_waiver_regreen.py` exist.
- **Check 3 (Classification)**: PASS — a stale doc with no reference; REVIEW is the cautious choice.
- **Check 4 (Evidence)**: PASS — pattern, scope and count are given.
- **Overall**: CONFIRMED

### Finding 22: `tests/troubleshoot/fixtures/assertions/A6/nonio/neg.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/troubleshoot/test_validator_assertions.py:19` globs `assertions/A*/*/*.md`.
- **Check 2 (Content)**: PASS — `polarity: neg`, `expected_flags: []`.
- **Check 3 (Classification)**: PASS — loaded by glob.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 23: `tests/troubleshoot/fixtures/assertions/A7/io/pos.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `test_validator_assertions.py:41` and covered by the glob at :19.
- **Check 2 (Content)**: PASS — `expected_flags: [run_site_unresolved]`.
- **Check 3 (Classification)**: PASS — loaded by name and by glob.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 24: `tests/troubleshoot/fixtures/assertions/A4/nonio/neg.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — glob at `test_validator_assertions.py:19`.
- **Check 2 (Content)**: PASS — `polarity: neg`, `expected_flags: []`.
- **Check 3 (Classification)**: PASS — loaded by glob.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 25: `tests/troubleshoot/backtest/fixtures/catch_rate/valid_minimal.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/troubleshoot/backtest/test_catch_rate_schema.py:333` loads it.
- **Check 2 (Content)**: PASS — a minimal report with zero escapes.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 26: `tests/troubleshoot/fixtures/assertions/C8/io/pos.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `test_calibrator_assertions.py:60` and covered by the glob at :17.
- **Check 2 (Content)**: PASS — `expected_flags: ["behaviour-cite: missing"]`.
- **Check 3 (Classification)**: PASS — loaded by name and by glob.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 27: `tests/troubleshoot/fixtures/assertions/C5/nonio/neg.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — glob `assertions/C*/*/*.md` at `test_calibrator_assertions.py:17`.
- **Check 2 (Content)**: PASS — `domain: nonio`, `polarity: neg`, `expected_flags: []`.
- **Check 3 (Classification)**: PASS — loaded by glob.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 28: `tests/troubleshoot/fixtures/assertions/A9/io/pos.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — glob at `test_validator_assertions.py:19`.
- **Check 2 (Content)**: PASS — `expected_flags: [probe_suspect]`.
- **Check 3 (Classification)**: PASS — loaded by glob.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 29: `tests/troubleshoot/fixtures/assertions/C8/io/pos-empty-status.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — glob at `test_calibrator_assertions.py:17`.
- **Check 2 (Content)**: PASS — `expected_flags: ["behaviour-cite: missing"]`; I did not read the body to confirm the "empty status" row.
- **Check 3 (Classification)**: PASS — loaded by glob.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 30: `tests/troubleshoot/fixtures/assertions/C1/io/neg.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — glob at `test_calibrator_assertions.py:17`.
- **Check 2 (Content)**: PASS — `domain: io`, `polarity: neg`, `expected_flags: []`.
- **Check 3 (Classification)**: PASS — loaded by glob.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 31: `docs/Templates/__init__.py`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — `docs/Templates|docs\.Templates|Templates/__init__` gives 0 hits in every non-hidden path outside `.dev/`.
- **Check 2 (Content)**: PASS — the file is empty, it is the only file in its folder, and `docs/__init__.py` does not exist.
- **Check 3 (Classification)**: PASS — nothing can import it, and the build includes only `src/**` and `plugins/**` (`pyproject.toml:73-92`).
- **Check 4 (Evidence)**: PASS — pattern, scope, count and the build-glob check are present.
- **Check 5a (wiring guard)**: PASS — no inbound import, registry entry or consumer exists.
- **Overall**: CONFIRMED

### Finding 32: `plugins/superclaude/hooks/__init__.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — no Python file in src, tests, scripts or plugins imports `plugins.superclaude.hooks`; hits are file paths to `hooks/scripts/*.sh` and `hooks.json` only.
- **Check 2 (Content)**: PASS — empty file beside `hooks.json`, and `src/superclaude/hooks/__init__.py` exists.
- **Check 3 (Classification)**: PASS — unused marker that still ships through the `plugins/**` build glob (`pyproject.toml:77`), so REVIEW is right.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 33: `plugins/superclaude/core/__init__.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — no importer found; hits name `core/*.md` files or the folder only.
- **Check 2 (Content)**: PASS — empty file, and `src/superclaude/core/__init__.py` exists.
- **Check 3 (Classification)**: PASS — same reasoning as finding 32.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 34: `tests/worktree_cleanup/fixtures/orca_terminal_list.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/worktree_cleanup/test_facts.py:56` loads it (also :162 and `test_git_facts.py:29`).
- **Check 2 (Content)**: PASS — a hand-written `orca terminal list` reply, which the folder's `README.md` confirms is made up.
- **Check 3 (Classification)**: PASS — live tests load it.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 35: `tests/troubleshoot/fixtures/procedures/tasklist/source-only-read.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/troubleshoot/test_hardstop_verdicts.py:21` names `source-only-read`, the folder is set at :12 and the file is read at :27.
- **Check 2 (Content)**: PASS — a 5-line tasklist with `capability-verdict: blocked` and a source-only read log.
- **Check 3 (Classification)**: PASS — a live test loads it.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 36: `src/superclaude/__version__.py`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — `__version__\.py|\.__version__ import|from \.__version__` gives 0 hits in non-hidden paths outside `.dev/`.
- **Check 2 (Content)**: PASS — the file holds only `__version__ = "0.4.0"`, while `src/superclaude/__init__.py:8` says `6.5.0` and `pyproject.toml:7` is a fixed `6.5.0`.
- **Check 3 (Classification)**: PASS — every `from superclaude import __version__` and `from . import __version__` (for example `pytest_plugin.py:201`) gets the value set in `__init__.py`, never this file.
- **Check 4 (Evidence)**: PASS — pattern, scope, count and successor are present.
- **Check 5a (wiring guard)**: PASS — no importer of the module, no registry entry, and `scripts/release_prep_write.py:104` updates `__init__.py`, not this file.
- **Overall**: CONFIRMED

### Finding 37: `scripts/worktree_cleanup.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — optional callable parameters sit at exactly lines 1809, 4372, 4900 and 4902.
- **Check 2 (Content)**: PASS — the script is run by `src/superclaude/commands/worktrees.md:49` (and :56) and tested at `tests/commands/test_worktrees_command.py:14`.
- **Check 3 (Classification)**: PASS — the file is live, and the REVIEW is only the wiring flag.
- **Check 4 (Evidence)**: PASS — all cited lines are exact.
- **Check 5b (wiring path)**: NOTE — the finding gives the declaration lines but no registration or invocation link; it defers them openly, so I count this as a note, not a discrepancy.
- **Overall**: CONFIRMED

### Finding 38: `scripts/analyze_workflow_metrics.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — outside its own usage text the name appears only in `docs/memory/*` notes and `docs/reference/complexity-consumer-inventory.md:268`, which records that no job runs it.
- **Check 2 (Content)**: PASS — it reads `docs/memory/workflow_metrics.jsonl` (line 332) with a default period of one week (line 323).
- **Check 3 (Classification)**: PASS — hand-run script with no caller; REVIEW is right.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 39: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `vcs.py:133` in the same folder has `from vcs_submodules import collect_submodules`.
- **Check 2 (Content)**: PASS — the docstring says "Submodule fact rows of the read-only `vcs` helper".
- **Check 3 (Classification)**: PASS — imported by a live script.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 40: `src/superclaude/cli/asks/decision_shadow.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/asks/decide_commands.py:32` imports it and uses it at ten later lines.
- **Check 2 (Content)**: PASS — the docstring describes the side-by-side trial of Decide.
- **Check 3 (Classification)**: PASS — imported by production code.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 41: `src/superclaude/cli/audit/resume.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `ResumeController` and `audit.resume` appear in `src/` only in the file itself; importers are `tests/audit/test_resume.py:13` and `tests/audit/test_ac_validation.py:129`.
- **Check 2 (Content)**: PASS — the docstring says "Resume semantics for interrupted audit runs".
- **Check 3 (Classification)**: PASS — tests only, so REVIEW is right.
- **Check 4 (Evidence)**: PASS — exact line (one extra test importer is not listed, which changes nothing).
- **Overall**: CONFIRMED

### Finding 42: `src/superclaude/cli/audit/validation_output.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — importers are `artifact_emitter.py:16` and `tests/audit/test_validation_output.py:4` only.
- **Check 2 (Content)**: PASS — the docstring says it uses "consistency rate" wording.
- **Check 3 (Classification)**: PASS — its one production importer, `artifact_emitter.py`, is itself imported only by a test, so REVIEW is right.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 43: `src/superclaude/cli/asks/module.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `engine/registry.py:15` lists `"superclaude.cli.asks.module:SPEC"` and `registry.py:30` imports it with `importlib`.
- **Check 2 (Content)**: PASS — the docstring says "The ask relay as an engine module".
- **Check 3 (Classification)**: PASS — the registry entry resolves to a real module (Check 5c holds by reading; I could not run an import).
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 44: `src/superclaude/cli/asks/policy.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `coord_watch/policy.py:19` imports `checked_runner` from it (also `coord_standing/owned.py:20`).
- **Check 2 (Content)**: PASS — the docstring says "The ask policies and the checked runners built from them".
- **Check 3 (Classification)**: PASS — imported by production code.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 45: `src/superclaude/cli/audit/credential_scanner.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_closeout_protocol.py:32` imports its patterns, and `sc-closeout-protocol/scripts/settle.sh:195` names it in a comment.
- **Check 2 (Content)**: PASS — the docstring describes secret scanning with redaction.
- **Check 3 (Classification)**: PASS — a test pins the live closeout script to its patterns, though no production Python imports it (see Recommendations).
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Overall**: CONFIRMED

### Finding 46: `src/superclaude/cli/eval/capabilities.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — `mcp_probe: Optional[Callable[[str], ProbeResult]] = None` is at line 281 and `eval/__init__.py:3` imports the module.
- **Check 2 (Content)**: PASS — it holds the capability classes of the eval harness.
- **Check 3 (Classification)**: PASS — the file is live, and the REVIEW is only the wiring flag.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Check 5b (wiring path)**: NOTE — I traced it: declared at 281, stored at 290, called at 343-344, and line 338 says tests inject it; the finding itself gives no chain.
- **Overall**: CONFIRMED

### Finding 47: `src/superclaude/cli/engine/discover.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — `runner: Callable[[list[str]], tuple[int, str]] | None = None` is at line 99 and `engine/workspace.py:32` imports the module.
- **Check 2 (Content)**: PASS — the docstring says it finds the ready checkouts under a workspace.
- **Check 3 (Classification)**: PASS — the file is live, and the REVIEW is only the wiring flag.
- **Check 4 (Evidence)**: PASS — both lines are exact.
- **Check 5b (wiring path)**: NOTE — `discover()` gets a runner at `workspace.py:268` and `cli.py:234`, but I did not trace which caller feeds the line-99 function; the finding gives no chain.
- **Overall**: CONFIRMED

### Finding 48: `src/superclaude/cli/estimate/record_time.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `estimate/cli.py:19` imports it and uses it at :195 and :205.
- **Check 2 (Content)**: PASS — the docstring describes `superclaude estimate record-time` and its private record.
- **Check 3 (Classification)**: PASS — imported by a live command.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 49: `src/superclaude/cli/coord_watch/observation.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `coord_watch/module.py:49` imports `observe` and three other names from it.
- **Check 2 (Content)**: PASS — the docstring says `observe` validates the sweep data.
- **Check 3 (Classification)**: PASS — imported by a registered engine module.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 50: `src/superclaude/cli/coord_standing/__init__.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/main.py:608` imports `coordinator_standing_group` from the package.
- **Check 2 (Content)**: PASS — a 5-line package entry that re-exports that command group.
- **Check 3 (Classification)**: PASS — wired into the main command line.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 50
- **Confirmed accurate**: 50 (100%)
- **Discrepancies found**: 0 (0%)
- **Discrepancy breakdown**: none (FALSE NEGATIVE 0, FALSE POSITIVE 0, LAZY 0, MISCLASSIFICATION 0, INCOMPLETE 0, wiring types 0)
- **Critical fails**: 0 (both DELETE findings, 31 and 36, have no inbound reference)

## Validation Status: PASS

## Recommendations
- **Wiring findings 37, 46 and 47** name the declaration line but leave the registration and invocation links for later. That is honest, but a later pass has to fill the chain before these can leave REVIEW.
- **Tests-only modules are treated two ways.** `audit/resume.py` and `audit/validation_output.py` are REVIEW, while `audit/credential_scanner.py` is KEEP because a test pins the closeout script to it. Both are defensible; a later pass should apply one rule.
- **What I did not check:** I ran no code, so the import of `superclaude.cli.asks.module` is confirmed by reading only. I did not open the binary `halt-before.pty`. I did not search `.dev/` (history, by the audit's own rules). For most fixtures I read the header lines, not the whole body.
- **Repo rules:** no violation seen in the sampled findings.
