```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.86
citations_total: 45
citations_revalidated: 45
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
verdict: FAIL
```

# Reflect pre-execution review: remediation plan for issue 564

## In plain words

Background: This is a pre-execution review of the plan to make `superclaude reflect run` exit with code 2 (blocked) instead of 1 when the proxy credentials are missing. Two reviewers read the plan against its spec and the real code, a debate merged their cards, and every citation below was re-read.
What each answer does: No answer needed from a person. The verdict is FAIL because of one blocking finding; the plan is repaired in the next remediation pass (F1 first, then the three Medium findings).
Risks: Left unrepaired, the planned end-to-end test would exit 2 for the wrong reason on any machine without the `claude` program (including the CI test job), so it could not tell fixed code from unfixed code.

## Summary

The plan covers every requirement in the spec and its Task 1 change points at real code, but one finding blocks it. Task 3's end-to-end test (and Task 1's first manual check) supplies no stand-in for the `claude` binary, so the preflight check stops the run first with reason claude-binary-missing and the planned runner-error assertion cannot hold; the CI `test` job never installs `claude`, and without the fix the old and the repaired code both exit 2, so `exit_code == 2` cannot tell them apart. Three Medium findings remain: no step shows the new tests fail on the unfixed code, the lint check skips the `ruff format --check` that CI runs, and a leaked wrapper marker in the environment makes every new `run` test exit 0. Five Notes cover a wrong slot spelling and per-case assertion strings, acceptance clauses that cannot fail, the `result.output` wording, a mypy check that exists but is unwired, and a missing real-route test for the pool-size error.

Finding counts: blocking 1, medium 3, note 5, label_high 0. Tier 2 (legacy rotation, 2 reviewers: analyzer on the haiku class, qa on the opus class; panel engine fell back per rule D4). Debate convergence 0.9167 (11 of 12 points; C-008 unresolved). Selected base: reviewer-2-card.

## Inferred requirements (Pass 2)

The coverage matcher labelled 4 requirements as unmapped; the reviewers read them and agreed with the Tier 1 card: source.md:19 (INF-005) is covered in text by Task 3 but defective (F1); source.md:21 (INF-007) is covered by plan lines 37 and 54; source.md:25 (INF-011) is covered by the Constraint at plan line 22; source.md:26 (INF-012) is partial (F8).

## Findings

### F1 (Blocking (decision))

**Claim.** Task 3's end-to-end test supplies no stand-in for the `claude` binary, and Task 1's first manual acceptance bullet has the same hidden need. (a) Code path: ReflectRunner.run calls preflight() before the audit; preflight returns "claude-binary-missing" when shutil.which("claude") is None (runner.py:386-387), and run() then writes a blocked sidecar and returns (runner.py:667-686) before run_tier2_ensemble, and so TransportEnvError, is reached. The Task 3 test uses only the `patch_git` fixture (plan:63) and asserts reason == "runner-error" (plan:66), which cannot hold on a machine without `claude`. (b) CI evidence: the CI `test` job (test.yml:11-47) installs the project and pytest-xdist and runs plain pytest; it does not install the Claude CLI. Only the separate doctor-check job does (lines 174-177). On CI the test therefore exits 2 with reason "claude-binary-missing". (c) Task 1's first acceptance bullet (plan:34) is a manual run of `superclaude reflect run` and has the same need: without `claude` on PATH it prints "reflect: blocked (claude-binary-missing)", not "(runner-error)". The test guides put a stub `claude` on PATH for the same reason (D09-reflect.md:667). (d) Orchestrator evidence (not a reviewer finding; recorded in invariant-probe.md under INV-002): the orchestrator's probe script artifacts/probe_noclaude.py ran on the UNFIXED tree and printed, for the test route without the stub, exit_code=2 with reason claude-binary-missing, and, with `patch_runner_env` applied, exit_code=1 with TransportEnvError and reason runner-error. The fixture `patch_runner_env` already exists in conftest.py (it stubs shutil.which and _child_env). `ClaudeProcess` must stay unpatched: the ensemble route is taken only while `ClaudeProcess is _ProductionClaudeProcess` (runner.py:538). Both reviewer cards reached this finding independently (Variant 1 F1, Variant 2 F1).

