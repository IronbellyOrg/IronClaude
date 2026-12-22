---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpecRev1-20261222-040701
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation plan: one ruff version source for IronClaude

Source: ./source.md
Goal: IronClaude names its ruff version in exactly one tracked file, `.ruff-version`, and runs ruff only through one launcher script, `scripts/ruff.sh`, so local runs, pre-commit, CI, the ruff tests and the `/sc:pr-submit` format gate use the same version; the Markdown files that the newer ruff flags (and one Python file) are reformatted at that version with Markdown kept in the formatter's scope.

## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.

## Phase 1: Version file and launcher

## Task 1: Add the version file `.ruff-version`

Create `.ruff-version` at the repository root. Its content is exactly one line, `0.17.7`, followed by a newline, and nothing else (no comment, no `v` prefix, no second line, no carriage return). It is the only tracked place that will name a ruff version once the later tasks are done.

Covers: REQ-618001

Acceptance criteria:
- `.ruff-version` exists at the repository root; `wc -l < .ruff-version` prints `1` and `grep -xE '[0-9]+\.[0-9]+\.[0-9]+' .ruff-version` prints `0.17.7`.
- The file ends in a plain line feed: `grep -c "$(printf '\r')" .ruff-version` prints `0`.
- `git check-ignore .ruff-version` prints nothing and exits 1, so the file can be tracked.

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
- `test -x scripts/ruff.sh` succeeds, `stat -c %a scripts/ruff.sh` prints `755`, and after `git add scripts/ruff.sh` the command `git ls-files -s scripts/ruff.sh` prints a line that starts with `100755` (a `100644` entry would make every CI call of the launcher exit 126).
- `scripts/ruff.sh --version` prints `ruff 0.17.7` (the observed output of `uvx ruff@0.17.7 --version` in this workspace).
- In a temporary directory (created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check; D-3) laid out as `<tmp>/scripts/ruff.sh` (a copy of the script) with `<tmp>/.ruff-version` holding each of `abc`, `v0.17.7`, `0.17`, an empty file and two lines `0.17.7` and `0.17.8`, running the copy with `--version` exits 2 and names the file on stderr; with the file holding `0.17.7`, `0.17.7` plus CRLF, and `0.17.7` plus a trailing space, it exits 0 and prints `ruff 0.17.7`; with no `.ruff-version` in `<tmp>` it exits 2.
- With `<tmp>/.ruff-version` holding 40 letters `a` followed by 20 letters `Z`, the copy exits 2 and its stderr line contains the 40 letters `a` and no letter `Z`.
- Through a symlink to the copy placed in a second temporary directory, run from a third directory as working directory, `--version` prints `ruff 0.17.7`, and `grep -nE '^[[:space:]]*(cd|pushd)[[:space:]]' scripts/ruff.sh` prints nothing, so the root comes from the script's real location and the working directory is never changed.
- Run with a PATH that holds no `uvx` (a temporary directory with symlinks only to the executables the script itself calls), the copy exits 127 and its stderr line contains `uv`.
- `scripts/ruff.sh format --check --no-cache src/superclaude/cli/review/decide/eval/_proc.py` exits 1 and the same command with `--force-exclude` added exits 0, which shows that arguments pass through unchanged and that the frozen-scorer exclude list of `pyproject.toml` lines 185 to 194 still applies when a caller passes `--force-exclude`.
- `uvx pre-commit run shellcheck --files scripts/ruff.sh` exits 0 (the repository's shellcheck hook at `--severity=warning`); if the hook repository cannot be fetched, `uvx shellcheck-py --severity=warning scripts/ruff.sh` exits 0.
- Start state: none, reads no runtime id at start: .ruff-version:1

## Phase 2: Move every consumer to the launcher

## Task 3: Run the CI lint and format steps through the launcher

Depends on: Task 2

In `.github/workflows/test.yml`, job `lint` ("Lint, Plugin, Sync and Dependency Checks"), change the run command of step "Run ruff linter" (line 102) from `ruff check src/ tests/` to `scripts/ruff.sh check src/ tests/`, and the run command of step "Check ruff formatting" (line 106) from `ruff format --check src/ tests/` to `scripts/ruff.sh format --check src/ tests/`. Keep both step names. Keep the install step `uv pip install -e ".[dev]"` (line 98) because later steps of the job need the dev extra; `astral-sh/setup-uv@v10.3.2` (line 91) already provides `uvx`. CI learns the ruff version from the checked-out `.ruff-version`, so it needs no credential for the private Coder repository.

Covers: REQ-618003, REQ-618005

Acceptance criteria:
- `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing, and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`.
- The step names "Run ruff linter" and "Check ruff formatting" are unchanged, and the steps that follow in the `lint` job (plugin load, fixtures, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, `pytest tests/cli/test_verify_sync_hooks.py`) are unchanged.
- The workflow file stays valid YAML: `uv run python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/test.yml'))"` exits 0.
- `scripts/ruff.sh --version` prints the same text as `ruff --version` in this Coder workspace (`ruff 0.17.7`), so the command the two CI steps now run is the version a current Coder workspace has.

## Task 4: Run `make lint` and `make format` through the launcher

Depends on: Task 2

In `Makefile`, add the line `RUFF := scripts/ruff.sh` directly after `SHELL := /bin/bash` (line 2). Change line 50 (target `lint`, which depends on `lint-architecture` at line 48) from `uv run ruff check .` to `$(RUFF) check .`, and line 55 (target `format`) from `uv run ruff format .` to `$(RUFF) format .`. The scope stays the whole repository. Keep the recipe indentation as tabs. The help text at lines 578 and 579 stays.

Covers: REQ-618005

Acceptance criteria:
- `make -n lint` and `make -n format` print the `scripts/ruff.sh check .` and `scripts/ruff.sh format .` command lines, and `grep -n 'uv run ruff' Makefile` prints nothing.
- `make lint` exits 0 in this checkout, where `.venv/bin/ruff` does not exist (ruff 0.17.7 reports "All checks passed!" on the whole repository today).
- The `.PHONY` line and every other target of the Makefile are unchanged.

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

`pass_filenames` stays at its default so pre-commit appends the staged file names. `--force-exclude` is required: pre-commit passes file names explicitly, and without the flag ruff would reformat the six frozen eval scorers under `src/superclaude/cli/review/decide/eval/` that `pyproject.toml` lines 185 to 194 exclude. `language: script` matches the two existing local hooks (lines 144 and 145, 159 and 160) and needs the launcher to be executable. The hook pattern also matches Markdown, so this task runs the hook only on files that are formatted already; the run over every file belongs to the reformat task (Task 11).

Covers: REQ-618002

Acceptance criteria:
- `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing, and the file still parses: `uv run python -c "import yaml; yaml.safe_load(open('.pre-commit-config.yaml'))"` exits 0.
- `uvx pre-commit validate-config .pre-commit-config.yaml` exits 0 (`pre-commit` itself is not installed in this workspace, hence `uvx`).
- `uvx pre-commit run ruff-format --files tests/cli/eval/test_ban_import_rule.py` exits 0 and `git status --porcelain tests/cli/eval/test_ban_import_rule.py` prints nothing, so the hook runs the launcher and leaves a formatted file alone.
- `uvx pre-commit run ruff-format --files src/superclaude/cli/review/decide/eval/_proc.py` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so a frozen scorer passed by name is not touched.
- The other hooks of the file (shellcheck at lines 119 to 124, `block-claude-generated-mirrors`, `verify-bare-review-mirror-matches-src`) are unchanged.
- Start state: none, reads no runtime id at start: .pre-commit-config.yaml:126-134

## Task 6: Make the two ruff-running test files call the launcher

Depends on: Task 2

Both files run ruff to check that the TID251 import ban for `anthropic` still fires. Once ruff leaves the dev extra, `sys.executable -m ruff` has no module (this checkout's venv prints `No module named ruff` today) and `uv run ruff` would fall back to whatever ruff is on PATH.

In `tests/cli/eval/test_ban_import_rule.py`, change the command list in `_run_ruff` (def at line 39, `subprocess.run` at lines 49 to 55) from `["uv", "run", "ruff", "check", "--no-cache", str(target)]` to `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]` (`REPO_ROOT` is defined at line 34), and update the text that names `uv run ruff` at lines 5, 8, 14, 19, 40 and 80 so it names the launcher instead. The helper keeps its signature `(target: Path)` and its return type; its three callers `test_clean_tree_passes_ruff_check` (line 79), `test_synthetic_import_anthropic_is_flagged_by_ruff` (line 99) and `test_ban_message_references_fr_g1` (line 137) stay unchanged.

In `tests/cli/eval/test_claude_process_adapter.py`, in `test_ruff_flags_synthetic_anthropic_import_under_cli_eval` (line 417) replace the first three list items `sys.executable, "-m", "ruff"` of the command at lines 435 to 448 with `str(REPO_ROOT / "scripts" / "ruff.sh")`, and do the same in `test_ruff_passes_on_real_adapter_module` (line 463, command at lines 466 to 475); `REPO_ROOT` is defined at line 59. Update the wording at lines 9 and 420 that names `uv run ruff` or `ruff check`. Remove the `sys` import only if nothing else in the file uses it.

Covers: REQ-618002

Acceptance criteria:
- `grep -nE '"-m"|sys\.executable, *"-m"' tests/cli/eval/test_claude_process_adapter.py` finds no ruff command, and `grep -n '"uv", "run", "ruff"' tests/cli/eval/test_ban_import_rule.py` prints nothing.
- `uv run pytest tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py -v` passes in this checkout, whose venv has no ruff; the two files now need `uvx` on PATH (`command -v uvx` prints `/usr/local/bin/uvx` here) and a cached or downloadable ruff 0.17.7.
- The synthetic `import anthropic` probes are still flagged with TID251 and the real adapter module `src/superclaude/cli/eval/claude_process.py` still passes the ban rule, so the import ban is still enforced.
- `scripts/ruff.sh format --check tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py` exits 0, so these two edited Python files are already formatted and the reformat task inherits no failure from them.

## Task 7: Remove the ruff pin from the `dev` extra

Depends on: Task 5, Task 6

In `pyproject.toml`, delete lines 50 to 54 of `[project.optional-dependencies]` `dev`: the four comment lines that begin `# Pinned exactly: ruff format output is version-sensitive...` and the entry `"ruff==0.15.20",`. Add no replacement entry: an unpinned `ruff` entry would put a floating ruff in `.venv/bin`, which `uv run ruff` would pick before any pinned one. The neighbouring entries `"scipy>=1.10.0",  # For A/B testing` (line 49) and `"mypy>=1.0",` (line 55) stay. The ruff tables at lines 175 to 220 stay unchanged. `uv.lock` is not tracked, so there is nothing to refresh.

