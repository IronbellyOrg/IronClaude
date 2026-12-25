**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 15 of 17. The auggie pass did not run.**

### scripts-ci-root L8. verify-deps prints EXIT=0 always; the status it claims to show is never the script's
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:411` (dead-code)
- Evidence:
```text
@echo "EXIT=$$?"
```
- Why: Each recipe line runs in its own shell, so $? here is always 0. When scripts/verify_deps.py fails, make stops before this line; when it passes, the line prints EXIT=0. The line can only mislead a reader of the log.
- Fix: Delete the line.
- Orchestrator check: Makefile:410-411 are two recipe lines, each run in its own shell, so $$? on line 411 is the status of a fresh shell (0); a failing verify_deps.py stops make before the echo.

### scripts-ci-root L9. Check 8 prints 'frontmatter complete' for a skill it has just reported as incomplete
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:489` (logging)
- Evidence:
```text
echo "  ✅ [Check 8]: $$(dirname $$skill_md | xargs basename) frontmatter complete"; \
```
- Why: The success line sits after the inner loop with no condition, so a SKILL.md that misses name, description or allowed-tools gets an error line followed by a green 'frontmatter complete' line for the same skill.
- Fix: Track a per-skill flag and print the success line only when no field was missing.
- Orchestrator check: Makefile:483-489: the 'frontmatter complete' echo on line 489 follows the inner field loop with no condition, so it prints after an error line for the same SKILL.md. The error count is still raised, so the target still fails.

### scripts-ci-root L10. Architecture lint writes to a fixed file name in /tmp
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:522` (concurrency)
- Evidence:
```text
--scan-paths src/superclaude/cli/ > /tmp/arch_lint_check11.out 2>&1; then \
```
- Why: This repository is worked on by many agents in parallel worktrees on one machine, and each `make lint` or `make lint-architecture` writes, reads and deletes the same /tmp/arch_lint_check11.out. Two runs at once can print the other run's errors or nothing (one run removes the file before the other cats it), and on a shared host another user can pre-create the path as a symlink so the redirect overwrites a file of the caller.
- Fix: Capture the output in a shell variable (out=$$(... 2>&1) || { echo "$$out"; errors=...; }) or use mktemp.
- Orchestrator check: Makefile:522-528 writes, reads and removes the fixed path /tmp/arch_lint_check11.out. Lowered: the worst outcome of two runs at once is missing or mixed error text for Check 11 (the error count is still raised), and the symlink case needs another user on the same host.

### scripts-ci-root L11. Four version numbers disagree across VERSION, pyproject.toml, package.json and __version__.py
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `VERSION:1` (api-contract)
- Evidence:
```text
3.7
```
- Why: VERSION says 3.7, pyproject.toml and src/superclaude/__init__.py say 6.5.0, package.json says 4.1.7 and src/superclaude/__version__.py says 0.4.0. scripts/build_superclaude_plugin.py reads VERSION and would stamp the plugin as 3.7, and release_prep_write.py only updates pyproject.toml and __init__.py, so the other three never move with a release.
- Fix: Delete VERSION and src/superclaude/__version__.py (nothing but the broken plugin build reads them) or make the release edit step update them; set or remove the package.json version.
- Orchestrator check: VERSION:1 is 3.7, pyproject.toml:7 and src/superclaude/__init__.py:8 are 6.5.0, package.json:3 is 4.1.7, src/superclaude/__version__.py:3 is 0.4.0; release_prep_write.py:104 sets only the first two. Lowered: the only reader of VERSION (scripts/build_superclaude_plugin.py:25) fails earlier at line 22 because the manifest folder is missing, so nothing is stamped 3.7 today, and no file imports the __version__.py module.

### scripts-ci-root L12. package.json runs and ships a bin/ folder that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `package.json:6` (dead-code)
- Evidence:
```json
"postinstall": "node ./bin/install.js",
```
- Why: No bin/ folder is tracked, so `npm install` in the repository root fails in the postinstall step and `npm run update` fails too. The file still declares a public registry publish configuration under a scoped package name, for a fork that scripts/README.md says is not published.
- Fix: Delete package.json, or remove the two scripts, the files entry and publishConfig.
- Orchestrator check: package.json:6-7 run node ./bin/install.js and ./bin/update.js, line 12 ships bin/, lines 46-49 set a public registry; no bin folder exists on disk or in git. Narrower than stated: scripts/README.md:3 says the fork is not published to PyPI and does not mention npm.

### scripts-ci-root L13. jinja2 is a declared runtime dependency that no tracked Python file imports
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `pyproject.toml:40` (dead-code)
- Evidence:
```toml
"jinja2>=3.0",
```
- Why: A search of every tracked .py file for 'jinja' (any letter case) finds nothing, so every install pulls jinja2 and MarkupSafe for no use, and both sit in the dependency allow-list.
- Fix: Remove jinja2 from dependencies and jinja2 and markupsafe from scripts/dependency_baseline.txt.
- Orchestrator check: pyproject.toml:40 declares jinja2>=3.0; a case-insensitive search for 'jinja' over every tracked .py file found nothing, and outside .dev and docs the word appears only in pyproject.toml, scripts/dependency_baseline.txt and the two PROJECT_INDEX files.

### scripts-ci-root L14. A generated pipeline result file is tracked at the repository root
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `return-contract.yaml:1` (dead-code)
- Evidence:
```yaml
completed_steps:
```
- Why: The file is the output of one past pipeline run (outcome SUCCESS, an empty resume command). Nothing in the Makefile, pyproject.toml, the workflows or the scripts reads a return-contract.yaml at the root; the scripts that use that file name read it inside run folders.
- Fix: Remove the file from the repository.
- Orchestrator check: return-contract.yaml is tracked at the root and holds one finished run (lines 1-17, outcome SUCCESS, empty resume_command); no hit for the name in Makefile, pyproject.toml, the workflows or the pre-commit file, and the three reflect scripts read it only inside run folders (reflect_shadow_exit.py:224, reflect_stage0a_replay.py:346, reflect_verdict_replay.py:64).

### scripts-ci-root L15. analyze_workflow_metrics.py accepts --task-type and ignores it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/analyze_workflow_metrics.py:326` (api-contract)
- Evidence:
```python
parser.add_argument("--task-type", help="Filter by specific task type")
```
- Why: The usage text shows `--task-type bug_fix`, but args.task_type is never read, so the report always covers every task type. The period filter at line 57 also compares a timezone-free `datetime.now()` with stored timestamps and raises TypeError for any record whose timestamp carries an offset.
- Fix: Filter the metrics by task type before the report, or remove the option; compare in UTC.
- Orchestrator check: scripts/analyze_workflow_metrics.py:326 defines --task-type and main (lines 329-342) reads only args.period and args.output; line 45 uses a naive datetime.now() and line 57 compares it with datetime.fromisoformat of the stored timestamp, which raises TypeError when that value has an offset.

