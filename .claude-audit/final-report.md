# Repository Audit: Final Report

**Repository**: IronClaude (branch `ironbelly/cleanupaudit-fable`)
**Date**: 2026-12-25
**Passes Completed**: 1, 2, 3 (command `/sc:cleanup-audit . --pass all`)
**Audit Duration**: all three passes ran on 2026-12-25. No input records the elapsed time.

---

## In plain words

Background: An automated, read-only audit read the 3,448 files of this repository that are in its scope and asked of each one whether it is unused, out of date, a copy of another file, or in the wrong place. All agents ran on Claude Fable 5.2. This report merges the three passes into one ordered list of recommendations. No repository file was changed, moved or deleted.

What each answer does:
- "Agreed" on an item: it becomes a candidate for a later, separate cleanup change. Nothing is removed by this report.
- "Keep" or "wrong" on an item: the file stays and the reason is recorded.
- No answer: nothing happens.

Risks: The findings come from AI agents that could read and search files but could not run anything. No test or build was run. Removing a file from these lists without running the test suite first could break installation, tests, or something loaded while the program runs. The 9 delete candidates were each re-checked by a second agent, which is a second text search, not proof.

---

## Executive Summary

- **Total files in repo**: 60,867 tracked in git.
- **Total files audited**: 3,448, which is every file in scope (100% of the scope, 5.7% of all tracked files). The other 57,419 files are in hidden folders and planning-tool folders that the command leaves out by design.
- **Actions identified**: DELETE 9, CONSOLIDATE 37 files (13 findings), MOVE 6 (1 from Pass 2, 5 from Pass 3), FLAG 301 files per file, plus the cross-file findings of Pass 3 (about 135 look-at findings).
- **Broken references**: 126 in Pass 2 after removing repeats, and 30 in Pass 3, of which 23 are new.
- **Files verified KEEP**: 2,984 in Pass 1 and 153 more in Pass 2, so 3,137 of the 3,448. Some Pass 3 cross-file findings land on files that are kept.
- **Estimated cleanup effort**: not estimated. No pass report gives effort figures, and this report does not invent them.

| Pass | What it did | Result | Spot-check |
|---|---|---|---|
| Pass 1, quick scan | 69 agents read every file in scope, 50 files each | 3 DELETE, 461 REVIEW, 2,984 KEEP | 345 checked, 341 confirmed, 4 discrepancies, PASS |
| Pass 2, detailed review | 19 agents profiled the 461 flagged files | 6 DELETE, 1 MOVE, 301 FLAG, 153 KEEP | 47 of 47 confirmed, PASS |
| Pass 3, file-to-file comparison | 14 agents compared files in 14 subject groups | 37 files to consolidate, 5 to move, about 135 look-at findings, 30 broken references | 56 checked, 52 confirmed, 4 incomplete reference lists, PASS |

The most important results, in the orchestrator's order (full text in `.dev/audits/fable-cleanup-audit/AUDIT-ALL.md`, section "The findings that matter most"):

1. A rule file holds the wrong text: `src/superclaude/rules/core/anti_sycophancy.md` is a byte copy of another rule.
2. The plugin build cannot run, and the plugin copy `plugins/superclaude/` is out of date and partly broken.
3. `package.json` describes an npm package that cannot install, and `SECURITY.md` belongs to the upstream project.
4. Two shipped commands point at a path that exists only inside this repository.
5. About 40 code modules have no caller in the product, and three whole folders of content are kept as stale extra copies.

Severity words used below. **High**: something is broken now, or points at a thing that does not exist. **Medium**: code or structure that nothing uses, or the same thing kept twice. **Low**: out-of-date or misplaced content that misleads a reader but breaks nothing.

---

## Action Items by Priority

Items are numbered once across the three groups. Before acting on any MOVE or CONSOLIDATE item, run the reference search again: the Pass 3 spot-check found 4 reference lists incomplete.

### Immediate (safe, no dependencies)

The 9 delete candidates. Each has no reference found by two independent text searches. What settles each one: run `uv run pytest` once without the file.

