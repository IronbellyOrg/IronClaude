937d30405cd7903676d2e1caa546930adbb91da0
Review one task for spec compliance.

Task brief: ## Task 4: Remove the two unused package markers and the unused profile template

Remove `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py` (C-1225), `src/superclaude/skills/sc-release-split-protocol/__init__.py` (C-1228) and `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md` (C-1327, C-1341). Remove their entries from the file list in `tests/unit/test_cli_install.py`. Before removing the template, check that its field lists are present in `rules/pass2-structural-audit.md`, `rules/pass3-cross-cutting.md`, `src/superclaude/agents/audit-analyzer.md` and `src/superclaude/agents/audit-comparator.md`; keep the template and record `not a defect` if any field exists nowhere else.

Covers: REQ-1782001, REQ-1782003, REQ-1782005, REQ-1782006

Acceptance criteria:
- T4.AC1: The part's staged files outside `.dev/`, listed by `git diff --cached --name-only` before the commit, are inside the skill folders, command files, tests and documents this plan names (R2:M2).
- T4.AC2: `./artifacts/t4-reference-search.md` holds the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for each removed file, run before the change, and every live hit is updated.
- T4.AC3: `tests/unit/test_cli_install.py` passes, and `make sync-dev && make verify-sync` and `make lint` pass.
- T4.AC4: `uv run pytest tests/skills tests/release_prep -q` passes (R2:M1).
- T4.AC5: A test in `tests/unit/test_cli_install.py`, in the form of `test_retired_skill_template_not_packaged`, fails on the old tree and asserts that neither removed `__init__.py` exists under `PKG / "skills"` (B3).
- T4.AC6: A stale copy of a removed file left under `.claude/skills/` by an earlier sync is deleted, not staged.
- T4.AC7: `./artifacts/outcomes-part1.md` has a line for C-1225, C-1228, C-1327 and C-1341, and says how the part's pull request is opened (see Constraints, R2:M3).
Global constraints: - Delivery is in four parts, one per phase below, each with its own pull request. One `/sc:implement` run delivers exactly one part: it runs only that phase's tasks, stops at the end of the phase and leaves this package open for the next part. The first run delivers Part 1. The request that starts `/sc:implement` names that phase's task numbers as its scope (R2:M9). Each part's pull request is opened after its implement run ends, with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (R2:M3).
- Each task records one line per statement it handles in `./artifacts/outcomes-part<phase number>.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). The owner ordered on 2026-12-27 that no follow-up issues are filed, so `known note` replaces the issue's "moved to a named follow-up issue". These lines go into the pull request body of the part, where each `fixed` line also names its commit id (R2:M4).
- A security statement left open as a known note is marked `SECURITY OPEN` on its line.
- Most statements were not re-read by the audit report: read the real code first, and record `not a defect` with the line when the statement does not hold. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 937d30405cd7903676d2e1caa546930adbb91da0
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
index 1daa345c5c..5c7ae2ba4d 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -8,3 +8,9 @@
 - C-0733: fixed. `sc-release-testing-protocol/scripts/common.sh` filters by author with a 10000 limit and keeps standard error out of the JSON; tests `test_open_finds_the_parent_among_more_than_500_open_issues` and `test_open_ignores_a_warning_gh_prints_on_standard_error` in `tests/skills/test_release_testing_file_tests.py`.
 - C-0939: fixed. `sc-cleanup-audit-protocol/SKILL.md` and `commands/cleanup-audit.md` take the file count and types from `repo-inventory.sh`; wording change, no new test.
 - C-0940: fixed. `sc-cleanup-audit-protocol/templates/pass-summary.md` has a REVIEW row; wording change, no new test.
+- C-1225: fixed. `sc-cleanup-audit-protocol/__init__.py` removed; test `test_removed_skill_package_marker_not_packaged` in `tests/unit/test_cli_install.py`. Reference search: `artifacts/t4-reference-search.md`.
+- C-1228: fixed. `sc-release-split-protocol/__init__.py` removed; same test.
+- C-1327: fixed. `sc-cleanup-audit-protocol/templates/finding-profile.md` removed; its field lists stay in the rules files and audit agents; checked by the installed-file list test `test_package_resource_class_present` in `tests/unit/test_cli_install.py`.
+- C-1341: fixed. Same removal, and its entry left the installed-file list in `tests/unit/test_cli_install.py`.
+
+The pull request for this part is opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
new file mode 100644
index 0000000000..5c35c9d7b1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
@@ -0,0 +1,268 @@
+# Reference search before removal (start tree 937d30405cd7)
+
+Live hits are the three installed-file-list entries of tests/unit/test_cli_install.py for the removed files (lines 183, 192 and 252); all other `__init__.py` hits refer to other files. The 8 Pass 2 fields of finding-profile.md are in rules/pass2-structural-audit.md and agents/audit-analyzer.md, the 7 Pass 3 fields in rules/pass3-cross-cutting.md and agents/audit-comparator.md.
+
+## git grep -n -F '__init__.py' -- . ':!.dev' ':!.claude-audit'
+
+    Makefile:103:			find "$$skill_dir" -type f ! -name '__init__.py' ! -path '*/__pycache__/*' -exec sh -c ' \
+    Makefile:120:		case "$$name" in README.md|__init__.py) continue;; esac; \
+    Makefile:173:			changes=$$(diff -rq --exclude='__init__.py' --exclude='__pycache__' "$$skill_dir" ".claude/skills/$$name" 2>/dev/null); \
+    Makefile:492:		--check-contracts src/superclaude/contracts/__init__.py \
+    docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:441:Evidence: every file path above was checked for existence on 2026-11-12 (batched read-only
+    docs/designs/issue-watcher.md:27:| Package `src/superclaude/cli/issue_watch/` (8 modules plus `__init__.py`) | Anything live: no deployment, no cron entry, no r
+    docs/designs/issue-watcher.md:96:| C9 | The architecture lint checks import layers | `src/superclaude/tools/arch_lint.py` has three rules only: rebinding a `con
+    docs/designs/issue-watcher.md:101:| C14 | `tests/issue_watch/test_cli.py` can sit in a package-less folder | `tests/cli_portify/test_cli.py` already exists; sam
+    docs/designs/issue-watcher.md:105:| C18 | Importing `write_prepared_bytes` is free of side effects | `import superclaude.cli.swarm.atomic` first runs `swarm/__i
+    docs/designs/issue-watcher.md:260:Import cost note (verified): `superclaude.cli.swarm.atomic` itself imports only `os`, `tempfile` and `pathlib` (`swarm/atomic.
+    docs/designs/issue-watcher.md:262:Arch lint: `src/superclaude/tools/arch_lint.py` has three rules only, constant rebinding (lines 164-186), ID-pattern literal d
+    docs/designs/issue-watcher.md:803:| `src/superclaude/cli/issue_watch/__init__.py` | Package marker; exports nothing |
+    docs/designs/issue-watcher.md:813:| `tests/issue_watch/__init__.py`, `conftest.py` | Package marker (C14); `FakeRunner`, `FakeClock`, `FakeLauncher`, `tmp_state
+    docs/designs/orchestrator-mode-review-1.md:156:| `recommend/__init__.py:12-20` lazy `__getattr__` (23) | VERIFIED | `def __getattr__` at 12, raise at 18, `__all
+    docs/designs/orchestrator-mode.md:31:- `src/superclaude/cli/recommend/__init__.py:12-20` is the lazy `__getattr__` export pattern.
+    docs/designs/orchestrator-mode.md:173: |  __init__.py   lazy __getattr__ -> sweep_group      (registered in cli/main.py)   |
+    docs/designs/orchestrator-mode.md:210:| `__init__.py` | `commands` (inside `__getattr__` only) | anything at import time |
+    docs/designs/orchestrator-mode.md:361:`__init__.py`
+    docs/designs/orchestrator-mode.md:816:| NFR-006 | Lazy `__getattr__` in `__init__.py` (7.1) | `sweep/test_cli_registration.py` |
+    docs/designs/orchestrator-mode.md:939:| 1.1 | | `src/superclaude/cli/sweep/__init__.py` with lazy `__getattr__` | 7.1 | none |
+    docs/designs/sc-release-testing.md:70:4. on X, pyproject.toml, src/superclaude/__init__.py and the newest versioned
+    docs/dev/lens-contribution-policy.md:3:**Scope:** governance for new entries in `cli/swarm/lenses/__init__.py::LENSES`
+    docs/dev/lens-contribution-policy.md:49:      `cli/swarm/recipes/__init__.py` and matches the prompt's
+    docs/dev/lens-contribution-policy.md:65:that touches `cli/swarm/lenses/<name>.py`, `cli/swarm/lenses/__init__.py`,
+    docs/dev/lens-contribution-policy.md:75:Every entry in `cli/swarm/lenses/__init__.py::LENSES` (other than the
+    docs/dev/lens-contribution-policy.md:108:  `cli/swarm/recipes/__init__.py::STRATEGIES` or carried as the
+    docs/dev/lens-contribution-policy.md:110:  `cli/swarm/recipes/__init__.py::REGISTRY`.
+    docs/dev/lens-contribution-policy.md:146:`cli/swarm/lenses/__init__.py`, or `cli/swarm/recipes/`:
+    docs/dev/migration-skill.md:85:  `__init__.py`) and exits non-zero on drift, prompting the contributor
+    docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1578:- `make sync-dev` copies every file of a skill folder that has a `SKILL.md`, exc
+    docs/developer-guide/pr-submit-merge-guard.md:17:The guard adds no state, transition or counter to the state machine. Its phases (`engage_pending`, `held`, `rel
+    docs/developer-guide/release-pipeline.md:96:- Nine legs in `check`, in this order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries
+    docs/developer-guide/release-procedure.md:56:   - `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py`
+    docs/developer-guide/release-procedure.md:79:   git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/inst
+    docs/developer-guide/release-procedure.md:83:   The skill runs the check once more after the stage line, so that the scope leg reads what is staged. When task f
+    docs/developer-guide/test-suite-and-ci.md:9:`tests/` holds three top-level files (`__init__.py`, `conftest.py`, `test_precommit_evidence_exclusions.py`) and 37 
+    docs/eval/validation-commands.md:158:**Symptom:** `eval doctor` reports `vendored.ptytest (SOFT-SKIP) — /config/workspace/IronClaude/src/superclaude/cli/eval/
+    docs/eval/validation-commands.md:160:**Root cause:** The ptytest vendoring (D-1 / R5 ADR) was scheduled for M2 but the `cli/eval/pty/` package has not been popu
+    docs/generated/contributor-knowledge-base/architecture-guide.md:255:- `__init__.py`
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:16:| Root package export | `src/superclaude/cli/__init__.py` exports `main` | Importing `supercla
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:24:├── __init__.py
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:60:| `src/superclaude/cli/__init__.py` | `main` | Minimal re-export of the root CLI entry point. 
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:78:### Exported/public surface from `pipeline/__init__.py`
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:96:| `__init__.py` | Broad `__all__` export list | Best starting point for shared workflow primit
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:166:- `pipeline/__init__.py` exports a larger shared API surface than older high-level docs usual
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:174:5. `src/superclaude/cli/pipeline/__init__.py` and `pipeline/models.py`
+    docs/generated/contributor-knowledge-base/components-guide.md:171:- `__init__.py`
+    docs/memory/last_session.md:46:- `__init__.py`: テストスイートメタデータ
+    docs/reference/complexity-consumer-inventory.md:312:6. G6: Count of command files, scope the commands folder at the evidence commit: `git ls-tree -r --name-only
+    docs/reference/complexity-consumer-inventory.md:431:- The caller map is stale in two small ways, both listed under Unknowns and neither edited here: it counts f
+    docs/reference/review-panel-callers.md:13:| `__init__.py` | Creates the `review` Click group (`review_group`, lines 14-16), then imports each name in the tuple 
+    docs/reference/review-panel-callers.md:110:`src/superclaude/cli/review/__init__.py` names `lint_cmd` and `estimate_cmd` in its module tuple (lines 24-25). No `l
+    docs/testing/master-51f0c9a1/c-e2e-transcript.txt:909:6.1.0 /tmp/ic61-e2e.<random>/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/master-51f0c9a1/c-e2e-transcript.txt:1949:5.0.0 /tmp/ic61-e2e.<random>/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/master-51f0c9a1/post-release-manifest.json:8:  "version_metadata_in_code": "6.1.0 (pyproject.toml, src/superclaude/__init__.py); the anchor is 1005
+    docs/testing/master-51f0c9a1/post-release-report.md:30:1. **Untagged, version metadata does not match the code.** There is no tag for this commit. `pyproject.to
+    docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md:85:touch pkg/__init__.py
+    docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md:80:: > src/calc/__init__.py
+    docs/testing/master-51f0c9a1/user/D06-pr-submit.md:200:: > src/sandbox/__init__.py
+    docs/testing/master-51f0c9a1/user/D10-swarm.md:8:- **Source of truth (all paths at the anchor, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd`
+    docs/testing/master-51f0c9a1/user/D11-eval-harness.md:251:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: i
+    docs/testing/release/G18-installer-doctor.md:112:- `ls` shows `confidence-check` and, inside it, `SKILL.md`, `__init__.py` and `confidence.ts`.
+    docs/testing/release/guides/D03-codegraph-graph-impact.md:76:touch pkg/__init__.py
+    docs/testing/release/guides/D06-plan-implement-review-cap.md:73:: > src/calc/__init__.py
+    docs/testing/release/guides/D07-pr-submit.md:122:mkdir -p tests/d07_sandbox && : > tests/d07_sandbox/__init__.py
+    docs/testing/release/guides/D14-swarm.md:5:- **Source of truth:** `src/superclaude/cli/swarm/commands.py:261-300,393-432,510-609,799-940,984-1081,1084-1178,1218
+    docs/testing/release/guides/D14-swarm.md:21:- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom`
+    docs/testing/release/guides/D14-swarm.md:100:Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, 
+    docs/testing/release/rehearsal.md:77:The seed is a small stub on purpose, enough for the promotion path and not a product (the next paragraph says what that lea
+    docs/testing/release/rehearsal.md:89:printf '__version__ = "0.0.1"\n' > src/superclaude/__init__.py
+    docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md:76:touch pkg/__init__.py
+    docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md:73:: > src/calc/__init__.py
+    docs/testing/v5.0.0/user/D07-pr-submit.md:122:mkdir -p tests/d07_sandbox && : > tests/d07_sandbox/__init__.py
+    docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5:- **Source of truth:** `src/superclaude/cli/prd/commands.py:32-145,148-234`; `src/superclaude/cli/pr
+    docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:307:`validate-config` and `discover-components` run in Python; `protocol-mapping` and `analysis-synthe
+    docs/testing/v5.0.0/user/D14-swarm.md:5:- **Source of truth:** `src/superclaude/cli/swarm/commands.py:261-300,393-432,510-609,799-940,984-1081,1084-1178,1218-13
+    docs/testing/v5.0.0/user/D14-swarm.md:21:- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom` en
+    docs/testing/v5.0.0/user/D14-swarm.md:100:Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, `tr
+    docs/testing/v5.0.0/user/D15-eval-harness.md:216:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every 5.0.0 install: its 
+    docs/testing/v6.0.0/c-e2e-transcript.txt:924:5.0.0 /tmp/ic6-e2e.<random>/upgrade/v500/src/superclaude/__init__.py
+    docs/testing/v6.4.0/c-e2e-transcript.txt:928:6.1.0 /tmp/ic64-e2e.thRjUEV6/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/v6.4.0/c-e2e-transcript.txt:2001:5.0.0 /tmp/ic64-e2e.thRjUEV6/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/v6.4.0/post-release-report.md:34:4. **Version metadata carried forward:** `VERSION` reads `3.7`; `package.json` (npm wrapper) says `4.1.7`; `.claud
+    docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md:57:- A plain Python 3.13 with `PYTHONPATH=<checkout>/src` did not help either: importing `superclaude.cli.b
+    docs/testing/v6.4.0/sysop/E15-release-prep.md:231:CHECK version_files pass pyproject.toml 6.4.0, __init__.py 6.4.0, newest changelog section 6.4.0
+    docs/testing/v6.4.0/sysop/E15-release-prep.md:242:`check 6.5.0 --base origin/integration`: `version_files` fails (`pyproject.toml 6.4.0, __init__.py 6.4.0, newe
+    docs/testing/v6.4.0/sysop/E15-release-prep.md:307:3. Wave 2 runs the release page's prep items in order and skips one whose result is already on disk (it says `
+    docs/testing/v6.4.0/sysop/E16-release-testing.md:227:| 4 | `version_not_ready` | `pyproject.toml` has no version; `__init__.py` or the changelog disagree with i
+    docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md:367:2. `✅ Skill 'confidence-check' installed successfully to <T>/skill-target/confidence-check`, exit 0
+    docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md:92:touch pkg/__init__.py
+    docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md:83:: > src/calc/__init__.py
+    docs/testing/v6.4.0/user/D06-pr-submit.md:264:: > src/sandbox/__init__.py
+    docs/testing/v6.4.0/user/D10-swarm.md:8:- **Source of truth (all paths at the tag, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd` `:289`, `va
+    docs/testing/v6.4.0/user/D11-eval-harness.md:257:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: its detail
+    docs/testing/v6.4.0/user/D14-review-cli.md:7:- **Source of truth (all paths at the tag, `src/superclaude/cli/review/`):** `__init__.py:19-38` (one loop over ele
+    docs/testing/v6.4.0/user/D14-review-cli.md:67:(source: real run at the tag; registration `__init__.py:19-38`)
+    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:933:6.1.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:2009:5.0.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:3487:6.4.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-640/seed-v6.4.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript.txt:933:6.1.0 /tmp/ic641-e2e.jTak7KfS/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript.txt:2009:5.0.0 /tmp/ic641-e2e.jTak7KfS/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript.txt:3487:6.4.0 /tmp/ic641-e2e.jTak7KfS/upgrade-640/seed-v6.4.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/post-release-manifest.json:71:      "paths": "pyproject.toml, src/superclaude/__init__.py, CHANGELOG.md, docs/releases/v6.4.1.md",
+    docs/testing/v6.4.1/post-release-report.md:34:2. **Tree equals tag, apart from this run's edits.** The worktree was cut from `origin/integration` at the tag com
+    docs/testing/v6.5.0/post-release-manifest.json:21:  "protected_paths": "pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,src/superclaude/cli/install_reti
+    docs/testing/v6.5.0/post-release-manifest.json:64:      "paths": "pyproject.toml, src/superclaude/__init__.py, CHANGELOG.md, docs/releases/v6.5.0.md",
+    scripts/gen_retired_install_data.py:47:AGENT_EXCLUDE = {"README.md", "__init__.py"}
+    scripts/precommit_verify_bare_review_sync.sh:32:  --exclude='__init__.py' \
+    scripts/release_prep.py:101:    "src/superclaude/__init__.py",
+    scripts/release_prep.py:884:        r'^__version__\s*=\s*"([^"]+)"', get("src/superclaude/__init__.py") or "", re.M
+    scripts/release_prep.py:893:        f"pyproject.toml {found[0]}, __init__.py {found[1]}, newest changelog section {found[2]}"
+    src/superclaude/agents/rf-qa-qualitative.md:659:12. **Ambient dependency completeness** — For each new function or modified module, verify the task addresses 
+    src/superclaude/cli/audit/dead_code.py:30:    "__init__.py",
+    src/superclaude/cli/audit/dependency_graph.py:133:            f"{module}/__init__.py",
+    src/superclaude/cli/audit/dependency_graph.py:135:            f"src/{module}/__init__.py",
+    src/superclaude/cli/audit/reachability.py:344:    Tries both ``module/path.py`` and ``module/path/__init__.py``.
+    src/superclaude/cli/audit/reachability.py:352:    # Try as a package __init__.py
+    src/superclaude/cli/audit/reachability.py:353:    candidate = source_root / Path(*parts) / "__init__.py"
+    src/superclaude/cli/audit/reachability.py:362:    if rel.name == "__init__.py":
+    src/superclaude/cli/audit/wiring_config.py:67:        default_factory=lambda: ["test_*.py", "conftest.py", "__init__.py"]
+    src/superclaude/cli/eval/commands.py:14:  ``src/superclaude/cli/eval/pty/__init__.py``. The full vendoring
+    src/superclaude/cli/eval/commands.py:382:    materialises ``cli/eval/pty/__init__.py``.
+    src/superclaude/cli/eval/commands.py:385:    init_file = target / "__init__.py"
+    src/superclaude/cli/eval/commands.py:680:only ships ``suite.schema.json`` and an ``__init__.py``; built-in
+    src/superclaude/cli/eval/suites/README.md:26:| `__init__.py`         | Exports `SCHEMA_PATH`. Not a manifest.                                                   
+    src/superclaude/cli/eval/suites/README.md:67:   (would shadow the `__init__.py` convention). Neither is loader-
+    src/superclaude/cli/eval/suites/audit_wiring_guard.yaml:57:        - path: workspace/fixture/handlers/__init__.py
+    src/superclaude/cli/eval/suites/audit_wiring_guard.yaml:124:        - path: workspace/fixture/handlers/__init__.py
+    src/superclaude/cli/install_agents.py:13:_EXCLUDE_FILES = {"README.md", "__init__.py"}
+    src/superclaude/cli/install_retired_data.py:66:        "__init__.py": ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",),
+    src/superclaude/cli/install_retired_data.py:77:        "__init__.py": ("ddf24d4b8d613798d7c9b4a618052cc8a2eaa817d6ee81d7bd104ede9c9df811",),
+    src/superclaude/cli/install_retired_data.py:86:        "__init__.py": ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",),
+    src/superclaude/cli/review/decide/eval/freeze.py:28:`__init__.py` stubs for the packages, so `import superclaude...` there never reaches the
+    src/superclaude/cli/review/decide/eval/freeze.py:462:        text = (pkg / "__init__.py").read_text(encoding="utf-8")
+    src/superclaude/cli/review/decide/eval/freeze.py:568:        stub = root / sub / "__init__.py"
+    src/superclaude/cli/review/decide/eval/runner.py:185:            and path.name != "__init__.py"
+    src/superclaude/cli/review/grader_eval_cmd.py:176:    "src/superclaude/cli/review/grader_eval/__init__.py",
+    src/superclaude/cli/swarm/__init__.py:135:# ``commands.py`` does not import from ``__init__.py``, so this is acyclic.
+    src/superclaude/cli/swarm/commands.py:4:``__init__.py`` placeholders one at a time as the Phase 2 / Phase 3
+    src/superclaude/cli/swarm/commands.py:6:``cli/swarm/__init__.py``;
+    src/superclaude/cli/swarm/commands.py:8:``__init__.py`` register them with ``swarm_group.add_command(...)`` so
+    src/superclaude/cli/swarm/commands.py:11:    ``__init__.py`` -> ``commands.py`` (one-way).
+    src/superclaude/cli/swarm/lenses/__init__.py:5:``cli/swarm/recipes/__init__.py`` in role -- the registry surface is the
+    src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:20:| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/config.py`, `scripts/lib
+    src/superclaude/skills/sc-release-prep-protocol/SKILL.md:32:- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.
+    src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:17:Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.to
+    src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:41:Proves: `pyproject.toml`, `src/superclaude/__init__.py` and the newest section heading of 
+    src/superclaude/tools/arch_lint.py:29:        --check-contracts src/superclaude/contracts/__init__.py \\
+    src/superclaude/tools/arch_lint.py:40:      (canonical in src/superclaude/contracts/__init__.py)
+    src/superclaude/tools/arch_lint.py:57:_CANONICAL_RELPATH = Path("src/superclaude/contracts/__init__.py")
+    tests/asks/test_failclosed_sentinels.py:189:    (pkg / "__init__.py").write_text("")
+    tests/audit/test_benchmark.py:88:            "src/__init__.py",
+    tests/audit/test_benchmark.py:252:            if any(f.endswith(p) for p in ("__init__.py", "setup.py", "conftest.py"))
+    tests/audit/test_eval_wiring_multifile.py:39:    "src/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:63:    "src/handlers/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:83:    "src/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:113:    "src/steps/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:140:    "src/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:148:    "src/plugins/__init__.py": """\
+    tests/audit/test_monotonicity_halt_F_5_5_5.py:46:# composes sys.path for tests/audit/ (the package has __init__.py
+    tests/audit/test_wiring_analyzer.py:215:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_analyzer.py:245:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_analyzer.py:269:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_analyzer.py:287:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_gate.py:68:        assert "__init__.py" in config.exclude_patterns
+    tests/audit/test_wiring_gate.py:344:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_gate.py:355:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:34:            __init__.py
+    tests/audit/test_wiring_integration.py:41:    (pkg / "__init__.py").write_text("")
+    tests/audit/test_wiring_integration.py:85:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:107:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:130:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:149:        (pkg / "__init__.py").write_text("")
+    tests/audit/test_wiring_integration.py:181:            exclude_patterns=["__init__.py"],
+    tests/cli/eval/test_ban_import_rule.py:109:    (PROBE_DIR / "__init__.py").write_text("", encoding="utf-8")
+    tests/cli/eval/test_ban_import_rule.py:151:    (PROBE_DIR / "__init__.py").write_text("", encoding="utf-8")
+    tests/cli/eval/test_doctor.py:138:    (pty / "__init__.py").write_text("")
+    tests/cli/reflect/test_cli_smoke.py:232:    (shadow / "__init__.py").write_text("raise SystemExit(7)\n", encoding="utf-8")
+    tests/cli/reflect/test_no_nesting_guard.py:29:_REFLECT_PY = sorted(p for p in _REFLECT_PKG.glob("*.py") if p.name != "__init__.py")
+    tests/cli/test_coordinator_standing_branch.py:299:    "superclaude/__init__.py": "",
+    tests/cli/test_coordinator_standing_branch.py:300:    "superclaude/cli/__init__.py": "",
+    tests/cli/test_coordinator_standing_branch.py:303:    "superclaude/cli/engine/__init__.py": "",
+    tests/cli/test_install_retired_files.py:383:SKILL_FILES = {"SKILL.md": b"skill\n", "refs/a.md": b"ref a\n", "__init__.py": b""}
+    tests/cli/test_install_retired_files.py:650:        if path.name not in {"README.md", "__init__.py"}:
+    tests/complexity_facts/test_complexity_facts.py:40:        ("src/superclaude/__init__.py", "superclaude"),
+    tests/contracts/test_arch_lint.py:173:        canonical_file=Path("src/superclaude/contracts/__init__.py"),
+    tests/docs/test_release_procedure.py:30:    "git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md"
+    tests/engine/test_import_boundaries.py:57:    return base.with_suffix(".py").is_file() or (base / "__init__.py").is_file()
+    tests/engine/test_worker.py:378:    (where.root / "superclaude" / "__init__.py").write_text(code)
+    tests/engine/test_worker.py:398:    (shadow / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
+    tests/engine/test_worker.py:434:        (stdlib / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
+    tests/estimate/test_gh_calls.py:20:SKIP = {"__init__.py", "conftest.py"}
+    tests/issue_watch/test_module_boundaries.py:280:    (tmp_path / "sub" / "__init__.py").write_text("", encoding="utf-8")
+    tests/issue_watch/test_module_boundaries.py:460:    bad = [PurePath("select.py"), PurePath("select/__init__.py")]
+    tests/issue_watch/test_no_shell.py:174:            "sub/__init__.py": "",
+    tests/recommend/conftest.py:3:Mirrors the ``tests/roadmap/`` CLI-submodule precedent (own ``__init__.py`` +
+    tests/release_prep/conftest.py:215:    put("src/superclaude/__init__.py", '__version__ = "6.1.0"\n')
+    tests/release_prep/test_check.py:9:    "src/superclaude/__init__.py": '__version__ = "6.2.0"\n',
+    tests/release_prep/test_check.py:31:    "src/superclaude/__init__.py",
+    tests/release_prep/test_check.py:809:        ("src/superclaude/__init__.py", "# no version here\n"),
+    tests/release_prep/test_docs_sync.py:25:    "protect: pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,"
+    tests/review/decide/eval/test_freeze.py:119:    put(pkg / "__init__.py", '__version__ = "9.9.9"\n')
+    tests/review/decide/eval/test_freeze.py:259:    assert (f / "superclaude/__init__.py").read_text() != (
+    tests/review/decide/eval/test_freeze.py:260:        REAL / "__init__.py"
+    tests/review/grader_eval/freeze.json:21:    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6ec6d3d58e8800df38fd50a6b7ee
+    tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json:21:    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6
+    tests/review/test_review_handoff_layers.py:98:        ("decide/__init__.py", "from superclaude.cli.review import handoff"),
+    tests/skills/iteration_plan/test_shared_code_import.py:29:    (other / "lib" / "__init__.py").write_text(
+    tests/skills/release_testing_fakes.py:421:        "src/superclaude/__init__.py": f'__version__ = "{version}"\n',
+    tests/skills/test_release_prep_protocol.py:14:    "src/superclaude/__init__.py",
+    tests/skills/test_release_prep_protocol.py:104:        "src/superclaude/__init__.py",
+    tests/skills/test_release_prep_recovery.py:357:    paths = "pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/
+    tests/skills/test_release_testing_e2e_install.py:71:        "src/superclaude/skills/__init__.py",
+    tests/skills/test_release_testing_protocol.py:64:ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
+    tests/swarm/test_bundled_lenses.py:18:    5. The aggregator (``cli/swarm/lenses/__init__.py``) wires each
+    tests/swarm/test_bundled_lenses.py:26:to ``recipes/__init__.py``) breaks here in lockstep with the lens
+    tests/swarm/test_concurrency_python_only.py:137:    "transports/__init__.py",
+    tests/swarm/test_contract_surface.py:92:    ("__init__.py", "CLI"),
+    tests/swarm/test_module_shape.py:5:in ``src/superclaude/cli/swarm/__init__.py``.
+    tests/swarm/test_module_shape.py:9:    __init__.py, commands.py, config.py, models.py, logging_.py, tmux.py,
+    tests/swarm/test_module_shape.py:42:    "__init__.py",
+    tests/swarm/test_module_shape.py:76:        "-- restore it or update the role table + cli/swarm/__init__.py docstring."
+    tests/swarm/test_module_shape.py:94:    init = target / "__init__.py"
+    tests/swarm/test_module_shape.py:97:        "-- subpackage requires __init__.py to be a Python package."
+    tests/swarm/test_module_shape.py:110:        f"{undocumented}. Document them in cli/swarm/__init__.py + "
+    tests/swarm/test_module_shape.py:121:        if p.is_dir() and p.name != "__pycache__" and (p / "__init__.py").exists()
+    tests/swarm/test_module_shape.py:126:        "Document it in cli/swarm/__init__.py + SWARM_ONLY_PACKAGES."
+    tests/swarm/test_no_claude_isms.py:44:    ("__init__.py", "CLI"),
+    tests/swarm/test_no_external_frameworks.py:185:    ``swarm/__init__.py``.  Replace each triple-quoted span with
+    tests/swarm/test_normalizer_strategy.py:301:    dict in ``recipes/__init__.py`` for the bundled lenses; this test
+    tests/swarm/test_recipe_custom_py.py:4:surface that T04.09 lands on top of the T04.02 ``__init__.py`` re-export
+    tests/swarm/test_recipe_custom_py.py:322:    (decoy_dir / "__init__.py").write_text("", encoding="utf-8")
+    tests/swarm/test_recipe_registry.py:115:    # __init__.py docstring).
+    tests/swarm/test_t2_env_contract.py:372:    (broken / "__init__.py").write_text('raise ImportError("stand-in: no package")\n')
+    tests/swarm/test_transport_protocol.py:5:``src/superclaude/cli/swarm/transports/__init__.py`` is the strategy
+    tests/swarm/test_validate_all_lenses.py:17:(see ``cli/swarm/lenses/__init__.py``); T02.23 replaces those with
+    tests/swarm/test_validate_all_lenses.py:586:    (``cli/swarm/lenses/__init__.py``); T02.23 replaces the placeholders
+    tests/sweep/test_classify.py:3132:    contracts = _class_names(root / "src/superclaude/contracts/__init__.py")
+    tests/sweep/test_cli_registration.py:8:because ``superclaude/cli/__init__.py`` imports ``main`` and ``main`` reads ``sweep_group`` at
+    tests/troubleshoot/backtest/schemas/__init__.py:7:filesystem-relative path tricks (mirrors ``src/superclaude/cli/eval/schemas/__init__.py``).
+    tests/unit/test_cli_install.py:63:README.md __init__.py audit-analyzer.md audit-comparator.md audit-consolidator.md
+    tests/unit/test_cli_install.py:103:README.md __init__.py adversarial.md agent.md analyze.md auggie-review.md
+    tests/unit/test_cli_install.py:114:CODEGRAPH.md HOW-WE-WORK.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md __init__.py
+    tests/unit/test_cli_install.py:119:__init__.py deep_research_workflows.md release-spec-template.md tdd_template.md
+    tests/unit/test_cli_install.py:124:README.md __init__.py auggie-projects.txt.example hooks.json
+    tests/unit/test_cli_install.py:156:README.md __init__.py clean_command_names.py ic session-init.sh
+    tests/unit/test_cli_install.py:161:__init__.py ccsession-tag/MODEL-TIERS.md ccsession-tag/README.md
+    tests/unit/test_cli_install.py:167:confidence-check/__init__.py confidence-check/confidence.ts
+    tests/unit/test_cli_install.py:169:sc-adversarial-protocol/__init__.py sc-adversarial-protocol/refs/agent-specs.md
+    tests/unit/test_cli_install.py:183:sc-cleanup-audit-protocol/SKILL.md sc-cleanup-audit-protocol/__init__.py
+    tests/unit/test_cli_install.py:194:sc-cli-eval-protocol/SKILL.md sc-cli-eval-protocol/__init__.py
+    tests/unit/test_cli_install.py:240:sc-reflect-protocol/__init__.py sc-reflect-protocol/refs/cost-profile.yaml
+    tests/unit/test_cli_install.py:252:sc-release-split-protocol/__init__.py
+    tests/unit/test_cli_install.py:260:sc-task-protocol/__init__.py sc-troubleshoot-protocol/SKILL.md
+    tests/unit/test_cli_install.py:279:sc-validate-tests-protocol/SKILL.md sc-validate-tests-protocol/__init__.py
+    tests/unit/test_cli_install.py:360:    located = Path(dist.locate_file("superclaude/__init__.py")).resolve()
+    tests/unit/test_cli_install.py:361:    assert located == PKG / "__init__.py", (located, PKG)
+    tests/unit/test_cli_install.py:742:        assert (PKG / "__init__.py").is_file()
+
+## git grep -n -F 'finding-profile.md' -- . ':!.dev' ':!.claude-audit'
+
+    tests/unit/test_cli_install.py:192:sc-cleanup-audit-protocol/templates/finding-profile.md
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index c802162f81..31a417b50d 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -180,7 +180,7 @@ sc-brainstorm-protocol/SKILL.md
 sc-brainstorm-protocol/refs/agent-spec-builder.md
 sc-brainstorm-protocol/refs/handoff-routing.md
 sc-brainstorm-protocol/refs/socratic-templates.md
-sc-cleanup-audit-protocol/SKILL.md sc-cleanup-audit-protocol/__init__.py
+sc-cleanup-audit-protocol/SKILL.md
 sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
 sc-cleanup-audit-protocol/rules/pass1-surface-scan.md
 sc-cleanup-audit-protocol/rules/pass2-structural-audit.md
@@ -189,7 +189,6 @@ sc-cleanup-audit-protocol/rules/verification-protocol.md
 sc-graph-protocol/SKILL.md sc-cleanup-audit-protocol/scripts/repo-inventory.sh
 sc-cleanup-audit-protocol/templates/batch-report.md
 sc-cleanup-audit-protocol/templates/final-report.md
-sc-cleanup-audit-protocol/templates/finding-profile.md
 sc-cleanup-audit-protocol/templates/pass-summary.md
 sc-cli-eval-protocol/SKILL.md sc-cli-eval-protocol/__init__.py
 sc-cli-eval-protocol/refs/create-pipeline.md
@@ -249,7 +248,6 @@ sc-reflect-protocol/refs/remediation-handoff.md
 sc-reflect-protocol/refs/report-template.md
 sc-reflect-protocol/refs/reviewer-spec.md
 sc-reflect-protocol/refs/runtime-surface.md sc-release-split-protocol/SKILL.md
-sc-release-split-protocol/__init__.py
 sc-release-split-protocol/refs/adversarial-integration.md
 sc-release-split-protocol/refs/phase-templates.md
 sc-release-split-protocol/refs/verification-protocol.md
@@ -805,6 +803,14 @@ def test_retired_skill_template_not_packaged():
     assert not violations, violations
 
 
+# Unused package markers removed by issue 1782: a hyphenated folder cannot be imported.
+@pytest.mark.parametrize(
+    "skill", ["sc-cleanup-audit-protocol", "sc-release-split-protocol"]
+)
+def test_removed_skill_package_marker_not_packaged(skill):
+    assert not (PKG / "skills" / skill / "__init__.py").exists()
+
+
 # Installer source lookups and the package-relative path each must resolve to.
 _RESOLVERS = {
     "core": (core_mod._get_core_source, "core"),

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
index 3bb9fb7d2a..5c7ae2ba4d 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -10,7 +10,7 @@
 - C-0940: fixed. `sc-cleanup-audit-protocol/templates/pass-summary.md` has a REVIEW row; wording change, no new test.
 - C-1225: fixed. `sc-cleanup-audit-protocol/__init__.py` removed; test `test_removed_skill_package_marker_not_packaged` in `tests/unit/test_cli_install.py`. Reference search: `artifacts/t4-reference-search.md`.
 - C-1228: fixed. `sc-release-split-protocol/__init__.py` removed; same test.
-- C-1327: fixed. `sc-cleanup-audit-protocol/templates/finding-profile.md` removed; its field lists stay in the rules files and audit agents. Removal only, no new test.
+- C-1327: fixed. `sc-cleanup-audit-protocol/templates/finding-profile.md` removed; its field lists stay in the rules files and audit agents; checked by the installed-file list test `test_package_resource_class_present` in `tests/unit/test_cli_install.py`.
 - C-1341: fixed. Same removal, and its entry left the installed-file list in `tests/unit/test_cli_install.py`.
 
 The pull request for this part is opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
index 4d129b072c..5c35c9d7b1 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/t4-reference-search.md
@@ -1,18 +1,268 @@
-# Reference search before removal (run at tree 937d30405cd7)
+# Reference search before removal (start tree 937d30405cd7)
 
-## git grep -n -F '__init__.py' -- . ':!.dev' ':!.claude-audit'
+Live hits are the three installed-file-list entries of tests/unit/test_cli_install.py for the removed files (lines 183, 192 and 252); all other `__init__.py` hits refer to other files. The 8 Pass 2 fields of finding-profile.md are in rules/pass2-structural-audit.md and agents/audit-analyzer.md, the 7 Pass 3 fields in rules/pass3-cross-cutting.md and agents/audit-comparator.md.
 
-The full output has many hits for other `__init__.py` files. A live hit is one that refers to a removed file:
+## git grep -n -F '__init__.py' -- . ':!.dev' ':!.claude-audit'
 
+    Makefile:103:			find "$$skill_dir" -type f ! -name '__init__.py' ! -path '*/__pycache__/*' -exec sh -c ' \
+    Makefile:120:		case "$$name" in README.md|__init__.py) continue;; esac; \
+    Makefile:173:			changes=$$(diff -rq --exclude='__init__.py' --exclude='__pycache__' "$$skill_dir" ".claude/skills/$$name" 2>/dev/null); \
+    Makefile:492:		--check-contracts src/superclaude/contracts/__init__.py \
+    docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:441:Evidence: every file path above was checked for existence on 2026-11-12 (batched read-only
+    docs/designs/issue-watcher.md:27:| Package `src/superclaude/cli/issue_watch/` (8 modules plus `__init__.py`) | Anything live: no deployment, no cron entry, no r
+    docs/designs/issue-watcher.md:96:| C9 | The architecture lint checks import layers | `src/superclaude/tools/arch_lint.py` has three rules only: rebinding a `con
+    docs/designs/issue-watcher.md:101:| C14 | `tests/issue_watch/test_cli.py` can sit in a package-less folder | `tests/cli_portify/test_cli.py` already exists; sam
+    docs/designs/issue-watcher.md:105:| C18 | Importing `write_prepared_bytes` is free of side effects | `import superclaude.cli.swarm.atomic` first runs `swarm/__i
+    docs/designs/issue-watcher.md:260:Import cost note (verified): `superclaude.cli.swarm.atomic` itself imports only `os`, `tempfile` and `pathlib` (`swarm/atomic.
+    docs/designs/issue-watcher.md:262:Arch lint: `src/superclaude/tools/arch_lint.py` has three rules only, constant rebinding (lines 164-186), ID-pattern literal d
+    docs/designs/issue-watcher.md:803:| `src/superclaude/cli/issue_watch/__init__.py` | Package marker; exports nothing |
+    docs/designs/issue-watcher.md:813:| `tests/issue_watch/__init__.py`, `conftest.py` | Package marker (C14); `FakeRunner`, `FakeClock`, `FakeLauncher`, `tmp_state
+    docs/designs/orchestrator-mode-review-1.md:156:| `recommend/__init__.py:12-20` lazy `__getattr__` (23) | VERIFIED | `def __getattr__` at 12, raise at 18, `__all
+    docs/designs/orchestrator-mode.md:31:- `src/superclaude/cli/recommend/__init__.py:12-20` is the lazy `__getattr__` export pattern.
+    docs/designs/orchestrator-mode.md:173: |  __init__.py   lazy __getattr__ -> sweep_group      (registered in cli/main.py)   |
+    docs/designs/orchestrator-mode.md:210:| `__init__.py` | `commands` (inside `__getattr__` only) | anything at import time |
+    docs/designs/orchestrator-mode.md:361:`__init__.py`
+    docs/designs/orchestrator-mode.md:816:| NFR-006 | Lazy `__getattr__` in `__init__.py` (7.1) | `sweep/test_cli_registration.py` |
+    docs/designs/orchestrator-mode.md:939:| 1.1 | | `src/superclaude/cli/sweep/__init__.py` with lazy `__getattr__` | 7.1 | none |
+    docs/designs/sc-release-testing.md:70:4. on X, pyproject.toml, src/superclaude/__init__.py and the newest versioned
+    docs/dev/lens-contribution-policy.md:3:**Scope:** governance for new entries in `cli/swarm/lenses/__init__.py::LENSES`
+    docs/dev/lens-contribution-policy.md:49:      `cli/swarm/recipes/__init__.py` and matches the prompt's
+    docs/dev/lens-contribution-policy.md:65:that touches `cli/swarm/lenses/<name>.py`, `cli/swarm/lenses/__init__.py`,
+    docs/dev/lens-contribution-policy.md:75:Every entry in `cli/swarm/lenses/__init__.py::LENSES` (other than the
+    docs/dev/lens-contribution-policy.md:108:  `cli/swarm/recipes/__init__.py::STRATEGIES` or carried as the
+    docs/dev/lens-contribution-policy.md:110:  `cli/swarm/recipes/__init__.py::REGISTRY`.
+    docs/dev/lens-contribution-policy.md:146:`cli/swarm/lenses/__init__.py`, or `cli/swarm/recipes/`:
+    docs/dev/migration-skill.md:85:  `__init__.py`) and exits non-zero on drift, prompting the contributor
+    docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1578:- `make sync-dev` copies every file of a skill folder that has a `SKILL.md`, exc
+    docs/developer-guide/pr-submit-merge-guard.md:17:The guard adds no state, transition or counter to the state machine. Its phases (`engage_pending`, `held`, `rel
+    docs/developer-guide/release-pipeline.md:96:- Nine legs in `check`, in this order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries
+    docs/developer-guide/release-procedure.md:56:   - `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py`
+    docs/developer-guide/release-procedure.md:79:   git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/inst
+    docs/developer-guide/release-procedure.md:83:   The skill runs the check once more after the stage line, so that the scope leg reads what is staged. When task f
+    docs/developer-guide/test-suite-and-ci.md:9:`tests/` holds three top-level files (`__init__.py`, `conftest.py`, `test_precommit_evidence_exclusions.py`) and 37 
+    docs/eval/validation-commands.md:158:**Symptom:** `eval doctor` reports `vendored.ptytest (SOFT-SKIP) — /config/workspace/IronClaude/src/superclaude/cli/eval/
+    docs/eval/validation-commands.md:160:**Root cause:** The ptytest vendoring (D-1 / R5 ADR) was scheduled for M2 but the `cli/eval/pty/` package has not been popu
+    docs/generated/contributor-knowledge-base/architecture-guide.md:255:- `__init__.py`
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:16:| Root package export | `src/superclaude/cli/__init__.py` exports `main` | Importing `supercla
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:24:├── __init__.py
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:60:| `src/superclaude/cli/__init__.py` | `main` | Minimal re-export of the root CLI entry point. 
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:78:### Exported/public surface from `pipeline/__init__.py`
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:96:| `__init__.py` | Broad `__all__` export list | Best starting point for shared workflow primit
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:166:- `pipeline/__init__.py` exports a larger shared API surface than older high-level docs usual
+    docs/generated/contributor-knowledge-base/cli-api-inventory.md:174:5. `src/superclaude/cli/pipeline/__init__.py` and `pipeline/models.py`
+    docs/generated/contributor-knowledge-base/components-guide.md:171:- `__init__.py`
+    docs/memory/last_session.md:46:- `__init__.py`: テストスイートメタデータ
+    docs/reference/complexity-consumer-inventory.md:312:6. G6: Count of command files, scope the commands folder at the evidence commit: `git ls-tree -r --name-only
+    docs/reference/complexity-consumer-inventory.md:431:- The caller map is stale in two small ways, both listed under Unknowns and neither edited here: it counts f
+    docs/reference/review-panel-callers.md:13:| `__init__.py` | Creates the `review` Click group (`review_group`, lines 14-16), then imports each name in the tuple 
+    docs/reference/review-panel-callers.md:110:`src/superclaude/cli/review/__init__.py` names `lint_cmd` and `estimate_cmd` in its module tuple (lines 24-25). No `l
+    docs/testing/master-51f0c9a1/c-e2e-transcript.txt:909:6.1.0 /tmp/ic61-e2e.<random>/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/master-51f0c9a1/c-e2e-transcript.txt:1949:5.0.0 /tmp/ic61-e2e.<random>/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/master-51f0c9a1/post-release-manifest.json:8:  "version_metadata_in_code": "6.1.0 (pyproject.toml, src/superclaude/__init__.py); the anchor is 1005
+    docs/testing/master-51f0c9a1/post-release-report.md:30:1. **Untagged, version metadata does not match the code.** There is no tag for this commit. `pyproject.to
+    docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md:85:touch pkg/__init__.py
+    docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md:80:: > src/calc/__init__.py
+    docs/testing/master-51f0c9a1/user/D06-pr-submit.md:200:: > src/sandbox/__init__.py
+    docs/testing/master-51f0c9a1/user/D10-swarm.md:8:- **Source of truth (all paths at the anchor, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd`
+    docs/testing/master-51f0c9a1/user/D11-eval-harness.md:251:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: i
+    docs/testing/release/G18-installer-doctor.md:112:- `ls` shows `confidence-check` and, inside it, `SKILL.md`, `__init__.py` and `confidence.ts`.
+    docs/testing/release/guides/D03-codegraph-graph-impact.md:76:touch pkg/__init__.py
+    docs/testing/release/guides/D06-plan-implement-review-cap.md:73:: > src/calc/__init__.py
+    docs/testing/release/guides/D07-pr-submit.md:122:mkdir -p tests/d07_sandbox && : > tests/d07_sandbox/__init__.py
+    docs/testing/release/guides/D14-swarm.md:5:- **Source of truth:** `src/superclaude/cli/swarm/commands.py:261-300,393-432,510-609,799-940,984-1081,1084-1178,1218
+    docs/testing/release/guides/D14-swarm.md:21:- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom`
+    docs/testing/release/guides/D14-swarm.md:100:Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, 
+    docs/testing/release/rehearsal.md:77:The seed is a small stub on purpose, enough for the promotion path and not a product (the next paragraph says what that lea
+    docs/testing/release/rehearsal.md:89:printf '__version__ = "0.0.1"\n' > src/superclaude/__init__.py
+    docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md:76:touch pkg/__init__.py
+    docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md:73:: > src/calc/__init__.py
+    docs/testing/v5.0.0/user/D07-pr-submit.md:122:mkdir -p tests/d07_sandbox && : > tests/d07_sandbox/__init__.py
+    docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5:- **Source of truth:** `src/superclaude/cli/prd/commands.py:32-145,148-234`; `src/superclaude/cli/pr
+    docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:307:`validate-config` and `discover-components` run in Python; `protocol-mapping` and `analysis-synthe
+    docs/testing/v5.0.0/user/D14-swarm.md:5:- **Source of truth:** `src/superclaude/cli/swarm/commands.py:261-300,393-432,510-609,799-940,984-1081,1084-1178,1218-13
+    docs/testing/v5.0.0/user/D14-swarm.md:21:- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom` en
+    docs/testing/v5.0.0/user/D14-swarm.md:100:Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, `tr
+    docs/testing/v5.0.0/user/D15-eval-harness.md:216:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every 5.0.0 install: its 
+    docs/testing/v6.0.0/c-e2e-transcript.txt:924:5.0.0 /tmp/ic6-e2e.<random>/upgrade/v500/src/superclaude/__init__.py
+    docs/testing/v6.4.0/c-e2e-transcript.txt:928:6.1.0 /tmp/ic64-e2e.thRjUEV6/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/v6.4.0/c-e2e-transcript.txt:2001:5.0.0 /tmp/ic64-e2e.thRjUEV6/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/v6.4.0/post-release-report.md:34:4. **Version metadata carried forward:** `VERSION` reads `3.7`; `package.json` (npm wrapper) says `4.1.7`; `.claud
+    docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md:57:- A plain Python 3.13 with `PYTHONPATH=<checkout>/src` did not help either: importing `superclaude.cli.b
+    docs/testing/v6.4.0/sysop/E15-release-prep.md:231:CHECK version_files pass pyproject.toml 6.4.0, __init__.py 6.4.0, newest changelog section 6.4.0
+    docs/testing/v6.4.0/sysop/E15-release-prep.md:242:`check 6.5.0 --base origin/integration`: `version_files` fails (`pyproject.toml 6.4.0, __init__.py 6.4.0, newe
+    docs/testing/v6.4.0/sysop/E15-release-prep.md:307:3. Wave 2 runs the release page's prep items in order and skips one whose result is already on disk (it says `
+    docs/testing/v6.4.0/sysop/E16-release-testing.md:227:| 4 | `version_not_ready` | `pyproject.toml` has no version; `__init__.py` or the changelog disagree with i
+    docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md:367:2. `✅ Skill 'confidence-check' installed successfully to <T>/skill-target/confidence-check`, exit 0
+    docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md:92:touch pkg/__init__.py
+    docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md:83:: > src/calc/__init__.py
+    docs/testing/v6.4.0/user/D06-pr-submit.md:264:: > src/sandbox/__init__.py
+    docs/testing/v6.4.0/user/D10-swarm.md:8:- **Source of truth (all paths at the tag, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd` `:289`, `va
+    docs/testing/v6.4.0/user/D11-eval-harness.md:257:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: its detail
+    docs/testing/v6.4.0/user/D14-review-cli.md:7:- **Source of truth (all paths at the tag, `src/superclaude/cli/review/`):** `__init__.py:19-38` (one loop over ele
+    docs/testing/v6.4.0/user/D14-review-cli.md:67:(source: real run at the tag; registration `__init__.py:19-38`)
+    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:933:6.1.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:2009:5.0.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:3487:6.4.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-640/seed-v6.4.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript.txt:933:6.1.0 /tmp/ic641-e2e.jTak7KfS/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript.txt:2009:5.0.0 /tmp/ic641-e2e.jTak7KfS/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/c-e2e-transcript.txt:3487:6.4.0 /tmp/ic641-e2e.jTak7KfS/upgrade-640/seed-v6.4.0/src/superclaude/__init__.py
+    docs/testing/v6.4.1/post-release-manifest.json:71:      "paths": "pyproject.toml, src/superclaude/__init__.py, CHANGELOG.md, docs/releases/v6.4.1.md",
+    docs/testing/v6.4.1/post-release-report.md:34:2. **Tree equals tag, apart from this run's edits.** The worktree was cut from `origin/integration` at the tag com
+    docs/testing/v6.5.0/post-release-manifest.json:21:  "protected_paths": "pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,src/superclaude/cli/install_reti
+    docs/testing/v6.5.0/post-release-manifest.json:64:      "paths": "pyproject.toml, src/superclaude/__init__.py, CHANGELOG.md, docs/releases/v6.5.0.md",
+    scripts/gen_retired_install_data.py:47:AGENT_EXCLUDE = {"README.md", "__init__.py"}
+    scripts/precommit_verify_bare_review_sync.sh:32:  --exclude='__init__.py' \
+    scripts/release_prep.py:101:    "src/superclaude/__init__.py",
+    scripts/release_prep.py:884:        r'^__version__\s*=\s*"([^"]+)"', get("src/superclaude/__init__.py") or "", re.M
+    scripts/release_prep.py:893:        f"pyproject.toml {found[0]}, __init__.py {found[1]}, newest changelog section {found[2]}"
+    src/superclaude/agents/rf-qa-qualitative.md:659:12. **Ambient dependency completeness** — For each new function or modified module, verify the task addresses 
+    src/superclaude/cli/audit/dead_code.py:30:    "__init__.py",
+    src/superclaude/cli/audit/dependency_graph.py:133:            f"{module}/__init__.py",
+    src/superclaude/cli/audit/dependency_graph.py:135:            f"src/{module}/__init__.py",
+    src/superclaude/cli/audit/reachability.py:344:    Tries both ``module/path.py`` and ``module/path/__init__.py``.
+    src/superclaude/cli/audit/reachability.py:352:    # Try as a package __init__.py
+    src/superclaude/cli/audit/reachability.py:353:    candidate = source_root / Path(*parts) / "__init__.py"
+    src/superclaude/cli/audit/reachability.py:362:    if rel.name == "__init__.py":
+    src/superclaude/cli/audit/wiring_config.py:67:        default_factory=lambda: ["test_*.py", "conftest.py", "__init__.py"]
+    src/superclaude/cli/eval/commands.py:14:  ``src/superclaude/cli/eval/pty/__init__.py``. The full vendoring
+    src/superclaude/cli/eval/commands.py:382:    materialises ``cli/eval/pty/__init__.py``.
+    src/superclaude/cli/eval/commands.py:385:    init_file = target / "__init__.py"
+    src/superclaude/cli/eval/commands.py:680:only ships ``suite.schema.json`` and an ``__init__.py``; built-in
+    src/superclaude/cli/eval/suites/README.md:26:| `__init__.py`         | Exports `SCHEMA_PATH`. Not a manifest.                                                   
+    src/superclaude/cli/eval/suites/README.md:67:   (would shadow the `__init__.py` convention). Neither is loader-
+    src/superclaude/cli/eval/suites/audit_wiring_guard.yaml:57:        - path: workspace/fixture/handlers/__init__.py
+    src/superclaude/cli/eval/suites/audit_wiring_guard.yaml:124:        - path: workspace/fixture/handlers/__init__.py
+    src/superclaude/cli/install_agents.py:13:_EXCLUDE_FILES = {"README.md", "__init__.py"}
+    src/superclaude/cli/install_retired_data.py:66:        "__init__.py": ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",),
+    src/superclaude/cli/install_retired_data.py:77:        "__init__.py": ("ddf24d4b8d613798d7c9b4a618052cc8a2eaa817d6ee81d7bd104ede9c9df811",),
+    src/superclaude/cli/install_retired_data.py:86:        "__init__.py": ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",),
+    src/superclaude/cli/review/decide/eval/freeze.py:28:`__init__.py` stubs for the packages, so `import superclaude...` there never reaches the
+    src/superclaude/cli/review/decide/eval/freeze.py:462:        text = (pkg / "__init__.py").read_text(encoding="utf-8")
+    src/superclaude/cli/review/decide/eval/freeze.py:568:        stub = root / sub / "__init__.py"
+    src/superclaude/cli/review/decide/eval/runner.py:185:            and path.name != "__init__.py"
+    src/superclaude/cli/review/grader_eval_cmd.py:176:    "src/superclaude/cli/review/grader_eval/__init__.py",
+    src/superclaude/cli/swarm/__init__.py:135:# ``commands.py`` does not import from ``__init__.py``, so this is acyclic.
+    src/superclaude/cli/swarm/commands.py:4:``__init__.py`` placeholders one at a time as the Phase 2 / Phase 3
+    src/superclaude/cli/swarm/commands.py:6:``cli/swarm/__init__.py``;
+    src/superclaude/cli/swarm/commands.py:8:``__init__.py`` register them with ``swarm_group.add_command(...)`` so
+    src/superclaude/cli/swarm/commands.py:11:    ``__init__.py`` -> ``commands.py`` (one-way).
+    src/superclaude/cli/swarm/lenses/__init__.py:5:``cli/swarm/recipes/__init__.py`` in role -- the registry surface is the
+    src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:20:| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/config.py`, `scripts/lib
+    src/superclaude/skills/sc-release-prep-protocol/SKILL.md:32:- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.
+    src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:17:Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.to
+    src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:41:Proves: `pyproject.toml`, `src/superclaude/__init__.py` and the newest section heading of 
+    src/superclaude/tools/arch_lint.py:29:        --check-contracts src/superclaude/contracts/__init__.py \\
+    src/superclaude/tools/arch_lint.py:40:      (canonical in src/superclaude/contracts/__init__.py)
+    src/superclaude/tools/arch_lint.py:57:_CANONICAL_RELPATH = Path("src/superclaude/contracts/__init__.py")
+    tests/asks/test_failclosed_sentinels.py:189:    (pkg / "__init__.py").write_text("")
+    tests/audit/test_benchmark.py:88:            "src/__init__.py",
+    tests/audit/test_benchmark.py:252:            if any(f.endswith(p) for p in ("__init__.py", "setup.py", "conftest.py"))
+    tests/audit/test_eval_wiring_multifile.py:39:    "src/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:63:    "src/handlers/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:83:    "src/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:113:    "src/steps/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:140:    "src/__init__.py": "",
+    tests/audit/test_eval_wiring_multifile.py:148:    "src/plugins/__init__.py": """\
+    tests/audit/test_monotonicity_halt_F_5_5_5.py:46:# composes sys.path for tests/audit/ (the package has __init__.py
+    tests/audit/test_wiring_analyzer.py:215:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_analyzer.py:245:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_analyzer.py:269:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_analyzer.py:287:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_gate.py:68:        assert "__init__.py" in config.exclude_patterns
+    tests/audit/test_wiring_gate.py:344:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_gate.py:355:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:34:            __init__.py
+    tests/audit/test_wiring_integration.py:41:    (pkg / "__init__.py").write_text("")
+    tests/audit/test_wiring_integration.py:85:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:107:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:130:            exclude_patterns=["__init__.py"],
+    tests/audit/test_wiring_integration.py:149:        (pkg / "__init__.py").write_text("")
+    tests/audit/test_wiring_integration.py:181:            exclude_patterns=["__init__.py"],
+    tests/cli/eval/test_ban_import_rule.py:109:    (PROBE_DIR / "__init__.py").write_text("", encoding="utf-8")
+    tests/cli/eval/test_ban_import_rule.py:151:    (PROBE_DIR / "__init__.py").write_text("", encoding="utf-8")
+    tests/cli/eval/test_doctor.py:138:    (pty / "__init__.py").write_text("")
+    tests/cli/reflect/test_cli_smoke.py:232:    (shadow / "__init__.py").write_text("raise SystemExit(7)\n", encoding="utf-8")
+    tests/cli/reflect/test_no_nesting_guard.py:29:_REFLECT_PY = sorted(p for p in _REFLECT_PKG.glob("*.py") if p.name != "__init__.py")
+    tests/cli/test_coordinator_standing_branch.py:299:    "superclaude/__init__.py": "",
+    tests/cli/test_coordinator_standing_branch.py:300:    "superclaude/cli/__init__.py": "",
+    tests/cli/test_coordinator_standing_branch.py:303:    "superclaude/cli/engine/__init__.py": "",
+    tests/cli/test_install_retired_files.py:383:SKILL_FILES = {"SKILL.md": b"skill\n", "refs/a.md": b"ref a\n", "__init__.py": b""}
+    tests/cli/test_install_retired_files.py:650:        if path.name not in {"README.md", "__init__.py"}:
+    tests/complexity_facts/test_complexity_facts.py:40:        ("src/superclaude/__init__.py", "superclaude"),
+    tests/contracts/test_arch_lint.py:173:        canonical_file=Path("src/superclaude/contracts/__init__.py"),
+    tests/docs/test_release_procedure.py:30:    "git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md"
+    tests/engine/test_import_boundaries.py:57:    return base.with_suffix(".py").is_file() or (base / "__init__.py").is_file()
+    tests/engine/test_worker.py:378:    (where.root / "superclaude" / "__init__.py").write_text(code)
+    tests/engine/test_worker.py:398:    (shadow / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
+    tests/engine/test_worker.py:434:        (stdlib / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
+    tests/estimate/test_gh_calls.py:20:SKIP = {"__init__.py", "conftest.py"}
+    tests/issue_watch/test_module_boundaries.py:280:    (tmp_path / "sub" / "__init__.py").write_text("", encoding="utf-8")
+    tests/issue_watch/test_module_boundaries.py:460:    bad = [PurePath("select.py"), PurePath("select/__init__.py")]
+    tests/issue_watch/test_no_shell.py:174:            "sub/__init__.py": "",
+    tests/recommend/conftest.py:3:Mirrors the ``tests/roadmap/`` CLI-submodule precedent (own ``__init__.py`` +
+    tests/release_prep/conftest.py:215:    put("src/superclaude/__init__.py", '__version__ = "6.1.0"\n')
+    tests/release_prep/test_check.py:9:    "src/superclaude/__init__.py": '__version__ = "6.2.0"\n',
+    tests/release_prep/test_check.py:31:    "src/superclaude/__init__.py",
+    tests/release_prep/test_check.py:809:        ("src/superclaude/__init__.py", "# no version here\n"),
+    tests/release_prep/test_docs_sync.py:25:    "protect: pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,"
+    tests/review/decide/eval/test_freeze.py:119:    put(pkg / "__init__.py", '__version__ = "9.9.9"\n')
+    tests/review/decide/eval/test_freeze.py:259:    assert (f / "superclaude/__init__.py").read_text() != (
+    tests/review/decide/eval/test_freeze.py:260:        REAL / "__init__.py"
+    tests/review/grader_eval/freeze.json:21:    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6ec6d3d58e8800df38fd50a6b7ee
+    tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json:21:    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6
+    tests/review/test_review_handoff_layers.py:98:        ("decide/__init__.py", "from superclaude.cli.review import handoff"),
+    tests/skills/iteration_plan/test_shared_code_import.py:29:    (other / "lib" / "__init__.py").write_text(
+    tests/skills/release_testing_fakes.py:421:        "src/superclaude/__init__.py": f'__version__ = "{version}"\n',
+    tests/skills/test_release_prep_protocol.py:14:    "src/superclaude/__init__.py",
+    tests/skills/test_release_prep_protocol.py:104:        "src/superclaude/__init__.py",
+    tests/skills/test_release_prep_recovery.py:357:    paths = "pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/
+    tests/skills/test_release_testing_e2e_install.py:71:        "src/superclaude/skills/__init__.py",
+    tests/skills/test_release_testing_protocol.py:64:ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
+    tests/swarm/test_bundled_lenses.py:18:    5. The aggregator (``cli/swarm/lenses/__init__.py``) wires each
+    tests/swarm/test_bundled_lenses.py:26:to ``recipes/__init__.py``) breaks here in lockstep with the lens
+    tests/swarm/test_concurrency_python_only.py:137:    "transports/__init__.py",
+    tests/swarm/test_contract_surface.py:92:    ("__init__.py", "CLI"),
+    tests/swarm/test_module_shape.py:5:in ``src/superclaude/cli/swarm/__init__.py``.
+    tests/swarm/test_module_shape.py:9:    __init__.py, commands.py, config.py, models.py, logging_.py, tmux.py,
+    tests/swarm/test_module_shape.py:42:    "__init__.py",
+    tests/swarm/test_module_shape.py:76:        "-- restore it or update the role table + cli/swarm/__init__.py docstring."
+    tests/swarm/test_module_shape.py:94:    init = target / "__init__.py"
+    tests/swarm/test_module_shape.py:97:        "-- subpackage requires __init__.py to be a Python package."
+    tests/swarm/test_module_shape.py:110:        f"{undocumented}. Document them in cli/swarm/__init__.py + "
+    tests/swarm/test_module_shape.py:121:        if p.is_dir() and p.name != "__pycache__" and (p / "__init__.py").exists()
+    tests/swarm/test_module_shape.py:126:        "Document it in cli/swarm/__init__.py + SWARM_ONLY_PACKAGES."
+    tests/swarm/test_no_claude_isms.py:44:    ("__init__.py", "CLI"),
+    tests/swarm/test_no_external_frameworks.py:185:    ``swarm/__init__.py``.  Replace each triple-quoted span with
+    tests/swarm/test_normalizer_strategy.py:301:    dict in ``recipes/__init__.py`` for the bundled lenses; this test
+    tests/swarm/test_recipe_custom_py.py:4:surface that T04.09 lands on top of the T04.02 ``__init__.py`` re-export
+    tests/swarm/test_recipe_custom_py.py:322:    (decoy_dir / "__init__.py").write_text("", encoding="utf-8")
+    tests/swarm/test_recipe_registry.py:115:    # __init__.py docstring).
+    tests/swarm/test_t2_env_contract.py:372:    (broken / "__init__.py").write_text('raise ImportError("stand-in: no package")\n')
+    tests/swarm/test_transport_protocol.py:5:``src/superclaude/cli/swarm/transports/__init__.py`` is the strategy
+    tests/swarm/test_validate_all_lenses.py:17:(see ``cli/swarm/lenses/__init__.py``); T02.23 replaces those with
+    tests/swarm/test_validate_all_lenses.py:586:    (``cli/swarm/lenses/__init__.py``); T02.23 replaces the placeholders
+    tests/sweep/test_classify.py:3132:    contracts = _class_names(root / "src/superclaude/contracts/__init__.py")
+    tests/sweep/test_cli_registration.py:8:because ``superclaude/cli/__init__.py`` imports ``main`` and ``main`` reads ``sweep_group`` at
+    tests/troubleshoot/backtest/schemas/__init__.py:7:filesystem-relative path tricks (mirrors ``src/superclaude/cli/eval/schemas/__init__.py``).
+    tests/unit/test_cli_install.py:63:README.md __init__.py audit-analyzer.md audit-comparator.md audit-consolidator.md
+    tests/unit/test_cli_install.py:103:README.md __init__.py adversarial.md agent.md analyze.md auggie-review.md
+    tests/unit/test_cli_install.py:114:CODEGRAPH.md HOW-WE-WORK.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md __init__.py
+    tests/unit/test_cli_install.py:119:__init__.py deep_research_workflows.md release-spec-template.md tdd_template.md
+    tests/unit/test_cli_install.py:124:README.md __init__.py auggie-projects.txt.example hooks.json
+    tests/unit/test_cli_install.py:156:README.md __init__.py clean_command_names.py ic session-init.sh
+    tests/unit/test_cli_install.py:161:__init__.py ccsession-tag/MODEL-TIERS.md ccsession-tag/README.md
+    tests/unit/test_cli_install.py:167:confidence-check/__init__.py confidence-check/confidence.ts
+    tests/unit/test_cli_install.py:169:sc-adversarial-protocol/__init__.py sc-adversarial-protocol/refs/agent-specs.md
     tests/unit/test_cli_install.py:183:sc-cleanup-audit-protocol/SKILL.md sc-cleanup-audit-protocol/__init__.py
+    tests/unit/test_cli_install.py:194:sc-cli-eval-protocol/SKILL.md sc-cli-eval-protocol/__init__.py
+    tests/unit/test_cli_install.py:240:sc-reflect-protocol/__init__.py sc-reflect-protocol/refs/cost-profile.yaml
     tests/unit/test_cli_install.py:252:sc-release-split-protocol/__init__.py
+    tests/unit/test_cli_install.py:260:sc-task-protocol/__init__.py sc-troubleshoot-protocol/SKILL.md
+    tests/unit/test_cli_install.py:279:sc-validate-tests-protocol/SKILL.md sc-validate-tests-protocol/__init__.py
+    tests/unit/test_cli_install.py:360:    located = Path(dist.locate_file("superclaude/__init__.py")).resolve()
+    tests/unit/test_cli_install.py:361:    assert located == PKG / "__init__.py", (located, PKG)
+    tests/unit/test_cli_install.py:742:        assert (PKG / "__init__.py").is_file()
 
 ## git grep -n -F 'finding-profile.md' -- . ':!.dev' ':!.claude-audit'
 
     tests/unit/test_cli_install.py:192:sc-cleanup-audit-protocol/templates/finding-profile.md
-
-All three hits are entries of the installed-file list and are removed in this task.
-
-## Field lists of finding-profile.md
-
-The 8 Pass 2 fields are in `rules/pass2-structural-audit.md` and `agents/audit-analyzer.md`. The 7 Pass 3 fields are in `rules/pass3-cross-cutting.md` and `agents/audit-comparator.md`.

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=artifacts/t4-reference-search.md:5 anchor="holds the output of" chk=y,n,n,n family=reference-search-output fix=paste the full output first=A1 origin=new: only hand-picked lines were saved.
F1.2 sev=blocking trigger=B4 ac=scope at=artifacts/outcomes-part1.md:13 anchor="naming the changed file and test" chk=n,n,n,y family=outcome-line-test-name fix=name the test first=A1 origin=new: the C-1327 line named no test.
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
