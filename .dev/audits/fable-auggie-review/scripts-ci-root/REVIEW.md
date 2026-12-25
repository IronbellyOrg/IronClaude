# Manual code review in the format of /sc:auggie-review: snapshot of scripts, .github and the root build files

**Target**: snapshot, scripts, .github and the root build files (commit 46dd933c7 of branch ironbelly/cleanupaudit-fable)
**Reviewer**: manual review in the format of /sc:auggie-review (depth=deep, focus=all). THE AUGGIE PASS DID NOT RUN. The command itself did not succeed: its contract is `.dev/audits/fable-auggie-review/cli/return-contract.yaml` (failed).
**Generated**: 2026-12-25 02:30 UTC
**Source PR**: none (snapshot)
**Base ↔ Head**: none (snapshot)
**Stats**: 1 reviewer chunks, 30 findings (0 dropped during grounding)

> **The auggie pass did not run.** The `auggie` program is not installed on this machine and the protocol says to
> stop without it. On the recommendation of the coordinator's decision tool this is a manual review in the command's
> format: one `auggie-reviewer` agent (model alias `fable`) per chunk wrote the findings, a second, separate agent
> re-read the real lines for every finding (confirmed, refuted or uncertain), and a script checked every quoted line
> against the cited file. A confirmed finding carries the checker's grade. An uncertain one is lowered one tier unless
> its category floor prevents that. A refuted one is dropped (see `audit.log`). Nothing was run.

---

## Summary

30 grounded findings: 0 critical, 0 high, 5 medium, 21 low, 4 nit. Recommendation by the rubric's table: **Approve with comments**. This is a whole-area snapshot, so the recommendation describes the state of the code, not a pull request.

## Findings

### 🔴 Critical (block merge)

None.

### 🟠 High (should fix before merge)

None.

### 🟡 Medium (fix if cheap, otherwise file followup)

#### M1. Workflow actions are pinned to movable tags and most jobs set no token permissions
- **File**: `.github/workflows/test.yml:37`
- **Category**: security
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#5`)
- **Evidence**:
  ```yaml
  uses: astral-sh/setup-uv@v10.3.2
  ```
- **Why this matters**: Every action in the four workflows (actions/checkout@v4, astral-sh/setup-uv@v10.3.2, actions/upload-artifact@v4, actions/download-artifact@v4, actions/setup-node@v4) is referenced by tag, which its owner can move to new code. Only doctor-check and evidence-guard declare `permissions: contents: read` and `persist-credentials: false`; the plan, shard, test, swarm, lint and test-summary jobs, and all of boundary-guard.yml, ci-trial.yml and the contract3 workflow, inherit the repository default token scope and leave the token in .git/config. A moved tag would run with that token.
- **Recommendation**: Pin each action to a full commit SHA with the tag in a comment, and add a top-level `permissions: contents: read` to all four workflow files.
- **Orchestrator check**: Every uses: line in test.yml, boundary-guard.yml:41 and ci-trial.yml:37,40,84 is a tag, and permissions and persist-credentials appear only at test.yml:303-310 and :348-356. Overstated in one point: contract3-generator-constraint-lint.yml uses no action and no checkout, so no token is left in .git/config there; the repository's default token scope is a setting not visible in the files.

#### M2. CI comment says the dependency check audits a uv.lock environment, but uv.lock is gitignored and not tracked
- **File**: `.github/workflows/test.yml:252`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#3`)
- **Evidence**:
  ```yaml
  # Audit a separate uv.lock-resolved project env, not the activated [dev]
  ```
- **Why this matters**: git ls-files shows no uv.lock and .gitignore ignores it twice, so a CI checkout has no lock file and `uv run` inside `make verify-deps` resolves the newest versions that pyproject.toml's open lower bounds allow. The allow-list check therefore runs against a floating set: a new sub-dependency in any upstream release fails the lint job for every pull request with no change in this repo, and no run is reproducible. The comment at line 79 makes the same claim about uv.lock staying unchanged.
- **Recommendation**: Either track uv.lock (and pass --locked in CI) or correct both comments to say the environment is resolved fresh on each run.
- **Orchestrator check**: git ls-files lists no uv.lock and .gitignore:178 and :231 ignore it, while .github/workflows/test.yml:79-80 and :252-254 speak of uv.lock staying unchanged and of a uv.lock-resolved environment; Makefile:410 runs uv run, and scripts/verify_deps.py:73-90 compares installed names to the allow-list, so the audited set is resolved fresh on each CI run.

#### M3. The hardcoded-secrets pre-commit hook skips the first staged file, sees only YAML files, and can scan the whole tree
- **File**: `.pre-commit-config.yaml:70`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#2`)
- **Evidence**:
  ```yaml
  bash -c '
  ```