1. [ ] DELETE `scripts/githubhttps.sh`. A one-off personal setup script that rewrites the global git settings when run. Evidence: pattern `githubhttps` gives 0 hits (Pass 1, confirmed again in Pass 3).
2. [ ] DELETE `docs/Templates/__init__.py`. An empty code file, the only file in its folder. Evidence: 0 matches for `docs/Templates` in code, tests, scripts and package settings (Pass 1).
3. [ ] DELETE `src/superclaude/__version__.py`. It holds the old version 0.4.0 and nothing imports it. The real version is at `src/superclaude/__init__.py:8` (Pass 1).
4. [ ] DELETE `return-contract.yaml`. Leftover output at the repository root of a command removed in 6.0.0 (`docs/releases/v6.0.0.md:118`). Evidence: its keys have no producer and no reader in `src/`, `tests/`, `scripts/`, `plugins/` (Pass 2 and Pass 3).
5. [ ] DELETE `scripts/cleanup.sh`. Replaced by `make clean` (`Makefile:73-78`). Its line 99 calls `scripts/validate_pypi_ready.py`, which does not exist, and lines 66-70 delete backup files anywhere in the tree with no prompt (Pass 2).
6. [ ] DELETE `superclaude` (the file at the repository root). A two-line wrapper with 0 references. The installed command at `pyproject.toml:66` replaces it (Pass 2).
7. [ ] DELETE `tests/audit/fixtures/broken_registry.py`. A test sample that no test loads. Importing it would raise an error at line 11 (Pass 2).
8. [ ] DELETE `tests/audit/fixtures/consumer.py`. A test sample that no test loads. Remove it together with `tests/audit/fixtures/unwired_callable.py`, which it imports (Pass 2).
9. [ ] DELETE `tests/run_ledger/fixtures/run_create_stdout.json`. A raw capture no test loads. The same content is inside `tests/run_ledger/fixtures/posttooluse_run_create.json:13`, which the tests do use (Pass 2).

The move recommendations with a clear target. What settles each one: a fresh search for the old path, then one test run.

10. [ ] MOVE `tests/cli/eval/test_panel_slots.py` to `tests/cli/review/`. It tests `superclaude.cli.review.panel`, not the eval package. The target folder does not exist yet. Reference to update: `tests/ci_support/timings.json:644`.
11. [ ] MOVE `src/superclaude/scripts/session-init.sh` to `src/superclaude/hooks/scripts/`. It is the only hook script outside that folder, which costs three special cases (`src/superclaude/cli/install_hooks.py:104`, `:600`, `Makefile:160-161`). The full reference list is in `.claude-audit/pass3-summary.md`, finding M-1.
12. [ ] MOVE `docs/dev/lens-contribution-policy.md` to `docs/swarm/lens-contribution-policy.md`, replacing the 26-line file there that only points back to it. There are 5 references to update. Not checked: whether a test asserts the path printed from `src/superclaude/cli/swarm/lenses/__init__.py:89`.
13. [ ] MOVE (optional, low priority) `tests/unit/test_cli_install.py`, `tests/unit/test_cli_doctor.py` and `tests/unit/test_install_ccsession.py` to `tests/cli/`, where the other 10 installer tests are. The checker found more references than the report listed, among them `tests/skills/test_review_severity_rule.py:536`, `tests/ci_support/timings.json` and `src/superclaude/cli/install_skills.py:20`.

### Requires Decision (needs human judgment)

Most flagged files belong to a set that one owner decision clears. In Pass 2, 141 of the 301 flagged files sit in five such sets.

