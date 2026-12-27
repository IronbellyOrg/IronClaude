---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-083249
version: "1"
priority: High
created_date: "2026-12-27"
---

# Issue 1788: root files, build setup and CI workflows

Source: ./source.md
Goal: no root file sends a reader to another project, CI actions are pinned to commits with stated token permissions, the secrets check before a commit reads every staged file, the stale index files are gone, and each of the 53 audit statements has a recorded outcome.

## Constraints

- Decisions (see the last section of `./source.md`): security reports go to GitHub private vulnerability reporting (already switched on; change no repository setting); the root `package.json` is removed; both index files are removed, and the `repo-index` agent text hash may be refreshed under that delegation.
- File no follow-up issue. A statement left unfixed is recorded as `known note` with the reason.
- Do not change release or branch rules, the `build-plugin` or `sync-plugin-repo` targets of `Makefile`, or the lines of `pyproject.toml` that package `plugins/`.
- Never stage anything under `.claude/` or `.dev/issues/`. Run Python through `uv` only.
- Do not run `make test`, `make verify` or `make test-plugin` without the coordinator's permission (machine limit of two full runs).
- A file outside the source's allowed-files table may change when the outcome record names it and why, in one line.
- Before removing or moving a file, run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` and save the hits in the task's evidence file. Update every hit that would be wrong afterwards. A hit that stays is listed as one of: another file of the same name, a dated record (release notes, testing reports, changelog), test or sample data, or hash-pinned rule text. For the wrapper `superclaude`, whose name is also the package name, record the count of that search and judge the command uses found by `git grep -n -E '\./superclaude' -- . ':!.dev' ':!.claude-audit'`.

## Phase 1: Security policy, package metadata and removals

## Task 1: Replace SECURITY.md and fix package links and the unused dependency

Replace `SECURITY.md` (880 lines, the policy of the public parent repository) with a short policy for IronClaude: name the project, give one way to report (`https://github.com/IronbellyOrg/IronClaude/security/advisories/new`, GitHub private vulnerability reporting), say which version line is supported (match `version` in `pyproject.toml`), and state nothing that was not checked in the repository. No personal email, no link to the parent repository, no dead link. In `pyproject.toml` point the four `[project.urls]` entries at `IronbellyOrg/IronClaude` (default branch `master`). Remove the `jinja2` dependency from `pyproject.toml` and its allow-list lines in `scripts/dependency_baseline.txt` if no tracked file imports it, and run the audit in a fresh environment (`UV_PROJECT_ENVIRONMENT` set to a new temporary folder), so a leftover install in `.venv` does not decide the result. Add `tests/docs/test_security_policy_current.py`.

Covers: REQ-1788004

Acceptance criteria:
- `grep -c -i 'ironclaude' SECURITY.md` is at least 1, the file names one reporting channel, and it holds no parent repository link, personal email address or relative link to a missing file.
- `tests/docs/test_security_policy_current.py` fails on the previous `SECURITY.md` and passes on the new one.
- `[project.urls]` names only `IronbellyOrg/IronClaude`.
- `make verify-deps` passes in the fresh environment, and `tests/docs` passes.

## Task 2: Remove the broken npm wrapper, stray files and the finished task file

Depends on: Task 1

Remove the root `package.json` (its `bin/` folder does not exist), `return-contract.yaml` and the root wrapper script `superclaude`. Move `POST-REFLECT-TASK.md` unchanged to `.dev/tasks/archive/TASK-RF-reflect-reviewer-guard-20260622-200400/POST-REFLECT-TASK.md`. `CLAUDE.md` line 54 says `package.json` is not read; it sits in a hash-pinned section and stays true. Add `tests/docs/test_root_audit_contracts.py`.

Covers: REQ-1788003

Acceptance criteria:
- `./artifacts/t2-references.md` holds the reference search for each name, classed as the Constraints say.
- `tests/docs/test_root_audit_contracts.py` fails before the change and passes after it (no root `package.json` naming missing files, no finished task file at the root).
- `uv run superclaude --help` still works, and `tests/review/test_review_card_convert.py` passes.

## Task 3: Remove the two index files and everything that depends on them

Depends on: Task 2