Covers: REQ-618001, REQ-618002

Acceptance criteria:
- `grep -nE 'ruff==|ruff>=|"ruff"' pyproject.toml` prints nothing, `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile` prints nothing, and the dev extra still lists `pytest-cov`, `pytest-benchmark`, `scipy` and `mypy`.
- `uv run python -c "import tomllib; tomllib.load(open('pyproject.toml','rb'))"` exits 0.
- `[tool.ruff.format] exclude` (the six frozen scorers, lines 185 to 194) is byte-identical to before.
- `uv run pytest tests/cli/eval/ -v` passes with no ruff installed in the venv.

## Phase 3: Format-gate wording

## Task 8: Update the VG-4 wording in the pr-submit skill and the `run_validation_gates` docstring

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, rewrite line 356 (item "VG-4", currently `uv run ruff format --check src/ tests/` as a separate gate) so it says: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/`. Keep the sentence that VG-4 is a separate gate and that a green VG-3 does not imply a green VG-4; never collapse the two. Name no repository script (the skill is installed into other projects). This file is also one of the files that the reformat task formats, so apply this edit before that task.

In `src/superclaude/pr_submit/fsm.py`, change the docstring of `run_validation_gates` (def at line 542; the sentence at line 551 lists `uv run ruff format --check` among the gate commands) so it names the same pair of forms. Text only: `VALIDATION_GATES` (line 533), `MANDATORY_GATES` (line 539), the function signature and its body stay unchanged. The function's dependents `conflict_validation_status` in `src/superclaude/pr_submit/conflicts.py` (line 1215) and the tests in `tests/pr_submit/test_validation_gate.py` keep working unchanged.

Covers: REQ-618005

Acceptance criteria:
- Line 356 of the skill names both forms and does not contain `scripts/ruff.sh`: `grep -nF 'uvx "ruff@$(cat .ruff-version)" format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `grep -nF 'uv run ruff format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` both hit line 356, and `grep -n 'scripts/ruff.sh' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints nothing.
- `grep -n 'ruff-version' src/superclaude/pr_submit/fsm.py` hits the docstring, `uv run pytest tests/pr_submit/test_validation_gate.py tests/pr_submit/test_static_grep.py tests/skills/test_worker_contract.py -v` passes (the new docstring text must not contain the words `git` or `gh`, which that test rejects; D-4), and `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py` exits 0.
- The sentence that VG-4 is a separate gate, and that a green VG-3 does not imply a green VG-4, is still on line 356 or the lines next to it. The rewritten item keeps its list number and the bold `**VG-4**` marker at its start: `grep -c '\*\*VG-4\*\*' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints 1 (D-2).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356

## Phase 4: Documentation

## Task 9: Document the version source in `CONTRIBUTING.md`

Depends on: Task 2

In `CONTRIBUTING.md`, section "Pre-PR local checks" (lines 34 to 48): change "run these three commands" to four; replace `uv run ruff check src/ tests/` in the code block (line 39) with `scripts/ruff.sh check src/ tests/` and add the line `scripts/ruff.sh format --check src/ tests/` after it; update the first bullet (line 46) to name the launcher and add a bullet that explains the format check. Add these four statements in plain sentences: the ruff version lives only in `.ruff-version`; CI and pre-commit read the same file through `scripts/ruff.sh`; outside the Coder workspace a contributor needs only `uv` and `bash` and gets the same ruff version as CI (the first run downloads that version once into the uv cache, and later runs use the cache); when the Coder ruff version is bumped, IronClaude changes first (one pull request that changes `.ruff-version` and reformats with that version), and Coder follows. Add one sentence that the literal command `uv run ruff format --check src/ tests/` equals the gate only while the ruff on PATH equals `.ruff-version`, and that a bare `ruff` or `uv run ruff` is not a supported gate.

Covers: REQ-618003, REQ-618005, REQ-618006

Acceptance criteria:
- `grep -n 'ruff-version' CONTRIBUTING.md` hits the new sentences, `grep -n 'scripts/ruff.sh format --check src/ tests/' CONTRIBUTING.md` hits the code block, and `grep -n 'uv run ruff format --check' CONTRIBUTING.md` hits the sentence about the literal command.
- The text states what a contributor outside Coder gets (only `uv` and `bash`, same version as CI, first-use download) and which repository changes first on a bump (IronClaude first).
- The rest of the file (the PR-target section from line 50 and everything after it) is unchanged.

## Task 10: Update the CI and developer-guide docs that name the ruff commands

Depends on: Task 2

In `.github/workflows/README.md`, line 20 (job `lint`, "`ruff check` and `ruff format --check`") also names `.ruff-version` as the one place the version is set and `scripts/ruff.sh` as the launcher CI uses; in the "Local Testing" block change line 55 to `scripts/ruff.sh check src/ tests/`, line 58 to `scripts/ruff.sh format --check src/ tests/`, and line 61 to `scripts/ruff.sh format src/ tests/`. In `docs/developer-guide/test-suite-and-ci.md`, line 55 (the table row for the `lint` job that lists `ruff check src/ tests/` and `ruff format --check`) names the launcher commands `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`; the rest of the row stays.

Covers: REQ-618003

Acceptance criteria:
- `git grep -n 'uv run ruff' -- .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` prints nothing, and `grep -n 'scripts/ruff.sh' .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` hits lines 55, 58 and 61 of the README and line 55 of the guide.
- `grep -n 'ruff-version' .github/workflows/README.md` hits at least one line.
- No other line of either file changes.

## Phase 5: Reformat, verify and record

## Task 11: Reformat the seven files with ruff 0.17.7, sync the mirrors and run the full checks

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10

Run `scripts/ruff.sh format --force-exclude` on exactly these seven paths, as the last text-changing step so that the final bytes are formatted: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py` (layout only). Markdown stays in the formatter's scope. Then run `make sync-dev` to copy `src/` to the ignored mirrors. Baseline measured today at 0.17.7: the format check flags 6 files under `src/ tests/` and 7 under `.`; ruff 0.17.7 formats only the Python code blocks inside the Markdown files (quote style, wrapped long calls) and changes one template text: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md` line 142 and `src/superclaude/templates/documents/release-spec-template.md` line 140. Of the twelve files the issue names, six no longer exist, so only the six present Markdown files and the one Python file are formatted. This task stages nothing. After the format pass, run the full checks of the criteria below: they are the proof for the whole plan, so they run here, once, on the final bytes.