14. [ ] **Retire or regenerate the plugin copy `plugins/superclaude/` (149 files). High.** Evidence: 100 files are identical to their source in `src/superclaude/`, 48 differ and 1 has no source. The build cannot run because `scripts/build_superclaude_plugin.py:18` reads `plugins/superclaude/manifest/`, which does not exist. `pyproject.toml:82` ships the tree in every built package although no code reads it. What settles it: whether anyone installs this project as a Claude Code plugin. This one answer also decides `VERSION`, the 32 plugin files to consolidate, `plugins/superclaude/hooks/hooks.json` and the two Makefile targets `build-plugin` and `sync-plugin-repo`.
15. [ ] **`package.json`. High.** It is at version 4.1.7 and names `bin/install.js` and `bin/update.js`, and there is no `bin/` folder. Its repository link points at the upstream project. What settles it: the owner states a reason to keep an npm wrapper, or it is deleted. Two release reports already record this as an open owner decision.
16. [ ] **`SECURITY.md`. High.** It is the upstream project's policy and sends security reports to the upstream maintainer, not to this fork. It lists 4.1.x as the supported version and has dead links. What settles it: the owner names the security contact for this fork.
17. [ ] **Retire the root folders `agents/`, `commands/` and `skills/` (43 files). Medium.** They are a stale third copy. The only code that reads any of it is a fallback at `src/superclaude/cli/install_skill.py:91-95`. Three agents there are ones the installer removes from users' machines (`src/superclaude/cli/install_retired_data.py:32,33,36`). What settles it: whether the repository root is still a supported Claude Code plugin (`.claude-plugin/plugin.json`, version 4.3.0). Retiring them needs test edits in the same change, listed in `.claude-audit/pass3-summary.md`, finding F-18.
18. [ ] **The code package `src/superclaude/cli/audit/` (40 of its 43 files flagged). Medium.** It is imported only by its own tests. `src/superclaude/cli/audit/reachability.py` has no importer and no test at all. What settles it: a planned `superclaude audit` command, or a statement that the package is retired with `tests/audit/`.
19. [ ] **The code package `src/superclaude/cli/pipeline/` (13 modules flagged) with `tests/pipeline/` (33 test files). Medium.** The product uses only `src/superclaude/cli/pipeline/process.py` and `src/superclaude/cli/pipeline/frontmatter.py`, yet `src/superclaude/cli/pipeline/__init__.py:23-89` loads everything on every import. What settles it: the owner's statement on whether the removed roadmap and sprint runners will return. For `src/superclaude/cli/pipeline/validation_text.py` and `src/superclaude/cli/vocabulary.py`, one `git log --follow` look settles it.
20. [ ] **Two shipped folders that nothing installs: `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files). Medium.** No installer copies them and no code reads them. Both are held in place by `tests/unit/test_cli_install.py:128-142`. What settles it: per folder, delete it with its plugin copy and test entries, or add an installer.
21. [ ] **The template folder `src/superclaude/templates/modularization-template-review/` (28 files). Medium.** It calls itself "set aside here for review" yet is installed for every user (`src/superclaude/cli/install_templates.py:61`). Its named consumers do not exist. What settles it: one owner decision for the whole folder.
22. [ ] **A retention rule for old release test records under `docs/testing/`. Medium.** The live release test depends on the oldest folder: 38 `reuse:` lines in `docs/testing/release/` point at guides in `docs/testing/v5.0.0/`. Two guide generations have no reader. What settles it: the owner's answer on whether "stay as history" means "in the working tree for good".
23. [ ] **The notes in `docs/memory/reflect/` (39 tracked files; 21 flagged). Low.** Every finished worktree leaves a note that nothing reads again. No worktree with any of the flagged names exists on this machine. What settles it: a rule for removing a note once its worktree is gone, and `orca worktree list` on every machine in use before any pruning.
24. [ ] **CONSOLIDATE 32 plugin files into their source files.** These are 12 agents, 13 commands, 5 hook scripts and 2 files of `plugins/superclaude/skills/confidence-check/`. The source file of the same path wins in every case. This item disappears if item 14 retires the plugin copy.
25. [ ] **CONSOLIDATE 5 more files.** `docs/reference/common-issues.md` into `docs/reference/troubleshooting.md`; `docs/developer-guide/documentation-index.md` into `docs/developer-guide/README.md`; `src/superclaude/examples/release-spec-template.md` into `src/superclaude/templates/documents/release-spec-template.md`; `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` into the copy under `src/superclaude/skills/sc-workflow-protocol/refs/`; `src/superclaude/agents/deep-research.md` into `src/superclaude/agents/deep-research-agent.md`. The two deep-research agents disagree on their fallback codes, so someone must choose one set.
26. [ ] **Stale descriptions of the project at the top level. Low.** `PROJECT_INDEX.json` and `PROJECT_INDEX.md` describe version 4.3.5 and their generator is gone. `POST-REFLECT-TASK.md` is a finished task file with a stale status. What settles it: the owner decision already requested at `docs/testing/v6.4.0/post-release-report.md:124`.
27. [ ] **Test data that no test loads (about 26 files in 7 families). Low.** Examples: `tests/pr_submit/fixtures/review-*.json` and `tests/sweep/fixtures/captured-*.json`. What settles it: per family, connect the file to a test or delete it, then run that test folder.
28. [ ] **Tests for one-time research code under `.dev/` (6 files in `tests/skills/`). Low.** What settles it: whether the research of issues 1104 and 1731 is finished.
29. [ ] **The command pair `src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/commands/spec-panel.md`. Low.** The first is a 90 to 95 percent clone of the second (estimated by reading). What settles it: whether the stop-rule experiment has ended.

### Requires Code Changes (FLAG items)

These need a developer. None needs an owner decision first unless the line says so.

30. [ ] **Restore the real text of `src/superclaude/rules/core/anti_sycophancy.md`. High.** It is a byte-for-byte copy of `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` (same sha256 `5dda8215...`, verified directly by the orchestrator). `src/superclaude/rules/core/ib_agent_core.md:291` promises anti-flattery rules from it. What settles it: `git log --follow` on the file, then restore from history.
31. [ ] **Fix the repository-only path in two shipped commands. High.** `src/superclaude/commands/spec-panel.md:220` and `src/superclaude/commands/spec-panel-stoprule.md:229` tell the agent to read `src/superclaude/examples/release-spec-template.md`, which does not exist once the command is installed elsewhere. The plugin copies carry the same lines. Fix: name `~/.claude/templates/documents/release-spec-template.md` first.
32. [ ] **Fix or retire the plugin build. High.** `scripts/build_superclaude_plugin.py:18` stops at line 22 on the missing folder. `VERSION` (value `3.7`, while `pyproject.toml:7` says `6.5.0`) is read only by that script. Depends on item 14.
33. [ ] **Remove the reference to a skill that is not in the source. Medium.** `src/superclaude/agents/rf-qa.md:83` and `src/superclaude/agents/rf-qa-qualitative.md:84` point at a `task-builder` skill. `src/superclaude/skills/task-builder` does not exist. The reference works only on a machine that still has that skill folder from another source.
34. [ ] **Fix the unsafe file writers, then share one helper. Medium.** A "write a file safely" helper exists in about 29 copies across `src/superclaude/cli/`. Five do not flush to disk before renaming: `src/superclaude/cli/review/manifest.py:156`, `src/superclaude/cli/review/decide/eval/cases.py:800`, `src/superclaude/cli/review/decide/eval/calls.py:287`, `src/superclaude/cli/review/decide/eval/score.py:147` and `src/superclaude/cli/review/decide/eval/report.py:467`. What settles it: one shared helper beside `src/superclaude/cli/engine/state.py:65-79`, with its own test.
35. [ ] **Fix two behaviour gaps in copied code. Medium.** `src/superclaude/cli/estimate/collect.py:108` runs the bare program name `orca` against the project's own rule. `src/superclaude/cli/coord_standing/owned.py:128-130` stops listing workers after the first 100 rows. What settles the second: one live `orchestration worker-list --limit 100 --json` reply.
36. [ ] **Merge the repeated installer code. Medium.** The copy loop is written four times (`src/superclaude/cli/install_agents.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/install_core.py`, `src/superclaude/cli/install_templates.py`). Timestamp, hash and git-runner helpers are repeated in the same way.
37. [ ] **Resolve the `audit.log` conflict. Medium.** The post-release skill treats `audit.log` as a required record, but `.gitignore:86` ignores `*.log`, so three release folders have it and three do not.
38. [ ] **Correct stale top-level text. Low.** `KNOWLEDGE.md` (sections from line 156) and `README.md:124` point at files removed in 6.0.0. `CLAUDE.md:109` says ruff is included in the dev install, and it is not. Remove the `translate` target at `Makefile:104-121`, which uses one person's home folder.
39. [ ] **Repair the broken references.** There are 126 in Pass 2 and 23 new ones in Pass 3. The full lists are in `.claude-audit/pass2-summary.md` and `.claude-audit/pass3-summary.md`, each under "Broken References".
40. [ ] **Decide the rest of the 301 per-file findings.** The full per-file list, with severity and evidence for each file, is in `.dev/audits/fable-cleanup-audit/AUDIT-ALL.md` under "The full list of findings, by area".

---

## Cross-Cutting Findings

### Finding 1: The same content lives in up to three trees

- **Scope**: 149 plugin files, 43 root files, about 60 test files, three `pyproject.toml` lines, two Makefile targets, two installer fallbacks.
- **Description**: `src/superclaude/` is the source. `plugins/superclaude/` is a hand-kept second copy. The root folders `agents/`, `commands/` and `skills/` are an older third copy. Neither extra copy has a working loader. Tests are what keep them in place.
- **Impact**: the copies have drifted in behaviour. The 5 differing plugin hook scripts lack bug fixes the source has.
- **Recommendation**: two owner decisions (items 14 and 17) settle most of it at once.

### Finding 2: Code that only tests use

- **Scope**: about 40 modules in `src/superclaude/cli/audit/`, 13 in `src/superclaude/cli/pipeline/`, and single modules such as `src/superclaude/cli/prompt_policy.py`.
- **Description**: whole modules have tests but no caller in shipped code.
- **Impact**: the test suite and every import pay for code the product never runs.
- **Recommendation**: one decision per package (items 18 and 19).

### Finding 3: Files held in place only by a test's file list

- **Scope**: every template under `src/superclaude/templates/`, the content of `src/superclaude/modes/` and `src/superclaude/mcp/`, and the plugin copies.
- **Description**: otherwise unused files are named in `tests/unit/test_cli_install.py`, in `docs/testing/release/plugin-drift.md`, or in `tests/ci_support/timings.json`.
- **Impact**: removing such a file breaks a test although nothing uses the file.
- **Recommendation**: every removal names the test edit that goes with it.

### Finding 4: Small helpers copied instead of shared

- **Scope**: the safe file writer (about 29 copies in `src/superclaude/cli/`), a folder-sync helper (5), the installer copy loop (4), timestamp and hash helpers, a 250-line hook scanner (2), and test fixtures and loaders.
- **Description**: the same few lines are written again per package, although shared homes exist.
- **Impact**: the copies differ in behaviour (items 34 and 35).
- **Recommendation**: fix the behaviour gaps first, then merge family by family. Several copies are deliberate and pinned by tests, so check those tests first.

### Finding 5: Text that describes removed features, and stale counts

- **Scope**: the `task-builder` skill, the `roadmap`, `sprint`, `prd` and `cli-portify` code, the `/sc:code-to-spec` command, and seven different version values in the tree (6.5.0, 0.4.0, 3.7, 4.1.7, 4.3.0, 4.3.5, 4.1.5).
- **Description**: documents, templates, tests and agents still point at things removed in 6.0.0 or 6.1.0, and count lines say 42 or 44 where the tree has 46 commands and 58 agents.
- **Recommendation**: one sweep over the broken reference lists, and one source for the version number.

### Finding 6: Tests in scope depend on the excluded `.dev/` folder

- **Scope**: `tests/cli/eval/test_panel_slots.py`, six `tests/skills/test_issue_*` files, `tests/review/test_reflect_cluster_pairs.py:21`.
- **Impact**: cleaning or archiving `.dev/` can break tests.

### Finding 7: One machine's paths in shared files

- **Scope**: `Makefile:110`, `scripts/run_swarm_real_e2e.sh:20`, `src/superclaude/hooks/auggie-projects.txt.example`, `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml:31`, `tests/pipeline/test_release_gate_validation.py:130`.
- **Impact**: the script stops on other hosts, the test is always skipped, and one file is installed for every user.

---

## Discovered Issues Registry

Defects found on the way that are not cleanup. Each one is real today whatever is decided about the cleanup lists.

1. **A rule file with the wrong content.** `src/superclaude/rules/core/anti_sycophancy.md` holds the text of another rule, so every agent told to read it gets the other rule twice. Affects: every install. Severity: high.
2. **The plugin build is broken.** `scripts/build_superclaude_plugin.py:18` needs a folder that does not exist, so the Makefile target `build-plugin` fails. Affects: the plugin route only. Severity: high.
3. **The plugin copy's hooks are behind and misdirected.** `plugins/superclaude/hooks/hooks.json` points every command at `~/.claude/hooks/`, which a plugin-only install does not have, and the 5 differing hook scripts lack fixes the source has. Four plugin commands start skills the plugin does not ship. Affects: a plugin-only install. Severity: high.
4. **`package.json` cannot install.** It runs files in a `bin/` folder that does not exist. Affects: anyone who tries npm. Severity: high.
5. **`SECURITY.md` routes vulnerability reports outside this fork.** Affects: anyone reporting a security problem. Severity: high.
6. **Installed commands read a repository-only path.** `src/superclaude/commands/spec-panel.md:220` and `src/superclaude/commands/spec-panel-stoprule.md:229`. This breaks the project rule against `src/superclaude/` paths in installed files. Affects: every project other than this one. Severity: high.
7. **Unsafe file writers.** Five writers skip the flush to disk before the rename (item 34). `src/superclaude/cli/review/decide/eval/cases.py:802` and `src/superclaude/cli/issue_watch/dispatch.py:190-200` use a fixed temporary name. `src/superclaude/pr_submit/contract_setup/writer.py:184-190` leaves its temporary file behind if the rename fails. Affects: records written during a crash or by two runs at once. Severity: medium.
8. **`superclaude eval run` can report PASS without running anything.** `src/superclaude/cli/eval/commands.py:1392-1411` returns a do-nothing executor, and the code warns about this at lines 1891-1895. Affects: anyone who trusts that result. Severity: medium.
9. **A wrong program name for Orca.** `src/superclaude/cli/estimate/collect.py:108`. Severity: medium.
10. **A worker list cut at 100 rows.** `src/superclaude/cli/coord_standing/owned.py:128-130`. Severity: medium.
11. **A git call that skips the read-only guard and the timeout.** `src/superclaude/cli/review/decide/invoke/shadow.py:53`. Severity: medium.
12. **Two agents point at a skill that is not in the source.** `src/superclaude/agents/rf-qa.md:83`, `src/superclaude/agents/rf-qa-qualitative.md:84`. Severity: medium.
13. **A reproduced crash is still live.** `repro/boundary_fork_repro.py` reproduces a bug at `src/superclaude/cli/pipeline/process.py:213`. Severity: medium.
14. **A required record file is ignored by git.** `audit.log` against `.gitignore:86`. Severity: medium.
15. **One machine's project list is installed for every user.** `src/superclaude/hooks/auggie-projects.txt.example`. Severity: low.
16. **A test that is always skipped.** `tests/pipeline/test_release_gate_validation.py:123-139` depends on a path on another machine. Severity: low.
17. **A subcommand list names two modules that do not exist.** `src/superclaude/cli/review/__init__.py:24-25`. The loader skips them silently. Severity: low.
18. **`NOTICE:21` says a licence file is kept at `src/superclaude/cli/eval/pty/LICENSE`, and it is absent.** Severity: low.
19. **The audit tool numbers its batches wrongly.** `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh` produced 36 uneven batches of 47 to 270 files instead of batches of 50. The orchestrator re-split its file list into 69 batches of 50 by hand. This is worth its own bug report. Severity: medium.
20. **Small faults in the audit's own records.** The summary line of `.claude-audit/pass2/batch-17.md` miscounts by one (the index is right). One batch report said `docs/memory/reflect/` holds 45 files; the orchestrator counted 39 tracked files. Severity: low.

---

## Duplication Matrix (from Pass 3)

"Computed" means measured from the tables under `.claude-audit/pass3/inputs/`. "Estimated" means a reader's estimate. The audit measured 95 sets of byte-identical files across the whole scope. The complete matrix is in `.claude-audit/pass3-summary.md`, section "Duplication Matrix (merged)".

| File A | File B | Overlap % | Key Differences | Recommendation |
|--------|--------|-----------|-----------------|----------------|
| `src/superclaude/rules/core/anti_sycophancy.md` | `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` | 100 (computed) | None. The first file has the wrong content. | Restore the real text. Do not merge. |
| 10 persona agents in `plugins/superclaude/agents/` | same names in `src/superclaude/agents/` | 99 to 100 (computed) | Plugin lacks one line each | Replace with the source |
| `plugins/superclaude/agents/deep-research-agent.md` | `src/superclaude/agents/deep-research-agent.md` | 87 (computed) | Plugin has no tool list | Replace with the source |
| 11 commands in `plugins/superclaude/commands/` | same names in `src/superclaude/commands/` | 78 to 97 (computed) | Plugin lacks the unattended mode | Replace with the source |
| `plugins/superclaude/commands/troubleshoot.md` | `src/superclaude/commands/troubleshoot.md` | 25 (computed) | Plugin is the old single-pass command | Replace with the source |
| 5 freshness hook scripts in `plugins/superclaude/hooks/scripts/` | same names in `src/superclaude/hooks/scripts/` | 40 to 87 (computed) | Plugin lacks bug fixes | Replace with the source |
| `plugins/superclaude/hooks/hooks.json` | `src/superclaude/hooks/hooks.json` | 75 (computed) | Plugin lacks 10 registrations | Regenerate or drop with the tree |
| `skills/confidence-check/confidence.ts` | `plugins/superclaude/skills/confidence-check/confidence.ts` | 100 (computed) | Both are 93% of the source copy | Retire both stale copies |
| `src/superclaude/examples/release-spec-template.md` | `src/superclaude/templates/documents/release-spec-template.md` | 99 (computed) | One placeholder line | Keep the installed copy |
| `src/superclaude/examples/tdd_template.md` | `src/superclaude/templates/documents/tdd_template.md` | 97 (computed) | Neither is a subset | Merge needs a real diff |
| `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` | `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | 100 (computed) | None | Keep the skill copy, or pin equality with a test |
| `src/superclaude/agents/deep-research.md` | `src/superclaude/agents/deep-research-agent.md` | about 33 (estimated) | Different fallback codes | Merge into the second |
| `docs/reference/common-issues.md` | `docs/reference/troubleshooting.md` | about 60 (estimated) | Two unique sections | Merge into the second |
| `docs/developer-guide/documentation-index.md` | `docs/developer-guide/README.md` | about 55 (estimated) | Two unique sections | Keep the README |
| `src/superclaude/commands/spec-panel-stoprule.md` | `src/superclaude/commands/spec-panel.md` | 90 to 95 (estimated) | One section added, one missing | Owner decision (item 29) |
| `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` | `src/superclaude/hooks/scripts/block-bare-python.sh` | about 75 (estimated) | About 13 changed lines | Add an equality test or one source |
| Guides under `docs/testing/master-51f0c9a1/` | Guides under `docs/testing/v6.4.0/` | 87 (summed from computed tables) | Version details | Retention rule (item 22) |