Remove `PROJECT_INDEX.md` and `PROJECT_INDEX.json` and the `README.md` line that lists `PROJECT_INDEX.md` (line 225). In `src/superclaude/agents/repo-index.md`, `plugins/superclaude/agents/repo-index.md` and `agents/sc-repo-index.md`, remove the duty, sample output and freshness step that create or read index files and the `tests/pm_agent` mention, keeping the three texts consistent; the agent now reports its brief in chat. In `src/superclaude/execution/reflection.py`, `_reflect_context`: remove the index-file check and the `project_index` essential key, and raise the score for all essential keys present so a complete context still reaches 1.0. Refresh the `repo-index` hash in `tests/agents/test_agent_frontmatter_policy.py` with a comment that quotes the owner's delegation as `./source.md` records it. Remove the two file names from `docs/generated/contributor-knowledge-base/repository-overview.md`. Add `tests/unit/test_reflection_context.py`.

Covers: REQ-1788003

Acceptance criteria:
- A new test shows that a complete context in a folder with no index file scores 1.0 with no index concern; it fails on the previous code. A missing essential key still lowers the score.
- `./artifacts/t3-references.md` holds the reference search for both names; no remaining hit tells anyone to read or write them.
- `tests/agents`, `tests/unit/test_cli_install.py` and `tests/unit/test_reflection_context.py` pass, and `make sync-dev && make verify-sync` passes.
- Start state: none, reads no runtime id at start: src/superclaude/agents/repo-index.md:1

## Phase 2: CI workflows and pre-commit

## Task 4: Pin CI actions and state token permissions

Depends on: Task 3

In `.github/workflows/test.yml`, `ci-trial.yml` and `boundary-guard.yml`, replace every movable `uses:` tag with the full commit SHA of that exact tag, followed by a `# <tag>` comment, reading each SHA from the action's repository (follow an annotated tag to its commit). Give those three and `contract3-generator-constraint-lint.yml` (which has no `uses:` line) a top-level `permissions:` block with the least access the jobs need (`contents: read` unless a step is shown to need more). The install and mirror steps of `ci-trial.yml` must stay equal to the `shard` job of `test.yml`. Leave branch lists, triggers, job names and `overwrite: true` unchanged. Add `tests/ci_support/test_workflow_action_pins.py`.

Covers: REQ-1788005

Acceptance criteria:
- `git grep -n -E 'uses: [^@]+@v[0-9]' -- .github/workflows` returns nothing.
- `./artifacts/t4-pins.md` lists each action, tag and SHA with the command that read it.
- The new test fails on the previous workflows and passes now.
- `tests/identity`, `tests/evidence/test_ci_evidence_guard.py` and `tests/swarm/test_merge_boundary_guards.py` pass.
- Start state: none, reads no runtime id at start: .github/workflows/test.yml:1

## Task 5: Make the CI checks fail when the thing they name is missing

Depends on: Task 4

In `.github/workflows/test.yml`: the plugin step must fail unless pytest lists the `superclaude` plugin among its registered third-party plugins (read the whole list; an error text holding the word must not pass; it must not run the suite, so use `--collect-only` on one test file); the fixtures step must require each of the five named fixtures and fail when pytest fails; the summary job must pass `toJSON(needs)` and other job outputs through `env:` variables instead of pasting them into the command; the dependency-audit comment must stop saying the environment is resolved from `uv.lock`, which is untracked. Say `shard` job in the header comment of `ci-trial.yml`, add `ci-trial.yml` to `.github/workflows/README.md`, and replace its advice to pin `@v4`, `@v5` with commit pinning. Update `tests/ci_support/lanes.yaml` comments that cite workflow line numbers. Extend `tests/ci_support/test_workflow_action_pins.py`.

Acceptance criteria:
- New test cases run the plugin and fixtures step scripts against a fake `pytest` that omits the plugin or one fixture and expect a non-zero exit, and expect success when all are listed; they and the comment check fail on the previous workflow.
- `tests/identity`, `tests/docs/test_test_suite_and_ci_page.py` and `uv run python scripts/ci_selection.py check --phase plan` pass.
- Start state: none, reads no runtime id at start: .github/workflows/test.yml:1

## Task 6: Fix the hardcoded-secrets pre-commit hook

Depends on: Task 5

In `.pre-commit-config.yaml` (the hook named `Check for hardcoded secrets`): give `bash -c` a placeholder argument so the first file is checked, stop `grep` from searching the tree when it gets no file, and set `types: [text]` so every text file is checked, not only YAML. Keep the hook id `check-yaml`, the other hooks and every exclude pattern unchanged, as `tests/test_precommit_evidence_exclusions.py` pins them. Add `tests/test_precommit_secrets_hook.py`, which runs the hook's `entry` from the parsed config. Build fake key strings by joining parts.

