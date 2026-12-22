# Reflect report: pre-execution review of the regenerated issue 618 plan

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.745
citations_total: 214
citations_revalidated: 211
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review of the plan for issue 618 (one ruff version for the whole project). The first plan failed with 4 blocking findings, so it was regenerated; this review checks the new plan (12 tasks) against the same design. Two reviewers on different models read it, a debate merged their findings, a fault-finder probed the result, and two checkers re-read every cited line.
What each answer does: No answer needed from a person. The verdict is FAIL because of one blocking finding: the plan forbids any task from staging files (a constraint) while its first task needs one `git add` to prove a file's recorded mode. The next step repairs that on a copy of the plan (one sentence), then repairs the five Medium findings in one more pass and reviews once more.
Risks: If the plan were run as written, an executor would have to choose between breaking the constraint and failing the mode check; the reformat task would look for a skill line by its old line number after the reformat moved it; and the full test run could overlap other checks.

Report status is `partial` and not `success` because the checkers dropped three citations (two test-file line ranges and one plan line in findings D-5 and D-18; see Review process). The plan is not affected by those drops.

## Coverage summary

- Requirements parsed from the design: 8 (6 matched a task). `REQ-1` and `REQ-13` are reference tokens at `source.md:3`, not requirements of this design, so `coverage_pct` reads 0.75 without any plan gap.
- Requirements inferred from the design text: 101 (82 matched a task by word overlap). `coverage_pct_union` is 0.8073 and `S_dev_density` is 0.1927 (below the 0.20 escalation line). Nothing was dropped from the inferred set, so these values stand.
- `coverage_degraded: parsed-sparse` (101 inferred rows against 8 parsed rows), which forced the second review tier.
- Unmatched union rows: REQ-1, REQ-13, INF-004, INF-005, INF-007, INF-008, INF-012, INF-037, INF-041, INF-047, INF-053, INF-055, INF-061, INF-064, INF-080, INF-082, INF-083, INF-092, INF-098, INF-099, INF-100. The reviewers found that most are carried by plan text the word-overlap matcher missed; the real gaps by content are the unchecked spec rules (INF-008, INF-047, D-14) and the documentation-file count (INF-100, D-15).

## Inferred requirements (Pass 2)

All 101 rows were re-read against `source.md` by an independent checker (and by a script before that): 101 matched, 0 dropped. The "match result" column is the best word-overlap fit to a plan task, not a verdict. INF-001 to INF-083 are the rows of the first review (source lines 1 to 184 are unchanged); INF-084 to INF-101 come from the Revision 1 section.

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

## Deviations

Totals: 20 findings. Grade by the first word of each headline: 1 Blocking, 5 Medium, 14 Note. All are classified Drift (the plan states a check or rule that cannot be carried out as written, or leaves a spec item unchecked). Authorized expansion 0, Necessary deviation 0, Regression 0. Verdict: FAIL.