- **Why this matters**: The hook reuses the id check-yaml and only replaces its entry, so it keeps that hook's file filter (YAML files only): a secret in a .py, .env, .json or .md file is never passed to it. pre-commit appends the file names after the script, and with bash -c the first appended name becomes $0, so "$@" leaves out the first file. When exactly one YAML file is staged, "$@" is empty and grep -r with no file searches the whole working directory, including .git and .venv, which is slow and can block a commit on unrelated content.
- **Recommendation**: Make it a repo: local hook with language: system, types: [text], and pass a placeholder for $0 (bash -c '...' --), or drop it and rely on detect-secrets.
- **Orchestrator check**: .pre-commit-config.yaml:67-76 reuses id check-yaml with only name and entry replaced, and the entry is bash -c '<script>' with no placeholder, so the first appended file name becomes $0 and "$@" omits it; with one file grep -rE gets no path and searches the working directory. The YAML-only file filter comes from the outside hook's own manifest (documented behaviour, not in this repository and not run here).

#### M4. The A/B report recommends promotion for small gains and calls large gains marginal
- **File**: `scripts/ab_test_workflows.py:150`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#24`)
- **Evidence**:
  ```python
  variant_b_stats["mean"] > variant_a_stats["mean"] * 0.8
  ```
- **Why this matters**: The comment says 'At least 20% better', but with the default lower-is-better metric (tokens_used) a winning B has a lower mean, and `b_mean > a_mean * 0.8` is true exactly when B is less than 20 percent better. A 5 percent gain prints 'Promote Variant B (significant improvement)' and a 40 percent gain prints 'Marginal improvement'. The function also ignores lower_is_better, so the higher-is-better case uses the same wrong side.
- **Recommendation**: Pass lower_is_better in and test `b_mean <= a_mean * 0.8` for lower-is-better and `b_mean >= a_mean * 1.2` otherwise; add one test per direction.
- **Orchestrator check**: scripts/ab_test_workflows.py:149-154 promotes when b_mean > a_mean * 0.8; in the lower-is-better case (default at line 163, B wins when b_mean <= a_mean, lines 120-126) that is true for gains under 20 percent and false for larger ones, the reverse of the comment. generate_recommendation takes no lower_is_better (line 203), and for higher-is-better the test is always true, so it always promotes. No workflow or target runs the script.

#### M5. The retire-data generator reads shipped skills from disk folders, so a leftover untracked folder hides a removed skill
- **File**: `scripts/gen_retired_install_data.py:107`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: medium; id `scripts-ci-root#27`)
- **Evidence**:
  ```python
  return [p.name for p in base.iterdir() if p.is_dir()] if base.is_dir() else []
  ```
- **Why this matters**: Without --ref the 'shipped today' names are every folder on disk, tracked or not, while the --ref branch above it counts only folders that hold a tracked file. After a skill with Python scripts is deleted, its folder usually survives with only __pycache__ inside, so the write run still counts the skill as shipped and leaves it out of the retire data. The release check on the merge commit (--check --ref) then reports the file out of date, and regenerating on the same machine writes the same wrong file again. Commands and agents have the same gap for untracked .md files (line 94).
- **Recommendation**: Read the working-tree names with `git ls-files` (or always through the ls-tree reader with HEAD plus the index) so both modes use tracked files only.
- **Orchestrator check**: scripts/gen_retired_install_data.py:106-107 lists every folder on disk when no --ref is given, while lines 98-105 count only folders with a tracked file; line 163 skips any name counted as shipped, and scripts/release_prep.py:1009-1013 runs the check with --ref on the merge commit. The mismatch needs a leftover untracked skill folder on the machine, which is a state of the working tree, not shown in the repository.

### 🟢 Low (nice-to-have)

#### L1. The plugin-loaded CI step passes on any output that contains the word superclaude, including an import error
- **File**: `.github/workflows/test.yml:245`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: medium; id `scripts-ci-root#4`)
- **Evidence**:
  ```yaml
  pytest --trace-config 2>&1 | grep -q "superclaude" && echo "✅ Plugin loaded successfully" || (echo "❌ Plugin not loaded" && exit 1)
  ```
- **Why this matters**: stderr is merged into the pipe and the match is the bare word, so a traceback from a plugin that fails to import (its path contains superclaude) satisfies the check, as does any test path or package line that holds the word. The command also names no path and no --collect-only, so it starts the full test suite in the lint job (including the hook-rewriting file that the workflow says must not run there in parallel context) until grep closes the pipe.
- **Recommendation**: Use `pytest --trace-config --collect-only -q tests/unit 2>/dev/null | grep -q 'PLUGIN registered.*superclaude.pytest_plugin'` or assert on `pytest -p superclaude --version`, and fail on a non-zero pytest exit.
- **Orchestrator check**: .github/workflows/test.yml:245 merges stderr and greps the bare word superclaude, so any line holding it passes, and pyproject.toml:103 (testpaths = tests) means the command names the whole suite. Lowered: how far the suite runs before grep closes the pipe, and whether the hook-rewriting test file is reached, cannot be established without running it.