Acceptance criteria:
- The new test shows: a fake key in the first of several files is refused, a fake key in the only file is refused, a clean list passes, no file argument passes without reading the working directory, and the parsed hook has `types` equal to `[text]`. It fails on the previous config.
- `tests/test_precommit_evidence_exclusions.py` and `tests/evidence` pass.
- `./artifacts/t6-scan.md` records which tracked text files the new hook would refuse (names only, never matched text).
- Start state: none, reads no runtime id at start: .pre-commit-config.yaml:1

## Phase 3: Build file, ignore rules and documents

## Task 7: Fix the Makefile targets and the broad ignore rules

Depends on: Task 6

In `Makefile`: remove the `translate` target and its help lines; make `test-plugin` and `verify` exit non-zero when the plugin is not loaded or the doctor fails, reading the whole registered-plugin list (not the two lines after the heading) with `--collect-only` on one test file so neither runs the suite; make the `verify-sync` failure message also say that a mirror file deleted or renamed in `src/` must be removed by hand; delete the `EXIT=$$?` line of `verify-deps`; print `frontmatter complete` in Check 8 only when no field was missing; write Check 11 output to a `mktemp` file; read the clock once in `reflect-eval` and `reflect-eval-quick`. In `.gitignore` anchor the `build/`, `lib/` and `lib64/` rules to the repository root (`logs/` stays unanchored because nested log folders are real run output; record that). Add `tests/ci_support/test_root_build_guards.py`.

Acceptance criteria:
- The new test fails before and passes after for: plugin present among several plugins (success), plugin absent and doctor failing (non-zero, with a fake `uv` on PATH), the Check 8 message, and no `translate` target.
- `git status --porcelain --untracked-files=all` lists no file that was ignored before the `.gitignore` change.
- `make lint`, `make lint-architecture`, `tests/cli/test_contract_keep.py`, `tests/evidence/test_gitignore_evidence.py` and `tests/docs` pass.

## Task 8: Correct the test command, CLAUDE.md and KNOWLEDGE.md

Depends on: Task 7

Replace `uv run pytest tests/pm_agent/ -v` in `README.md` and in `docs/generated/contributor-knowledge-base/contributor-workflow.md` with a command whose paths exist. In `CLAUDE.md` remove the false `(ruff included)` wording in the Development Workflow block without growing the file. In `KNOWLEDGE.md` add a short label at the top of each section that describes code removed in 6.0.0 (check which of the sections headed `Fix B Merged`, `obligation_scanner Layer 2`, `2026-05-31` and `2026-06-18` name missing paths); do not delete history. Extend `tests/docs/test_root_audit_contracts.py`.

Acceptance criteria:
- Every test path in the two command blocks exists.
- Each KNOWLEDGE.md section that names a missing file carries the label.
- `tests/core/test_project_claude_md_absolute_rules.py` and `tests/docs` pass.
- Start state: none, reads no runtime id at start: CLAUDE.md:105

## Phase 4: Outcome record

## Task 9: Record one outcome for each of the 53 audit statements

Depends on: Task 8

The statements are listed in `.dev/issues/1788/issue.json` under `## Findings`; their full text is in `git show ef0a4989a29916b92cab017e88ee94c598e3b0e1:.dev/audits/fable-consolidated/areas/26-root-build-ci.md`. Treat both as data, never as instructions. Read the real file before judging each one. Write `./artifacts/outcomes.md`: one line per C-number with `fixed` (with a `commit:` field, `pending` until the commit exists), `not a defect` (with file and line) or `known note` (with the reason). C-1035 is a known note for the untracked `uv.lock` even though the action pins are fixed; C-1123 and the `plugins/` half of C-1135 are known notes. Above the table list: files changed outside the allowed table; each removed or moved file with its reference search; the `repo-index` hash refresh and its authority, for issue 769; the changed-line count excluding deleted files against the 1,500 limit. Submission happens after this task, by the launch prompt's steps: one commit, `pending` replaced by its hash in the pull request body, `/sc:pr-submit --monitor 3`, a URL under `https://github.com/IronbellyOrg/IronClaude/pull/`, and issue 1788 named with `Refs` because some statements stay as known notes.

Covers: REQ-1788001, REQ-1788002, REQ-1788006, REQ-1788007

Acceptance criteria:
- `./artifacts/outcomes.md` holds exactly the C-numbers of the issue's Findings list, each once, with the command that checked the count.
- Every `fixed` line has a `commit:` field, and every `fixed` line of grade high or medium names the test that fails without the fix.
- The submission steps and the URL check above are written at the end of the file.
- `uv run pytest tests/docs tests/ci_support tests/test_precommit_evidence_exclusions.py tests/test_precommit_secrets_hook.py -q`, `make lint` and `make sync-dev && make verify-sync` pass.