### scripts-ci-root L16. The plugin build script cannot run: its manifest folder does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/build_superclaude_plugin.py:22` (dead-code)
- Evidence:
```python
with (MANIFEST_DIR / "metadata.json").open() as f:
```
- Why: plugins/superclaude/manifest/ is not in the repository, so `make build-plugin` ends in a FileNotFoundError traceback; the Makefile help text itself says the target is broken. `make sync-plugin-repo` depends on it and would otherwise run six `rsync -a --delete` commands into an unquoted $(PLUGIN_REPO) path.
- Fix: Remove the script and the two Makefile targets, or restore the manifest folder and quote the rsync paths.
- Orchestrator check: plugins/superclaude/manifest does not exist on disk or in git, and scripts/build_superclaude_plugin.py:22 opens metadata.json there without a guard; Makefile:607-608 call both targets broken, and Makefile:96-101 pass $(PLUGIN_REPO) to rsync -a --delete unquoted.

### scripts-ci-root L17. cleanup.sh never removes egg-info folders and points to a script that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/cleanup.sh:46` (correctness)
- Evidence:
```bash
safe_remove "*.egg-info" "Egg-info directories"
```
- Why: The pattern is quoted, so safe_remove tests for a file literally named *.egg-info, finds none and prints 'not found (already clean)' while the real folders stay. Line 99 tells the user to run python3 scripts/validate_pypi_ready.py, which is not in the repository, and the PyPI steps contradict scripts/README.md, which says this fork is not published.
- Fix: Loop over the unquoted glob (for d in *.egg-info; do ...) and drop the stale next-step lines, or delete the script since `make clean` covers the same ground.
- Orchestrator check: scripts/cleanup.sh:46 passes the quoted text "*.egg-info" to safe_remove, whose test at line 28 is [ -e "$target" ], so the glob is never expanded; line 99 names scripts/validate_pypi_ready.py, which does not exist.

### scripts-ci-root L18. cleanup.sh deletes backup and temp files across the whole tree, including .git, .venv and .dev, with no confirmation
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/cleanup.sh:69` (anti-pattern)
- Evidence:
```bash
find . -name "*.bak" -type f -delete 2>/dev/null || true
```
- Why: Lines 66 to 70 and 79 to 82 run `find . ... -delete` for *.tmp, *.temp, *~, *.bak, *.backup and ._* from the repository root with no excluded folder, no dry run and no prompt. Those patterns are gitignored, so a deleted file (for example a hand-made .bak of a config, or a work file under .dev/) is not in git and cannot be recovered; the search also walks .git and .venv. Errors are discarded and the script always prints 'Cleanup completed successfully'.
- Fix: Use `git clean -n -X` style listing first, exclude .git, .venv and .dev, and require a --yes flag before deleting.
- Orchestrator check: scripts/cleanup.sh:66-70 and :79-82 run find . -delete from the project root with no excluded folder, no dry run and no prompt, discard errors, and line 85 always reports success; .gitignore:124-125 ignore *.backup and *.bak, so such files are not in git. Lowered: the script is run by hand only (no caller in the Makefile, workflows or other scripts) and removing these file types is its stated job.

### scripts-ci-root L19. githubhttps.sh rewrites the user's global git configuration and contacts an unrelated outside repository
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/githubhttps.sh:4` (anti-pattern)
- Evidence:
```bash
git config --global url."https://github.com/".insteadOf "git@github.com:"
```
- Why: The script changes ~/.gitconfig for every repository of whoever runs it, with no prompt, no check for an existing value and no `set -e`. Line 7 then runs `git ls-remote` against a hard-coded third-party repository that has nothing to do with this project, which is a network call to an outside party from a project that forbids contact with other repositories. It looks like one person's debugging note that was committed.
- Fix: Delete the script; if the rewrite is needed, document the one git config command in the developer guide.
- Orchestrator check: scripts/githubhttps.sh:4 sets a global insteadOf rule with no prompt and no set -e, and line 7 runs git ls-remote against a hard-coded outside repository. Lowered: nothing in the Makefile, workflows, scripts, src or tests calls the script, and the project rule the finding cites forbids contact with the fork's parent project, not with every outside repository.

### scripts-ci-root L20. release_prep_write.py edit reads tags from origin without the check that origin is not the upstream project
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/release_prep_write.py:87` (security)
- Evidence:
```python
tags = rp._tags()
```
- Why: release_prep.py contacts origin only after _context has proven that origin is not the upstream project (its comment at line 305 says 'never fetch from it'). The `edit` call never runs _context, so `git ls-remote --tags origin` runs against whatever origin is, including the forbidden upstream if a checkout is misconfigured.
- Fix: Call rp._origin() (or rp._context) at the start of edit and refuse when it returns None.
- Orchestrator check: scripts/release_prep_write.py:103-109 (edit) reaches rp._tags() at line 87 with no call to rp._origin or rp._context, and release_prep.py:239 runs git ls-remote --tags origin; the upstream refusal lives only in _context (release_prep.py:291-306). It is a read, and only reaches the forbidden project in a checkout whose origin is set wrongly.

### scripts-ci-root L21. release_prep_write.py edit rewrites the version files before it knows the changelog can be cut
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/release_prep_write.py:105` (data-integrity)
- Evidence:
```python
if not _set_version(path, key, version):
```
- Why: The version is written to pyproject.toml and __init__.py first; only then does _cut_changelog refuse (no [Unreleased] text) or the tag read or the generator fail. The call exits 1 with the two files already changed, and the changelog and retire data not. A rerun does not undo it, so the tree holds a half-made prep until someone restores the files by hand.
- Fix: Run the refusals first (changelog section present, tag list readable), then write all files.
- Orchestrator check: scripts/release_prep_write.py:104-106 write the version to both files before line 107 runs _cut_changelog (refusal at line 61) and _regenerate_retire_data (failures at lines 89 and 99), so an exit 1 leaves the two files changed. Lowered: both files are tracked, so git restores them, and a rerun after the cause is fixed completes the edit.

