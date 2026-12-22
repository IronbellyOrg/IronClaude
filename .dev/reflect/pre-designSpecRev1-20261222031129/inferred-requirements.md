## Inferred requirements (Pass 2)

| id | quote | citation | match result |
|----|-------|----------|--------------|
| INF-001 | One thing needs the owner's confirmation before merge: the direction of the version flow (IronClaude's file is the source and Coder follows it, not the other way round) | source.md:10 | Task 12 |
| INF-002 | Make local runs, pre-commit, CI, the tests and the `/sc:pr-submit` format gate use the same ruff version, named in one place, with Markdown kept in the formatter's scope | source.md:15 | Task 11 |
| INF-003 | coordinator decision: `repro/boundary_fork_repro.py` is reformatted too, layout only | source.md:15 | Task 12 |
| INF-004 | In scope: `.ruff-version`, `scripts/ruff.sh`, `pyproject.toml`, `.pre-commit-config.yaml`, `.github/workflows/test.yml`, `Makefile`, two test files, one docstring, the `/sc:pr-submit` skill text, four documentation files, and the reformat of seven files. | source.md:16 | none |
| INF-005 | Out of scope: any edit to the private Coder repository (section 8 describes its change); lint-rule selection; widening CI beyond `src/ tests/` | source.md:17 | none |
| INF-006 | Nothing depends on the ruff on PATH or in the venv. | source.md:33 | Task 2 |
| INF-007 | One line, `<major>.<minor>.<patch>` (digits only) and a newline. | source.md:38 | none |
| INF-008 | No other file or environment variable names a ruff version (no `RUFF_VERSION` override: a second input would be a second source). | source.md:39 | none |
| INF-009 | Mode 100755 in git (`git ls-files -s scripts/ruff.sh` prints `100755`); `set -euo pipefail`; | source.md:42 | Task 2 |
| INF-010 | passes shellcheck at `--severity=warning` (the repository's hook, `.pre-commit-config.yaml` shellcheck entry). | source.md:42 | Task 2 |
| INF-011 | Root: the parent of the script's own directory, resolved from `${BASH_SOURCE[0]}`; the script never changes directory, so ruff's config discovery still starts from the caller's directory. | source.md:43 | Task 2 |
| INF-012 | Because the root comes from the script's location, a copy of the script plus a `.ruff-version` in any directory works (used by the negative tests in section 9). | source.md:43 | none |
| INF-013 | Version: read C1, strip trailing whitespace and CR; reject anything that is not `^[0-9]+\.[0-9]+\.[0-9]+$`, an empty file, or a missing file, with exit code 2 and a stderr message that names the path and the offending value (first 40 characters). | source.md:44 | Task 2 |
| INF-014 | shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one. | source.md:44 | Task 2 |
| INF-015 | Run: `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no flag, and exit code, stdout and stderr are ruff's. | source.md:45 | Task 2 |
| INF-016 | If `uvx` is not on PATH it exits 127 with a message that names uv as the requirement. | source.md:45 | Task 2 |
| INF-017 | Writes nothing to the repository (ruff's own `.ruff_cache/` is git-ignored, `.gitignore:184`). | source.md:46 | Task 2 |
| INF-018 | Replaces `.pre-commit-config.yaml:126-134` (stale comment that names a missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repo, `rev: v0.15.20`). | source.md:49 | Task 5 |
| INF-019 | # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named). | source.md:52 | Task 5 |
| INF-020 | entry: scripts/ruff.sh | source.md:57 | Task 2 |
| INF-021 | args: [format, --force-exclude] | source.md:58 | Task 5 |
| INF-022 | language: script | source.md:59 | Task 5 |
| INF-023 | files: '^(src\|tests)/.*\.(py\|pyi\|md)$' | source.md:60 | Task 5 |
| INF-024 | `pass_filenames` stays at its default (true): pre-commit appends the staged file names. | source.md:63 | Task 5 |
| INF-025 | `--force-exclude` is required: measured today, `uvx ruff@0.17.7 format --check src/superclaude/cli/review/decide/eval/_proc.py` exits 1 (it would reformat a frozen scorer), and with `--force-exclude` it exits 0. | source.md:63 | Task 11 |
| INF-026 | `ruff check src/ tests/` becomes `scripts/ruff.sh check src/ tests/`; `ruff format --check src/ tests/` becomes `scripts/ruff.sh format --check src/ tests/`. Step names stay. | source.md:66 | Task 11 |
| INF-027 | The install step (`uv pip install -e ".[dev]"`, :98) stays, because other steps in the job need the dev extra. | source.md:66 | Task 3 |
| INF-028 | Add `RUFF := scripts/ruff.sh` after `SHELL := /bin/bash` (line 2). `Makefile:50` becomes `$(RUFF) check .`; `Makefile:55` becomes `$(RUFF) format .`. | source.md:69 | Task 4 |
| INF-029 | Scope stays the whole repository; `make lint` still depends on `lint-architecture` (:48). | source.md:69 | Task 4 |
| INF-030 | `tests/cli/eval/test_ban_import_rule.py:49-55`, in `_run_ruff` (:39): the command list becomes `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]`; update the docstring lines naming `uv run ruff` (:5, :8, :14, :19, :40, :80). | source.md:72 | Task 6 |
| INF-031 | `tests/cli/eval/test_claude_process_adapter.py:435-448` and `:466-475`: replace `sys.executable, "-m", "ruff"` with the same launcher path (both files define `REPO_ROOT`); update the wording at :9 and :420. | source.md:73 | Task 6 |
| INF-032 | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356` (VG-4) becomes: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has `.ruff-version`, otherwise `uv run ruff format --check src/ tests/`; keep the sentence that a green VG-3 does not imply a green VG-4. | source.md:77 | Task 8 |
| INF-033 | The skill installs into other projects, so it names no repository script and keeps the fallback. | source.md:77 | Task 8 |
| INF-034 | `src/superclaude/pr_submit/fsm.py:551`, docstring of `run_validation_gates` (:542): replace `uv run ruff format --check` with the same pair of forms. Text only, no behaviour; `VALIDATION_GATES` (:533) and `MANDATORY_GATES` (:539) are untouched. | source.md:78 | Task 8 |
| INF-035 | `.github/workflows/README.md:20` names `.ruff-version`; lines 55, 58, 61 use `scripts/ruff.sh`. | source.md:82 | Task 10 |
| INF-036 | `docs/developer-guide/test-suite-and-ci.md:55` names the launcher commands. | source.md:83 | Task 10 |
| INF-037 | Not edited: `docs/designs/issue-watcher.md:97,841` and `docs/testing/v6.0.0/post-release-report.md:141` (dated records that quote 0.15.20). | source.md:84 | none |
| INF-038 | A tracked `.ruff-version` is the source | source.md:90 | Task 1 |
| INF-039 | Ruff leaves the `dev` extra; the two tests call C2 | source.md:93 | Task 6 |
| INF-040 | No guard test file | source.md:95 | Task 2 |
| INF-041 | Reformat with 0.17.7 in the same change as the switch | source.md:96 | none |
| INF-042 | edit docs and skill text first, run the format last so the final bytes are formatted | source.md:96 | Task 11 |
| INF-043 | delete the comment and `"ruff==0.15.20"`; no replacement; `[tool.ruff]` at :175-194 untouched | source.md:105 | Task 7 |
| INF-044 | Seven paths, formatted with `scripts/ruff.sh format --force-exclude <paths>` after every text edit above: | source.md:116 | Task 11 |
| INF-045 | `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py`. | source.md:116 | Task 11 |
| INF-046 | Baseline measured today at 0.17.7: `format --check src/ tests/` flags 6 files, `format --check .` flags 7; `check` passes on both scopes ("All checks passed!"). | source.md:116 | Task 11 |
| INF-047 | No `exclude` for `*.md` is added. | source.md:116 | none |
| INF-048 | Then `make sync-dev` (copies `src/` to the ignored `.claude/` mirrors; never stage `.claude/`). | source.md:116 | Task 11 |
| INF-049 | The one text change: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md:142` and `src/superclaude/templates/documents/release-spec-template.md:140`; the templates' own `grep -c '{{SC_PLACEHOLDER:'` still matches. | source.md:116 | Task 11 |
| INF-050 | Of the twelve files the issue names, six no longer exist, and `uv.lock` is not tracked (`.gitignore` lists it), so neither needs an edit. | source.md:116 | Task 12 |
| INF-051 | missing, empty, multi-line, `v0.17.7`, `0.17`, CRLF-only \| missing, empty, multi-line, `v`-prefixed and two-part values exit 2 with a message; a trailing CR or space is stripped and accepted | source.md:122 | Task 2 |
| INF-052 | exit 127, message names uv | source.md:123 | Task 2 |
| INF-053 | `uvx` fails; the gate is red, no fallback to PATH ruff (it would bring back the mismatch); open item: pre-warm the uv cache in the Coder image | source.md:124 | none |
| INF-054 | root comes from the script's real location | source.md:125 | Task 2 |
| INF-055 | untouched because of `--force-exclude` | source.md:127 | none |
| INF-056 | its own `.ruff-version` is old; CI checks the merge result; the mandatory pre-PR rebase (`CLAUDE.md`, Pre-PR checks, step 2) aligns both | source.md:128 | Task 12 |
| INF-057 | in a workspace with no dev extra it runs the PATH ruff; it equals the gate only while the image ruff equals `.ruff-version`; the contributor docs say so and the criterion text needs amending on the issue | source.md:129 | Task 12 |
| INF-058 | IronClaude pull request: change `.ruff-version`, run `scripts/ruff.sh format .` at that version, commit the file and the reformatted files together; CI is green only if the format matches. | source.md:133 | Task 12 |
| INF-059 | It merges to `integration` and reaches `master` by the normal release. | source.md:134 | Task 12 |
| INF-060 | Coder's image build then installs the version in IronClaude's `.ruff-version` as `/usr/local/bin/ruff` and fails its build if `ruff --version` differs; Coder's Renovate stops bumping ruff. | source.md:135 | Task 12 |
| INF-061 | How Coder fetches the file, and whether it needs a read token (the repository's `CLAUDE.md` calls it a private fork; a memory note says it is public), is UNVERIFIED. | source.md:135 | none |
| INF-062 | No contract check across repositories: CI cannot read Coder, and gates never read the PATH ruff. | source.md:135 | Task 2 |
| INF-063 | Disagreement windows: gates, none. A bare `ruff` on a workspace PATH differs from step 2 until the workspace image is rebuilt after step 3. | source.md:136 | Task 12 |
| INF-064 | If Coder bumps its own pin first, no IronClaude gate changes. | source.md:136 | none |
| INF-065 | Launcher prints the file's version \| `scripts/ruff.sh --version` \| `ruff 0.17.7` | source.md:142 | Task 2 |
| INF-066 | Launcher rejects a bad file \| copy `scripts/ruff.sh` and a `.ruff-version` containing `abc` to a temporary directory laid out as `<tmp>/scripts/ruff.sh`, run it \| exit 2 | source.md:143 | Task 2 |
| INF-067 | Single source \| `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile`; `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` \| both print nothing; `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2` | source.md:144 | Task 2 |
| INF-068 | Format, CI scope \| `scripts/ruff.sh format --check src/ tests/` \| exit 0 (baseline today: 6 files flagged) | source.md:145 | Task 11 |
| INF-069 | Format, whole repo \| `scripts/ruff.sh format --check .` \| exit 0 (baseline: 7) | source.md:146 | Task 11 |
| INF-070 | Lint \| `make lint` \| exit 0 | source.md:147 | Task 2 |
| INF-071 | Hook \| `uvx pre-commit run ruff-format --all-files`, then `git status --porcelain src/superclaude/cli/review/decide/eval/` \| exit 0, then no output | source.md:148 | Task 11 |
| INF-072 | Shell lint \| `uvx pre-commit run shellcheck --files scripts/ruff.sh` \| exit 0 | source.md:149 | Task 2 |
| INF-073 | Mode \| `git ls-files -s scripts/ruff.sh` \| `100755` | source.md:150 | Task 2 |
| INF-074 | Tests \| `uv run pytest tests/cli/eval/ tests/unit/test_cli_install.py -v` with no `.venv/bin/ruff` \| pass | source.md:151 | Task 11 |
| INF-075 | Sync \| `make sync-dev && make verify-sync` \| exit 0 | source.md:152 | Task 11 |
| INF-076 | Full suite \| `make test`, run alone, once \| pass, or any remaining failure shown to fail identically on a clean `origin/integration` copy | source.md:153 | Task 11 |
| INF-077 | CI \| the `lint` job on the pull request \| green | source.md:154 | Task 12 |
| INF-078 | VG-4 on an unrelated change \| the skill's VG-4 text in a worktree with and without `.ruff-version` \| passes in both forms | source.md:155 | Task 8 |
| INF-079 | the pull request body and result file state the option and reason (the coordinator copies them to the issue) | source.md:161 | Task 12 |
| INF-080 | Direction (needs the owner's confirmation, UNVERIFIED against the 2026-12-09 claim comment, which the issue text does not carry): if "Coder-derived" means Coder's process writes `.ruff-version` into IronClaude, sections 1 to 7 stay and only section 8 flips (Coder bumps first and its bot opens the IronClaude pull request with the reformat). | source.md:170 | none |
| INF-081 | First use of a version needs PyPI (CI and every machine); a PyPI outage turns the lint job red. | source.md:171 | Task 12 |
| INF-082 | `scripts/ruff.sh` is bash; Windows without Git Bash or WSL is unsupported (UNVERIFIED, no Windows host). | source.md:172 | none |
| INF-083 | The pre-commit and shellcheck rows need `uvx pre-commit`, because `pre-commit` and `shellcheck` are not installed in this workspace. | source.md:174 | none |
| INF-084 | Required: the hook task checks only what can be true when it ends (the config parses with `uvx pre-commit validate-config .pre-commit-config.yaml`, and `uvx pre-commit run ruff-format --files <one already formatted Python test file>` exits 0 and leaves that file and the frozen scorers unchanged) | source.md:192 | Task 5 |
| INF-085 | the `--all-files` run belongs to the reformat task, after the seven paths are formatted. | source.md:192 | Task 11 |
| INF-086 | Required: the CI task checks only local facts (the two workflow lines call the launcher, the file is valid YAML, `scripts/ruff.sh --version` prints `ruff 0.17.7`, the same text `ruff --version` prints in this Coder workspace). | source.md:193 | Task 3 |
| INF-087 | The job log is evidence for the pull request step and is recorded as an expected observation in the decision record, never as a task check. | source.md:193 | Task 12 |
| INF-088 | Required: the reformat task (the last task that changes files in `src/`, `tests/` and `repro/`) runs `make test` once, alone, in the background, keeps only the summary and failure lines, and shows every remaining failure to fail identically on a clean copy of `origin/integration`, named. | source.md:194 | Task 11 |
| INF-089 | Required: the VG-4 task also checks that the exact quoted command sits in the skill file, and the reformat task, after the format pass, runs the skill's two forms exactly as written: the `.ruff-version` form at the repository root (exit 0), and the fallback form in a temporary project that has no `.ruff-version` and lists `ruff==0.17.7` as its own dependency (exit 0). | source.md:195 | Task 11 |
| INF-090 | The launcher task must check `stat -c %a scripts/ruff.sh` prints `755`, and, after `git add scripts/ruff.sh`, that `git ls-files -s scripts/ruff.sh` prints a line starting `100755` | source.md:199 | Task 2 |
| INF-091 | The launcher task must check, on a temporary copy: the root resolved through a symlink and from another working directory, no `cd` in the script, exit 127 with uv named when `uvx` is not on PATH, and a 60-character bad value shown as its first 40 characters only. | source.md:200 | Task 2 |
| INF-092 | The test-file task and the VG-4 task each end with `scripts/ruff.sh format --check` on the Python files they edited, so the reformat task never inherits an unowned failure. | source.md:201 | none |
| INF-093 | The decision record task must require a named open item: the owner's confirmation of the direction of the version flow (section 11 item 1). | source.md:202 | Task 12 |
| INF-094 | The two ruff tests call the launcher, which needs `uvx` and a cached or downloadable ruff 0.17.7; the decision record lists this as an open item. | source.md:203 | Task 12 |
| INF-095 | The launcher accepts a trailing CR in `.ruff-version`, the skill text `$(cat .ruff-version)` does not; the decision record lists this as a known limit | source.md:204 | Task 12 |
| INF-096 | The decision record lists a re-run of both format checks after that rebase as an expected launch step. | source.md:205 | Task 12 |
| INF-097 | The reformat task's diff check names its baseline ("against the task-start snapshot"). | source.md:209 | Task 11 |
| INF-098 | Any task that adds a dependency edge the plan relies on says so with a `Depends on:` line (the dependency removal task depends on the hook task and the test task). | source.md:210 | none |
| INF-099 | prove "layout only" for `repro/boundary_fork_repro.py` by comparing the `ast.dump` of the file at `HEAD` with the working file. | source.md:211 | none |
| INF-100 | State the design's count of documentation files as three | source.md:212 | none |
| INF-101 | The reformat task stages nothing; the launch step stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never anything under `.claude/`. | source.md:213 | Task 11 |
