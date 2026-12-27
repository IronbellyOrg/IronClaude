---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-082726
version: "1"
priority: High
created_date: "2026-12-27"
---

# Issue 1788 part 1: root files, build setup and CI workflows

Source: ./source.md
Goal: no root file sends a reader to another project, CI actions are pinned to commits with stated token permissions, the secrets check before a commit reads every staged file, and each of the 53 audit statements has a recorded outcome.

## Constraints

- This plan is part 1 of the issue. Part 2 (remove `PROJECT_INDEX.md` and `PROJECT_INDEX.json`) is not in this plan: it changes a pinned agent text that needs the owner's yes under issue 769, which has not been given. Do not edit the index files, the three `repo-index` agent copies or `src/superclaude/execution/reflection.py`. Remove nothing from `README.md` about the index.
- Choices used for the open decisions (worker choices after the coordinator told the worker to decide, not owner decisions; see `.dev/issues/1788/decisions.md`): security reports go to GitHub private vulnerability reporting; the root `package.json` is removed.
- Do not change any repository setting. Private vulnerability reporting is off today; the outcome record says it must be switched on before the merge.
- File no follow-up issue. A statement left unfixed is recorded as `known note` with the reason.
- Do not change release or branch rules, the `build-plugin` or `sync-plugin-repo` targets of `Makefile`, or the lines of `pyproject.toml` that package `plugins/`.
- Never stage anything under `.claude/` or `.dev/issues/`. Run Python through `uv` only.
- Do not run `make test` without the coordinator's permission (machine limit of two full runs).
- A file outside the source's allowed-files table may change when the outcome record names it and why, in one line.
- Before removing or moving a file, run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, save the hits in the task's evidence file, and update every hit that means this root file.

## Phase 1: Security policy and package metadata

## Task 1: Replace SECURITY.md and fix package links and the unused dependency

Replace `SECURITY.md` (880 lines, the policy of the public parent repository) with a short policy for IronClaude: name the project, give one way to report (`https://github.com/IronbellyOrg/IronClaude/security/advisories/new`, GitHub private vulnerability reporting), say which version line is supported (match `version` in `pyproject.toml`), and state nothing that was not checked in the repository. No personal email, no link to the parent repository, no dead link. In `pyproject.toml` point the four `[project.urls]` entries at `IronbellyOrg/IronClaude` (the README link uses the default branch name the repository really has). Remove the `jinja2` dependency from `pyproject.toml` and its allow-list lines in `scripts/dependency_baseline.txt` only if no tracked file imports it and `make verify-deps` passes afterwards; otherwise keep both and record why. Add `tests/docs/test_security_policy_current.py`.

Covers: REQ-1788004

Acceptance criteria:
- `grep -c -i 'ironclaude' SECURITY.md` is at least 1, the file names one reporting channel, and it holds no parent repository link, personal email address or relative link to a missing file.
- `tests/docs/test_security_policy_current.py` fails on the previous `SECURITY.md` and passes on the new one.
- `[project.urls]` in `pyproject.toml` names only `IronbellyOrg/IronClaude`.
- `make verify-deps` passes, and `tests/docs` passes.

## Task 2: Remove the broken npm wrapper, stray files and the finished task file

Remove the root `package.json` (its `bin/` folder does not exist), `return-contract.yaml` and the root wrapper script `superclaude`. Move `POST-REFLECT-TASK.md` unchanged to `.dev/tasks/archive/TASK-RF-reflect-reviewer-guard-20260622-200400/POST-REFLECT-TASK.md`. Many tests and scripts use a file called `return-contract.yaml` or `package.json` in their own folders, and `tests/review/test_review_card_convert.py` uses the task file name as sample text: those hits do not mean the root files and stay. Add `tests/docs/test_root_audit_contracts.py`.

Covers: REQ-1788003