### scripts-ci-root N1. ci-trial.yml comment names a job that no longer holds the steps, and the workflow README omits the file
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `.github/workflows/ci-trial.yml:6` (docs)
- Evidence:
```yaml
# The install and mirror steps below repeat those of the `test` job in test.yml exactly
```
- Why: In test.yml the install and mirror steps are in the `shard` job; the `test` job is now a gate that checks out nothing. .github/workflows/README.md lists three workflows and does not describe ci-trial.yml at all.
- Fix: Say `shard` job in the comment and add a ci-trial.yml entry to the README.
- Orchestrator check: .github/workflows/ci-trial.yml:6 names the `test` job, but in test.yml the install and mirror steps sit in `shard` (lines 59-91) and `test` (line 138) only downloads records; tests/identity/test_ci_trial_workflow.py:30 compares against the shard job. .github/workflows/README.md lists three workflows (headings at lines 9, 44, 48) and has no ci-trial entry.

### scripts-ci-root N2. reflect-eval builds its output folder name with two separate clock reads
- Severity: **nit** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:561` (correctness)
- Evidence:
```text
@mkdir -p .dev/eval-workspaces/sc-reflect/iterations/$(shell date +%Y%m%d-%H%M%S)
```
- Why: The folder is created with one `$(shell date ...)` and handed to grader.py with a second one two lines later. When the two reads fall on different seconds the grader is given a folder that was not created. reflect-eval-quick has the same pattern, and its own note says it runs the full set, not the quick subset its name and comment promise.
- Fix: Compute the stamp once in a single shell line (stamp=$$(date ...); mkdir -p .../$$stamp; uv run ... .../$$stamp).
- Orchestrator check: Makefile:561 and :563 (and :569, :571) each call $(shell date +%Y%m%d-%H%M%S) separately, so the made folder and the folder handed to grader.py differ if a second boundary falls between the two reads; line 572 states the quick target runs the full set. Lowered: the mismatch needs the two reads to straddle a second, which is rare.

### scripts-ci-root N3. The gh error message of complexity_facts.py prints 'view' where the issue number belongs
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/complexity_facts.py:226` (logging)
- Evidence:
```python
raise RuntimeError(f"gh {args[0]} view {args[1]}: {first}")
```
- Why: args is ['issue', 'view', '<number>', ...], so args[1] is the word 'view' and a failure reads 'gh issue view view: ...' with no number. The number is args[2].
- Fix: Use args[2] in the message.
- Orchestrator check: scripts/complexity_facts.py:226 formats 'gh {args[0]} view {args[1]}', and the callers at lines 231 and 235 pass ['issue'|'pr', 'view', '<number>', ...], so args[1] is the word 'view' and the number (args[2]) is not printed.

### scripts-ci-root N4. swarm_env_readiness.sh advises a make target that does not exist
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/swarm_env_readiness.sh:89` (docs)
- Evidence:
```bash
bad "$label not importable. Install project deps (e.g. 'make dev' / 'uv pip install $module')."
```
- Why: The Makefile has no `dev` target; the install target is `make install`. A user who follows the message gets 'No rule to make target dev'.
- Fix: Say 'make install'.
- Orchestrator check: scripts/swarm_env_readiness.sh:89 advises 'make dev'; the Makefile has no dev target (the .PHONY list at line 1 and the targets through line 582 hold none), the install target is at line 6.

### scripts-ci-root: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)
- **Several checks report success without proving anything** (tests, reviewer grade medium): The plugin-loaded step, the fixtures step, make test-plugin, make verify, Check 8 of the architecture lint, the EXIT line of verify-deps, the hardcoded-secrets hook and cleanup.sh all print a green or 'done' message on paths where the thing they name was not checked or not done. Each is small, but together they make the green output of the build files unreliable as evidence. Fix: Give every check an explicit failing branch with a non-zero exit, and remove messages that are printed unconditionally. Files: `.github/workflows/test.yml`, `Makefile`, `.pre-commit-config.yaml`, `scripts/cleanup.sh`
- **Leftovers of the upstream project remain in the root build files and scripts** (dead-code, reviewer grade low): The npm wrapper with no bin folder, the PyPI token template for a fork that is not published, the stale VERSION file, the broken plugin build, the translate target, the PyPI cleanup script and two metric scripts that nothing runs are all inherited or personal files that no test, workflow or documented procedure of this fork uses. They are where most of the defects in this chunk sit. Fix: Remove them in one cleanup change instead of fixing each defect. Files: `VERSION`, `package.json`, `.env.example`, `return-contract.yaml`, `Makefile`, `scripts/cleanup.sh`, `scripts/build_superclaude_plugin.py`, `scripts/githubhttps.sh`, `scripts/ab_test_workflows.py`, `scripts/analyze_workflow_metrics.py`
- **Unpinned inputs make CI results depend on the day they run** (architecture, reviewer grade medium): Actions are referenced by tag, uv.lock is not tracked, and every dependency in pyproject.toml has only a lower bound, while the Claude CLI and ruff are pinned exactly. A pull request can fail or pass because of an upstream release and a past run cannot be reproduced. Fix: Track uv.lock and install with it in CI, and pin actions to commit SHAs. Files: `.github/workflows/test.yml`, `.github/workflows/ci-trial.yml`, `.github/workflows/boundary-guard.yml`, `.gitignore`, `pyproject.toml`

## Area: tests

Report: `.dev/audits/fable-auggie-review/tests/REVIEW.md`. 53 findings.

### tests M1. The end-to-end --no-mcp test always skips, and its probe looks for text the product does not contain
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_no_mcp_skip.py:506` (tests)
- Evidence:
```python
if not _no_mcp_runtime_wired():
```
- Why: _no_mcp_runtime_wired (lines 438-461) needs the string capability_gate: in the source of eval_run; that string does not occur anywhere in src/superclaude/cli/eval/commands.py, so the test always skips. The other half of the probe (line 459, the text no_mcp:) is satisfied by the parameter annotation alone, so it proves nothing. The product builds the gate object for --no-mcp and deletes it straight away (commands.py:1854-1855), so the flag has no tested runtime effect. The skip message also cites commands.py lines 1537-1548, which no longer hold that code.
- Fix: Decide whether --no-mcp is meant to skip MCP-tagged evals at run time; if yes, wire it and let this test run by checking behaviour (patched _run_one_spec) instead of scanning source text; if no, delete the test and fix the help text.
- Orchestrator check: tests/cli/eval/test_no_mcp_skip.py:459-461 needs the text capability_gate: in eval_run's source; that text is nowhere in src/superclaude/cli/eval/commands.py, while no_mcp: is matched by the parameter line 1665 alone, so line 506 always skips. commands.py:1850-1855 builds the gate and deletes it, no_mcp is not used again in eval_run, and the skip message's line numbers 1537-1548 are stale (run_one is at 1899).