#### L2. The fixtures CI step passes when only one of the five named fixtures exists
- **File**: `.github/workflows/test.yml:249`
- **Category**: tests
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#7`)
- **Evidence**:
  ```yaml
  pytest --fixtures | grep -E "(confidence_checker|self_check_protocol|reflexion_pattern|token_budget|pm_context)"
  ```
- **Why this matters**: grep exits 0 on the first line that matches any one alternative, so removing four of the five fixtures still passes. The run step has no pipefail (no explicit shell), so a failing pytest is also hidden as long as one line matched.
- **Recommendation**: Loop over the five names and require each one, or replace the step with a small test that requests all five fixtures.
- **Orchestrator check**: .github/workflows/test.yml:249 pipes pytest --fixtures into one grep -E with five alternatives; grep exits 0 on any single match and the step sets no shell with pipefail, so one fixture is enough and a pytest failure is hidden.

#### L3. Job outputs are pasted into a shell command inside single quotes in the summary job
- **File**: `.github/workflows/test.yml:421`
- **Category**: security
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#6`)
- **Evidence**:
  ```yaml
  python scripts/ci_selection.py check --phase summary --records "$RUNNER_TEMP/records" --commit ${{ github.sha }} --run-id ${{ github.run_id }} --attempt ${{ github.run_attempt }} --event ${{ github.event_name }} --needs-json '${{ toJSON(needs) }}' ${{ inputs.baseline && '--baseline' || '' }}
  ```
- **Why this matters**: toJSON(needs) includes the plan job's outputs, and the `hash` output is whatever text the pull request's own scripts/ci_selection.py prints after `assignment-hash: `. A single quote in that text ends the quoting and the rest runs as shell in the summary job. It crosses no privilege boundary today (the same pull request code already runs with the same token), so this is hygiene, but it becomes a real injection if the summary job is ever given more rights.
- **Recommendation**: Pass the value through `env: NEEDS_JSON: ${{ toJSON(needs) }}` and use --needs-json "$NEEDS_JSON", as the other steps already do for PLAN_HASH and EXPECTED.
- **Orchestrator check**: .github/workflows/test.yml:421 pastes ${{ toJSON(needs) }} inside single quotes, and needs.plan.outputs.hash is the raw text after 'assignment-hash: ' written at line 56, so a single quote in it ends the quoting. As the finding itself says, the same pull request code already runs with the same token, so no boundary is crossed today.

#### L4. Broad unanchored ignore rules hide new source folders named lib, build, logs and similar
- **File**: `.gitignore:13`
- **Category**: anti-pattern
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `scripts-ci-root#20`)
- **Evidence**:
  ```text
  lib/
  ```
- **Why this matters**: lib/, build/, var/, parts/, env/, logs/, temp/, tmp/, site/, private/ and secrets/ are ignored at any depth. The file already carries three hand-written exceptions for skill folders that this hid; the next skill or package with such a folder name will be left out of a commit without any warning, and the install will ship without it.
- **Recommendation**: Anchor the Python build rules to the repository root (/build/, /lib/, /dist/ and so on).
- **Orchestrator check**: .gitignore:7 build/, :13 lib/, :22 parts/, :24 var/, :59 env/, :85 logs/, :133-134 temp/ and tmp/, :158 site/, :170-171 secrets/ and private/ carry no leading slash; git check-ignore matched a/lib/, a/build/ and a/logs/, and lines 14-20 are hand-written exceptions for skill folders.

#### L5. make test-plugin and make verify exit 0 when the plugin is not loaded or the doctor fails
- **File**: `Makefile:35`
- **Category**: error-handling
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#12`)
- **Evidence**:
  ```text
  @uv run python -m pytest --trace-config 2>&1 | grep -A2 "registered third-party plugins:" | grep superclaude && echo "✅ Plugin loaded successfully" || echo "❌ Plugin not loaded"
  ```
- **Why this matters**: The `|| echo` branch ends with status 0, so the target succeeds either way. `make verify` (lines 54 and 57) has the same shape and then prints 'Phase 1 verification complete' unconditionally at line 60, and the install target tells users to run it as the check.
- **Recommendation**: End the failure branch with `{ echo ...; exit 1; }` in both targets.
- **Orchestrator check**: Makefile:35, :54 and :57 each end in `|| echo`, which exits 0, and line 60 prints 'Phase 1 verification complete' without condition; line 11 points users to make verify.