Covers: REQ-618004, REQ-618005

Acceptance criteria:
- `scripts/ruff.sh format --check src/ tests/` exits 0 and `scripts/ruff.sh format --check .` exits 0 (the first flagged 6 files and the second 7 before this task); `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh check .` both report "All checks passed!".
- The changes this task made (the difference from the task-start snapshot that the executor records) touch only the seven listed paths; `grep -c '{{SC_PLACEHOLDER:' src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md` prints the same count per file as before the task, and no Python file under `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (`grep -rn SC_PLACEHOLDER --include=*.py src tests scripts` prints nothing).
- `repro/boundary_fork_repro.py` changes layout only: `uv run python -c "import ast,subprocess,sys; old=subprocess.check_output(['git','show','HEAD:repro/boundary_fork_repro.py'],text=True); new=open('repro/boundary_fork_repro.py').read(); sys.exit(ast.dump(ast.parse(old)) != ast.dump(ast.parse(new)))"` exits 0, which means the syntax tree is identical to the one at `HEAD`.
- `uvx pre-commit run ruff-format --all-files` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so the hook agrees with the format pass and the frozen scorers were not touched.
- The two forms of the VG-4 gate, taken exactly as written in the item that begins with the bold marker `**VG-4**` of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, both pass and their two exit codes are written to `./artifacts/t11-vg4-forms.log`: first `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` at the repository root exits 0; second, in a temporary project (created with `mktemp -d` under `/tmp`, outside the worktree and outside `./artifacts/`, and deleted after the check; D-3) that has no `.ruff-version`, a `pyproject.toml` with `[project]` (name `vg4-probe`, version `0`, dependencies `ruff==0.17.7`) and `[tool.uv] package = false`, and formatted files `src/a.py` and `tests/b.py`, `uv run ruff format --check src/ tests/` exits 0.
- `make sync-dev` then `make verify-sync` exit 0, `git status --porcelain` shows no path under `.claude/` as staged, and `uv run pytest tests/unit/test_cli_install.py -v` passes (it lists the release-spec template by name).
- `make test` is started only after every other bullet of this task has passed, is run once, alone, in the background with no other command running until it exits, its stray byproducts are removed afterwards (D-5), and only its summary and failure lines are kept (no whole verbose log); it passes, or every remaining failure is shown to fail identically on a clean copy of `origin/integration` (made with `git archive origin/integration` into a fresh `mktemp -d` directory under `/tmp`, with `make sync-dev` run there, then only the failing tests run and compared by name and message; D-6) and is named with that proof, which is also how the decision record names it.

## Task 12: Write the decision record and the Coder-change description

Depends on: Task 11

Write `./artifacts/decision-record.md` in this package. It is the text the pull request body, the coordinator's issue comment and the final result file point to. Sections: the chosen option and why (one tracked `.ruff-version`, read through one launcher; "ruff on PATH with no pin" rejected because CI has no Coder image; a `ruff==` pin in `pyproject.toml` rejected because pre-commit and the Coder image build cannot read an optional-dependency list); the pin sites and what happened to each (`pyproject.toml` dev extra removed, `.pre-commit-config.yaml` replaced, `uv.lock` untracked so no edit, the "must equal" comments deleted); how CI learns the version and what a contributor outside Coder gets; the twelve flagged Markdown files (six present and reformatted at 0.17.7 together with `repro/boundary_fork_repro.py`, six no longer exist); the release order on a Coder ruff bump (IronClaude first: one pull request changes `.ruff-version` and reformats at that version, it merges to `integration` and reaches `master`; Coder second); the three disagreement windows (gates none; bare `ruff` on a workspace PATH until the image is rebuilt; a feature branch cut before a bump, aligned by the mandatory pre-PR rebase); and the matching change in the private Coder repository, described and not made (its image build installs the version in IronClaude's `.ruff-version` as the ruff on PATH and fails if `ruff --version` differs; its Renovate stops bumping ruff; open: how Coder fetches the file and whether a read token is needed, and whether the image pre-warms the uv cache). Under the heading "Open items" the record holds these named items: the owner's confirmation of the direction of the version flow (if "Coder-derived" means Coder writes `.ruff-version` into IronClaude, only the release order flips); first use of a version needs PyPI; the two ruff tests (`tests/cli/eval/test_ban_import_rule.py`, `tests/cli/eval/test_claude_process_adapter.py`) now need `uvx` and a cached or downloadable ruff 0.17.7; `scripts/ruff.sh` needs bash, and a CRLF `.ruff-version` is accepted by the launcher but not by the skill text `$(cat .ruff-version)` (known limit: the file is written with LF and Windows hosts are unsupported); the criterion text for the literal `uv run ruff format --check src/ tests/` command needs amending on the issue; and the publishing step's expected observations: both format checks are run again after the mandatory rebase onto `origin/integration` (a newly merged Markdown file can be flagged), and the `lint` job log on the pull request shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7.

Covers: REQ-618001, REQ-618002, REQ-618003, REQ-618006

Acceptance criteria:
- `./artifacts/decision-record.md` exists and has a heading for each of: chosen option and reason, pin sites, CI and outside-Coder contributor, flagged Markdown files, release order, matching Coder change, open items.
- The open items list names each of: the owner's confirmation of the direction of the version flow, the first-use download, the two tests' dependency on `uvx`, the CRLF known limit, the criterion text of the literal command, the re-run of both format checks after the rebase, and the expected `lint` job log on the pull request.
- The record states which repository changes first when the Coder ruff version is bumped (IronClaude first, Coder second) and that CI and the workspaces therefore never disagree on a gate.
- The record names the untracked `uv.lock`, the six missing files, and that the Coder repository was not edited.
- No file outside `./artifacts/` is created or changed by this task.