### tests M2. Three 'differential' gate tests call the stand-in they just installed, so they check the test's own fake and not the product
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pr_submit/test_gate_helper_differentials.py:535` (tests)
- Evidence:
```python
assert diagnosis_mod._stale_blockers(data, None, None, "bbb") == []
```
- Why: The test replaces diagnosis._stale_blockers with the test-local _naive_stale_blockers (line 533) and then calls that same name directly, so the assertion only checks what the fake returns. The same shape is at lines 397-401 (lockgate._emission_shape_observed) and 421-426 (diagnosis._resolve_optional_path). The module docstring (lines 10-14) says a differential shows a downstream observation flip and proves the mutation is detected; here no product code runs after the swap, so this half can never fail whatever the product does, yet tests/pr_submit/conftest.py counts it as the required differential coverage for the helper.
- Fix: After installing the naive helper, call a real caller of it (the lock gate or the diagnosis entry point) and assert that caller's result flips, as the candidate.* differentials in the same file do through derive_candidate.
- Orchestrator check: tests/pr_submit/test_gate_helper_differentials.py:397-401, 421-426 and 533-535 each install a test-local _naive_* function (defined at lines 218, 225, 459 of the same file) with monkeypatch.setattr and then call that same module attribute directly, so the second assertion only checks the fake; the real callers (diagnosis.py:134 and :182, lockgate.py:58) are never run after the swap. The same shape also exists at lines 375-379 for lockgate._paths_resolve, so it is four tests, not three.

### tests M3. Reflexion lookup tests pass a string to a function that takes a dict, so the lookup can never match
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/unit/test_reflexion.py:65` (tests)
- Evidence:
```python
solution = reflexion.get_solution(error_signature)

# Note: Actual implementation might return None if not implemented yet
# This test documents expected behavior
assert solution is None or isinstance(solution, str)
```
- Why: get_solution takes the error as a dict and builds its search text from the keys error_type, error_message and test_name. The test passes a plain string, so the key checks become substring checks that are false, the search text is empty and the result is always None. The assertion then accepts None, and its other half (a string) is a type the function never returns: a real hit is a dict and would fail the test. The test named test_get_solution_for_known_error therefore never looks up the error it just recorded. The same pattern repeats at lines 94-96 and 132-135.
- Fix: Pass the same kind of dict that record_error received and assert that the returned dict holds the recorded solution text.
- Orchestrator check: tests/unit/test_reflexion.py:64-69, 93-96 and 131-135 pass a plain string to get_solution; src/superclaude/pm_agent/reflexion.py:155-168 then does substring checks for the key names, which are false, so the search text is empty and reflexion.py:238-239 returns no match, giving None every time. A real hit is a dict (reflexion.py:210-215), which the assertion would reject, and a search of the tests folder finds no other test that calls get_solution, so the lookup has no working test.