#### L6. The translate target depends on one person's home folder and is missing from .PHONY
- **File**: `Makefile:110`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#15`)
- **Evidence**:
  ```text
  ln -sf ~/github/neural/src-tauri/target/release/neural-cli ~/.local/bin/neural-cli; \
  ```
- **Why this matters**: The target links a binary from ~/github/neural, which exists on no other machine, reports 'installed' even when the link target is missing, and then fails. It is advertised in `make help` and is not in the .PHONY list at line 1.
- **Recommendation**: Remove the translate target and its help line.
- **Orchestrator check**: Makefile:105-121 links ~/github/neural/.../neural-cli with ln -sf, prints 'installed' with no check of the link target, then runs it; translate is not in .PHONY (line 1) and is listed in help (line 611).

#### L7. verify-sync tells the user to run sync-dev for drift that sync-dev cannot fix
- **File**: `Makefile:403`
- **Category**: api-contract
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#13`)
- **Evidence**:
  ```text
  echo "❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/."; \
  ```
- **Why this matters**: sync-dev only copies files; it never removes a file from .claude/ that was deleted or renamed in src/. verify-sync compares skills with `diff -rq` (line 203), which reports such a leftover as a difference, so after a file is removed from a skill the pair fails until someone deletes the mirror copy by hand. The two targets also disagree on templates: sync-dev skips any agent-memory folder (line 166) while verify-sync checks every template file (line 319).
- **Recommendation**: Have sync-dev clear each mirrored skill folder before copying (or use rsync -a --delete per folder), and apply the same exclusions in both targets.
- **Orchestrator check**: sync-dev (Makefile:125-181) only copies with cp and never deletes, while verify-sync compares skills with diff -rq (line 203), which reports a leftover mirror file, and line 403 says sync-dev fixes it. The template disagreement (line 166 skips agent-memory, line 319 does not) is real in the code but has no effect today: no agent-memory folder exists under src/superclaude/templates.

#### L8. verify-deps prints EXIT=0 always; the status it claims to show is never the script's
- **File**: `Makefile:411`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#10`)
- **Evidence**:
  ```text
  @echo "EXIT=$$?"
  ```
- **Why this matters**: Each recipe line runs in its own shell, so $? here is always 0. When scripts/verify_deps.py fails, make stops before this line; when it passes, the line prints EXIT=0. The line can only mislead a reader of the log.
- **Recommendation**: Delete the line.
- **Orchestrator check**: Makefile:410-411 are two recipe lines, each run in its own shell, so $$? on line 411 is the status of a fresh shell (0); a failing verify_deps.py stops make before the echo.

#### L9. Check 8 prints 'frontmatter complete' for a skill it has just reported as incomplete
- **File**: `Makefile:489`
- **Category**: logging
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#11`)
- **Evidence**:
  ```text
  echo "  ✅ [Check 8]: $$(dirname $$skill_md | xargs basename) frontmatter complete"; \
  ```
- **Why this matters**: The success line sits after the inner loop with no condition, so a SKILL.md that misses name, description or allowed-tools gets an error line followed by a green 'frontmatter complete' line for the same skill.
- **Recommendation**: Track a per-skill flag and print the success line only when no field was missing.
- **Orchestrator check**: Makefile:483-489: the 'frontmatter complete' echo on line 489 follows the inner field loop with no condition, so it prints after an error line for the same SKILL.md. The error count is still raised, so the target still fails.

#### L10. Architecture lint writes to a fixed file name in /tmp
- **File**: `Makefile:522`
- **Category**: concurrency
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#9`)
- **Evidence**:
  ```text
  --scan-paths src/superclaude/cli/ > /tmp/arch_lint_check11.out 2>&1; then \
  ```
- **Why this matters**: This repository is worked on by many agents in parallel worktrees on one machine, and each `make lint` or `make lint-architecture` writes, reads and deletes the same /tmp/arch_lint_check11.out. Two runs at once can print the other run's errors or nothing (one run removes the file before the other cats it), and on a shared host another user can pre-create the path as a symlink so the redirect overwrites a file of the caller.
- **Recommendation**: Capture the output in a shell variable (out=$$(... 2>&1) || { echo "$$out"; errors=...; }) or use mktemp.
- **Orchestrator check**: Makefile:522-528 writes, reads and removes the fixed path /tmp/arch_lint_check11.out. Lowered: the worst outcome of two runs at once is missing or mixed error text for Check 11 (the error count is still raised), and the symlink case needs another user on the same host.