Citation shorthand: `plan:N` is a line of `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md` (238 lines); `spec:N` a line of `source.md` in the same folder (213 lines); `impl:N`, `qa:N`, `mw:N` lines of `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`, its `refs/qa.md` and `refs/managed-workspace.md`; `SKILL.md:N` a line of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`. Debate confidence is in brackets; rows D-3 to D-6 and D-17 to D-20 come from the fault-finder probe and were not debated.

### Deviation D-1: Blocking (Decision): the no-staging constraint contradicts Task 2's mode check

- **Location:** plan:28 with plan:59
- **Mapped tasklist item:** Task 2 (constraint of the whole plan)
- **Spec section:** spec:199 (finding M5), spec:213
- **Evidence:** plan:28 says "No task stages or commits anything"; plan:59 runs `git add scripts/ruff.sh` before `git ls-files -s` can print `100755`, which spec:199 requires. spec:213 limits "stages nothing" to the reformat task and plan:212 repeats it, so plan:28 widened the rule. An executor obeying plan:28 cannot meet plan:59 (qa:49); one meeting plan:59 breaches a quoted Constraints item (impl:114, qa:9). [HIGH, 58%; Blocking against Medium 55 to 62 percent]
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): an acceptance check and a constraint of the same plan cannot both be satisfied; correcting the text changes a named check.
- **Default remediation:** add "except the one `git add scripts/ruff.sh` that Task 2's mode check needs" to plan:28, naming only that file.

### Deviation D-2: Medium: Task 11 looks for the VG-4 item "on line 356" after it reformats that file

- **Location:** plan:221
- **Mapped tasklist item:** Task 11 (and Task 8)
- **Spec section:** spec:195 (finding B4)
- **Evidence:** plan:221 runs the two VG-4 forms "taken exactly as written on line 356" of `SKILL.md`; plan:212 reformats that file first. The fence at SKILL.md:97-154 has trailing commas and a line over 88 characters (:145), so the item moves (estimate +10 to +21 lines, not run). SKILL.md:356 is the only line with "VG-4". [MEDIUM, 70%]
- **Classification:** drift
- **Classification rationale:** Medium: the full commands are written out at plan:221, so a run can recover; B4 is partly resolved.
- **Default remediation:** locate the item by its `**VG-4**` text, and make Task 8 keep the list number and bold marker.

### Deviation D-3: Medium: temporary directory and project locations are unstated

- **Location:** plan:61, 64, 221
- **Mapped tasklist item:** Tasks 2 and 11
- **Spec section:** spec:143, spec:155
- **Evidence:** the plan names no location; `pyproject.toml:180-183` excludes `.dev/`, so a probe project under the package can make the format check report "no files" and pass vacuously. [MEDIUM, not debated]
- **Classification:** drift
- **Classification rationale:** Medium: a real weakness that no named decision rests on.
- **Default remediation:** require `mktemp -d` under `/tmp`, outside the worktree, deleted after the check.

### Deviation D-4: Medium: the new docstring is not checked against the static-grep test

- **Location:** plan:168, 174
- **Mapped tasklist item:** Task 8
- **Spec section:** spec:78 (C7)
- **Evidence:** `tests/pr_submit/test_static_grep.py:47` lists `fsm.py` in `CORE_PURE_FILES` and `:136-147` fail on the words `gh` or `git`; Task 8 runs only two other test files, so a bad docstring fails first in Task 11's `make test` (plan:223), where a fix breaks the seven-path limit (plan:218). [MEDIUM, not debated]
- **Classification:** drift
- **Classification rationale:** Medium: a real failure path in plan order.
- **Default remediation:** forbid the two words in the new docstring text and add that test file to plan:174.

### Deviation D-5: Medium: a background `make test` can overlap the other Task 11 checks

- **Location:** plan:223
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:153
- **Evidence:** while `make test` runs, the ruff tests write probe files (`tests/cli/eval/test_claude_process_adapter.py:428-450`, probe directory under `tests/cli/eval/`) and the hook-sync test rewrites hook files in place; other Task 11 commands run in that window can fail for no real reason (Makefile:13-15, plan:217-223). [MEDIUM, not debated] The checkers dropped the citations `tests/cli/eval/test_ban_import_rule.py:36` and `:58-71` (the writes are at :108-111 and :150-152).
- **Classification:** drift
- **Classification rationale:** Medium: a real interaction weakness.
- **Default remediation:** start `make test` only after every other bullet of the task has passed and run nothing else until it exits.

### Deviation D-6: Medium: no method for the clean copy of `origin/integration`

- **Location:** plan:223
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:153, spec:194
- **Evidence:** neither plan nor spec names a method; a `git archive` copy has no `.claude/` mirrors (`.gitignore:134`) and audit tests assert parity with them (`.github/workflows/test.yml:32-38`); the project rule forbids a raw `git worktree add`. [MEDIUM, 72% on the missing method]
- **Classification:** drift
- **Classification rationale:** Medium: the remaining-failure proof cannot be produced reliably as written.
- **Default remediation:** name `git archive` into `mktemp -d` under `/tmp`, run `make sync-dev` there, compare only the failing tests.

### Deviation D-7: Note: Task 8 omits Task 2 from its dependency line

- **Location:** plan:164
- **Mapped tasklist item:** Task 8
- **Spec section:** spec:207, spec:210
- **Evidence:** plan:164 says `Depends on: Task 1`; plan:174 runs `scripts/ruff.sh` from Task 2. The executor ignores `Depends on:` lines and runs in source order (impl:100, impl:118). [LOW, 82%]
- **Classification:** drift
- **Classification rationale:** Note: wording; no run can fail.
- **Default remediation:** `Depends on: Task 1, Task 2`.

### Deviation D-8: Note: Task 5's check and Task 6's edit share a test file

- **Location:** plan:123, 130, 134
- **Mapped tasklist item:** Tasks 5 and 6
- **Spec section:** n/a
- **Evidence:** plan:123 expects a clean `git status` on `tests/cli/eval/test_ban_import_rule.py`; plan:134 edits it; both tasks depend only on Task 2 (plan:100, 130). File order makes Task 5 pass. [LOW, 75%]
- **Classification:** drift
- **Classification rationale:** Note: latent ordering hazard.
- **Default remediation:** use a formatted test file that no task edits.

### Deviation D-9: Note: the "no letter Z" check can fail on a random temporary name

- **Location:** plan:62
- **Mapped tasklist item:** Task 2
- **Spec section:** spec:44
- **Evidence:** plan:50 puts the file path in the stderr line; plan:62 forbids the letter Z in that line; a random `mktemp` name holds an uppercase Z about 15 percent of the time (tool knowledge). [LOW, 65%]
- **Classification:** drift
- **Classification rationale:** Note: a flaky check, rerunnable.
- **Default remediation:** assert on the value text, not the whole line.

### Deviation D-10: Note: the shell-lint fallback names the package, not its executable

- **Location:** plan:66
- **Mapped tasklist item:** Task 2
- **Spec section:** spec:149
- **Evidence:** `shellcheck_py-0.9.0.6.dist-info/RECORD` line 1 in the uv cache lists only `scripts/shellcheck`; the hook is at `.pre-commit-config.yaml:119-124`. [LOW, 90%]
- **Classification:** drift
- **Classification rationale:** Note: only the fallback path fails.
- **Default remediation:** `uvx --from shellcheck-py shellcheck --severity=warning scripts/ruff.sh`.

### Deviation D-11: Note: the evidence log path lacks "in this package"; the seven-path scope is unstated

- **Location:** plan:218, 221, 229
- **Mapped tasklist item:** Task 11
- **Spec section:** n/a
- **Evidence:** plan:221 writes `./artifacts/t11-vg4-forms.log`; plan:229 says "in this package". The package `artifacts/` folder is the ledger, outside product paths (mw:33, impl:140); `.gitignore:86` ignores a root-level `*.log` and `:92` keeps the package log. [LOW, 72%]
- **Classification:** drift
- **Classification rationale:** Note: wording ambiguity; the first reviewer's Blocking grade and the second reviewer's root-folder claim were both withdrawn.
- **Default remediation:** say "in this package" at plan:221 and "among product paths, the package folder excluded" at plan:218.

### Deviation D-12: Note: the expected job-log observation conflicts with the spec

- **Location:** plan:229, 235
- **Mapped tasklist item:** Task 12
- **Spec section:** spec:154, spec:193
- **Evidence:** the record must say the `lint` job log "shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7"; spec:193 says that log does not show the version; spec:154 expects "green". [LOW, 75%]
- **Classification:** drift
- **Classification rationale:** Note: text in a record, no check can fail on it.
- **Default remediation:** say the job is green and runs `scripts/ruff.sh` in both steps; drop "at ruff 0.17.7".

### Deviation D-13: Note: no `ruff check` on the two edited test files

- **Location:** plan:136, 144
- **Mapped tasklist item:** Task 6
- **Spec section:** spec:201
- **Evidence:** `import sys` at `tests/cli/eval/test_claude_process_adapter.py:45` becomes unused (uses at :437 and :468 are replaced); Task 11 runs `check src/ tests/` (plan:217); plan:136 states the removal condition; E501 is ignored (`pyproject.toml:199`). [LOW, 68%]
- **Classification:** drift
- **Classification rationale:** Note: caught later by Task 11.
- **Default remediation:** add `scripts/ruff.sh check` on the two files to plan:144.

### Deviation D-14: Note: three spec rules have no direct acceptance bullet

- **Location:** plan:52, 54, 157
- **Mapped tasklist item:** Tasks 2 and 7
- **Spec section:** spec:15, spec:39, spec:46
- **Evidence:** no environment override, nothing written into the repository, no Markdown exclude; plan:157 checks only `[tool.ruff.format] exclude` while `extend-exclude` is at `pyproject.toml:180-183`. The Constraints (plan:20, 22) and task instructions reach the reviewer (qa:52). [LOW, 70%]
- **Classification:** drift
- **Classification rationale:** Note: covered by the review contract, not by a bullet.
- **Default remediation:** add one grep per rule.

### Deviation D-15: Note: the documentation-file count of three is not stated

- **Location:** plan (whole), spec:16
- **Mapped tasklist item:** Tasks 9 and 10
- **Spec section:** spec:212
- **Evidence:** spec:212 asks for the count three; spec:16 and spec:30 still say "four". [LOW, 90%]
- **Classification:** drift
- **Classification rationale:** Note: a "when it costs nothing" item.
- **Default remediation:** state three in Task 9 or 10.

### Deviation D-16: Note: line-number anchors move when earlier tasks edit the same file

- **Location:** plan:89, 150, 157, 191, 197, 202
- **Mapped tasklist item:** Tasks 4, 7, 9, 10
- **Spec section:** n/a
- **Evidence:** README line 20 is edited before the "lines 55, 58 and 61" hit check; deleting `pyproject.toml:50-54` shifts the ruff tables by five lines; Makefile numbers are read before the `RUFF :=` insert; `CONTRIBUTING.md` gains lines before the section "from line 50". The bullets use `grep` and `make -n`, so they pass. [LOW, 75%]
- **Classification:** drift
- **Classification rationale:** Note: wording.
- **Default remediation:** write "before the edit" beside each number.

### Deviation D-17: Note: the baseline of flagged files is not re-measured before the reformat

- **Location:** plan:212
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:116
- **Evidence:** plan:212 and plan:229 give 6 and 7 flagged files as measured earlier and admit a change after the rebase. [LOW, not debated]
- **Classification:** drift
- **Classification rationale:** Note: hardening.
- **Default remediation:** start Task 11 with `scripts/ruff.sh format --check .` and stop if any path outside the seven is flagged.

### Deviation D-18: Note: a `grep -c` bullet prints 0 but exits 1

- **Location:** plan:40
- **Mapped tasklist item:** Task 1
- **Spec section:** n/a
- **Evidence:** plan:40 expects the count `0` from `grep -c`, which exits 1 for a zero count; chained bullets read Task 1 as failed. The checkers dropped the citation of plan:41 (it is the `git check-ignore` bullet). [LOW, not debated]
- **Classification:** drift
- **Classification rationale:** Note: wording.
- **Default remediation:** write "prints 0 (grep exits 1 here, which is the expected result)".

### Deviation D-19: Note: the all-files hook run can rewrite files after the seven-path check

- **Location:** plan:217-220
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:148
- **Evidence:** plan:220 runs the formatter hook (it rewrites unformatted files and exits 1); plan:218, listed before it, would not see a rewrite outside the seven paths. [LOW, not debated]
- **Classification:** drift
- **Classification rationale:** Note: ordering of bullets.
- **Default remediation:** judge plan:218 after every other bullet of the task.

### Deviation D-20: Note: hook runs need the clone cache or the network; `make lint` runs `lint-architecture` first

- **Location:** plan:66, 95, 122-124
- **Mapped tasklist item:** Tasks 2, 4, 5
- **Spec section:** spec:124
- **Evidence:** `pre-commit run <id>` resolves every remote repo of the config (`.pre-commit-config.yaml:6, 39, 119`); `Makefile:48` makes `lint` depend on `lint-architecture`, which no one read or ran. [LOW, not debated]
- **Classification:** drift
- **Classification rationale:** Note: environment dependence.
- **Default remediation:** record a check as BLOCKED, never as passed, when neither cache nor network is available; name `lint-architecture` at plan:95.

## Review process

- Tier 2. The first single-agent card was calibrated at 0.56 and forced the second tier (three or more domains touched, and the coverage was degraded as "parsed-sparse").
- The shared review panel could not run (`ExclusionExhausted` with the executor's model class excluded), so the older rotation ran: a haiku reviewer (analyzer lens, calibrated 0.69) and an opus reviewer (qa lens, calibrated 0.80), each calibrated blind by a sonnet-class calibrator.
- Debate: 24 points, all agreed after round 2 (convergence 1.00, threshold 0.80); thin margins on D-1 and D-2. The second reviewer's report won the base (combined 0.9157 against 0.7745, margin 14.1 percent, no tiebreaker). The probe covered 24 invariants: 0 high-risk gaps, 4 medium (D-3 to D-6), 10 low.
- Evidence check: 214 citations (113 in the findings, 101 requirement quotes). 211 re-read, 3 dropped (`tests/cli/eval/test_ban_import_rule.py:36`, `tests/cli/eval/test_ban_import_rule.py:58-71`, `plan:41`); zero-drop flag false; status partial. `citations_dropped_extrapolated` is 3.
- Merge method `adversarial` (merged verdict on disk at `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpecRev1-20261222031129/adversarial/merged-verdict.yaml`, two calibrated cards in `reviewer-cards/`).
- Earlier findings of the first review: 9 resolved, B4 and M5 partly resolved (D-2 and D-1).
- Withdrawn in the debate: the first reviewer's Blocking grade on the evidence log; the second reviewer's claim that a root-level log would be staged; its grades on its own rows 3 to 6 and 8 to 14.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 214` = 0.00

