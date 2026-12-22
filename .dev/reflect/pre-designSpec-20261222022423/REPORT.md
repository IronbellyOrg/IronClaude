# Reflect report: pre-execution review of the issue 618 plan

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.72
citations_total: 150
citations_revalidated: 149
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: The plan that turns the issue 618 design (one ruff version for the whole project) into 12 tasks was checked against that design before any code is written. Two reviewers on different models read it, a debate merged their findings, and two checkers re-read every cited line.
What each answer does: No answer needed from a person. The verdict is FAIL because four checks the plan asks for cannot run at the point where the plan asks for them. The next step repairs those four on a copy of the plan and reviews it again; the medium findings are repaired in one later pass.
Risks: If the plan were run as written, Task 5 and Task 3 could never pass their own checks, nothing would run the full test suite, and a wrongly written format-gate command in the pull-request skill would pass every check.

Report status is `partial` and not `success` because the checkers dropped one citation (finding D-9, see Review process). The plan is not affected by that drop.

## Coverage summary

- Requirements parsed from the design: 8 (6 matched a task). `REQ-1` and `REQ-13` are reference tokens from `source.md:3` (they point to the brainstorm file), not requirements of this design, so `coverage_pct` reads 0.75 without any plan gap.
- Requirements inferred from the design text: 83 (73 matched a task). `coverage_pct_union` is 0.8681 and `S_dev_density` is 0.1319. Nothing was dropped from the inferred set, so these values stand.
- `coverage_degraded: parsed-sparse` (83 inferred rows against 8 parsed rows), which forced the second review tier.
- Unmatched union rows: REQ-1, REQ-13, INF-002, INF-004, INF-005, INF-007, INF-037, INF-053, INF-056, INF-076, INF-081, INF-082. Two are real gaps by content: no task runs the full suite (INF-076, finding D-3) and the one-line version-file format is only loosely checked (INF-007).

## Inferred requirements (Pass 2)

All 83 rows were re-read against `source.md` by an independent checker: 83 matched, 0 dropped. The "match result" column is the best lexical fit to a plan task, not a verdict.