---

## Audit Methodology

### Passes Executed

- **Pass 1 (Surface Scan)**: 3,448 files, 69 batches, audit-scanner agents.
- **Pass 2 (Structural Audit)**: 461 files, 19 batches, audit-analyzer agents. Each file got an 8-point profile, and 44 files got a ninth "Wiring path" field.
- **Pass 3 (Cross-Cutting Sweep)**: 14 subject groups (about 3,323 group memberships, 251 individual profiles), audit-comparator agents. Checksum and diff tables were measured beforehand.
- **Model**: the session and every one of its 117 helper agents ran on Claude Fable 5.2. The agent files name another model tier. The helper agents were started with an explicit model override because the owner asked for Fable 5.2.
- **Changes to the command's routine**: the Pass 1 batches were re-split by hand (registry item 19). The detailed review covered the flagged files only. The helper agents cannot write files, so their reports were copied out of their session records without editing. The detailed review started while the last Pass 1 checkers were still finishing, and they passed.

### Quality Assurance

- **Spot-check rate**: 10% in Pass 1 (345 of 3,448, 5 per 50-file batch) and in Pass 2 (47 of 461). In Pass 3 the checkers drew 56 findings from the action lists.
- **Validation pass rate**: Pass 1: 341 of 345 confirmed (98.8%). Pass 2: 47 of 47 (100%). Pass 3: 52 of 56 (92.9%). Together: 440 of 448 (98.2%). No discrepancy changed a classification, and none was critical.
- **What the 8 discrepancies were**: 4 wrong details in Pass 1 evidence lines, and 4 incomplete "references to update" lists in Pass 3, completed in the Pass 3 summary.
- **Failed reports regenerated**: 0. Three early Pass 1 batches (3, 4 and 6) read only a sample of their files' opening lines, by their own admission. Their findings passed the spot-check and were not regenerated.
- **Limit**: the checkers are the same model with the same tools as the agents they checked.