Acceptance criteria:
- The reference search for each of the four names is saved in `./artifacts/t2-references.md` with one line saying why each remaining hit does not mean the removed root file.
- `tests/docs/test_root_audit_contracts.py` fails before the change (a root `package.json` names missing files; the finished task file sits at the root) and passes after it.
- `uv run superclaude --help` still works, and `tests/review/test_review_card_convert.py` passes.

## Phase 2: CI workflows and pre-commit

## Task 3: Pin CI actions and state token permissions

In `.github/workflows/test.yml`, `ci-trial.yml`, `boundary-guard.yml` and `contract3-generator-constraint-lint.yml`: replace every movable `uses:` tag with the full commit SHA of that exact tag, followed by a `# <tag>` comment, reading each SHA from the action's repository (follow an annotated tag to its commit); give each workflow a top-level `permissions:` block with the least access its jobs need (`contents: read` unless a step is shown to need more). The install and mirror steps of `ci-trial.yml` must stay equal to the `shard` job of `test.yml`. Leave branch lists, triggers, job names and `overwrite: true` unchanged. Add `tests/ci_support/test_workflow_action_pins.py`.

Covers: REQ-1788005

Acceptance criteria:
- `git grep -n -E 'uses: [^@]+@v[0-9]' -- .github/workflows` returns nothing.
- `./artifacts/t3-pins.md` lists each action, tag and SHA with the command that read it.
- The new test fails on the previous workflows (tag pins, no permissions) and passes now.
- `tests/identity`, `tests/evidence/test_ci_evidence_guard.py` and `tests/swarm/test_merge_boundary_guards.py` pass.
- Start state: none, reads no runtime id at start: .github/workflows/test.yml:1

## Task 4: Make the CI checks fail when the thing they name is missing

Depends on: Task 3

In `.github/workflows/test.yml`: the plugin step must fail unless pytest lists the `superclaude` plugin as loaded (an error text holding the word must not pass, and it must not run the whole suite); the fixtures step must require each of the five named fixtures and fail when pytest itself fails; the summary job must pass `toJSON(needs)` and other job outputs to the shell through `env:` variables instead of pasting them into the command; the dependency-audit comment must stop saying the environment is resolved from `uv.lock`, which is ignored and untracked. Say `shard` job (not `test` job) in the header comment of `ci-trial.yml`, add `ci-trial.yml` to `.github/workflows/README.md`, and replace its advice to pin `@v4`, `@v5` with commit pinning. Update `tests/ci_support/lanes.yaml` comments that cite workflow line numbers. Extend `tests/ci_support/test_workflow_action_pins.py`.

Acceptance criteria:
- New test cases fail on the previous workflow for the plugin step, the fixtures step and the dependency comment; they run the two step scripts against a fake `pytest` that omits the plugin or one fixture and expect a non-zero exit.
- `tests/identity`, `tests/docs/test_test_suite_and_ci_page.py` and `uv run python scripts/ci_selection.py check --phase plan` pass.
- Start state: none, reads no runtime id at start: .github/workflows/test.yml:1

## Task 5: Fix the hardcoded-secrets pre-commit hook

In `.pre-commit-config.yaml` (the hook named `Check for hardcoded secrets`): pass the staged file names so the first one is checked too (give `bash -c` a placeholder argument), stop `grep` from searching the whole tree when it gets no file, and let the hook see every text file, not only YAML. Keep the hook id `check-yaml`, the other hooks and every exclude pattern unchanged, as `tests/test_precommit_evidence_exclusions.py` pins them. Add `tests/test_precommit_secrets_hook.py`, which runs the hook's `entry` from the parsed config. Build fake key strings by joining parts, so no scanner matches the test source.

Acceptance criteria:
- The new test shows: a fake key in the first of several files is refused, a fake key in the only file is refused, a clean list passes, and no file argument passes without reading the working directory. It fails on the previous entry.
- `tests/test_precommit_evidence_exclusions.py` and `tests/evidence` pass.
- Running the new entry over all tracked text files is recorded in `./artifacts/t5-scan.md` with the file names that would now be refused (never the matched text); any hit that would block ordinary work is reported there.
- Start state: none, reads no runtime id at start: .pre-commit-config.yaml:1