**What changes if it is fixed.** Fixing the text changes Task 3's fixture list and an acceptance check. As written, "uv run pytest tests/cli/reflect -q passes" fails on CI, and so does "the test fails on the pre-change code (exit code 1 with TransportEnvError)": on CI the old code exits 2 with claude-binary-missing. Without the fix, both the original and the repaired code return exit 2 for the earlier, unrelated prerequisite failure, so the planned before-and-after distinction does not exist: `exit_code == 2` passes for the wrong reason, and only `reason == "runner-error"` and `error_detail` tell fixed code from unfixed code, and those are the assertions that fail. This is a "broken plan check" under the review rule: the plan's own fixture choice makes its own acceptance check fail.

**Fix.** In Task 3, add the existing `patch_runner_env` fixture (conftest.py:83-95) to both the end-to-end test and the marker variant, alongside `patch_git`. Keep the real runner method and `ClaudeProcess` unpatched, so the production environment check stays reachable. In Task 1's first acceptance bullet, say the manual run needs `claude` (or a stub `claude` on PATH, as the test guides do at D09-reflect.md:667). Add an acceptance line that the new tests, and `uv run pytest tests/cli/reflect -q`, pass on a machine with no `claude` on PATH, as on the CI `test` job. Keep the assertions about runner-error, the missing variable names, and failure on the original code.

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:34`: With the T2 proxy variables unset, `superclaude reflect run <tasklist> --output <dir>` exits with code 2 (the value of `Verdict.BLOCKED.exit_code`), prints a first stderr line that starts with `reflec
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:63`: and with the existing `patch_git` fixture (so `resolve_config` succeeds), invoke `reflect_group` with `["run", str(temp_tasklist), "--output", str(out_dir)]` at the default depth and transport.
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:66`: The environment-driven test asserts `result.exit_code == 2`, a sidecar with `verdict == "blocked"` and `reason == "runner-error"`, and that `error_detail` names `T2ProxyUrl` and `T2ProxyKey`; it needs
- `src/superclaude/cli/reflect/runner.py:386-387`: if shutil.which("claude") is None: return "claude-binary-missing"
- `src/superclaude/cli/reflect/runner.py:667-668`: # Preflight blocker -> blocked verdict + sidecar. if blocker is not None:
- `src/superclaude/cli/reflect/runner.py:684-686`: write_status="not-attempted", ) return result
- `src/superclaude/cli/reflect/runner.py:538`: if expected_tier == 2 and ClaudeProcess is _ProductionClaudeProcess:
- `.github/workflows/test.yml:25-29`: - name: Install dependencies # pytest-xdist is installed here, not in the `dev` extra, so uv.lock and # scripts/dependency_baseline.txt (the `make verify-deps` allow-list) stay unchanged. run: | uv pi
- `.github/workflows/test.yml:46-47`: run: | pytest -v --tb=short --color=yes -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py
- `.github/workflows/test.yml:174-176`: - name: Install Claude CLI run: | npm install -g @anthropic-ai/claude-code@2.1.286
- `tests/cli/reflect/conftest.py:94-95`: monkeypatch.setattr(runner_mod, "_child_env", lambda: {}) monkeypatch.setattr(runner_mod.shutil, "which", lambda name: "/usr/bin/claude")
- `docs/testing/v6.4.0/user/D09-reflect.md:667`: env -u T2ProxyUrl -u T2ProxyKey -u T2Model01 -u T2Model02 -u T2Model03 -u T2Model04 -u T2Model05 -u T2Model06 -u T2Model07 -u T2Model08 -u T2Model09 PATH="/tmp/d09/stub:$PATH" superclaude reflect run 

### F2 (Medium)

**Claim.** Task 3 claims "the test fails on the pre-change code", but no step ever runs the new tests against the pre-change code. Tasks 2 and 3 both depend on Task 1, so by the time the tests are written, commands.py has already been changed. The same gap affects Task 2's discriminating assertions (exit_code == 2, result.exception is not the raised class). If this is not done, a test that passes for the wrong reason (as in F1, on a machine without `claude`) is never caught.

**What changes if it is fixed.** A stated acceptance claim has no way to be carried out. Nothing else in the plan depends on it, but it is the only guard against tests that cannot tell fixed code from unfixed code.

**Fix.** Add a step that runs the new Task 2 and Task 3 tests before the commands.py change lands (or move the test tasks ahead of Task 1). Record that they fail with exit 1 and TransportEnvError / ModelPoolTooSmallError in result.exception, then pass after Task 1.

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:68`: - Missing configuration is still rejected: in both tests the exit code is never 0, and the test fails on the pre-change code (exit code 1 with `TransportEnvError` in `result.exception`).
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:60-61`: Covers: REQ-564001 Depends on: Task 1