### Exclusions

- **Default exclusions** (`repo-inventory.sh` floor, applied in every project): hidden paths (any segment that starts with a dot, such as `.claude/`, `.dev/`, `.github/`), BMAD directories (`_bmad/`, `_bmad-output/`, `_planning-input/`), audit output (`.claude-audit/`).
- **Find-fallback exclusions** (non-git enumeration only): the pass summaries show no sign that the fallback was used.
- **Project exclusions** (from `.claude-audit/SCOPE.md`): (none). The project has no such file.
- **Files not audited**: 57,419 of 60,867 tracked files (the exclusions above).

What was not covered or could not be verified:

- **No test, build or install was run.** Every "nothing uses this" finding is a text search result. Code loaded by a computed name could be missed.
- **The 2,984 files Pass 1 marked KEEP got no detailed profile.** Pass 3 looked at them again only where they belonged to a comparison group.
- **Pass 3 compared files by subject group, not every file against every other.** Near-duplicates in different groups can be missed. Exact duplicates were measured across the whole scope by checksum. Groups 10, 11 and 12 read fewer files per folder than their tier asks for.
- **Git history was not read**, so "when and why was this removed" could not be answered. Several look-at findings wait on exactly that.
- **Whether anyone installs this project as a Claude Code plugin is unknown.** The plugin findings depend on it.
- One run of the `deep-opus` configuration in the decide skill with its judge seat missing was not traced.