## Recommendations

### Recommendation R-1: Add an exception for Task 2's `git add` to the no-staging constraint

- **File:** /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md
- **Change:** at plan:28 add "except the one `git add scripts/ruff.sh` that Task 2's mode check needs", naming only that file.
- **Verifier:** Grep of the plan shows the exception at the constraint, and plan:59 still names `git add scripts/ruff.sh`.
- **Linked deviation(s):** D-1
- **Priority:** P0

### Recommendation R-2: Locate the VG-4 item by its marker and keep the marker

- **File:** the same plan file (Tasks 8 and 11)
- **Change:** at plan:221 replace "on line 356" with "the item that begins `**VG-4**`"; at plan:166 add "keep the list number and the bold `**VG-4**` marker"; at plan:173 add `grep -c '\*\*VG-4\*\*' <skill file>` prints 1; add `tests/pr_submit/test_static_grep.py` to plan:174 and the words-`git`-and-`gh` rule to plan:168.
- **Verifier:** Grep of the plan finds no "on line 356" in Task 11.
- **Linked deviation(s):** D-2, D-4
- **Priority:** P1

### Recommendation R-3: Fix where temporary projects live and how `make test` runs

- **File:** the same plan file (Tasks 2 and 11)
- **Change:** `mktemp -d` under `/tmp` for every temporary directory (plan:61, 64, 221); run `make test` last and alone (plan:223); name the clean-copy method (`git archive` into `/tmp`, then `make sync-dev`).
- **Verifier:** each of those bullets names the location or the order.
- **Linked deviation(s):** D-3, D-5, D-6
- **Priority:** P1

### Recommendation R-4: Tidy wording, dependencies and anchors

- **File:** the same plan file
- **Change:** D-7 to D-20 as listed in the findings; notes are not repaired by the plan workflow, so do these only if the plan is edited anyway.
- **Verifier:** re-read of the touched bullets.
- **Linked deviation(s):** D-7 to D-20
- **Priority:** P2