| id | quote | citation | match result |
|----|-------|----------|--------------|
| INF-001 | One thing needs the owner's confirmation before merge: the direction of the version flow (IronClaude's file is the source and Coder follows it, not the other way round) | source.md:10 | Task 12 |
| INF-002 | Make local runs, pre-commit, CI, the tests and the `/sc:pr-submit` format gate use the same ruff version, named in one place, with Markdown kept in the formatter's scope | source.md:15 | none |
| INF-003 | coordinator decision: `repro/boundary_fork_repro.py` is reformatted too, layout only | source.md:15 | Task 12 |
| INF-004 | In scope: `.ruff-version`, `scripts/ruff.sh`, `pyproject.toml`, `.pre-commit-config.yaml`, `.github/workflows/test.yml`, `Makefile`, two test files, one docstring, the `/sc:pr-submit` skill text, four documentation files, and the reformat of seven files. | source.md:16 | none |
| INF-005 | Out of scope: any edit to the private Coder repository (section 8 describes its change); lint-rule selection; widening CI beyond `src/ tests/` | source.md:17 | none |
| INF-006 | Nothing depends on the ruff on PATH or in the venv. | source.md:33 | Task 6 |
| INF-007 | One line, `<major>.<minor>.<patch>` (digits only) and a newline. | source.md:38 | none |
| INF-008 | No other file or environment variable names a ruff version (no `RUFF_VERSION` override: a second input would be a second source). | source.md:39 | Task 2 |
| INF-009 | Mode 100755 in git (`git ls-files -s scripts/ruff.sh` prints `100755`); `set -euo pipefail`; | source.md:42 | Task 2 |
| INF-010 | passes shellcheck at `--severity=warning` (the repository's hook, `.pre-commit-config.yaml` shellcheck entry). | source.md:42 | Task 2 |
| INF-011 | Root: the parent of the script's own directory, resolved from `${BASH_SOURCE[0]}`; the script never changes directory, so ruff's config discovery still starts from the caller's directory. | source.md:43 | Task 2 |
| INF-012 | Because the root comes from the script's location, a copy of the script plus a `.ruff-version` in any directory works (used by the negative tests in section 9). | source.md:43 | Task 2 |
| INF-013 | Version: read C1, strip trailing whitespace and CR; reject anything that is not `^[0-9]+\.[0-9]+\.[0-9]+$`, an empty file, or a missing file, with exit code 2 and a stderr message that names the path and the offending value (first 40 characters). | source.md:44 | Task 2 |
| INF-014 | shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one. | source.md:44 | Task 2 |
| INF-015 | Run: `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no flag, and exit code, stdout and stderr are ruff's. | source.md:45 | Task 2 |
| INF-016 | If `uvx` is not on PATH it exits 127 with a message that names uv as the requirement. | source.md:45 | Task 2 |
| INF-017 | Writes nothing to the repository (ruff's own `.ruff_cache/` is git-ignored, `.gitignore:184`). | source.md:46 | Task 2 |
| INF-018 | Replaces `.pre-commit-config.yaml:126-134` (stale comment that names a missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repo, `rev: v0.15.20`). | source.md:49 | Task 5 |
| INF-019 | # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named). | source.md:52 | Task 5 |
| INF-020 | entry: scripts/ruff.sh | source.md:57 | Task 5 |
| INF-021 | args: [format, --force-exclude] | source.md:58 | Task 5 |
| INF-022 | language: script | source.md:59 | Task 5 |
| INF-023 | files: '^(src\|tests)/.*\.(py\|pyi\|md)$' | source.md:60 | Task 5 |
| INF-024 | `pass_filenames` stays at its default (true): pre-commit appends the staged file names. | source.md:63 | Task 5 |
| INF-025 | `--force-exclude` is required: measured today, `uvx ruff@0.17.7 format --check src/superclaude/cli/review/decide/eval/_proc.py` exits 1 (it would reformat a frozen scorer), and with `--force-exclude` it exits 0. | source.md:63 | Task 2 |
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
| INF-041 | Reformat with 0.17.7 in the same change as the switch | source.md:96 | Task 3 |
| INF-042 | edit docs and skill text first, run the format last so the final bytes are formatted | source.md:96 | Task 11 |
| INF-043 | delete the comment and `"ruff==0.15.20"`; no replacement; `[tool.ruff]` at :175-194 untouched | source.md:105 | Task 7 |
| INF-044 | Seven paths, formatted with `scripts/ruff.sh format --force-exclude <paths>` after every text edit above: | source.md:116 | Task 11 |
| INF-045 | `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py`. | source.md:116 | Task 11 |
| INF-046 | Baseline measured today at 0.17.7: `format --check src/ tests/` flags 6 files, `format --check .` flags 7; `check` passes on both scopes ("All checks passed!"). | source.md:116 | Task 11 |
| INF-047 | No `exclude` for `*.md` is added. | source.md:116 | Task 2 |
| INF-048 | Then `make sync-dev` (copies `src/` to the ignored `.claude/` mirrors; never stage `.claude/`). | source.md:116 | Task 11 |
| INF-049 | The one text change: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md:142` and `src/superclaude/templates/documents/release-spec-template.md:140`; the templates' own `grep -c '{{SC_PLACEHOLDER:'` still matches. | source.md:116 | Task 11 |
| INF-050 | Of the twelve files the issue names, six no longer exist, and `uv.lock` is not tracked (`.gitignore` lists it), so neither needs an edit. | source.md:116 | Task 12 |
| INF-051 | missing, empty, multi-line, `v0.17.7`, `0.17`, CRLF-only \| missing, empty, multi-line, `v`-prefixed and two-part values exit 2 with a message; a trailing CR or space is stripped and accepted | source.md:122 | Task 2 |
| INF-052 | exit 127, message names uv | source.md:123 | Task 2 |
| INF-053 | `uvx` fails; the gate is red, no fallback to PATH ruff (it would bring back the mismatch); open item: pre-warm the uv cache in the Coder image | source.md:124 | none |
| INF-054 | root comes from the script's real location | source.md:125 | Task 2 |
| INF-055 | untouched because of `--force-exclude` | source.md:127 | Task 11 |
| INF-056 | its own `.ruff-version` is old; CI checks the merge result; the mandatory pre-PR rebase (`CLAUDE.md`, Pre-PR checks, step 2) aligns both | source.md:128 | none |
| INF-057 | in a workspace with no dev extra it runs the PATH ruff; it equals the gate only while the image ruff equals `.ruff-version`; the contributor docs say so and the criterion text needs amending on the issue | source.md:129 | Task 12 |
| INF-058 | IronClaude pull request: change `.ruff-version`, run `scripts/ruff.sh format .` at that version, commit the file and the reformatted files together; CI is green only if the format matches. | source.md:133 | Task 12 |
| INF-059 | It merges to `integration` and reaches `master` by the normal release. | source.md:134 | Task 12 |
| INF-060 | Coder's image build then installs the version in IronClaude's `.ruff-version` as `/usr/local/bin/ruff` and fails its build if `ruff --version` differs; Coder's Renovate stops bumping ruff. | source.md:135 | Task 12 |
| INF-061 | How Coder fetches the file, and whether it needs a read token (the repository's `CLAUDE.md` calls it a private fork; a memory note says it is public), is UNVERIFIED. | source.md:135 | Task 12 |
| INF-062 | No contract check across repositories: CI cannot read Coder, and gates never read the PATH ruff. | source.md:135 | Task 12 |
| INF-063 | Disagreement windows: gates, none. A bare `ruff` on a workspace PATH differs from step 2 until the workspace image is rebuilt after step 3. | source.md:136 | Task 12 |
| INF-064 | If Coder bumps its own pin first, no IronClaude gate changes. | source.md:136 | Task 12 |
| INF-065 | Launcher prints the file's version \| `scripts/ruff.sh --version` \| `ruff 0.17.7` | source.md:142 | Task 2 |
| INF-066 | Launcher rejects a bad file \| copy `scripts/ruff.sh` and a `.ruff-version` containing `abc` to a temporary directory laid out as `<tmp>/scripts/ruff.sh`, run it \| exit 2 | source.md:143 | Task 2 |
| INF-067 | Single source \| `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile`; `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` \| both print nothing; `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2` | source.md:144 | Task 2 |
| INF-068 | Format, CI scope \| `scripts/ruff.sh format --check src/ tests/` \| exit 0 (baseline today: 6 files flagged) | source.md:145 | Task 11 |
| INF-069 | Format, whole repo \| `scripts/ruff.sh format --check .` \| exit 0 (baseline: 7) | source.md:146 | Task 11 |
| INF-070 | Lint \| `make lint` \| exit 0 | source.md:147 | Task 3 |
| INF-071 | Hook \| `uvx pre-commit run ruff-format --all-files`, then `git status --porcelain src/superclaude/cli/review/decide/eval/` \| exit 0, then no output | source.md:148 | Task 2 |
| INF-072 | Shell lint \| `uvx pre-commit run shellcheck --files scripts/ruff.sh` \| exit 0 | source.md:149 | Task 2 |
| INF-073 | Mode \| `git ls-files -s scripts/ruff.sh` \| `100755` | source.md:150 | Task 2 |
| INF-074 | Tests \| `uv run pytest tests/cli/eval/ tests/unit/test_cli_install.py -v` with no `.venv/bin/ruff` \| pass | source.md:151 | Task 11 |
| INF-075 | Sync \| `make sync-dev && make verify-sync` \| exit 0 | source.md:152 | Task 11 |
| INF-076 | Full suite \| `make test`, run alone, once \| pass, or any remaining failure shown to fail identically on a clean `origin/integration` copy | source.md:153 | none |
| INF-077 | CI \| the `lint` job on the pull request \| green | source.md:154 | Task 3 |
| INF-078 | VG-4 on an unrelated change \| the skill's VG-4 text in a worktree with and without `.ruff-version` \| passes in both forms | source.md:155 | Task 8 |
| INF-079 | the pull request body and result file state the option and reason (the coordinator copies them to the issue) | source.md:161 | Task 12 |
| INF-080 | Direction (needs the owner's confirmation, UNVERIFIED against the 2026-12-09 claim comment, which the issue text does not carry): if "Coder-derived" means Coder's process writes `.ruff-version` into IronClaude, sections 1 to 7 stay and only section 8 flips (Coder bumps first and its bot opens the IronClaude pull request with the reformat). | source.md:170 | Task 12 |
| INF-081 | First use of a version needs PyPI (CI and every machine); a PyPI outage turns the lint job red. | source.md:171 | none |
| INF-082 | `scripts/ruff.sh` is bash; Windows without Git Bash or WSL is unsupported (UNVERIFIED, no Windows host). | source.md:172 | none |
| INF-083 | The pre-commit and shellcheck rows need `uvx pre-commit`, because `pre-commit` and `shellcheck` are not installed in this workspace. | source.md:174 | Task 5 |

## Deviations

Totals: 19 findings. Grade by the first word of each headline: 4 Blocking, 7 Medium, 8 Note. All are classified Drift (the plan does not carry out, or cannot check, something the design states). Authorized expansion 0, Necessary deviation 0, Regression 0. Verdict: FAIL.

Citation shorthand: `plan:N` is a line of `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md`; `spec:N` is a line of `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md`. Debate confidence is in brackets.

### Deviation D-1: Blocking (Decision): Task 5's hook check runs before the reformat task

- **Location:** plan:116
- **Mapped tasklist item:** Task 5 (reformat is Task 11)
- **Spec section:** verification plan, spec:145, 148 and the hook design, spec:96
- **Evidence:** the bullet needs `uvx pre-commit run ruff-format --all-files` to exit 0 "after the reformat task" (plan:116); Task 5 depends only on Task 2 (plan:94); the reformat is Task 11 (plan:199, 201). The hook pattern at plan:107 matches `src/**/*.md`, so an early run also reformats `SKILL.md` before Task 8 edits it (plan:157).
- **Classification:** drift
- **Classification rationale:** the acceptance check for Task 5 cannot pass at Task 5. Grade Blocking (Decision): it names a check the executor must pass at a point where it cannot. [HIGH, 63%, both reviewers agree]
- **Default remediation:** move the `--all-files` bullet from Task 5 to Task 11 and keep a config-only check in Task 5.

### Deviation D-2: Blocking (Decision): Task 3's last check needs a pull-request job log that does not exist yet

- **Location:** plan:77
- **Mapped tasklist item:** Task 3
- **Spec section:** CI step design, spec:154, 180
- **Evidence:** plan:67-77 ask for a pull-request job log; none exists when Task 3 completes, and a log that "shows `scripts/ruff.sh`" does not prove version 0.17.7. [MEDIUM, 84%]
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the acceptance check of Task 3 cannot be run at its scheduled point.
- **Default remediation:** replace it with a local check (`scripts/ruff.sh --version` prints `ruff 0.17.7`) and leave the job-log check to the pull-request step.

### Deviation D-3: Blocking (Missing): no task runs the full test suite

- **Location:** plan:149, 166, 211
- **Mapped tasklist item:** none (should be Task 11)
- **Spec section:** verification plan, spec:153, 173
- **Evidence:** spec:153 names `make test` and spec:173 makes it the safety net for ruff callers the search missed; the plan has no `make test` anywhere (checker confirmed by search); plan:134, 149, 211 are the nearest checks. [MEDIUM, 83%]
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): a required check named by the design is absent in substance; it is what proves that removing ruff from the dev extra breaks nothing else.
- **Default remediation:** add one `make test` run, alone, to Task 11 with the clean-base comparison for any failure.

### Deviation D-4: Blocking (Missing): the format gate in the pull-request skill is never exercised in both forms

- **Location:** plan:164-166
- **Mapped tasklist item:** Task 8
- **Spec section:** spec:155, 165, 182 (second clause of the issue criterion)
- **Evidence:** Task 8's third bullet says the fallback "still runs" because its text is unchanged, which is circular; a wrongly quoted `uvx "ruff@$(cat .ruff-version)"` at plan:157 passes every Task 8 bullet. [HIGH, 78%]
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): the check for the second clause of the issue's acceptance criterion is absent in substance.
- **Default remediation:** run the gate command once with the version file present and once without, on an unrelated change.

### Deviation D-5: Medium: nothing checks that git records the launcher as executable

- **Location:** plan:57
- **Mapped tasklist item:** Task 2
- **Spec section:** spec:42, 92, 150
- **Evidence:** Task 2 checks only `test -x` (plan:45, 57); spec:150 wants `git ls-files -s scripts/ruff.sh` to print `100755`. A `100644` commit makes both CI ruff steps exit 126. [MEDIUM, 78%]
- **Classification:** drift
- **Classification rationale:** a real weakness in a check, not tied to a named decision; staging the file is the launch step's job.
- **Default remediation:** add `stat -c %a scripts/ruff.sh` printing 755 to Task 2, and name the mode check in the launch step.

### Deviation D-6: Medium: launcher behaviours the design states have no check

- **Location:** plan:48-50, 57-60
- **Mapped tasklist item:** Task 2
- **Spec section:** spec:43, 44, 45, 123, 125
- **Evidence:** root resolved through a symlink, no change of directory, exit 127 when `uvx` is missing, the 40-character value in the message: none has a bullet. A launcher with an unresolved `dirname` passes every Task 2 bullet. [MEDIUM, 82%]
- **Classification:** drift
- **Classification rationale:** Medium: a real weakness that no named decision rests on.
- **Default remediation:** add one run per behaviour against a temporary copy of the script.

### Deviation D-7: Medium: no task checks the format of the Python files Tasks 6 and 8 edit

- **Location:** plan:126-128, 159, 203, 208
- **Mapped tasklist item:** Tasks 6, 8, 11
- **Spec section:** verification plan, spec:145-148
- **Evidence:** Task 11 formats seven fixed paths yet requires `format --check src/ tests/` to exit 0; an unformatted edit from Task 6 or 8 would fail it with no owner (invariant INV-013). [MEDIUM, 63%]
- **Classification:** drift
- **Classification rationale:** Medium: a real weakness in task ownership.
- **Default remediation:** add `scripts/ruff.sh format --check <edited files>` to Tasks 6 and 8.

### Deviation D-8: Medium: Task 12 can drop the owner-confirmation item and still pass

- **Location:** plan:218, 223-225
- **Mapped tasklist item:** Task 12
- **Spec section:** spec:10, 170
- **Evidence:** the record needs an "open items" heading, not the owner-confirmation item for the direction of the version flow. Unresolved in the debate: one reviewer holds plan:218 already delivers the content, the other that plan:223 cannot catch its omission. [MEDIUM, 50%, unresolved]
- **Classification:** drift
- **Classification rationale:** Medium: a check that is too weak, not a missing decision.
- **Default remediation:** name the item in Task 12's acceptance bullet.

### Deviation D-9: Medium: the two ruff tests now need the uv cache or the package index

- **Location:** plan:126-128
- **Mapped tasklist item:** Task 6
- **Spec section:** spec:33 (nothing depends on the ruff on PATH)
- **Evidence:** after Task 6 the tests call the launcher, which fetches ruff through uv; an offline `make test` depends on that and no bullet covers it (invariant INV-015). The anchor `test.yml:10-30` first given for the CI job was dropped by the checker (those lines are the job header and install step), so the claim about the CI job is not carried here. [MEDIUM, not debated]
- **Classification:** drift
- **Classification rationale:** Medium: a real operational weakness found by the invariant probe.
- **Default remediation:** state the dependency in Task 6 and in the contributor note of Task 9.

### Deviation D-10: Medium: carriage-return handling differs between the launcher and the skill text

- **Location:** plan:157 with plan:48
- **Mapped tasklist item:** Tasks 2 and 8
- **Spec section:** spec:44
- **Evidence:** the launcher strips a trailing CR from `.ruff-version`; the skill's `uvx "ruff@$(cat .ruff-version)"` does not, so a CRLF checkout fails the gate while CI passes (INV-004). [MEDIUM, not debated]
- **Classification:** drift
- **Classification rationale:** Medium: a real weakness without a named decision.
- **Default remediation:** add a CRLF case to the Task 8 gate check, or strip the CR in the skill text.

### Deviation D-11: Medium: the "6 and 7 files" baseline can drift after the pre-pull-request rebase

- **Location:** plan:208
- **Mapped tasklist item:** Task 11
- **Spec section:** spec:128
- **Evidence:** the baseline holds at the current HEAD; the mandatory rebase onto `origin/integration` can bring a Markdown file that 0.17.7 flags, and nothing re-runs the check after it (INV-017). [MEDIUM, not debated]
- **Classification:** drift
- **Classification rationale:** Medium: a real weakness.
- **Default remediation:** add a re-run of both format checks after the rebase to the launch step.

### Deviation D-12: Note: the `git diff --stat` bullet names no baseline

- **Location:** plan:209
- **Mapped tasklist item:** Task 11
- **Spec section:** n/a
- **Evidence:** the bullet is a bare diff; the executor diffs against the task-start snapshot (`git diff "$start"`, `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`, Q0 and Q2), so the check can run. [LOW, 85%; the reviewer who first graded it Blocking conceded]
- **Classification:** drift
- **Classification rationale:** Note: wording only.
- **Default remediation:** reword to "against the task-start snapshot".

### Deviation D-13: Note: Task 7 greps a file Task 5 edits but does not depend on Task 5

- **Location:** plan:139, 146
- **Mapped tasklist item:** Task 7
- **Spec section:** n/a
- **Evidence:** Task 7 depends only on Task 6 (plan:139) and greps `.pre-commit-config.yaml` (plan:146); the executor runs in source order, so it cannot fail. [LOW, 65%]
- **Classification:** drift
- **Classification rationale:** Note: the dependency line is redundant today.
- **Default remediation:** add `Depends on: Task 5`.

### Deviation D-14: Note: `python -m py_compile` wording and no token-stream command

- **Location:** plan:210
- **Mapped tasklist item:** Task 11
- **Spec section:** n/a
- **Evidence:** the command runs through uv, but the project rule bans bare `python -m`, and "its token stream is unchanged" has no command. [LOW, 59%]
- **Classification:** drift
- **Classification rationale:** Note: wording.
- **Default remediation:** use `uv run python -c` with `ast.parse`, and name a token-stream command.

### Deviation D-15: Note: four bullets state nothing a reader can run

- **Location:** plan:39, 61, 118, 167
- **Mapped tasklist item:** Tasks 1, 2, 5, 8
- **Spec section:** n/a
- **Evidence:** "no other file is edited in this task" and three "Start state: none, reads no runtime id at start" lines (invariant INV-012). [LOW, 68%]
- **Classification:** drift
- **Classification rationale:** Note: form only.
- **Default remediation:** replace each with a `git status --short` check or remove it.

### Deviation D-16: Note: the design says "four documentation files" but lists three

- **Location:** spec:16
- **Mapped tasklist item:** Task 9 and Task 10
- **Spec section:** scope line
- **Evidence:** spec:16 says four; spec:81-83 list three, and the plan edits those three (INV-010). [LOW, 85%]
- **Classification:** drift
- **Classification rationale:** Note: a count in the design, no plan gap.
- **Default remediation:** correct the count in the design on its next edit.

### Deviation D-17: Note: Task 11's staging sentence leaves the launcher and the version file to the launch step

- **Location:** plan:203
- **Mapped tasklist item:** Task 11
- **Spec section:** n/a
- **Evidence:** "Stage only `src/` and `repro/` paths" is right inside Task 11, but nothing in the plan stages `scripts/ruff.sh` or `.ruff-version` (checker found no `git add` or staging step for them). [LOW, not debated]
- **Classification:** drift
- **Classification rationale:** Note: the launch step stages every changed path.
- **Default remediation:** reword to "this task stages nothing; the launch step stages every changed path".

### Deviation D-18: Note: the launcher pattern accepts any well-formed version

- **Location:** plan:48, 58
- **Mapped tasklist item:** Task 2
- **Spec section:** spec:44
- **Evidence:** a value such as `9.9.9` passes the pattern and then fails with uv's exit code, not 2 (INV-005). [LOW, not debated]
- **Classification:** drift
- **Classification rationale:** Note: documented limit.
- **Default remediation:** note the limit in the decision record.

### Deviation D-19: Note: the coverage extraction counted two reference tokens as requirements

- **Location:** coverage matrix
- **Mapped tasklist item:** unmapped
- **Spec section:** spec:3
- **Evidence:** `REQ-1` and `REQ-13` at spec:3 are references to the brainstorm file, so `coverage_pct` reads 0.75 without a plan gap (`/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/artifacts/coverage-summary.yaml:27-28`). Whether the matrix also marks rows unmapped that the plan covers in substance stayed unresolved in the debate. [LOW, unresolved]
- **Classification:** drift
- **Classification rationale:** Note: an evidence artifact of the extraction, not missing work.
- **Default remediation:** none for the plan.

## Review process

- Tier 2. The first single-reviewer pass was calibrated at 0.72 and forced the second tier (three or more domains touched, and the coverage was degraded as "parsed-sparse").
- The shared review panel could not run (`ExclusionExhausted` with the executor's model class excluded), so the older rotation ran: a haiku reviewer (analyzer lens, calibrated 0.73) and an opus reviewer (qa lens, calibrated 0.70), each calibrated blind by a sonnet-class calibrator.
- Debate: 26 points, converged on 21 (0.808, threshold 0.80). Unresolved: S-001, S-002, S-003, C-012, C-013. The first reviewer's report won the base by tiebreak (combined 0.8917 against 0.9, a margin under 5 percent). A final probe over 19 invariants found 0 high-risk gaps, 5 medium and 3 low.
- Evidence check: 150 citations (67 in the findings, 83 requirement quotes). 149 re-read, 1 dropped (the `test.yml:10-30` anchor of D-9). The checkers' totals are 66 of 67 and 83 of 83; one finding citation was not counted as a re-readable range.
- Merge method `adversarial` (merged verdict on disk at `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/adversarial/merged-verdict.yaml`, two calibrated cards in `reviewer-cards/`).
- Withdrawn in the debate: a pointer to `test_worker_contract.py:3433-3481` (those entries pin prose bullets, not the gate line); a Blocking grade for the `git diff --stat` bullet; a claim that Task 11 stages the launcher (it does not, D-17).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 150` = 0.00

## Recommendations

### Recommendation R-1: Move Task 5's `--all-files` hook run to Task 11

- **File:** /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md
- **Change:** delete the `uvx pre-commit run ruff-format --all-files` bullet at plan:116 from Task 5 (keep a config-only check there) and add it to Task 11 after the reformat.
- **Verifier:** Grep of the plan shows `--all-files` only inside Task 11.
- **Linked deviation(s):** D-1
- **Priority:** P0

### Recommendation R-2: Replace Task 3's pull-request job-log check with a local one

- **File:** the same plan file
- **Change:** at plan:77 require `scripts/ruff.sh --version` to print `ruff 0.17.7` locally; move the job-log check to the pull-request step.
- **Verifier:** every Task 3 bullet can run before a pull request exists.
- **Linked deviation(s):** D-2
- **Priority:** P0

### Recommendation R-3: Add one full test run to Task 11

- **File:** the same plan file
- **Change:** add `make test` run once, alone, with a clean-base comparison of any failure, to Task 11's acceptance criteria.
- **Verifier:** Grep of the plan finds `make test` in Task 11.
- **Linked deviation(s):** D-3
- **Priority:** P0

### Recommendation R-4: Exercise the pull-request format gate in both forms

- **File:** the same plan file
- **Change:** replace Task 8's circular third bullet (plan:166) with two runs of the gate command on an unrelated change, one with `.ruff-version` present and one without.
- **Verifier:** the plan names both runs and their expected exit codes.
- **Linked deviation(s):** D-4
- **Priority:** P0

### Recommendation R-5: Close the launcher and Python-file check gaps

- **File:** the same plan file (Tasks 2, 6, 8, 12)
- **Change:** add the file-mode check (D-5), the four launcher behaviour runs (D-6), `scripts/ruff.sh format --check <edited files>` in Tasks 6 and 8 (D-7) and the owner-confirmation item in Task 12 (D-8); state the uv dependency of the tests (D-9), the CRLF case (D-10) and the post-rebase re-run (D-11).
- **Verifier:** each added bullet is a command with an expected result.
- **Linked deviation(s):** D-5, D-6, D-7, D-8, D-9, D-10, D-11
- **Priority:** P1

### Recommendation R-6: Tidy wording and dependencies

- **File:** the same plan file
- **Change:** name the baseline of the diff bullet (D-12), add `Depends on: Task 5` to Task 7 (D-13), fix the `python -m` wording (D-14), replace the four empty bullets (D-15) and reword the staging sentence (D-17). Notes are not repaired by the plan workflow; do these only if the plan is edited anyway.
- **Verifier:** re-read of the touched bullets.
- **Linked deviation(s):** D-12, D-13, D-14, D-15, D-17
- **Priority:** P2