---

## Recommendations

### Process Improvements

1. File a bug report for the batch numbering defect in `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`, so the next audit does not need a hand re-split.
2. Give the audit agents a way to run tests and read git history, or add a fixed follow-up step that does. The findings that wait on a test run or a history check are the ones this audit could not close.
3. Decide once how extra copies are kept: either generate `plugins/superclaude/` from `src/superclaude/` or drop it. A hand-kept copy drifted in 48 of 148 paired files.
4. Give the templates installer an allow-list, so a folder set aside for review is not installed for every user.
5. Write a retention rule for `docs/testing/` and for `docs/memory/reflect/`, so records stop piling up without a decision.

### Suggested Workflow

1. Take the owner decisions first (items 14 to 23). They clear the largest groups and change what the other items need.
2. Fix the defects that need no decision (items 30, 31, 33, 34, 35).
3. Remove the 9 delete candidates (items 1 to 9), one change, after `uv run pytest` passes without them.
4. Do the moves and merges (items 10 to 13, 24, 25), each with a fresh reference search.
5. Run `/sc:test` to verify no regressions after each cleanup change.
6. Commit through `/sc:git` on a feature branch, with a reference to this audit.

---

## Appendix: Pass Summaries

- Pass 1 summary: `.claude-audit/pass1-summary.md`
- Pass 2 summary: `.claude-audit/pass2-summary.md`
- Pass 3 summary: `.claude-audit/pass3-summary.md`
- Spot-check tallies: `.claude-audit/validation/pass1-validation-result.md`, `.claude-audit/validation/pass2-validation-result.md`, `.claude-audit/validation/pass3-validation-result.md`
- Batch reports: `.claude-audit/pass1/` (69), `.claude-audit/pass2/` (19), `.claude-audit/pass3/` (14)
- The orchestrator's cross-pass synthesis, with the full per-file list by area: `.dev/audits/fable-cleanup-audit/AUDIT-ALL.md`

