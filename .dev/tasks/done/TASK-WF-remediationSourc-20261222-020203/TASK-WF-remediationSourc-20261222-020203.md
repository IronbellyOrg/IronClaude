---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-020203
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Exit with the blocked code when reflect run lacks proxy credentials

Source: ./source.md
Goal: `superclaude reflect run` exits with code 2 (the blocked verdict code) instead of 1 when the T2 proxy settings are missing or the model pool is too small, still writes the blocked `wrapper-result.yaml` sidecar, still lets every unexpected exception propagate, and the change is pinned by model-free tests and reflected in the two test guides that recorded exit 1.

## Constraints

- The exit code comes from `Verdict.BLOCKED.exit_code` (`src/superclaude/cli/reflect/models.py`); no second hard-coded mapping and no change to the sidecar `reason` value `runner-error`.
- Only the two expected configuration classes are mapped: `TransportEnvError` (`src/superclaude/cli/swarm/transports/openai_compat.py`) and `ModelPoolTooSmallError` (`src/superclaude/cli/swarm/commands.py`). Catching `RuntimeError` in general is out of scope because it would hide real crashes.
- Output and tests name environment variables only and never a credential value; no test makes a model call or needs credentials.
- The change is limited to `src/superclaude/cli/reflect/commands.py`, `tests/cli/reflect/test_cli_smoke.py`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/v5.0.0/user/D12-reflect.md`. Preview-prompt and scorer behavior are separate issues.
- No option of the `run` command is added, removed or renamed, so `tests/cli/reflect/test_docs_cli_parity.py` keeps passing unchanged.

## Phase 1: Map expected configuration failures to the blocked exit

## Task 1: Exit with the blocked code for TransportEnvError and ModelPoolTooSmallError in the reflect run crash handler

Covers: REQ-564001

In `src/superclaude/cli/reflect/commands.py`, in the `run` command, the `except Exception as exc:` handler of the crash-durability wrap (the block after `result = ReflectRunner(config).run()`) builds the blocked `runner-error` sidecar, writes it inside a `try/except OSError`, and ends with a bare `raise`. After that sidecar `try/except OSError` and before the bare `raise`, add a branch that applies when `isinstance(exc, (TransportEnvError, ModelPoolTooSmallError))`: print one line to stderr with `click.echo(..., err=True)` in the existing style `reflect: blocked (runner-error): <exception text>` (the text of both classes lists environment variable names or pool counts only), write the `.reflect-exitcode` sentinel with `_write_exit_sentinel(config.output_dir, blocked.verdict.exit_code)` only when `not (config.dry_run or config.print_command)` (the same condition the normal path uses), and call `sys.exit(blocked.verdict.exit_code)`. Import the two classes lazily inside the handler next to the existing lazy imports (`TransportEnvError` from `superclaude.cli.swarm.transports.openai_compat`, `ModelPoolTooSmallError` from `superclaude.cli.swarm.commands`). Leave the bare `raise` in place for every other exception.

Acceptance criteria:
- With the T2 proxy variables unset and `claude` on PATH (or a stub `claude` there, as the v6.4.0 test guide does), `superclaude reflect run <tasklist> --output <dir>` exits with code 2 (the value of `Verdict.BLOCKED.exit_code`), prints a first stderr line that starts with `reflect: blocked (runner-error)` and names the missing variables, and prints no Python traceback.
- `<dir>/wrapper-result.yaml` is still written before the exit with `verdict: blocked`, `reason: runner-error` and the variable names in `error_detail`, byte-for-byte as before the change.
- `<dir>/.reflect-exitcode` contains `2` after such a run, and is not written under `--dry-run` or `--print-command`.
- A `RuntimeError` raised by `ReflectRunner.run` (and any other exception that is neither expected class) still propagates: `uv run pytest tests/cli/reflect/test_cli_smoke.py::test_runner_crash_writes_blocked_runner_error_sidecar -q` passes unchanged.
- The new lines contain no literal `2` as an exit code (`grep -n "sys.exit(2)" src/superclaude/cli/reflect/commands.py` shows nothing new) and `_write_exit_sentinel` keeps its signature, so its only production caller, the `run` command, and `tests/cli/reflect/test_docs_cli_parity.py` (which imports `run`) need no change.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:365

## Phase 2: Pin the exit code with patched-runner tests

## Task 2: Add patched-runner regression tests for the blocked exit and the propagation guard

Covers: REQ-564001
Depends on: Task 1

In `tests/cli/reflect/test_cli_smoke.py`, next to `test_runner_crash_writes_blocked_runner_error_sidecar`, add model-free tests that use the existing fixtures `cli_runner`, `temp_tasklist`, `patch_git` and `tmp_path` and patch `ReflectRunner.run` with `patch.object(ReflectRunner, "run", side_effect=...)`. Add one test parametrized over two raised exceptions, `TransportEnvError(("T2ProxyUrl", "T2ProxyKey", "T2Model1..9"))` and `ModelPoolTooSmallError(1, 3)`, that invokes `reflect_group` with `["run", str(temp_tasklist), "--output", str(out_dir)]`. Add a second test that raises a local subclass of `RuntimeError` that is neither expected class.

Acceptance criteria:
- For both parametrized exceptions the test asserts `result.exit_code == 2`, that `result.exception` is not an instance of the raised exception class, and that the first stderr/output line starts with `reflect: blocked (runner-error)` and contains the variable names or the pool counts.
- The same test asserts that `out_dir / "wrapper-result.yaml"` loads with YAML to `verdict == "blocked"`, `reason == "runner-error"` and a non-empty `error_detail` that contains the variable names, and that `out_dir / ".reflect-exitcode"` reads `2`.
- The negative-control test asserts that the `RuntimeError` subclass still produces a non-zero exit with `isinstance(result.exception, <that subclass>)`, and that the sidecar still reads `verdict == "blocked"` and `reason == "runner-error"`.
- No new test imports a credential, sets a real proxy variable, or reaches the network; `uv run pytest tests/cli/reflect/test_cli_smoke.py -q` passes, including the existing crash test.

## Phase 3: Pin the exit code end to end

## Task 3: Add the environment-driven regression test through the real reflect run route

Covers: REQ-564001
Depends on: Task 1

In `tests/cli/reflect/test_cli_smoke.py`, add a test that does not patch `ReflectRunner.run` or `ClaudeProcess`: with `monkeypatch.delenv(name, raising=False)` for `T2ProxyUrl`, `T2ProxyKey` and `T2Model01` to `T2Model09`, and with the existing `patch_git` and `patch_runner_env` fixtures (so `resolve_config` succeeds and the `claude` preflight passes; the variant below uses both too), invoke `reflect_group` with `["run", str(temp_tasklist), "--output", str(out_dir)]` at the default depth and transport. This reaches the real eager environment check (`run_tier2_ensemble` in `src/superclaude/cli/reflect/ensemble.py` through `read_env_for_pool`). Add a variant in the same test module where `T2ProxyKey` is set to the marker value `not-a-real-key-marker` while the URL and models stay unset, to prove that values never appear in output.

Acceptance criteria:
- The environment-driven test asserts `result.exit_code == 2`, a sidecar with `verdict == "blocked"` and `reason == "runner-error"`, and that `error_detail` names `T2ProxyUrl` and `T2ProxyKey`; it needs no credentials and makes no model call.
- The marker variant asserts that the string `not-a-real-key-marker` appears in none of the invoke output, `wrapper-result.yaml` or `.reflect-exitcode`.
- Missing configuration is still rejected: in both tests the exit code is never 0, and the test fails on the pre-change code (exit code 1 with `TransportEnvError` in `result.exception`).
- `uv run pytest tests/cli/reflect -q` passes on a machine with no `claude` on PATH (as on the CI `test` job), including `tests/cli/reflect/test_docs_cli_parity.py`, and `make lint` passes with no new findings in the edited Python files.

## Phase 4: Reconcile the test guides

## Task 4: Mark the exit-1 record in the v6.4.0 reflect test guide as historical and state the repaired result

Covers: REQ-564001
Depends on: Task 1

In `docs/testing/v6.4.0/user/D09-reflect.md`, keep the two records of the old behavior (the "Observed-as-coded at the tag" bullet that says `the run ends in a Python traceback and exit 1, not exit 2` and Step 17, "Default `openai_compat` transport without credentials") because they describe what the tag did, and label them as historical for that tag. Add, directly under that bullet and directly under the Step 17 `Expected result` block, a short note that the behavior was repaired after the tag (issue 564): on a build that includes the repair the same command ends with `exit=2`, a first log line `reflect: blocked (runner-error): T2 proxy env contract incomplete; missing: ...`, no traceback, and the same `verdict: blocked` / `reason: runner-error` sidecar. Leave every other expectation, including the preview, scorer and `--isolate-reviewers` text, unchanged.

Acceptance criteria:
- The historical `exit=1` and traceback text stays and is labelled as the behavior at tag v6.4.0; the new note names exit 2, the one-line `reflect: blocked (runner-error)` message and the unchanged sidecar values.
- `git diff --stat` for this file shows additions only near the Observed-as-coded bullet and Step 17; no other step or bullet changes.
- `uv run pytest tests/skills/test_model_alias_policy.py tests/cli/reflect/test_docs_cli_parity.py -q` still passes.

## Task 5: Mark the exit-1 record in the v5.0.0 reflect test guide as historical and state the repaired result

Covers: REQ-564001
Depends on: Task 4

In `docs/testing/v5.0.0/user/D12-reflect.md`, apply the same reconciliation as Task 4: keep the `Observed-as-coded in 5.0.0` bullet about exit 1 and Step 16 ("Default `openai_compat` transport without credentials") as the historical record of that tag, and add a short note under the bullet and under the Step 16 `Expected result` block saying that the behavior was repaired after the tag (issue 564) and now ends with `exit=2`, the one-line `reflect: blocked (runner-error): ...` message, no traceback and the same blocked sidecar. Leave the other expectations unchanged.

Acceptance criteria:
- The historical `exit=1` and traceback text stays and is labelled as the 5.0.0 behavior; the new note names exit 2 and the unchanged sidecar values.
- `git diff --stat` for this file shows additions only near the Observed-as-coded bullet and Step 16.
- `uv run pytest tests/skills/test_model_alias_policy.py -q` still passes.
