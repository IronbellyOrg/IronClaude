reviewer: 2
persona: qa
model_class: opus
calibration:
  calibrator_model_class: sonnet (claude-gw-tier1b)
  calibrator_diversity: full   # disjoint from the reviewer classes haiku and opus; same class as the executor (partition collision noted)
  calibrated_confidence_C: 0.8
  dimensions:
    citation_grounding: 0.88
    coverage_completeness: 0.9
    deviation_classification_clarity: 0.78
    risk_surface_coverage: 0.8
    recommendation_actionability: 0.62
  notes: "rows 3 to 6, 8, 10 to 14 verified; row 7 unsupported (.gitignore line 86 ignores *.log at the root; the package log is re-included at line 92); rows 1, 2 and 9 overstated in severity (one-sentence fixes; row 9's miss is caught by the lint run in Task 11); row 5 depends on how the temporary directory is named"
report: |
  # Reflect Reviewer - Deviation Findings

  **Reviewer persona**: qa (coverage and acceptance lens)
  **Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-618
  **Diff scope**: Pre-execution audit of the regenerated plan against its source spec; no implementation diff supplied
  **Timestamp**: 2026-12-22T03:30:00Z
  **Total deviations**: 14 (2 Blocking, 9 Medium, 3 Note)

  ## Deviations

  | # | Category | Location | What diverged | Evidence (file:line) | Severity |
  |---|----------|----------|---------------|----------------------|----------|
  | 1 | Drift | plan:59 vs plan:28 | Blocking (Decision): the plan contradicts itself. Task 2's mode check needs `git add scripts/ruff.sh` before `git ls-files -s` can print `100755`. The plan-wide constraint says "No task stages or commits anything." An executor either breaks the constraint or cannot run the check. This is the check that the earlier finding M5 required (spec:199). Affected action: Task 2's mode acceptance check, and the no-staging rule that the publish step relies on. Fix: add an explicit exception to plan:28 for this one `git add`. | plan:28 "No task stages or commits anything"; plan:59 "after `git add scripts/ruff.sh` the command `git ls-files -s`..."; spec:199 | HIGH |
  | 2 | Drift | plan:221 | Blocking (Decision): Task 11 runs the two VG-4 forms "taken exactly as written on line 356" of the pr-submit skill (`SKILL.md`). But Task 11 has just reformatted that same file (plan:212). The file has a Python code block before line 356 with magic trailing commas (a trailing comma that makes ruff put each item on its own line), at lines 98-101, 111-113, 115-117, 136-138 and 140-142, plus one line over 88 characters (line 145). Ruff will add lines, so the VG-4 item moves off line 356 [INFERRED: ruff's magic-trailing-comma and line-length behaviour; the spec itself says the reformat "wrapped long calls", spec:116 / plan:212]. A literal executor finds a different item on line 356, so this check (the fix for the earlier finding B4) cannot pass as written. The line-356 anchors in Task 8 (plan:173, :175) are fine because they run before the reformat. Affected action: the Task 11 VG-4 two-form gate run. Fix: locate the item by its `**VG-4**` text, not by line number. | SKILL.md:97-154 (python block, trailing commas at :100, :112, :116, :137, :141; long line :145), SKILL.md:356; plan:212, plan:221 | HIGH |
  | 3 | Drift | plan:164 | Medium: Task 8 says "Depends on: Task 1", but its own check runs `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py`, and the launcher is created in Task 2. The check passes only if tasks run in number order, not if they are scheduled by their dependency lines. | plan:164, plan:174, plan:43-47 | MEDIUM |
  | 4 | Drift | plan:123 / plan:130 | Medium: Task 5 checks the new hook on `tests/cli/eval/test_ban_import_rule.py` and expects `git status --porcelain` on that file to print nothing. Task 6 edits that same file. Both tasks depend only on Task 2, with no link between them. If Task 6 runs first, the file shows as modified and Task 5's check fails. Fix: use a Python test file that no task edits, or add a dependency between Task 5 and Task 6. | plan:100, plan:123, plan:130, plan:134 | MEDIUM |
  | 5 | Drift | plan:62 | Medium: this check can fail at random. The plan requires the launcher's stderr line to name the file path (plan:50), and the check then demands "no letter `Z`" in that line. The path sits in a temporary directory whose random name (from `mktemp`) can contain an uppercase Z, roughly a 15% chance for a 10-character random name [INFERRED: mktemp uses letters and digits]. Fix: test for the 20 Z's as a run, or use a character that cannot appear in a path. | plan:50, plan:62 | MEDIUM |
  | 6 | Drift | plan:66 | Medium: the fallback command `uvx shellcheck-py --severity=warning scripts/ruff.sh` would not work as written. The `shellcheck-py` package installs an executable named `shellcheck`, not `shellcheck-py` (the repository's hook calls it with id `shellcheck`). The working form is `uvx --from shellcheck-py shellcheck --severity=warning scripts/ruff.sh` [INFERRED: package entry point not read]. So the shell-lint check cannot pass on its fallback path. | plan:66; .pre-commit-config.yaml:119-123 | MEDIUM |
  | 7 | Drift | plan:221 | Medium: the log path `./artifacts/t11-vg4-forms.log` does not say "in this package", although Task 12 does (plan:229). Task 11's commands run "at the repository root", so the log can land in the root `artifacts/` folder, which `.gitignore` does not ignore. That would break Task 11's own check that its changes "touch only the seven listed paths" (plan:218), and the publish step "stages every changed path" (plan:28) would then stage a root `artifacts/` file. The global CLAUDE.md says the root `artifacts/` folder is never staged. | plan:28, plan:218, plan:221, plan:229; .gitignore (no root `artifacts` entry; matches only at :89) | MEDIUM |
  | 8 | Drift | plan:229, plan:235 | Medium: the decision record must list, as an expected observation, that the pull request's `lint` job log "shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7". The spec says that log "does not show the version" (spec:193), so this observation cannot be made as stated. The spec's verification row also expects the job to be "green" (spec:154), and the plan's expected observation leaves green out. | spec:154, spec:193; plan:229 (last sentence), plan:235 | MEDIUM |
  | 9 | Drift | plan:136, plan:141-144 | Medium: after Task 6, the `import sys` at test_claude_process_adapter.py:45 has no remaining use (its only uses are :437 and :468, both replaced). Task 6 removes it only conditionally and runs `format --check` but no `ruff check` on the edited files. A missed removal (an unused-import error, F401) would surface only in Task 11 (plan:217). That is exactly the "inherited unowned failure" that the earlier finding M7 (spec:201) was meant to prevent. Fix: add `scripts/ruff.sh check` on the two files. | test_claude_process_adapter.py:45, :437, :468; plan:136, plan:144, plan:217; spec:201 | MEDIUM |
  | 10 | Drift | plan:52, plan:54, plan:157 | Medium: three spec rules are stated in the plan but no check covers them. (a) No environment-variable override of the version (spec:39). (b) The launcher writes nothing into the repository (spec:46). (c) No Markdown exclude: plan:157 checks only that `[tool.ruff.format] exclude` is unchanged, so a `*.md` entry added to `[tool.ruff] extend-exclude` (pyproject.toml:180-183) would pass Task 7, and it would also let both format checks in Task 11 (plan:217) pass. That would undo the owner's "without excluding markdown files" decision (spec:15). Task 11's "seven paths only" check catches this only if it is done in Task 11, not in Task 7. | spec:15, spec:39, spec:46; plan:20, plan:52, plan:54, plan:157; pyproject.toml:178-183 | MEDIUM |
  | 11 | Drift | plan:223 | Medium: the plan does not say how to make the "clean copy of `origin/integration`" that it needs to prove a failure is pre-existing. The project CLAUDE.md forbids raw `git worktree add` for project worktrees and allows only named internal exceptions, so a likely executor reflex breaks a project rule. Fix: name a safe method, for example `git archive origin/integration` into a fresh `/tmp` directory. | plan:223; spec:153, spec:194; project CLAUDE.md "Never create a project worktree with raw `git worktree add`" | MEDIUM |
  | 12 | Drift | plan (whole) | Note: no plan line states the documentation-file count as three, which the spec's revision notes ask for (spec:212). The T1 card's mapping of spec:212 to plan:212 is wrong: plan:212 is the reformat text. The spec still says "four documentation files" at spec:16 and spec:30. | spec:16, spec:30, spec:212; plan:212 | LOW |
  | 13 | Drift | plan:64 | Note: "symlinks only to the executables the script itself calls" leaves out `bash`, which `#!/usr/bin/env bash` finds through PATH. A literal setup gets env's own "No such file" error (exit 127, no "uv" in the message) instead of the launcher's error. The stderr check catches this, so it is an executor trap, not a false pass. | plan:48, plan:64 | LOW |
  | 14 | Drift | plan:197, plan:202 | Note: the check says the README hits are at "lines 55, 58 and 61". If the line-20 edit adds a line (for example a sub-bullet), those numbers shift. The grep will also hit line 20, since that line now names `scripts/ruff.sh`. | .github/workflows/README.md:20, :55, :58, :61; plan:197, plan:202 | LOW |

  ## Adherence summary

  - Spec units audited: 55. That is the 14 verification rows of spec section 9, the 11 earlier Blocking and Medium findings, the 5 revision notes (spec:209-213), the 6 acceptance criteria REQ-618001 to REQ-618006, and the 19 inferred coverage rows the matcher left unmatched.
  - Fully adherent: 41 | Authorized expansion: 0 | Necessary deviation: 0 | Drift: 14 | Regression: 0

  Earlier findings:
  - B1 (hook check placed before the reformat): **resolved**. plan:122-124 only validate the config and run the hook on one formatted file and one frozen scorer; the run over every file is in Task 11 at plan:220.
  - B2 (pull-request log check inside a local task): **resolved**. plan:80-83 check only local facts. The job log is moved to the decision record (plan:229), but see row 8 about what that record now claims.
  - B3 (no full test run): **resolved**. plan:223 runs `make test` once, alone, in the background, with the failure proof (method gap in row 11).
  - B4 (VG-4 never run in both forms): **partly resolved**. The exact quoted command is checked at plan:173, and both forms run at plan:221, but the line-356 locator breaks after the reformat (row 2).
  - M5 (launcher file mode): **resolved** at plan:59, but it conflicts with the no-staging rule at plan:28 (row 1).
  - M6 (launcher behaviours unchecked): **resolved** at plan:62-64. The Z check is flaky (row 5) and the PATH setup is ambiguous (row 13).
  - M7 (format checks on edited Python files): **resolved** at plan:144 and plan:174. Lint is not checked in Task 6 (row 9).
  - M8 (owner confirmation of the version-flow direction): **resolved** at plan:229 and plan:235.
  - M9 (tests now need uvx): **resolved** at plan:229 and plan:235.
  - M10 (CRLF known limit): **resolved** at plan:229 and plan:235.
  - M11 (re-run both format checks after the rebase): **resolved** at plan:229 and plan:235.

  Spec section 9 verification table: which plan bullet checks each row, and whether it can pass where it sits.

  | Spec row | Plan bullet | Can it pass where it sits? |
  |---|---|---|
  | spec:142 launcher prints the version | plan:60 (Task 2) | Yes. |
  | spec:143 launcher rejects a bad file | plan:61 (Task 2) | Yes. |
  | spec:144 single source | plan:155 (Task 7, after Task 5 removes `v0.15.20`); plan:80 (Task 3) | Yes. I checked by grep that the workflow pattern matches today only test.yml:102 and :106, and that no `0.1[5-9].x` string sits under `.github/workflows`. |
  | spec:145 format check, CI scope | plan:217 (Task 11) | Yes. |
  | spec:146 format check, whole repository | plan:217 (Task 11) | Yes. `.dev/` and `docs/` are excluded at pyproject.toml:178-183. |
  | spec:147 `make lint` | plan:95 (Task 4) | Yes. The ruff part is re-checked on the final files by plan:217. |
  | spec:148 hook over every file | plan:220 (Task 11) | Yes. pre-commit's "unstaged config" refusal does not apply with `--all-files` or `--files` [INFERRED: pre-commit behaviour]. |
  | spec:149 shell lint | plan:66 (Task 2) | Primary command yes; fallback no (row 6). |
  | spec:150 file mode | plan:59 (Task 2) | Conflicts with plan:28 (row 1). |
  | spec:151 tests without a venv ruff | split across plan:158 (Task 7) and plan:222 (Task 11) | Yes. |
  | spec:152 sync | plan:222 (Task 11) | Yes. |
  | spec:153 full suite | plan:223 (Task 11) | Yes, but no method for the clean copy (row 11). |
  | spec:154 CI `lint` job green | decision-record expected observation only (plan:229, plan:235), as B2 requires | "Green" is missing and the version claim is unobservable (row 8). |
  | spec:155 VG-4 in both forms | plan:173 (Task 8) and plan:221 (Task 11) | Line-locator defect (row 2). |

  ## Notes

  - Line numbers I verified against the live files: pyproject.toml:49-55, :175-219, :185-194; test.yml:91, :98, :102, :106; .pre-commit-config.yaml:119-124, :126-134, :144-145, :159-160; Makefile:2, :48, :50, :55, :578-579; SKILL.md:356; fsm.py:533, :539, :542, :551; conflicts.py:1215; test_ban_import_rule.py:5, 8, 14, 19, 34, 39, 40, 50, 79, 80, 99, 137; test_claude_process_adapter.py:9, 45, 59, 417, 420, 437-439, 463, 468-470; CONTRIBUTING.md:34-48; README.md:20, 55, 58, 61; test-suite-and-ci.md:55; the template placeholders at :142 and :140. All of them match the plan.
  - The six missing issue files really are absent (searched the sc-cli-portify and sc-roadmap refs and `tests/roadmap/fixtures/recurrence`). The six present Markdown files and `repro/boundary_fork_repro.py` exist. No Python file under `src`, `tests` or `scripts` mentions `SC_PLACEHOLDER`; the only hit is in `.dev/tasks/to-do/TASK-RESEARCH-recommend-refresh-20261024-044336/artifacts/check_spec.py:69`, which is outside the check's scope. The files `tests/pr_submit/test_validation_gate.py`, `tests/skills/test_worker_contract.py` and `tests/unit/test_cli_install.py` exist.
  - Of the 19 unmatched inferred rows, most are carried by plan text even though the matcher missed them: INF-004/005 at plan:19-28, INF-007 at plan:34/39, INF-012 at plan:61, INF-053 at plan:52, INF-055 at plan:124, INF-061/064/080/082 at plan:229, INF-083 at plan:122, INF-092 at plan:144/174, INF-098 at plan:148, INF-099 at plan:219. The ones with no check are INF-008 and INF-047 (row 10) and INF-100 (row 12). INF-037 (the dated records stay unchanged) is a constraint with no check (plan:25), but `docs/` is excluded from ruff (pyproject.toml:178), so the reformat cannot touch those files. No row filed.
  - Not verified: whether `make lint-architecture` passes today (Makefile:399 onward; I only read the first checks), and whether `tests/cli/test_verify_sync_hooks.py`, which "rewrites hook files in place" (README.md:17), leaves tracked files changed after the `make test` run in Task 11. The latter could disturb plan:218 if the snapshot comparison runs after `make test` [INFERRED].
  - REQ-618005's literal command (`uv run ruff format --check src/ tests/`) is never run in this repository. The spec routes it to the explanatory text of section 7 and an amendment to the criterion (spec:129, spec:165), so I filed no row.

  I ran nothing (read-only review), so the ruff line shift in row 2, the shellcheck-py executable name in row 6 and the temp-name odds in row 5 come from my knowledge of those tools and are marked [INFERRED].