---

## Wiring Health

"Wiring" means: a function accepts an optional piece of code that a caller may pass in, or a file holds a lookup table of functions. The question is whether shipped code really passes something in and really calls it. Pass 1 tagged 44 files for this check. Pass 2 traced all 44 (source: `.claude-audit/pass2-summary.md`, section "Wiring Findings"). Pass 3 added links from groups 03, 10 and 14.

### Summary Metrics

- **Total wiring findings**: 14 (9 named in Pass 2, 5 from Pass 3).
- **By type**:
  - Unwired declarations (UNWIRED_DECLARATION): 6, as labelled by the Pass 2 batches.
  - Broken registrations (BROKEN_REGISTRATION): 1 (Pass 3, the plugin hook file).
  - Orphan providers (ORPHAN_PROVIDER): 3, as labelled by the Pass 2 batches.
  - Orphan wiring claims (ORPHAN_WIRING_CLAIM): 1 (Pass 3).
  - Phantom consumers (PHANTOM_CONSUMER): 2 (Pass 3).
  - Registry mismatches (REGISTRY_MISMATCH): 1 (Pass 3).
- **Suppressed (whitelisted)**: 0. No wiring gate report (`wiring-verification.md`) was produced, and no whitelist was applied.
- **Wiring health score**: DEGRADED.