#### L11. Four version numbers disagree across VERSION, pyproject.toml, package.json and __version__.py
- **File**: `VERSION:1`
- **Category**: api-contract
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#1`)
- **Evidence**:
  ```text
  3.7
  ```
- **Why this matters**: VERSION says 3.7, pyproject.toml and src/superclaude/__init__.py say 6.5.0, package.json says 4.1.7 and src/superclaude/__version__.py says 0.4.0. scripts/build_superclaude_plugin.py reads VERSION and would stamp the plugin as 3.7, and release_prep_write.py only updates pyproject.toml and __init__.py, so the other three never move with a release.
- **Recommendation**: Delete VERSION and src/superclaude/__version__.py (nothing but the broken plugin build reads them) or make the release edit step update them; set or remove the package.json version.
- **Orchestrator check**: VERSION:1 is 3.7, pyproject.toml:7 and src/superclaude/__init__.py:8 are 6.5.0, package.json:3 is 4.1.7, src/superclaude/__version__.py:3 is 0.4.0; release_prep_write.py:104 sets only the first two. Lowered: the only reader of VERSION (scripts/build_superclaude_plugin.py:25) fails earlier at line 22 because the manifest folder is missing, so nothing is stamped 3.7 today, and no file imports the __version__.py module.

#### L12. package.json runs and ships a bin/ folder that does not exist
- **File**: `package.json:6`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#17`)
- **Evidence**:
  ```json
  "postinstall": "node ./bin/install.js",
  ```
- **Why this matters**: No bin/ folder is tracked, so `npm install` in the repository root fails in the postinstall step and `npm run update` fails too. The file still declares a public registry publish configuration under a scoped package name, for a fork that scripts/README.md says is not published.
- **Recommendation**: Delete package.json, or remove the two scripts, the files entry and publishConfig.
- **Orchestrator check**: package.json:6-7 run node ./bin/install.js and ./bin/update.js, line 12 ships bin/, lines 46-49 set a public registry; no bin folder exists on disk or in git. Narrower than stated: scripts/README.md:3 says the fork is not published to PyPI and does not mention npm.

#### L13. jinja2 is a declared runtime dependency that no tracked Python file imports
- **File**: `pyproject.toml:40`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#18`)
- **Evidence**:
  ```toml
  "jinja2>=3.0",
  ```
- **Why this matters**: A search of every tracked .py file for 'jinja' (any letter case) finds nothing, so every install pulls jinja2 and MarkupSafe for no use, and both sit in the dependency allow-list.
- **Recommendation**: Remove jinja2 from dependencies and jinja2 and markupsafe from scripts/dependency_baseline.txt.
- **Orchestrator check**: pyproject.toml:40 declares jinja2>=3.0; a case-insensitive search for 'jinja' over every tracked .py file found nothing, and outside .dev and docs the word appears only in pyproject.toml, scripts/dependency_baseline.txt and the two PROJECT_INDEX files.

#### L14. A generated pipeline result file is tracked at the repository root
- **File**: `return-contract.yaml:1`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `scripts-ci-root#19`)
- **Evidence**:
  ```yaml
  completed_steps:
  ```
- **Why this matters**: The file is the output of one past pipeline run (outcome SUCCESS, an empty resume command). Nothing in the Makefile, pyproject.toml, the workflows or the scripts reads a return-contract.yaml at the root; the scripts that use that file name read it inside run folders.
- **Recommendation**: Remove the file from the repository.
- **Orchestrator check**: return-contract.yaml is tracked at the root and holds one finished run (lines 1-17, outcome SUCCESS, empty resume_command); no hit for the name in Makefile, pyproject.toml, the workflows or the pre-commit file, and the three reflect scripts read it only inside run folders (reflect_shadow_exit.py:224, reflect_stage0a_replay.py:346, reflect_verdict_replay.py:64).

#### L15. analyze_workflow_metrics.py accepts --task-type and ignores it
- **File**: `scripts/analyze_workflow_metrics.py:326`
- **Category**: api-contract
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#25`)
- **Evidence**:
  ```python
  parser.add_argument("--task-type", help="Filter by specific task type")
  ```
- **Why this matters**: The usage text shows `--task-type bug_fix`, but args.task_type is never read, so the report always covers every task type. The period filter at line 57 also compares a timezone-free `datetime.now()` with stored timestamps and raises TypeError for any record whose timestamp carries an offset.
- **Recommendation**: Filter the metrics by task type before the report, or remove the option; compare in UTC.
- **Orchestrator check**: scripts/analyze_workflow_metrics.py:326 defines --task-type and main (lines 329-342) reads only args.period and args.output; line 45 uses a naive datetime.now() and line 57 compares it with datetime.fromisoformat of the stored timestamp, which raises TypeError when that value has an offset.