### F3 (Medium)

**Claim.** The plan's lint check is only `make lint`, which runs ruff check (plus the lint-architecture step it depends on). The CI lint job also runs `ruff format --check src/ tests/`. New test code that is not formatted would pass every check in the plan and still fail CI. The ruff pin comment in pyproject.toml (lines 50-54) shows this check has gone red in CI before, when an unpinned ruff reformatted the committed tree.

**What changes if it is fixed.** The pull request could fail CI's formatting step even though the plan's acceptance checks all pass. No named decision depends on this.

**Fix.** Add `uv run ruff format --check src/superclaude/cli/reflect/commands.py tests/cli/reflect/test_cli_smoke.py` to the acceptance of Task 3 (or Task 2).

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:69`: - `uv run pytest tests/cli/reflect -q` passes, including `tests/cli/reflect/test_docs_cli_parity.py`, and `make lint` passes with no new findings in the edited Python files.
- `.github/workflows/test.yml:104-106`: - name: Check ruff formatting run: | ruff format --check src/ tests/
- `Makefile:48-50`: lint: lint-architecture @echo "Running linter..." uv run ruff check .
- `pyproject.toml:50-54`: # Pinned exactly: `ruff format` output is version-sensitive, so an # unpinned floor let CI install newer ruffs whose reformatting drifted # `ruff format --check` red against the committed tree. Pin so

### F4 (Medium)

**Claim.** The `reflect` group callback exits 0 with "reflect-wrapper recursion breaker: nested gate suppressed" whenever the environment variable SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE equals "1" (commands.py:75-79). Reflect itself exports that marker into its own audit child (runner.py:558) and fix child (runner.py:600). If the test suite runs inside such a child, every new test that invokes `["run", ...]` (Task 2 and both Task 3 tests) exits 0 before `run` or the ensemble is reached, so it fails for a reason unrelated to the change. No fixture in the reflect tests clears the marker (tests/cli/reflect/conftest.py has no autouse fixture for it); test_marker_suppression.py sets it explicitly. Neither reviewer card nor the debate mentioned it; the plan's "patch_runner_env makes the tests reach the missing-credentials path" assumption (F1 fix) holds only when the marker is unset.

**What changes if it is fixed.** In a reflect child the new tests fail (exit 0 instead of 2), and the plan's own check "the exit code is never 0" (plan:68) cannot hold. The failure would point at the fix instead of at the leaked environment. Outside a reflect child nothing changes.

**Fix.** In every new test that invokes `run` (Task 2 and Task 3), add `monkeypatch.delenv("SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE", raising=False)`, or add an acceptance line that the suite is run with that marker unset.

**Citations.**
- `src/superclaude/cli/reflect/commands.py:75-79`: if os.environ.get(_WRAPPER_MARKER_ENV, "").strip() == "1": click.echo( "reflect-wrapper recursion breaker: nested gate suppressed", err=True ) sys.exit(0)
- `src/superclaude/cli/reflect/runner.py:558`: env_vars={_WRAPPER_MARKER: "1"},
- `src/superclaude/cli/reflect/runner.py:600`: env_vars={_WRAPPER_MARKER: "1"},

### F5 (Note)

**Claim.** Task 2's inputs and assertions are loose in two places. First, the fake TransportEnvError uses the slot name "T2Model1..9", but the real code produces "T2Model01..9" (prefix "T2Model0" + "1..9"). Second, the sidecar assertion "error_detail that contains the variable names" is written for both test cases. The ModelPoolTooSmallError message names only "T2Model0N" and the pool counts, so a test that looks for T2ProxyUrl in that case would fail.

**What changes if it is fixed.** Wording only. An implementer may write a wrong assertion and then have to adjust it. No acceptance outcome changes.

**Fix.** Use "T2Model01..9" in the fake error. For each case, say which strings to assert: T2ProxyUrl/T2ProxyKey for TransportEnvError, and "T2Model0N" plus the counts 1 and 3 for ModelPoolTooSmallError.

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:48`: `TransportEnvError(("T2ProxyUrl", "T2ProxyKey", "T2Model1..9"))`
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:52`: - The same test asserts that `out_dir / "wrapper-result.yaml"` loads with YAML to `verdict == "blocked"`, `reason == "runner-error"` and a non-empty `error_detail` that contains the variable names, an
- `src/superclaude/cli/swarm/transports/openai_compat.py:224-225`: if not models: missing.append(f"{model_prefix}1..{max_slots}")
- `src/superclaude/cli/swarm/config.py:58`: T2_MODEL_ENV_PREFIX = "T2Model0"
- `src/superclaude/cli/swarm/commands.py:634-636`: f"T2 model pool has {pool_size} model(s) but the job requests " f"{workers_requested} worker(s); each worker binds a distinct " f"T2Model0N slot. Set at least {workers_requested} T2Model0N "

### F6 (Note)

**Claim.** Several acceptance clauses cannot actually fail. (a) In Task 1, ".reflect-exitcode is not written under --dry-run or --print-command" can never be violated, because run() returns at the dry-run gate before the ensemble, so TransportEnvError cannot occur in that mode. (b) Task 1's "byte-for-byte as before the change" names no before-copy to compare against. (c) Tasks 4 and 5 use `git diff --stat` to show where additions landed, but --stat shows only counts per file, not positions. (d) (INV-004) The Task 3 marker variant (`T2ProxyKey` set to the marker, URL and models unset) asserts only that the marker string is absent from the output (plan:67). That is true by construction today: the key is read into a local variable (openai_compat.py:211) and never put into a message. If the variant also asserts that error_detail names T2ProxyKey, that passes only because the message always ends with the boilerplate "Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot" (openai_compat.py:161-165), whatever was missing. With the key set, the real `missing` list is (T2ProxyUrl, T2Model01..9) (openai_compat.py:219-225).

**What changes if it is fixed.** Wording of checks only. No outcome changes today; clause (d) would not catch a regression that starts to echo a key value into a different part of the message than the one checked.

**Fix.** Keep the dry-run condition in the code text but drop it from acceptance (or label it as checked by reading the code). Make the Task 2 sidecar field assertions the real "unchanged" check. Use `git diff` (not --stat) for the location checks in Tasks 4 and 5. In the Task 3 marker variant, assert the exact text `missing: T2ProxyUrl, T2Model01..9` in error_detail (in addition to the marker being absent), so the variant separates the key-set case from the all-missing case.

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:36`: - `<dir>/.reflect-exitcode` contains `2` after such a run, and is not written under `--dry-run` or `--print-command`.
- `src/superclaude/cli/reflect/runner.py:649`: if config.print_command or config.dry_run:
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:82`: - `git diff --stat` for this file shows additions only near the Observed-as-coded bullet and Step 17; no other step or bullet changes.
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:67`: - The marker variant asserts that the string `not-a-real-key-marker` appears in none of the invoke output, `wrapper-result.yaml` or `.reflect-exitcode`.
- `src/superclaude/cli/swarm/transports/openai_compat.py:211`: api_key = (env_map.get(proxy_key_env) or "").strip()
- `src/superclaude/cli/swarm/transports/openai_compat.py:161-165`: super().__init__( f"T2 proxy env contract incomplete; missing: {names}. " f"Set {T2_PROXY_URL_ENV}, {T2_PROXY_KEY_ENV}, and at least " f"one {T2_MODEL_ENV_PREFIX}1..{T2_MODEL_MAX_SLOTS} slot." )
- `src/superclaude/cli/swarm/transports/openai_compat.py:219-225`: missing: list[str] = [] if not base_url: missing.append(proxy_url_env) if not api_key: missing.append(proxy_key_env) if not models: missing.append(f"{model_prefix}1..{max_slots}")

