# Reviewer brief 1

- persona_lens: analyzer
- model class for this reviewer: haiku
- output_path (written by the orchestrator, not by you): pre-designSpec-20261222022423/reviewer-cards/reviewer-1-card.yaml

- Mode: UC-1 pre-execution. You audit an implementation PLAN (the tasklist) against the SPEC that drives it, before any task is executed.
- spec_path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md
- tasklist_path: .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md
- reviewer_grounding_root: /home/coder/workspaces/worktrees/IronClaude/issue-618 (live worktree; no snapshot was made in this run: reviewer isolation is off)
- Every line you cite must be a line you Read. Plan and spec line numbers are those of the files named above.
- A "deviation" here is a way the plan fails the spec or fails its own checks: a requirement the plan drops or misstates, an acceptance check that cannot pass or cannot be run as written, an ordering or dependency error, a contradiction between tasks. Use the 4 deviation categories; a plan-internal contradiction or an unrunnable check is `Drift` unless it contradicts a spec requirement or an acceptance criterion (then `Regression`).
- Return your report in the Output Format of your agent definition (Deviations table with graded cells, Adherence summary, Notes); the orchestrator persists it. Do not run anything and do not write files.

## T1 card excerpt

## Findings

F1 (blocking, unpassable check). Task 5 (`## Task 5`, plan line 92, `Depends on: Task 2` at line 94) lists the acceptance bullet "`uvx pre-commit run ruff-format --all-files` exits 0 after the reformat task" (plan line 116). The reformat is Task 11 (plan line 199), which depends on Tasks 2, 8, 9 and 10 only (line 201). When Task 5 is done, the six Markdown files are still unformatted (spec baseline: 6 files flagged, `source.md:145`), so the hook would rewrite them and exit 1, and the check cannot pass inside its own task. The same bullet also lets Task 5 alter the six in-scope files that Task 11 owns (the hook's `files:` filter, plan line 107, excludes `repro/boundary_fork_repro.py`).

F2 (medium, unpassable check). Task 11 acceptance (plan line 209) says "`git diff --stat` for this task touches only the seven listed paths". The working tree at that point also holds the edits of Tasks 1 to 10 (new files, pyproject, workflow, Makefile, tests, docs), so a plain `git diff --stat` lists them all; the bullet has no baseline.

F3 (medium, missing requirement). The spec's verification table has a full-suite row ("`make test`, run alone, once", `source.md:153`) and a mode row ("`git ls-files -s scripts/ruff.sh` ... `100755`", `source.md:150`). No task carries either as an acceptance bullet (Task 2 checks only `test -x`, plan line 57; the matrix maps the mode row, INF-073, to Task 2 by word overlap at 0.8889, which this card overrides because no bullet checks `100755`); INF-076 is unmapped in the matrix. The executor owns final whole-plan verification, so the full-suite row is acceptable to leave out, but the mode row is a deliverable property of Task 2.

F4 (note). Task 3's last bullet (plan line 77) depends on a pull-request CI run, which does not exist while the tasks are implemented.

F5 (note). Task 11 (plan line 210) uses `uv run python -m py_compile`; the project rule names bare `python -m` as forbidden, so `uv run python -c "import ast, pathlib; ast.parse(pathlib.Path('repro/boundary_fork_repro.py').read_text())"` is the safer form.

F6 (note). `REQ-1` and `REQ-13` are mechanically parsed requirement ids that no task can cover (extraction note in `artifacts/coverage-summary.yaml`); they lower `coverage_pct` to 0.75 without any plan gap.

## Risk register

- Blast radius of Task 2 (the launcher): Tasks 3, 4, 5, 6, 9, 10 and 11 depend on it (plan lines 67, 81, 94, 122, 173, 186, 201), so a defect in it fails the CI lint job, `make lint`, the hook and both ruff tests together.
- Task 7 removes ruff from the dev extra; it depends on Task 6 (plan line 139), which moves the two tests to the launcher, so the order protects them. `tests/cli/eval/test_claude_process_adapter.py` already fails here today without ruff in the venv [INFERRED from spec `source.md:74` and the observed `No module named ruff` of this checkout's venv; the test itself was not run].
- The frozen scorers: Task 5's `--force-exclude` and Task 11's untouched-status check protect them; an unchecked path would change their hashes.
- Network: the first `uvx` run of a version needs the package index (spec section 11, item 2).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T02:21:37Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-618

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md:20-27

````markdown
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.

````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md:41-62

````markdown
## Task 2: Add the launcher `scripts/ruff.sh`

Depends on: Task 1

Create `scripts/ruff.sh` (new file, bash) with file mode 755 on disk, so that `git add` records mode 100755; `scripts/precommit_block_claude_mirrors.sh` and `scripts/precommit_verify_bare_review_sync.sh` are tracked with mode 100755 and are the model for naming and mode. The launcher is the only way this repository runs ruff. Contract:
- First line `#!/usr/bin/env bash`, then `set -euo pipefail`.
- The repository root is the parent of the directory that holds the script, taken from the script's own real location (resolve `${BASH_SOURCE[0]}` through symlinks). The script never changes directory, so ruff's own config discovery still starts from the caller's directory.
- The version is read from `<root>/.ruff-version`. Trailing whitespace, a trailing carriage return and trailing newlines are stripped. The remaining text must match `^[0-9]+\.[0-9]+\.[0-9]+$` on a single line. A missing or unreadable file, an empty file, a multi-line file, a `v`-prefixed value, a two-part value or any other text makes the script print one line on stderr that names the file path and the first 40 characters of the offending value, and exit with code 2.
- If `uvx` is not on PATH the script prints one line on stderr that names uv as the requirement and exits 127.
- Otherwise the script runs `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no ruff flag, and the exit code, stdout and stderr are ruff's. There is no environment-variable override of the version.
- Leave a comment of the form `shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one` next to the version check.
- The script writes nothing into the repository (ruff's own `.ruff_cache/` is ignored by `.gitignore` line 184).

Covers: REQ-618001, REQ-618003

Acceptance criteria:
- `test -x scripts/ruff.sh` succeeds, and `scripts/ruff.sh --version` prints `ruff 0.17.7` (the observed output of `uvx ruff@0.17.7 --version` in this workspace).
- In a temporary directory laid out as `<tmp>/scripts/ruff.sh` (a copy of the script) with `<tmp>/.ruff-version` holding each of `abc`, `v0.17.7`, `0.17`, an empty file and two lines `0.17.7` and `0.17.8`, running the copy with `--version` exits 2 and names the file on stderr; with the file holding `0.17.7`, `0.17.7` plus CRLF, and `0.17.7` plus a trailing space, it exits 0 and prints `ruff 0.17.7`; with no `.ruff-version` in `<tmp>` it exits 2.
- `scripts/ruff.sh format --check --no-cache src/superclaude/cli/review/decide/eval/_proc.py` exits 1 and the same command with `--force-exclude` added exits 0, which shows that arguments pass through unchanged and that the frozen-scorer exclude list of `pyproject.toml` lines 185 to 194 still applies when a caller passes `--force-exclude`.
- `uvx pre-commit run shellcheck --files scripts/ruff.sh` exits 0 (the repository's shellcheck hook at `--severity=warning`); if the hook repository cannot be fetched, `uvx shellcheck-py --severity=warning scripts/ruff.sh` exits 0.
- Start state: none, reads no runtime id at start: .ruff-version:1

````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md:92-118

````markdown
## Task 5: Replace the pre-commit ruff hook with a local hook that calls the launcher

Depends on: Task 2

In `.pre-commit-config.yaml`, replace lines 126 to 134 (the comment that says `rev` must equal the pyproject pin and names the missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repository entry, `rev: v0.15.20`, hook `ruff-format`, `files: '^(src|tests)/'`) with exactly this block, at the same indentation as its neighbours:

```yaml
  # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named).
  - repo: local
    hooks:
      - id: ruff-format
        name: ruff format (.ruff-version)
        entry: scripts/ruff.sh
        args: [format, --force-exclude]
        language: script
        files: '^(src|tests)/.*\.(py|pyi|md)$'
```

`pass_filenames` stays at its default so pre-commit appends the staged file names. `--force-exclude` is required: pre-commit passes file names explicitly, and without the flag ruff would reformat the six frozen eval scorers under `src/superclaude/cli/review/decide/eval/` that `pyproject.toml` lines 185 to 194 exclude. `language: script` matches the two existing local hooks (lines 144 and 145, 159 and 160) and needs the launcher to be executable.

Covers: REQ-618002

Acceptance criteria:
- `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing, and the file still parses: `uv run python -c "import yaml; yaml.safe_load(open('.pre-commit-config.yaml'))"` exits 0.
- `uvx pre-commit run ruff-format --all-files` exits 0 after the reformat task, and `git status --porcelain src/superclaude/cli/review/decide/eval/` then prints nothing, so the frozen scorers were not touched (`pre-commit` itself is not installed in this workspace, hence `uvx`).
- The other hooks of the file (shellcheck at lines 119 to 124, `block-claude-generated-mirrors`, `verify-bare-review-mirror-matches-src`) are unchanged.
- Start state: none, reads no runtime id at start: .pre-commit-config.yaml:126-134
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md:120-149

````markdown
## Task 6: Make the two ruff-running test files call the launcher

Depends on: Task 2

Both files run ruff to check that the TID251 import ban for `anthropic` still fires. Once ruff leaves the dev extra, `sys.executable -m ruff` has no module (this checkout's venv prints `No module named ruff` today) and `uv run ruff` would fall back to whatever ruff is on PATH.

In `tests/cli/eval/test_ban_import_rule.py`, change the command list in `_run_ruff` (def at line 39, `subprocess.run` at lines 49 to 55) from `["uv", "run", "ruff", "check", "--no-cache", str(target)]` to `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]` (`REPO_ROOT` is defined at line 34), and update the text that names `uv run ruff` at lines 5, 8, 14, 19, 40 and 80 so it names the launcher instead. The helper keeps its signature `(target: Path)` and its return type; its three callers `test_clean_tree_passes_ruff_check` (line 79), `test_synthetic_import_anthropic_is_flagged_by_ruff` (line 99) and `test_ban_message_references_fr_g1` (line 137) stay unchanged.

In `tests/cli/eval/test_claude_process_adapter.py`, in `test_ruff_flags_synthetic_anthropic_import_under_cli_eval` (line 417) replace the first three list items `sys.executable, "-m", "ruff"` of the command at lines 435 to 448 with `str(REPO_ROOT / "scripts" / "ruff.sh")`, and do the same in `test_ruff_passes_on_real_adapter_module` (line 463, command at lines 466 to 475); `REPO_ROOT` is defined at line 59. Update the wording at lines 9 and 420 that names `uv run ruff` or `ruff check`. Remove the `sys` import only if nothing else in the file uses it.

Covers: REQ-618002

Acceptance criteria:
- `grep -nE '"-m"|sys\.executable, *"-m"' tests/cli/eval/test_claude_process_adapter.py` finds no ruff command, and `grep -n '"uv", "run", "ruff"' tests/cli/eval/test_ban_import_rule.py` prints nothing.
- `uv run pytest tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py -v` passes in this checkout, whose venv has no ruff.
- The synthetic `import anthropic` probes are still flagged with TID251 and the real adapter module `src/superclaude/cli/eval/claude_process.py` still passes the ban rule, so the import ban is still enforced.

## Task 7: Remove the ruff pin from the `dev` extra

Depends on: Task 6

In `pyproject.toml`, delete lines 50 to 54 of `[project.optional-dependencies]` `dev`: the four comment lines that begin `# Pinned exactly: ruff format output is version-sensitive...` and the entry `"ruff==0.15.20",`. Add no replacement entry: an unpinned `ruff` entry would put a floating ruff in `.venv/bin`, which `uv run ruff` would pick before any pinned one. The neighbouring entries `"scipy>=1.10.0",  # For A/B testing` (line 49) and `"mypy>=1.0",` (line 55) stay. The ruff tables at lines 175 to 220 stay unchanged. `uv.lock` is not tracked, so there is nothing to refresh.

Covers: REQ-618001, REQ-618002

Acceptance criteria:
- `grep -nE 'ruff==|ruff>=|"ruff"' pyproject.toml` prints nothing, `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile` prints nothing, and the dev extra still lists `pytest-cov`, `pytest-benchmark`, `scipy` and `mypy`.
- `uv run python -c "import tomllib; tomllib.load(open('pyproject.toml','rb'))"` exits 0.
- `[tool.ruff.format] exclude` (the six frozen scorers, lines 185 to 194) is byte-identical to before.
- `uv run pytest tests/cli/eval/ -v` passes with no ruff installed in the venv.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md:199-212

````markdown
## Task 11: Reformat the seven files with ruff 0.17.7 and sync the mirrors

Depends on: Task 2, Task 8, Task 9, Task 10

Run `scripts/ruff.sh format --force-exclude` on exactly these seven paths, as the last text-changing step so that the final bytes are formatted: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py` (layout only). Markdown stays in the formatter's scope. Then run `make sync-dev` to copy `src/` to the ignored mirrors. Baseline measured today at 0.17.7: the format check flags 6 files under `src/ tests/` and 7 under `.`; ruff 0.17.7 formats only the Python code blocks inside the Markdown files (quote style, wrapped long calls) and changes one template text: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md` line 142 and `src/superclaude/templates/documents/release-spec-template.md` line 140. Of the twelve files the issue names, six no longer exist, so only the six present Markdown files and the one Python file are formatted. Stage only `src/` and `repro/` paths; never `.claude/`.

Covers: REQ-618004, REQ-618005

Acceptance criteria:
- `scripts/ruff.sh format --check src/ tests/` exits 0 and `scripts/ruff.sh format --check .` exits 0 (the first flagged 6 files and the second 7 before this task); `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh check .` both report "All checks passed!".
- `git diff --stat` for this task touches only the seven listed paths; `grep -c '{{SC_PLACEHOLDER:' src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md` prints the same count per file as before the task, and no Python file under `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (`grep -rn SC_PLACEHOLDER --include=*.py src tests scripts` prints nothing).
- `repro/boundary_fork_repro.py` changes layout only (blank lines, wrapped calls, comment spacing): `uv run python -m py_compile repro/boundary_fork_repro.py` exits 0 and its token stream is unchanged.
- `make sync-dev` then `make verify-sync` exit 0, `git status --porcelain` shows no path under `.claude/` as staged, and `uv run pytest tests/unit/test_cli_install.py -v` passes (it lists the release-spec template by name).
- `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so the frozen scorers are untouched.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md:41-63

````markdown
### C2 `scripts/ruff.sh`
- Mode 100755 in git (`git ls-files -s scripts/ruff.sh` prints `100755`); `set -euo pipefail`; passes shellcheck at `--severity=warning` (the repository's hook, `.pre-commit-config.yaml` shellcheck entry).
- Root: the parent of the script's own directory, resolved from `${BASH_SOURCE[0]}`; the script never changes directory, so ruff's config discovery still starts from the caller's directory. Because the root comes from the script's location, a copy of the script plus a `.ruff-version` in any directory works (used by the negative tests in section 9).
- Version: read C1, strip trailing whitespace and CR; reject anything that is not `^[0-9]+\.[0-9]+\.[0-9]+$`, an empty file, or a missing file, with exit code 2 and a stderr message that names the path and the offending value (first 40 characters). `shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one.`
- Run: `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no flag, and exit code, stdout and stderr are ruff's. If `uvx` is not on PATH it exits 127 with a message that names uv as the requirement.
- Writes nothing to the repository (ruff's own `.ruff_cache/` is git-ignored, `.gitignore:184`).

### C3 pre-commit hook
Replaces `.pre-commit-config.yaml:126-134` (stale comment that names a missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repo, `rev: v0.15.20`). New block, same indentation as its neighbours:

```yaml
  # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named).
  - repo: local
    hooks:
      - id: ruff-format
        name: ruff format (.ruff-version)
        entry: scripts/ruff.sh
        args: [format, --force-exclude]
        language: script
        files: '^(src|tests)/.*\.(py|pyi|md)$'
```

`pass_filenames` stays at its default (true): pre-commit appends the staged file names. `--force-exclude` is required: measured today, `uvx ruff@0.17.7 format --check src/superclaude/cli/review/decide/eval/_proc.py` exits 1 (it would reformat a frozen scorer), and with `--force-exclude` it exits 0.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md:71-74

````markdown
### C6 tests
- `tests/cli/eval/test_ban_import_rule.py:49-55`, in `_run_ruff` (:39): the command list becomes `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]`; update the docstring lines naming `uv run ruff` (:5, :8, :14, :19, :40, :80).
- `tests/cli/eval/test_claude_process_adapter.py:435-448` and `:466-475`: replace `sys.executable, "-m", "ruff"` with the same launcher path (both files define `REPO_ROOT`); update the wording at :9 and :420.
- Why: ruff leaves the dev extra, so `sys.executable -m ruff` has no module (observed today: this checkout's venv prints `No module named ruff`) and `uv run ruff` falls back to whatever is on PATH.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md:138-155

````markdown
## 9. Verification plan

| Check | Command | Expected |
|-------|---------|----------|
| Launcher prints the file's version | `scripts/ruff.sh --version` | `ruff 0.17.7` (`uvx ruff@0.17.7 --version` printed this today) |
| Launcher rejects a bad file | copy `scripts/ruff.sh` and a `.ruff-version` containing `abc` to a temporary directory laid out as `<tmp>/scripts/ruff.sh`, run it | exit 2 |
| Single source | `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile`; `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` | both print nothing; `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2` |
| Format, CI scope | `scripts/ruff.sh format --check src/ tests/` | exit 0 (baseline today: 6 files flagged) |
| Format, whole repo | `scripts/ruff.sh format --check .` | exit 0 (baseline: 7) |
| Lint | `make lint` | exit 0 |
| Hook | `uvx pre-commit run ruff-format --all-files`, then `git status --porcelain src/superclaude/cli/review/decide/eval/` | exit 0, then no output (`pre-commit` is not on PATH here) |
| Shell lint | `uvx pre-commit run shellcheck --files scripts/ruff.sh` | exit 0 |
| Mode | `git ls-files -s scripts/ruff.sh` | `100755` |
| Tests | `uv run pytest tests/cli/eval/ tests/unit/test_cli_install.py -v` with no `.venv/bin/ruff` | pass |
| Sync | `make sync-dev && make verify-sync` | exit 0 |
| Full suite | `make test`, run alone, once | pass, or any remaining failure shown to fail identically on a clean `origin/integration` copy |
| CI | the `lint` job on the pull request | green |
| VG-4 on an unrelated change | the skill's VG-4 text in a worktree with and without `.ruff-version` | passes in both forms |
````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1 | none | unmapped | source.md:3 (none) |
| REQ-13 | none | unmapped | source.md:3 (none) |
| REQ-618001 | Task 1, Task 2, Task 7, Task 12 | covered | source.md:3 (exact) |
| REQ-618006 | Task 9, Task 12 | covered | source.md:3 (exact) |
| REQ-618005 | Task 3, Task 4, Task 8, Task 9, Task 11 | covered | source.md:81 (exact) |
| REQ-618002 | Task 5, Task 6, Task 7, Task 12 | covered | source.md:162 (exact) |
| REQ-618003 | Task 2, Task 3, Task 9, Task 10, Task 12 | covered | source.md:163 (exact) |
| REQ-618004 | Task 11 | covered | source.md:164 (exact) |
| INF-002: Make local runs, pre-commit, CI, the tests and the `/sc:pr-submit` format gate use the sam | none | unmapped | source.md:15 (none 0.5833) |
| INF-004: In scope: `.ruff-version`, `scripts/ruff.sh`, `pyproject.toml`, `.pre-commit-config.yaml`, | none | unmapped | source.md:16 (none 0.5172) |
| INF-005: Out of scope: any edit to the private Coder repository (section 8 describes its change); l | none | unmapped | source.md:17 (none 0.4737) |
| INF-007: One line, `<major>.<minor>.<patch>` (digits only) and a newline. | none | unmapped | source.md:38 (none 0.5) |
| INF-037: Not edited: `docs/designs/issue-watcher.md:97,841` and `docs/testing/v6.0.0/post-release-r | none | unmapped | source.md:84 (none 0.3) |
| INF-053: `uvx` fails; the gate is red, no fallback to PATH ruff (it would bring back the mismatch); | none | unmapped | source.md:124 (none 0.5556) |
| INF-056: its own `.ruff-version` is old; CI checks the merge result; the mandatory pre-PR rebase (` | none | unmapped | source.md:128 (none 0.5) |
| INF-076: Full suite / `make test`, run alone, once / pass, or any remaining failure shown to fail i | none | unmapped | source.md:153 (none 0.3333) |
| INF-081: First use of a version needs PyPI (CI and every machine); a PyPI outage turns the lint job | none | unmapped | source.md:171 (none 0.4615) |
| INF-082: `scripts/ruff.sh` is bash; Windows without Git Bash or WSL is unsupported (UNVERIFIED, no  | none | unmapped | source.md:172 (none 0.4545) |


Full matrix: pre-designSpec-20261222022423/artifacts/coverage-matrix.yaml; summary: pre-designSpec-20261222022423/artifacts/coverage-summary.yaml