#### L16. The plugin build script cannot run: its manifest folder does not exist
- **File**: `scripts/build_superclaude_plugin.py:22`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#16`)
- **Evidence**:
  ```python
  with (MANIFEST_DIR / "metadata.json").open() as f:
  ```
- **Why this matters**: plugins/superclaude/manifest/ is not in the repository, so `make build-plugin` ends in a FileNotFoundError traceback; the Makefile help text itself says the target is broken. `make sync-plugin-repo` depends on it and would otherwise run six `rsync -a --delete` commands into an unquoted $(PLUGIN_REPO) path.
- **Recommendation**: Remove the script and the two Makefile targets, or restore the manifest folder and quote the rsync paths.
- **Orchestrator check**: plugins/superclaude/manifest does not exist on disk or in git, and scripts/build_superclaude_plugin.py:22 opens metadata.json there without a guard; Makefile:607-608 call both targets broken, and Makefile:96-101 pass $(PLUGIN_REPO) to rsync -a --delete unquoted.

#### L17. cleanup.sh never removes egg-info folders and points to a script that does not exist
- **File**: `scripts/cleanup.sh:46`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#23`)
- **Evidence**:
  ```bash
  safe_remove "*.egg-info" "Egg-info directories"
  ```
- **Why this matters**: The pattern is quoted, so safe_remove tests for a file literally named *.egg-info, finds none and prints 'not found (already clean)' while the real folders stay. Line 99 tells the user to run python3 scripts/validate_pypi_ready.py, which is not in the repository, and the PyPI steps contradict scripts/README.md, which says this fork is not published.
- **Recommendation**: Loop over the unquoted glob (for d in *.egg-info; do ...) and drop the stale next-step lines, or delete the script since `make clean` covers the same ground.
- **Orchestrator check**: scripts/cleanup.sh:46 passes the quoted text "*.egg-info" to safe_remove, whose test at line 28 is [ -e "$target" ], so the glob is never expanded; line 99 names scripts/validate_pypi_ready.py, which does not exist.

#### L18. cleanup.sh deletes backup and temp files across the whole tree, including .git, .venv and .dev, with no confirmation
- **File**: `scripts/cleanup.sh:69`
- **Category**: anti-pattern
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#22`)
- **Evidence**:
  ```bash
  find . -name "*.bak" -type f -delete 2>/dev/null || true
  ```
- **Why this matters**: Lines 66 to 70 and 79 to 82 run `find . ... -delete` for *.tmp, *.temp, *~, *.bak, *.backup and ._* from the repository root with no excluded folder, no dry run and no prompt. Those patterns are gitignored, so a deleted file (for example a hand-made .bak of a config, or a work file under .dev/) is not in git and cannot be recovered; the search also walks .git and .venv. Errors are discarded and the script always prints 'Cleanup completed successfully'.
- **Recommendation**: Use `git clean -n -X` style listing first, exclude .git, .venv and .dev, and require a --yes flag before deleting.
- **Orchestrator check**: scripts/cleanup.sh:66-70 and :79-82 run find . -delete from the project root with no excluded folder, no dry run and no prompt, discard errors, and line 85 always reports success; .gitignore:124-125 ignore *.backup and *.bak, so such files are not in git. Lowered: the script is run by hand only (no caller in the Makefile, workflows or other scripts) and removing these file types is its stated job.

#### L19. githubhttps.sh rewrites the user's global git configuration and contacts an unrelated outside repository
- **File**: `scripts/githubhttps.sh:4`
- **Category**: anti-pattern
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `scripts-ci-root#21`)
- **Evidence**:
  ```bash
  git config --global url."https://github.com/".insteadOf "git@github.com:"
  ```
- **Why this matters**: The script changes ~/.gitconfig for every repository of whoever runs it, with no prompt, no check for an existing value and no `set -e`. Line 7 then runs `git ls-remote` against a hard-coded third-party repository that has nothing to do with this project, which is a network call to an outside party from a project that forbids contact with other repositories. It looks like one person's debugging note that was committed.
- **Recommendation**: Delete the script; if the rewrite is needed, document the one git config command in the developer guide.
- **Orchestrator check**: scripts/githubhttps.sh:4 sets a global insteadOf rule with no prompt and no set -e, and line 7 runs git ls-remote against a hard-coded outside repository. Lowered: nothing in the Makefile, workflows, scripts, src or tests calls the script, and the project rule the finding cites forbids contact with the fork's parent project, not with every outside repository.

#### L20. release_prep_write.py edit reads tags from origin without the check that origin is not the upstream project
- **File**: `scripts/release_prep_write.py:87`
- **Category**: security
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#28`)
- **Evidence**:
  ```python
  tags = rp._tags()
  ```