### F7 (Note)

**Claim.** Plan line 51 says the test asserts on "the first stderr/output line". In Click from 8.2 on, `result.output` is its own stream that mixes stdout and stderr in the order written, and `result.stderr` no longer raises; before 8.2, `result.stderr` could raise when stderr was not captured separately. The installed Click is 8.5.1 (uv.lock pins it) but pyproject allows `click>=8.0.0`, and CI installs from pyproject, so the pin does not necessarily govern CI. The "stderr/output" wording therefore works only if the implementer reads `result.output`. In the patched-runner tests nothing else prints before the new line.

**What changes if it is fixed.** Wording only.

**Fix.** Say "result.output" explicitly in Task 2's acceptance.

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/TASK-WF-remediationSourc-20261222-012522.md:51`: - For both parametrized exceptions the test asserts `result.exit_code == 2`, that `result.exception` is not an instance of the raised exception class, and that the first stderr/output line starts with
- `.venv/lib/python3.11/site-packages/click/testing.py:283-289`: def output(self) -> str: """The terminal output as unicode string, as the user would see it. .. versionchanged:: 8.2 No longer a proxy for ``self.stdout``. Now has its own independent stream that is m
- `.venv/lib/python3.11/site-packages/click/testing.py:302-306`: def stderr(self) -> str: """The standard error as unicode string. .. versionchanged:: 8.2 No longer raise an exception, always returns the `<stderr>` string.
- `uv.lock:108-109`: name = "click" version = "8.5.1"
- `pyproject.toml:36`: "click>=8.0.0",

### F8 (Note)

**Claim.** The spec asks for no new type errors (source.md:26). mypy is a dev dependency (pyproject.toml:55) with a `[tool.mypy]` section (pyproject.toml:221-229), but neither `make lint` (Makefile:48-50) nor `.github/workflows/test.yml` runs it (a search of the Makefile and of .github finds no mypy or pyright), and the plan has no step that does. `uv run mypy <edited files>` is runnable. Whether the repository is clean under mypy today is unknown, so the check has to compare output before and after the change.

**What changes if it is fixed.** The type half of the spec requirement has no check in the plan. Nothing breaks if it is left out, but "no new type errors" cannot be shown.

**Fix.** Add a before-and-after `uv run mypy <edited files>` check to the plan (run on the unfixed tree first, then after Task 1 and Task 3), or state that the type half is checked by reading.

**Citations.**
- `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012522/source.md:26`: - No new lint or type errors introduced.
- `pyproject.toml:55`: "mypy>=1.0",
- `pyproject.toml:221-229`: [tool.mypy] python_version = "3.10" warn_return_any = true warn_unused_configs = true disallow_untyped_defs = false # Allow for gradual typing check_untyped_defs = true no_implicit_optional = true war
- `Makefile:48-50`: lint: lint-architecture @echo "Running linter..." uv run ruff check .

### F9 (Note)

**Claim.** ModelPoolTooSmallError is exercised only in Task 2, with `ReflectRunner.run` patched; Task 3 drives only the all-missing and key-only environments, which can raise only TransportEnvError, so the second expected class is never pinned on the real route. A real-route case needs no network: set `T2ProxyUrl`, `T2ProxyKey` and `T2Model01` to marker strings; with 3 reviewers the pool (1 model) is smaller than the worker count and the factory raises ModelPoolTooSmallError(1, 3) before any transport is built (swarm/commands.py:759-760). A partial case (URL and key set, no models) gives only `missing: T2Model01..9` (openai_compat.py:224-225).

**What changes if it is fixed.** A change that stops the real route from mapping the pool-size error to exit 2 would pass every new test. Wording and scope only; no acceptance outcome changes.

**Fix.** Optionally add a Task 3 case that sets `T2ProxyUrl`, `T2ProxyKey` and `T2Model01` to marker strings and asserts exit 2 with `reason == "runner-error"` and the counts 1 and 3 in the output, or state that the pool-size error is covered only through the patched-runner test.

**Citations.**
- `src/superclaude/cli/swarm/commands.py:759-760`: if workers_requested is not None and len(pool) < workers_requested: raise ModelPoolTooSmallError(len(pool), workers_requested)
- `src/superclaude/cli/swarm/transports/openai_compat.py:224-225`: if not models: missing.append(f"{model_prefix}1..{max_slots}")

## Coverage gaps

- source.md:19 (end-to-end test with the variables removed): the plan delivers the text in Task 3, but as written the test is not runnable on CI (see F1), so the requirement is only partly delivered.
- source.md:24 (uv run pytest tests/cli/reflect -q passes): without a controlled `claude`-presence prerequisite in the new tests, the passing-suite requirement is not reliably delivered on machines without `claude`, such as the CI test job (see F1). (Variant 1's gap, merged.)
- source.md:26 (no new type errors): mypy is configured but wired into neither make lint nor CI, and the plan has no mypy step; partly delivered (see F8).
- source.md:18 (patched test asserts stderr 'contains no credential value'): Task 2's acceptance does not assert this; it is covered only by Task 3's marker variant (plan line 67). Minor.
- I checked the matcher's unmapped rows by reading them. INF-005 (source.md:19): covered by Task 3 in text, but defective (F1). INF-007 (source.md:21): covered by plan lines 37 and 54. INF-011 (source.md:25): covered by the Constraint at plan line 22. INF-012 (source.md:26): partial (F8). I agree with the Tier 1 card's handling of all four.

## Coverage notes

- N1: A third reflect test guide, docs/testing/master-51f0c9a1/user/D09-reflect.md, records the same exit-1 behaviour (line 51 and its Step 17). The spec's file list leaves it out, and the plan rightly keeps it unchanged. That guide is tied to a commit from before the fix, so its record stays historically true. Recorded so no one later reads it as a missed file; no fix needed in this plan. Unresolved point (debate C-008): the Variant 1 advocate would keep it as a Note.
  - `docs/testing/master-51f0c9a1/user/D09-reflect.md:51`: - With the default `--transport openai_compat` and no proxy credentials, the run ends in a Python traceback and exit 1, not exit 2; the sidecar still records `blocked` / `runner-error` (Step 17).

## Grounding gaps (reviewer-declared)

- I did not run any test or command (read-only reviewers). That the CI test job lacks `claude` comes from reading .github/workflows/test.yml lines 11-47 and 174-177; no CI log was checked, and it is not confirmed that the ubuntu-latest image ships no `claude` (F1 holds without that).
- Click CliRunner behaviour: the installed Click 8.5.1 source (testing.py:283-289, 302-306) was read, but Click versions 8.0 to 8.1 (allowed by `click>=8.0.0`) were not read, and the repo's `cli_runner` fixture was not checked for a stderr-mixing option. F7 states the pre-8.2 behaviour from the version notes in the 8.5.1 source.
- I did not read the troubleshoot REPORT.md, audit.log, repro_564.py or the impact report; the review relies on the source.md snapshot and the code.
- I did not check whether any logging writes to stderr before the new line on the real end-to-end path (this matters only for Task 1's manual 'first stderr line' bullet).
- I did not read config.resolve_config in full; that patch_git is enough for it is taken from the existing crash test's docstring and the conftest fixture.
- Variant 1's reading: this was a read-only plan review; no tests, lint checks or type checks were executed, and no implementation of the plan was available to verify.
- Variant 1's reading: the source requires no new type errors but the plan names no separate type-checking step; this is a verification limitation, not evidence that the proposed change introduces a type error (superseded in detail by F8).
- Variant 1's reading: whether Claude is installed in the current environment was not checked; the blocking finding follows from the verified early-return path when it is absent and does not depend on the current machine.
- The invariant probe findings (INV-001, INV-003, INV-004) were produced by a separate fault-finder agent, not by a reviewer; the orchestrator re-read commands.py:75-79 only. The merge executor re-read the other lines cited for F4, F6 and F9 while writing this card, but ran nothing. F9's claim that 3 reviewers is the default pool request was taken from the probe and not re-read.
- The orchestrator's probe artifacts/probe_noclaude.py (cited in F1(d)) ran on the unfixed tree only; it did not cover the tree after Task 1, the marker variant, a real-route ModelPoolTooSmallError, a machine where `claude` is present, or an ambient wrapper marker. Its output was not re-run for this merge.

## Recommendations

1. Repair F1 (Blocking): in Task 3 add the existing `patch_runner_env` fixture to both end-to-end tests; keep `ClaudeProcess` unpatched; say the manual run in Task 1 needs a `claude` stand-in; add an acceptance line that the suite passes with no `claude` on PATH.
2. Then, in the one Medium pass: F2 (run the new tests on the unfixed code first), F3 (add `ruff format --check` on the edited files), F4 (clear `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` in every new `run` test).
3. Notes F5 to F9 are recorded and not repaired (plan wording only); the implementer should still apply F5 and F7 by reading.

## Process notes

- Input tree hash af646529e7d74d759b711ce592e1b799d5bdb176cee503abd6b286648fc3b40f (12 files) re-checked at Wave 5: no drift.
- Both reviewer cards were blind-calibrated (0.89 and 0.86). Invariant probe: 4 findings, none HIGH; folded into F4, F6, F9.
- Orchestrator probe artifacts/probe_noclaude.py (unfixed tree): without a `claude` stand-in exit 2 / claude-binary-missing; with `patch_runner_env` exit 1 / TransportEnvError / runner-error.
- Nothing was executed by the reviewers; the orchestrator ran only the model-free probe and a mechanical citation check.