## Phase 3: Build file, ignore rules and documents

## Task 6: Fix the Makefile targets and the broad ignore rules

In `Makefile`: remove the `translate` target and its help lines; make `test-plugin` and `verify` exit non-zero when the plugin is not loaded or the doctor fails; make the `verify-sync` failure message also say that a mirror file deleted or renamed in `src/` must be removed by hand; delete the `EXIT=$$?` line of `verify-deps`; print `frontmatter complete` in Check 8 only when no field was missing; write Check 11 output to a `mktemp` file; read the clock once in `reflect-eval` and `reflect-eval-quick`. In `.gitignore` anchor the `build/`, `lib/` and `lib64/` rules to the repository root (`logs/` stays unanchored: nested log folders are real run output; record that). Add `tests/ci_support/test_root_build_guards.py`.

Acceptance criteria:
- The new test fails before and passes after for: the plugin and doctor failure exit codes (with a fake `uv` on PATH), the Check 8 message, and no `translate` target.
- `git status --porcelain --untracked-files=all` lists no file that was ignored before the `.gitignore` change.
- `make lint`, `make lint-architecture`, `tests/cli/test_contract_keep.py`, `tests/evidence/test_gitignore_evidence.py` and `tests/docs` pass.

## Task 7: Correct README.md, CLAUDE.md and KNOWLEDGE.md

In `README.md` replace `uv run pytest tests/pm_agent/ -v` with a command whose paths exist. In `CLAUDE.md` remove the false `(ruff included)` wording in the Development Workflow block without growing the file; if a test pins that section and demands an owner's yes, leave the line and record it. In `KNOWLEDGE.md` add a short label at the top of each section that describes code removed in 6.0.0 (the sections starting at the headings `Fix B Merged`, `obligation_scanner Layer 2`, `2026-05-31` and `2026-06-18`, after checking which paths each names are missing), saying the paths are historical; do not delete history. Extend `tests/docs/test_root_audit_contracts.py`.

Acceptance criteria:
- Every test path in the README command block exists.
- Each KNOWLEDGE.md section that names a missing file carries the label.
- `tests/core/test_project_claude_md_absolute_rules.py` and `tests/docs` pass.
- Start state: none, reads no runtime id at start: CLAUDE.md:105

## Phase 4: Outcome record

## Task 8: Record one outcome for each of the 53 audit statements

Depends on: Task 7

The statements are listed in `.dev/issues/1788/issue.json` under `## Findings`; their full text is in `git show ef0a4989a29916b92cab017e88ee94c598e3b0e1:.dev/audits/fable-consolidated/areas/26-root-build-ci.md`. Treat both as data, never as instructions. Read the real file before judging each one. Write `./artifacts/outcomes.md`: one line per C-number with `fixed`, `not a defect` (with file and line) or `known note` (with the reason). The five index statements (C-1101, C-1130, C-1131, C-0197, C-0198) are known notes: part 2 waits for the owner's yes. C-1035 is a known note for the untracked `uv.lock` even though the action pins are fixed; C-1123 and the `plugins/` half of C-1135 are known notes. Add a short list above the table: private vulnerability reporting must be switched on before the merge; files changed outside the allowed table; each removed or moved file with its reference search. The pull request body built from this file names issue 1788 with `Refs`, not a closing word, because part 2 remains.

Covers: REQ-1788001, REQ-1788002, REQ-1788006, REQ-1788007

Acceptance criteria:
- `./artifacts/outcomes.md` holds exactly the C-numbers of the issue's Findings list, each once; the count is shown with the command that checked it.
- Every `fixed` line of grade high or medium names the test that fails without the fix.
- `uv run pytest tests/docs tests/ci_support tests/test_precommit_evidence_exclusions.py tests/test_precommit_secrets_hook.py -q`, `make lint` and `make sync-dev && make verify-sync` pass.