- **Why this matters**: release_prep.py contacts origin only after _context has proven that origin is not the upstream project (its comment at line 305 says 'never fetch from it'). The `edit` call never runs _context, so `git ls-remote --tags origin` runs against whatever origin is, including the forbidden upstream if a checkout is misconfigured.
- **Recommendation**: Call rp._origin() (or rp._context) at the start of edit and refuse when it returns None.
- **Orchestrator check**: scripts/release_prep_write.py:103-109 (edit) reaches rp._tags() at line 87 with no call to rp._origin or rp._context, and release_prep.py:239 runs git ls-remote --tags origin; the upstream refusal lives only in _context (release_prep.py:291-306). It is a read, and only reaches the forbidden project in a checkout whose origin is set wrongly.

#### L21. release_prep_write.py edit rewrites the version files before it knows the changelog can be cut
- **File**: `scripts/release_prep_write.py:105`
- **Category**: data-integrity
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `scripts-ci-root#29`)
- **Evidence**:
  ```python
  if not _set_version(path, key, version):
  ```
- **Why this matters**: The version is written to pyproject.toml and __init__.py first; only then does _cut_changelog refuse (no [Unreleased] text) or the tag read or the generator fail. The call exits 1 with the two files already changed, and the changelog and retire data not. A rerun does not undo it, so the tree holds a half-made prep until someone restores the files by hand.
- **Recommendation**: Run the refusals first (changelog section present, tag list readable), then write all files.
- **Orchestrator check**: scripts/release_prep_write.py:104-106 write the version to both files before line 107 runs _cut_changelog (refusal at line 61) and _regenerate_retire_data (failures at lines 89 and 99), so an exit 1 leaves the two files changed. Lowered: both files are tracked, so git restores them, and a rerun after the cause is fixed completes the edit.

### 💬 Nits (style, naming, comments)

#### N1. ci-trial.yml comment names a job that no longer holds the steps, and the workflow README omits the file
- **File**: `.github/workflows/ci-trial.yml:6`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: nit, confidence: high; id `scripts-ci-root#8`)
- **Evidence**:
  ```yaml
  # The install and mirror steps below repeat those of the `test` job in test.yml exactly
  ```
- **Why this matters**: In test.yml the install and mirror steps are in the `shard` job; the `test` job is now a gate that checks out nothing. .github/workflows/README.md lists three workflows and does not describe ci-trial.yml at all.
- **Recommendation**: Say `shard` job in the comment and add a ci-trial.yml entry to the README.
- **Orchestrator check**: .github/workflows/ci-trial.yml:6 names the `test` job, but in test.yml the install and mirror steps sit in `shard` (lines 59-91) and `test` (line 138) only downloads records; tests/identity/test_ci_trial_workflow.py:30 compares against the shard job. .github/workflows/README.md lists three workflows (headings at lines 9, 44, 48) and has no ci-trial entry.

#### N2. reflect-eval builds its output folder name with two separate clock reads
- **File**: `Makefile:561`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `scripts-ci-root#14`)
- **Evidence**:
  ```text
  @mkdir -p .dev/eval-workspaces/sc-reflect/iterations/$(shell date +%Y%m%d-%H%M%S)
  ```
- **Why this matters**: The folder is created with one `$(shell date ...)` and handed to grader.py with a second one two lines later. When the two reads fall on different seconds the grader is given a folder that was not created. reflect-eval-quick has the same pattern, and its own note says it runs the full set, not the quick subset its name and comment promise.
- **Recommendation**: Compute the stamp once in a single shell line (stamp=$$(date ...); mkdir -p .../$$stamp; uv run ... .../$$stamp).
- **Orchestrator check**: Makefile:561 and :563 (and :569, :571) each call $(shell date +%Y%m%d-%H%M%S) separately, so the made folder and the folder handed to grader.py differ if a second boundary falls between the two reads; line 572 states the quick target runs the full set. Lowered: the mismatch needs the two reads to straddle a second, which is rare.

#### N3. The gh error message of complexity_facts.py prints 'view' where the issue number belongs
- **File**: `scripts/complexity_facts.py:226`
- **Category**: logging
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: nit, confidence: high; id `scripts-ci-root#26`)
- **Evidence**:
  ```python
  raise RuntimeError(f"gh {args[0]} view {args[1]}: {first}")
  ```
- **Why this matters**: args is ['issue', 'view', '<number>', ...], so args[1] is the word 'view' and a failure reads 'gh issue view view: ...' with no number. The number is args[2].
- **Recommendation**: Use args[2] in the message.
- **Orchestrator check**: scripts/complexity_facts.py:226 formats 'gh {args[0]} view {args[1]}', and the callers at lines 231 and 235 pass ['issue'|'pr', 'view', '<number>', ...], so args[1] is the word 'view' and the number (args[2]) is not printed.