### tests L1. Orphan-module detection test skips instead of failing when nothing is detected
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/audit/test_eval_wiring_multifile.py:235` (tests)
- Evidence:
```python
pytest.skip(
```
- Why: test_detects_orphan_module asserts only inside `if orphan_files:` (line 228). If analyze_orphan_modules returns no findings at all, which is exactly the regression the test is named for, the test skips. It can fail only when the analyzer finds some other orphan but not transform_step. The neighbouring test_no_orphan_modules (lines 200-203) asserts inside a loop over findings and passes trivially on an empty list too, though there an empty list is the expected result.
- Fix: Assert that a finding for transform_step exists; if the analyzer genuinely cannot see it from this scan root, mark the test xfail(strict=True) with that reason so a change in behaviour is noticed.
- Orchestrator check: tests/audit/test_eval_wiring_multifile.py:228-237 asserts only inside if orphan_files: and calls pytest.skip in the else branch, so an analyzer that finds no orphan at all gives a skip, not a failure. test_no_orphan_modules at lines 195-203 does loop over findings as described.

### tests L2. Execution Context tests assert only on a hand-written fixture file, not on anything the product generates
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/audit/test_execution_context_full.py:66` (tests)
- Evidence:
```python
block = _extract_header_range(FIXTURE.read_text(encoding="utf-8"))
```
- Why: The module docstring (lines 3-6) says a fully-populated BUILD_REQUEST produces a header block with three labelled bullets, but no generator is called: every test reads the checked-in tests/audit/fixtures/execution_context/fully_populated.md and asserts on its fixed content. The tests can fail only if someone edits the fixture, so they give no evidence about the behaviour they are named for. tests/audit/test_execution_context_minimal_buildrequest.py has the same shape (lines 45-73) and imports nothing from the product.
- Fix: Generate the block with the real builder and compare it with the fixture, or rename the tests to say they pin a reference document.
- Orchestrator check: tests/audit/test_execution_context_full.py imports only pathlib (line 13) and every test reads the checked-in fixture (lines 41-77); no generator is called although the docstring at lines 3-6 says a BUILD_REQUEST produces the block. tests/audit/test_execution_context_minimal_buildrequest.py lines 15 and 41-87 have the same shape.

### tests L3. Three halt-rule test modules test a re-implementation that lives in the tests folder, and the promised check against the skill text is missing
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/audit/test_monotonicity_halt_F_5_5_5.py:50` (tests)
- Evidence:
```python
from _halt_emitter import (  # noqa: E402
```
- Why: tests/audit/_halt_emitter.py is a pure-Python model of a prose rule written for these tests; no product module is imported by test_monotonicity_halt_F_5_5_5.py, test_regression_halt_pass1_fail2.py or test_slow_shrink_continues.py, so they pass whatever the shipped skill says. Each module docstring lists a fifth check (lines 25-26 here) that the skill contract table still contains the exact halt string, but no test reads any skill file: the section headed Static schema / source guards (lines 82-84) is empty and REPO_ROOT (line 43) is unused. The docstring also says the halt string is 24 bytes (line 17) while the test asserts 25 (line 110).
- Fix: Add the missing check that reads the installed skill source and asserts both halt strings appear verbatim, or state plainly in the docstrings that these tests cover a reference model only.
- Orchestrator check: tests/audit/test_monotonicity_halt_F_5_5_5.py imports only from tests/audit/_halt_emitter.py (lines 50-54), whose own imports are dataclasses and typing; REPO_ROOT (line 43) is unused, the Static schema section (lines 81-84) is empty, docstring item 5 (lines 25-26) has no test, and line 17 says 24 bytes while line 110 asserts 25. test_regression_halt_pass1_fail2.py (item 5 at 33-35) and test_slow_shrink_continues.py (empty section at 147-149) read no skill file either. Lowered from medium: the rule is prose in a skill, off any critical path, and the fault is a missing check plus stale docstrings.

### tests L4. Import-boundary test reads its source through a path relative to the current directory and skips when it is not found
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/audit/test_wiring_gate.py:985` (tests)
- Evidence:
```python
wiring_gate_path = Path("src/superclaude/cli/audit/wiring_gate.py")
```
- Why: The path resolves against the process working directory. Run from any directory other than the repository root (or after another test changes directory), the file is not found and the test silently skips with wiring_gate.py not found, so the import rule is not checked and nobody is told the file moved.
- Fix: Build the path from Path(__file__).resolve().parents[2] and assert the file exists instead of skipping.
- Orchestrator check: tests/audit/test_wiring_gate.py:985-987 builds Path("src/superclaude/cli/audit/wiring_gate.py") relative to the current directory and skips when it does not exist, so the import check is silently dropped when pytest is not started from the repository root. No conftest in tests changes the directory.

### tests L5. Stale exclusion entry makes every load of the lane table emit a warning
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/ci_support/lanes.yaml:14` (dead-code)
- Evidence:
```yaml
- path: tests/sprint/test_property_based.py
```
- Why: The folder tests/sprint does not exist (the comment on line 13 says so). The loader warns for every exclusion path that is missing (tests/ci_support/lanes.py:90-94), and tests/conftest.py:21 loads the table at import, so each pytest process and each parallel worker raises the warning. The comment in tests/conftest.py:18 still explains the entry as a missing dependency, and tests/ci_support/test_lanes.py:220 pins the stale value.
- Fix: Remove the entry and update the comment and the pinning test.
- Orchestrator check: tests/ci_support/lanes.yaml:13-15 keeps an exclusion for tests/sprint/test_property_based.py, a folder that does not exist here; tests/ci_support/lanes.py:90-94 warns for each missing exclusion path and tests/conftest.py:21-23 loads the table at import. pyproject.toml has no warning filter, the comment at tests/conftest.py:17-18 still gives the missing-dependency reason, and tests/ci_support/test_lanes.py:220 pins the value. Whether the warning is displayed in CI output was not checked.

### tests L6. A module-level pytest.skip without allow_module_level turns a missing console script into a collection error
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_exit_codes.py:78` (tests)
- Evidence:
```python
pytest.skip(
```
- Why: _resolve_superclaude_bin is called at import time (line 84: SUPERCLAUDE_BIN = _resolve_superclaude_bin()). pytest rejects pytest.skip raised during module import unless allow_module_level=True is passed, and reports a collection error instead of a skip. On a host where the superclaude script is not installed the whole run errors, which is the opposite of the clean skip the message promises. tests/cli/eval/test_retention_policy.py lines 75 and 81 repeat the pattern.
- Fix: Pass allow_module_level=True, or resolve the binary inside a fixture and skip from there.
- Orchestrator check: tests/cli/eval/test_exit_codes.py:78-84 and tests/cli/eval/test_retention_policy.py:75-81 call pytest.skip at import time without allow_module_level. The installed pytest (.venv/lib/python3.11/site-packages/_pytest/python.py:564-572) turns exactly that into a CollectError. Only reached on a host with no superclaude script; not run here.

### tests L7. The process-level test for exit code 1 is skipped forever because it waits for a function that does not exist
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_exit_codes.py:224` (tests)
- Evidence:
```python
if not hasattr(_commands_mod, "_build_expects_from_spec"):
```
- Why: The name _build_expects_from_spec appears nowhere in the repository except these two lines of this test (searched every .py file), so test_exit_code_1_failing_run always skips. The mapping from a failed eval to process exit code 1 therefore has no process-level test, while the test name suggests it is covered. If the guard were ever removed the test would also fail for a different reason: it passes tmp_path as --output-dir (line 259), which tests/cli/eval/conftest.py lines 7-12 says is outside the allowed scratch roots.
- Fix: Either build the failing run with the pieces that exist today (monkeypatched executor or a failing expect callable) or delete the test and record the gap. Use the allowlisted_output_dir fixture for the output folder.
- Orchestrator check: tests/cli/eval/test_exit_codes.py:224-230 skips unless commands has _build_expects_from_spec; a search of every .py file finds that name only at lines 224 and 226 of this test, and src/superclaude/cli/eval/commands.py:1478 still passes expect_callables=(), so the test always skips. The tmp_path remark also holds (line 259; commands.py:1737-1757 checks --output-dir against the base allowlist). Lowered from medium: the skip is visible with its reason and the eval command is not on a critical path.

### tests L8. The exit code 3 test and the disk-budget breach test always skip because the product only ever returns the null executor
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_exit_codes.py:391` (tests)
- Evidence:
```python
if type(_executor_sample).__name__ == "_NullLifecycleExecutor":
```
- Why: src/superclaude/cli/eval/commands.py lines 1407-1408 return _NullLifecycleExecutor unconditionally, so this condition is always true and test_exit_code_3_interrupted_run never runs its SIGINT assertion. The same guard at tests/cli/eval/test_retention_policy.py line 325 permanently skips the disk-budget breach test. Two operator-facing exit paths (interrupt, disk budget) have no end-to-end test, and the suite reports them as skips, not gaps.
- Fix: Monkeypatch _resolve_executor_factory with a slow fake executor (the product docstring at commands.py:1397-1398 says tests do this) so the signal and disk-budget paths run, or remove the two tests and track the gap in an issue.
- Orchestrator check: src/superclaude/cli/eval/commands.py:1407-1408 returns _NullLifecycleExecutor with no other branch, so the guards at tests/cli/eval/test_exit_codes.py:390-398 and tests/cli/eval/test_retention_policy.py:324-332 are always true and both tests always skip. Lowered from medium: the skips state their reason, and the suggested monkeypatch would not reach these tests because they start the command as a separate process.

### tests L9. Hard-guard tests point the code under test at the developer's real ~/.claude folder, and the module text contradicts what the tests now assert
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_hard_guard_real_home.py:272` (tests)
- Evidence:
```python
home_root=real_claude_dir,
```
- Why: The tests pass Path.home()/.claude as the scratch root to HomeIsolation.setup, so a regression in the guard writes into the real folder of whoever runs the suite; the cleanup fixture (lines 224-238) removes only entries with one prefix and does not run if the process is killed. The snapshot also reads every top-level file of that folder (line 179). The module docstring (lines 60-65) and the cleanup fixture docstring (lines 209-217) say mkdtemp runs before the guard and leaks an empty folder there, while the test at lines 319-328 says the pre-check now fires before mkdtemp and nothing is created.
- Fix: Point HOME at a tmp_path copy with monkeypatch (as tests/cli/eval/test_hook_adapter.py line 207 does) so the same guard is tested without touching the real folder, and update the two stale docstrings.
- Orchestrator check: tests/cli/eval/test_hard_guard_real_home.py:122 and 270-279 pass the real Path.home()/.claude as home_root (no conftest overrides HOME), line 179 reads every top-level file, and the cleanup at 224-238 removes only prefixed entries. Lines 60-65 and 209-217 say mkdtemp runs before the guard while lines 319-328 say the pre-check now fires first. Using the real folder is the stated purpose of the test, so the write risk exists only if the guard regresses.

### tests L10. Performance budget assertion is unreachable when the budget is exceeded
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_perf_home_setup.py:257` (tests)
- Evidence:
```python
if p50 > BUDGET_SEC:
```
- Why: When the median exceeds the budget the test calls pytest.xfail and stops; the assert p50 <= BUDGET_SEC at line 267 runs only when it is already true. The budget check can therefore never produce a failure on any host, fast or slow, so a real slowdown of HOME setup shows up only as an expected failure.
- Fix: Gate the xfail on a host property (as tests/cli/eval/test_suite_runtime.py lines 272-284 does with free memory) and let the budget assertion fail on qualifying hosts.
- Orchestrator check: tests/cli/eval/test_perf_home_setup.py:257-265 calls pytest.xfail whenever p50 > BUDGET_SEC, so the assert at 267-269 is reached only when it already holds. The comment at 254-256 shows the non-strict xfail is deliberate, but the budget can never fail a run.

### tests L11. Smoke test writes a run folder under /tmp/eval-runs and never removes it, which can also break the write-leak tests of parallel workers
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/eval/test_single_command.py:224` (tests)
- Evidence:
```python
output_dir = Path("/tmp/eval-runs") / f"t04_11_{os.getpid()}_{id(tmp_path):x}"
```
- Why: The folder is created outside tmp_path and there is no cleanup in the test; 16 leftover t04_11_* folders were present in /tmp/eval-runs on this host when checked. The shared snapshot helper in tests/cli/eval/conftest.py (lines 68-74) ignores only folders named pytest-<12 hex>, so while this test and its uv subprocess write into t04_11_*, a rejection test in another pytest-xdist worker (for example tests/cli/eval/test_schema_id_rejection.py lines 415-430) sees new entries between its two snapshots and fails. CI runs with -n auto (.github/workflows/test.yml:122). The name also uses id(tmp_path), a memory address, as its uniqueness source.
- Fix: Use the allowlisted_output_dir fixture, which mints a pytest-<hex> folder the snapshot filter skips and removes it afterwards.
- Orchestrator check: tests/cli/eval/test_single_command.py:224-285 creates /tmp/eval-runs/t04_11_* and never removes it; 16 such folders exist on this host. tests/cli/eval/conftest.py:72 filters only pytest-<12 hex> names, so the snapshot tests (test_schema_id_rejection.py:415-430) can see these writes under -n auto (.github/workflows/test.yml:122). Lowered from medium: the cross-worker failure needs a write to land in the few milliseconds between two snapshots and is not shown to have happened.

### tests L12. Two skill-contract tests compare the working tree with HEAD, so they check nothing on a clean checkout
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/reflect/test_shadow_skill_contract.py:54` (tests)
- Evidence:
```python
diff = git("diff", "HEAD", "-U0", "--", SKILL_REL)
```
- Why: On a clean checkout (CI, or any run after committing) the diff is an empty string, the for loop at line 81 has no hunks and no assertion runs, so test_skill_changes_are_confined_to_the_allowed_sections passes whatever the commit changed. test_no_new_src_superclaude_hit_in_the_skill_directory (lines 91-111) has the same shape: it counts hits at HEAD and in the working tree, which are equal once committed, so now <= before always holds. Both rules are enforced only between an edit and its commit.
- Fix: Compare against a fixed base (a pinned count, a pinned section digest, or the merge base with the development branch) so a committed violation fails.
- Orchestrator check: tests/cli/reflect/test_shadow_skill_contract.py:54 diffs the working tree against HEAD; with no uncommitted change the loop at line 81 finds no hunk and nothing is asserted. Lines 92-111 compare a count at HEAD with a count in the working tree, which are equal once committed, so now <= before always holds.

### tests L13. Test named live tavily search smoke makes no call and only asserts two constants
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/cli/test_install_mcp_tavily.py:372` (tests)
- Evidence:
```python
def test_live_tavily_search_smoke():
```
- Why: The name and docstring promise a live presence check that confirms the pinned entry resolves, and the test is gated on TAVILY_API_KEY being set (line 371). The body only checks that a dictionary entry ends with a version string and names an environment variable; nothing is resolved or contacted and the key is never used. The gate means these two offline assertions are skipped in CI for no reason.
- Fix: Remove the skip and rename the test to say it pins the registry entry, or make it do the live check it is named for.
- Orchestrator check: tests/cli/test_install_mcp_tavily.py:371-376: the test is skipped without TAVILY_API_KEY, yet its body only asserts two values of install_mcp.MCP_SERVERS["tavily"]; nothing is contacted and the key is never read.

### tests L14. Seven placeholder tests that always skip
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/hooks/test_launch_level_observations.py:453` (tests)
- Evidence:
```python
pytest.skip(f"{item}: needs a real governed session and has not been run")
```
- Why: test_pending_live_observation is parametrized over the seven names in _PENDING (line 101) and its whole body is an unconditional skip. It shows seven skipped results on every run and can never run or fail; it is a to-do list kept as tests.
- Fix: Keep the list as data (the gate test at line 128 already reads it) and drop the always-skipped test, or link each item to its issue.
- Orchestrator check: tests/hooks/test_launch_level_observations.py:451-453 is parametrized over the seven names of _PENDING (line 101) and its whole body is an unconditional pytest.skip. This is deliberate (the docstring at lines 122-124 says the pending items are 'skipped here'), so it is a to-do list shown as seven skips, not a defect in behaviour.

### tests L15. Skip condition for finished work can silently skip 31 push-hook tests
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/hooks/test_launch_level_pre_push.py:1364` (tests)
- Evidence:
```python
needs_seam = pytest.mark.skipif(
```
- Why: The mark skips a test when the hook has no line starting with L2_GIT=, with the reason that the hook has none until Task 10 (version 5). The same file already vendors the version 5 hook and speaks of a version 6 edit (line 1358), so that work is done. If a later edit renames or reformats that one line, the 31 tests marked needs_seam (and the two inline copies at lines 1530 and 1802) turn into skips instead of failures.
- Fix: Replace the skip with a plain assertion that the hook has the line, so losing it fails the run.
- Orchestrator check: tests/hooks/test_launch_level_pre_push.py:1361-1367 skips when the hook has no line starting with L2_GIT=; 31 tests carry @needs_seam and lines 1530 and 1802 repeat the condition inline. The hook has that line now (src/superclaude/hooks/scripts/launch-level-pre-push.sh:29) and the version 5 copy is vendored (line 1359), so the 'until Task 10' reason is out of date, and the only unconditional check of the line (line 1463) sits in a helper reached from the skipped tests.

### tests L16. Expected-failure test is not strict, so a fix of the known gap goes unnoticed
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/hooks/test_launch_level_pre_push.py:3468` (tests)
- Evidence:
```python
@pytest.mark.xfail(
```
- Why: The test documents a known gap (a marker file that exists only during one git call) and is marked as an expected failure with strict=False. If the hook starts refusing that case, the test passes quietly and the stated gap stays written down as open. Other expected failures in this suite use strict=True (tests/hooks/test_launch_level_guard.py:1850).
- Fix: Set strict=True so an unexpected pass fails the run and the note is updated.
- Orchestrator check: tests/hooks/test_launch_level_pre_push.py:3468-3471 marks the stated-gap test as an expected failure with strict=False, so an unexpected pass is reported quietly and does not fail the run. tests/hooks/test_launch_level_guard.py:1850-1852 uses strict=True for its expected failures.

### tests L17. Plugin tests with an empty body or `assert True`
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/integration/test_pytest_plugin.py:184` (tests)
- Evidence:
```python
pass
```
- Why: test_pytest_markers_registered has only comments and `pass`, so the marker registration it names is not checked. test_plugin_loaded (line 194) and test_integration_marker_works (line 216) assert the constant True. All three pass whatever the plugin does.
- Fix: Assert the four marker names against request.config.getini('markers'), and delete the two constant tests (the provenance class above them already proves the plugin is loaded).
- Orchestrator check: tests/integration/test_pytest_plugin.py:178-184 is comments plus `pass`, and lines 194 and 216 are `assert True`; none of the three can fail. The class TestPluginDiscoveryProvenance that the recommendation mentions exists at line 47 of the same file.

### tests L18. Assertion ends in `or True`, so the auto-marker test can never fail
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/integration/test_pytest_plugin.py:206` (tests)
- Evidence:
```python
assert "integration" in markers or True  # Auto-marker should be applied
```
- Why: test_auto_markers_applied claims to check that the plugin adds the integration marker to tests under an integration folder. The `or True` makes the assertion true whatever the marker list holds, so removing the auto-marker code would not fail it. Two autouse guards (tests/sweep/conftest.py:26-28 and tests/run_ledger/conftest.py) are written around that auto-marker behaviour, so it is relied on.
- Fix: Drop `or True` and assert the marker is present.
- Orchestrator check: tests/integration/test_pytest_plugin.py:206 reads `assert "integration" in markers or True`, which is always true. The auto-marker code exists at src/superclaude/pytest_plugin.py:221-222, and tests/sweep/conftest.py:26-31 and tests/run_ledger/conftest.py:14-16 are written around it, as the finding says.

### tests L19. Marker contract test reads the real home folder
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/issue_watch/test_marker_contract.py:24` (tests)
- Evidence:
```python
"installed ~/.claude": Path.home() / ".claude",
```
- Why: The test reads the skill files installed under the developer's real ~/.claude when they exist and asserts they hold the claim marker. A developer whose installed copy is older than the source gets a failing repository test for a reason outside the repository, while CI (no installed copy) never runs that branch. The docstring says this is intended, but the result still depends on machine state.
- Fix: Move the installed-copy check to the doctor or install verification command and keep the test to the tracked copies.
- Orchestrator check: tests/issue_watch/test_marker_contract.py:22-25 and 34-39 read the skill files under the real home folder's .claude when they exist and assert the marker is in them, so an old installed copy fails a repository test. The module docstring (lines 6-7) states this is intended; whether CI has an installed copy cannot be seen from the repository.

### tests L20. Privacy check depends on an untracked file and never runs in a clean checkout
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/org_rulesets/test_page.py:137` (tests)
- Evidence:
```python
@pytest.mark.skipif(
```
- Why: test_no_real_private_repo_name_is_written_in_a_tracked_file reads its list of names from .dev/issues/838/issue-summary.md (line 13), which is not tracked (git ls-files returns nothing for that folder). In CI and in any fresh checkout the file is absent, so the check that no private repository name is committed is skipped everywhere except on the one machine that holds the file.
- Fix: State in the test docstring that it is a local-only check, or replace it with a tracked check that does not need the names (for example an allow-list of the synthetic names).
- Orchestrator check: tests/org_rulesets/test_page.py:13 points at .dev/issues/838/issue-summary.md and lines 137-139 skip the test when it is absent. `git ls-files .dev/issues/838` prints nothing and the file is absent in this checkout too, so the check that no private repository name is committed is skipped wherever the file was not placed by hand.

### tests L21. Conflict detection test asserts a length is at least zero
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pipeline/test_dataflow_pass.py:169` (tests)
- Evidence:
```python
assert len(output.contracts) >= 1 or len(output.conflicts) >= 0
```
- Why: A length is never negative, so the second half is always true and the whole assertion cannot fail. test_conflicts_detected and its comment (a scope mismatch between D4.1 and D5.1) say a conflict is found, yet an empty conflict list passes.
- Fix: Assert len(output.conflicts) >= 1, or name the expected conflict.
- Orchestrator check: tests/pipeline/test_dataflow_pass.py:169 is `assert len(output.contracts) >= 1 or len(output.conflicts) >= 0`; the second half is always true, so test_conflicts_detected (line 157) passes with an empty conflict list although its comment at line 167 names a scope mismatch.

### tests L22. Performance tests fail on a 50 ms wall-clock limit measured on a shared runner
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `tests/pipeline/test_gate_performance.py:95` (tests)
- Evidence:
```python
assert median < 50.0, (
```
- Why: The test times ten real calls and fails if the median is 50 ms or more. test_gate_performance_deterministic (lines 129-137) allows only one of twenty calls to reach 50 ms. CI runs four test processes side by side (tests/conftest.py:97), so a busy runner can fail these with no code change.
- Fix: Keep the limit but move these tests to a lane that runs alone, or raise the limit well above the measured time and report the measurement.
- Orchestrator check: The lines are as cited: tests/pipeline/test_gate_performance.py:95 fails on a median of 50 ms or more over ten real calls and lines 129-137 allow one slow call in twenty; CI runs the suite in parallel (.github/workflows/test.yml:122 uses `-n auto`, and the comment at tests/conftest.py:97 says four processes). Whether this can really fail depends on how long the call takes on the runner, which cannot be established without running it; the reviewer reports no observed failure.

### tests L23. Release gate tests assert only inside an if, so they pass when nothing is detected
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pipeline/test_release_gate_validation.py:40` (tests)
- Evidence:
```python
if output.has_blocking_violations:
    # Verify blocking condition
    for v in output.release_gate_violations:
        assert not v.accepted, "Unresolved violations must block"
```
- Why: test_silent_corruption_blocks_progression says the pipeline refuses to advance with unresolved silent corruption, but every assertion sits under an if that is true only when a violation was found. If the detector stops finding the violation, the body is skipped and the test still passes. test_acceptance_unblocks_progression at lines 62-68 has the same shape.
- Fix: Assert output.has_blocking_violations is True before the loop in both tests, so a detector that finds nothing fails them.
- Orchestrator check: tests/pipeline/test_release_gate_validation.py:40-43 and 62-68 hold every assertion under `if output.has_blocking_violations`, so both tests pass when nothing is detected (tests/pipeline/test_combined_m2_pass.py:130 has the same shape). Lowered from medium because the blocking flag itself is asserted without a condition in tests/pipeline/test_fmea_promotion.py:51, 133, 178 and 185; what is unchecked is only that the combined pass detects this scenario.

### tests L24. Exit-criteria test reads a hardcoded absolute path of another machine and always skips
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pipeline/test_release_gate_validation.py:132` (tests)
- Evidence:
```python
if not os.path.isdir(base):
```
- Why: The variable base on line 130 is an absolute path under /config/workspace that exists on no current checkout and is not derived from the repository root. The test test_all_deliverable_types_present therefore skips on every run and checks nothing. It is also outside tmp_path and outside the repository.
- Fix: Delete the test, or point it at a tracked folder computed from the file's own location.
- Orchestrator check: tests/pipeline/test_release_gate_validation.py:130-135 uses a hardcoded absolute path under /config/workspace and skips when it is not a folder; on this machine /config/workspace exists but the cited artifacts folder does not, so the test skips here. 'Exists on no current checkout' cannot be proven from the repository, but the path is not derived from the repository root, so the test only runs on a machine that happens to hold that old folder.

### tests L25. Runtime-checkable test is true for every Protocol class
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pipeline/test_trailing_gate.py:551` (tests)
- Evidence:
```python
assert hasattr(TrailingGatePolicy, "__protocol_attrs__") or hasattr(
```
- Why: The second name checked, _is_runtime_protocol, is a class attribute of typing.Protocol itself (value False until the runtime_checkable decorator sets it True), so hasattr is true for any Protocol subclass. test_protocol_is_runtime_checkable would still pass if the decorator were removed.
- Fix: Assert TrailingGatePolicy._is_runtime_protocol is True, or rely on an isinstance check against a conforming class.
- Orchestrator check: tests/pipeline/test_trailing_gate.py:551-553 only checks that the attribute _is_runtime_protocol exists; the Python 3.10 standard library sets it to False on the Protocol base class (typing.py:1547) and the decorator sets it True (typing.py:1733), so the check holds for any Protocol class. The real class is decorated (src/superclaude/cli/pipeline/trailing_gate.py:241), and the isinstance test next to it (test_trailing_gate.py:566) would raise if the decorator were removed, so the behaviour is still covered by the neighbouring test.

### tests L26. Edge case 16 test claims the missing base branch halt is documented but passes on the word 'behind' anywhere in the skill
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `tests/pr_submit/test_edge_cases.py:267` (tests)
- Evidence:
```python
assert "Wrong origin" in text or "behind" in text or "wrong-owner" in text
```
- Why: The name and docstring (lines 262-263) say a --base branch absent on the fork leads to a halt that is documented in the skill. None of the three accepted strings is about a missing base branch, and `behind` is a common word, so the test passes whether or not that halt is described.
- Fix: Assert the sentence of SKILL.md that describes the missing base branch halt, or rename the test to what it checks.
- Orchestrator check: tests/pr_submit/test_edge_cases.py:262-267: the name and docstring claim the missing --base branch halt is documented, but the only assertion is `"Wrong origin" in text or "behind" in text or "wrong-owner" in text`; a search of the skill's SKILL.md finds `behind` on lines 268, 269, 346, 350, 351 and 413, so the test passes regardless of any base-branch text.

