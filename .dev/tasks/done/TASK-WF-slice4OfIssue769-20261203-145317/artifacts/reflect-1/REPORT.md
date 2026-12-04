# Reflect pre-execution review (advisory): TASK-WF-slice4OfIssue769-20261203-145317

Mode: pre (UC-1). Tier reached: 1 (single-agent, grounded, run by the orchestrator itself). Status: partial.

## Why partial

- Same cause as slices 1 to 3: the inline source has no requirement IDs, so the parse-density guard (`coverage_degraded: parsed-sparse`) calls for Tier 2. Tier 2 (heterogeneous reviewers, adversarial merge) was NOT run; no reviewer agents, no blind calibration, no evidence-validator agent. `evidence_validator_ran: false`.

## Coverage map (inferred rows from ./source.md)

- INF-001 two keys added only when absent, existing value never changed: Tasks 1 and 2. INF-002 reuse the existing merge, no second routine, one backup and one write per changing run, idempotent second run: Constraints, Task 1 (data-only diff, install code unchanged) and Task 2 (backup count and no-op tests). INF-003 test list (missing or empty file, kept values, preserved keys, malformed refused, no-op, backup once, temp HOME, one test fails on base): Task 2 (malformed case covered by the existing test, named). INF-004 one docs sentence naming both keys: Task 3. INF-005 live real-file check in a disposable interactive Sonnet session, evidence under artifacts, plain NOT RUN when impossible: Task 4. INF-006 out of scope list (hooks, agents, project CLAUDE.md, hooks.json, template, no switch): Constraints. INF-007 gates: Task 3.

## Grounded checks (read-only, on branch ironbelly/issue-769-ins4 at origin/integration 27e91dc2d)

- `apply_settings_defaults` (`src/superclaude/cli/install_user_setup.py:230`) already is the additive merge: a top-level key is added only when `key not in settings`, one `settings.json.bak.<time>` backup and one atomic write per changing run, nothing written when no key was added, a malformed or non-object file refused. Its data is `src/superclaude/cli/user_settings_defaults.json` (one tracked copy, no plugins/ mirror).
- Run on a temporary home with the unchanged code: a `{}` file gets exactly one backup; a second call returns `(True, "✅ Settings defaults: already present")`; a user `verbose: false` and `model: sonnet` are kept; a missing file gets no backup. These are the behaviours Task 2 pins.
- No test counts or pins the full key set of the defaults file, so adding two keys breaks no existing test; `install_plugins` reads only `enabledPlugins` and `ironclaudeMarketplace`.
- The doc paragraph "Conversation retention" (`docs/getting-started/installation.md:360` to 372) already documents a settings key the installer writes, so the new sentence sits beside it.
- Environment: `tmux` and `claude` 2.1.335 are installed; the gateway auth comes from `ANTHROPIC_AUTH_TOKEN` and `ANTHROPIC_BASE_URL` in the environment, so a disposable home can authenticate without a credentials file. `pytest-xdist` is not installed in this venv.

## Findings

No Blocking finding.

1. Medium: Task 4's interactive session in a fresh home may stop at a first-run dialog or fail to reach the model. The task already seeds the first-run files and has a plain `LIVE CHECK: NOT RUN (<reason>)` outcome, so a failure is reported and never claimed as a pass; the PR body must repeat that outcome.
2. Note: the source names `install_hooks.py`, `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py`; the code puts the plain-key merge in `install_user_setup.py` and its tests in `tests/cli/test_install_user_setup.py`. The plan states this deviation in its Constraints and in `artifacts/codegraph-grounding.md`.

finding_counts: blocking 0, label_high 0, medium 1, note 1.