#### N4. swarm_env_readiness.sh advises a make target that does not exist
- **File**: `scripts/swarm_env_readiness.sh:89`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: nit, confidence: high; id `scripts-ci-root#30`)
- **Evidence**:
  ```bash
  bad "$label not importable. Install project deps (e.g. 'make dev' / 'uv pip install $module')."
  ```
- **Why this matters**: The Makefile has no `dev` target; the install target is `make install`. A user who follows the message gets 'No rule to make target dev'.
- **Recommendation**: Say 'make install'.
- **Orchestrator check**: scripts/swarm_env_readiness.sh:89 advises 'make dev'; the Makefile has no dev target (the .PHONY list at line 1 and the targets through line 582 hold none), the install target is at line 6.

## Architectural / Cross-Cutting Observations

These were written by the reviewer agents and were NOT re-checked by a second agent.

- **Several checks report success without proving anything** (tests, reviewer grade medium, chunk scripts-ci-root). The plugin-loaded step, the fixtures step, make test-plugin, make verify, Check 8 of the architecture lint, the EXIT line of verify-deps, the hardcoded-secrets hook and cleanup.sh all print a green or 'done' message on paths where the thing they name was not checked or not done. Each is small, but together they make the green output of the build files unreliable as evidence. Recommendation: Give every check an explicit failing branch with a non-zero exit, and remove messages that are printed unconditionally. Files: `.github/workflows/test.yml`, `Makefile`, `.pre-commit-config.yaml`, `scripts/cleanup.sh`
- **Leftovers of the upstream project remain in the root build files and scripts** (dead-code, reviewer grade low, chunk scripts-ci-root). The npm wrapper with no bin folder, the PyPI token template for a fork that is not published, the stale VERSION file, the broken plugin build, the translate target, the PyPI cleanup script and two metric scripts that nothing runs are all inherited or personal files that no test, workflow or documented procedure of this fork uses. They are where most of the defects in this chunk sit. Recommendation: Remove them in one cleanup change instead of fixing each defect. Files: `VERSION`, `package.json`, `.env.example`, `return-contract.yaml`, `Makefile`, `scripts/cleanup.sh`, `scripts/build_superclaude_plugin.py`, `scripts/githubhttps.sh`, `scripts/ab_test_workflows.py`, `scripts/analyze_workflow_metrics.py`
- **Unpinned inputs make CI results depend on the day they run** (architecture, reviewer grade medium, chunk scripts-ci-root). Actions are referenced by tag, uv.lock is not tracked, and every dependency in pyproject.toml has only a lower bound, while the Claude CLI and ruff are pinned exactly. A pull request can fail or pass because of an upstream release and a past run cannot be reproduced. Recommendation: Track uv.lock and install with it in CI, and pin actions to commit SHAs. Files: `.github/workflows/test.yml`, `.github/workflows/ci-trial.yml`, `.github/workflows/boundary-guard.yml`, `.gitignore`, `pyproject.toml`

## Coverage

- **scripts-ci-root**: 51 files read fully, 8 skimmed, 8 not read. scripts/worktree_cleanup.py (6,094 lines): read lines 640-1069 (the command allowlist and the process runner) and 4900-5280 (the removal steps); the rest was only searched for deletes, temp files, shell use and broad exception handlers, so defects in its archive, lock and report code would not have been seen. scripts/ci_selection.py (2,356 lines): read lines 330-500, 750-1045 and 1280-1525 (partition, the plan, job and summary checks, the check command); the timings, compare, trials and report parts were not read. The five reflect scripts were only searched for risky calls. .secrets.baseline was checked for shape and file list only; no secret value was read out. Not verified, because no network or gh call was allowed: whether the action tags used exist, the live GitHub rulesets and default token permissions of the repository, and whether the @ironbelly code owner resolves. The claim that the plugin-loaded step starts the whole suite before grep closes the pipe was reasoned from the command, not run. The staging parity script fails by design while only the development branch requires the Evidence guard check; docs/developer-guide/branch-protection.md line 145 states this, so it is not reported as a finding.

## Audit

- Auggie chunks: 0 (the program is not installed; succeeded: 0, retried: 0, skipped: all)
- Reviewer agent chunks: 1 (unreadable results: 0)
- Findings dropped during grounding: 0 (see `audit.log`)
- Persona cross-check: disabled (no Auggie findings to compare with)
- Reviewer agent model: fable (passed as the Agent tool model argument on every spawn)
- Token cost: not measured