How the score was reached: the batch reports do not grade wiring findings as critical or major. This report counts no finding as critical, because none breaks a path the product uses today, and counts the 9 findings in product code and the plugin copy as major. More than 2 major findings gives DEGRADED. The type labels on the 5 Pass 3 findings are this report's own mapping, because Pass 3 did not assign type labels.

### Files with Wiring Issues

| File | Finding Type | Severity | Wiring Path Status |
|------|-------------|----------|-------------------|
| `src/superclaude/cli/audit/spot_check.py` | UNWIRED_DECLARATION | major | incomplete: `reclassify_fn` is passed only by tests |
| `src/superclaude/cli/audit/tool_orchestrator.py` | UNWIRED_DECLARATION | major | incomplete: the analyzer slot is filled only by tests |
| `src/superclaude/cli/audit/wiring_analyzer.py` | ORPHAN_PROVIDER | major | missing: built for that slot, never passed in |
| `src/superclaude/cli/eval/claude_process.py` | UNWIRED_DECLARATION | major | missing: no caller passes its three hooks, test or product |
| `src/superclaude/cli/pipeline/models.py` | UNWIRED_DECLARATION | major | missing: `cosmetic_remediator` is never assigned |
| `src/superclaude/cli/pipeline/process.py` | UNWIRED_DECLARATION | major | incomplete: three lifecycle hooks get values from tests only |
| `plugins/superclaude/hooks/hooks.json` | BROKEN_REGISTRATION | major | incomplete: 15 scripts are registered through paths outside the plugin |
| `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` | ORPHAN_WIRING_CLAIM | major | incomplete: it clears a flag the plugin scripts never set |
| `plugins/superclaude/commands/brainstorm.md`, `plugins/superclaude/commands/pm.md`, `plugins/superclaude/commands/reflect.md`, `plugins/superclaude/commands/task.md` | PHANTOM_CONSUMER | major | missing: each starts a skill the plugin does not ship |
| `src/superclaude/skills/sc-decide-protocol/SKILL.md` | PHANTOM_CONSUMER | info | missing by design: the `deep-opus` judge seat file is not shipped |
| `src/superclaude/cli/review/__init__.py` | REGISTRY_MISMATCH | info | incomplete: lines 24-25 name two modules that do not exist |
| `tests/audit/fixtures/unwired_callable.py` | UNWIRED_DECLARATION | info | incomplete on purpose, and no test loads the file |
| `tests/audit/fixtures/broken_registry.py` | ORPHAN_PROVIDER | info | broken on purpose, and no test loads the file (delete candidate) |
| `tests/audit/fixtures/consumer.py` | ORPHAN_PROVIDER | info | no test loads the file (delete candidate) |

Noted without a finding: in `src/superclaude/cli/eval/runner.py` the `home_factory` option is passed only by tests, so the retry-once behaviour is off in the real command. In `src/superclaude/cli/engine/contract.py` three checker fields are set but never read through the field in the product. `tests/audit/fixtures/valid_registry.py` has table entries that nothing reads.

### Cross-File Consistency

- **Verified wiring links**: 36 of the 44 traced files are complete or fall back to a working default (35 KEEP, plus `src/superclaude/cli/eval/commands.py`, which is flagged for stale text and not for wiring).
- **Inconsistent links**: 8 of the 44 traced files (7 FLAG and 1 DELETE).
- **Consistency rate**: 81.8% of the traced files. The count is per file, not per link, because the batch reports do not give a link total.
- From Pass 3: all model pins in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:13-25` match the agent files. The agents `pm-agent` and `python-expert` are named only as persona labels, which is a weak link.

### Recommendations

- Most wiring gaps go away with the package decisions: items 18 and 19 cover five of the six product-code files, and item 14 covers the three plugin rows.
- For `src/superclaude/cli/eval/claude_process.py`, either build the real executor from the adapter or record it as planned and not built (registry item 8).
- For `src/superclaude/cli/pipeline/process.py`, keep the file and either remove the three hooks or record them as an intended extension point.
- Optional functions that exist only so a test can replace a real dependency, with a working default in the product, are correct design. The batches found this pattern in many kept files and it needs no action.
- The Pass 1 wiring search matched single lines only, so an option split over several lines in a kept file may have been missed. A multi-line search over `src/superclaude/` would close that gap.
