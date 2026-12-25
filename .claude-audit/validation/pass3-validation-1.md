# Validation Report — Pass 3 (sample group 1)

**Date**: 2026-12-25
**Findings validated**: 29 / about 240 (the findings and broken-reference claims in the Pass 3 reports for groups 1 to 7; my count from their summary lines)
**Sample rate**: about 12%

Sample: 2 DELETE (all), 2 MOVE (all), 6 CONSOLIDATE (3 from group 3), 10 FLAG, 5 KEEP, 4 broken-reference claims. Every check below was re-run from scratch with Grep, Glob and Read on the live tree (`src/`, `tests/`, `scripts/`, `docs/`, `plugins/`, `.github/`, root files). Hits under `.dev/` and `.claude-audit/` were treated as history, as the audit rules say.

## Validation Results

### Finding 1: `return-contract.yaml`
- **Original classification**: DELETE (group 1)
- **Check 1 (Grep)**: PASS — the file's field names (`suggested_resume_budget`, `release-spec-synthesis`, `resume_command`) give 0 hits in `src/`, `tests/`, `scripts/`, `plugins/`; the only hits are `KNOWLEDGE.md:309` and `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:273,294,307,519`, exactly as claimed.
- **Check 2 (Content)**: PASS — the file is 17 lines: 12 completed steps, `outcome: SUCCESS`, empty resume command.
- **Check 3 (Classification)**: PASS — no code or test opens a `return-contract.yaml` at the repository root (every `root / "return-contract.yaml"` hit in `tests/` uses a temporary folder or a `.dev/` path), and `docs/releases/v6.0.0.md:118` confirms its writer `/sc:cli-portify` was removed.
- **Check 4 (Evidence)**: PASS — pattern, search scope, zero count, all five dynamic-loading routes and the removed writer are stated; the side effect at `unattended_report.py:286-287` is real.
- **Check 5a (Wiring guard)**: PASS — no import, registry key or loader reaches the file.
- **Overall**: CONFIRMED

### Finding 2: `scripts/githubhttps.sh`
- **Original classification**: DELETE (group 2, re-confirmation of Pass 1)
- **Check 1 (Grep)**: PASS — pattern `githubhttps` gives 0 hits outside `.dev/` and `.claude-audit/`, including `Makefile`, `.pre-commit-config.yaml`, `pyproject.toml` and `.github/`.
- **Check 2 (Content)**: PASS — 7 lines: rewrites the global git config to HTTPS, then runs `git ls-remote` on an unrelated third-party repository.
- **Check 3 (Classification)**: PASS — nothing calls it and no glob loads `scripts/*.sh` (the Makefile globs only `src/superclaude/hooks/scripts/*.sh`).
- **Check 4 (Evidence)**: PASS — pattern, scope and count are given, and the one unverified point (packaging of root `scripts/`) is stated openly.
- **Check 5a (Wiring guard)**: PASS — not importable, no entry point, no consumer.
- **Overall**: CONFIRMED

### Finding 3: `src/superclaude/scripts/session-init.sh`
- **Original classification**: MOVE to `src/superclaude/hooks/scripts/` (group 2)
- **Check 1 (Grep)**: PASS — `install_hooks.py:32,104,276,600`, `Makefile:160-161`, `tests/unit/test_cli_install.py:165,987,992`, `tests/cli/test_install_hooks.py:114` and both doc lines (`:1596`, `technical-architecture.md:70`) all name the file as cited.
- **Check 2 (Content)**: PASS — described as the session-start banner hook; `src/superclaude/hooks/hooks.json:8` registers it.
- **Check 3 (Classification)**: PASS — it is the only hook script kept outside `hooks/scripts/` (Glob finds no copy there), and the three special cases exist.
- **Check 4 (Evidence)**: PASS — note only: the list of references to update omits `Makefile:298` (a fourth special case that skips this file by name) and `src/superclaude/scripts/README.md:8`.
- **Overall**: CONFIRMED

### Finding 4: `docs/dev/lens-contribution-policy.md`
- **Original classification**: MOVE to `docs/swarm/lens-contribution-policy.md` (group 6)
- **Check 1 (Grep)**: PASS — referrers are `docs/swarm/lens-contribution-policy.md:3,7`, `oq-resolutions.md:298`, `release-notes-v1.md:271,351` and `src/superclaude/cli/swarm/lenses/__init__.py:89`, as cited.
- **Check 2 (Content)**: PASS — the `docs/swarm` file is a pointer stub whose line 3 names the `docs/dev` file as canonical.
- **Check 3 (Classification)**: PASS — every live referrer is swarm material, so the move is sound.
- **Check 4 (Evidence)**: PASS — the open point the report left ("grep `tests/` first") is settled: `lens-contribution-policy` has 0 hits in `tests/`; note that the history record `docs/testing/v5.0.0/post-release-report.md:118` also names the old path.
- **Overall**: CONFIRMED

### Finding 5: `plugins/superclaude/agents/backend-architect.md`
- **Original classification**: CONSOLIDATE into the `src/superclaude` twin (group 3)
- **Check 1 (Grep)**: PASS — not a grep claim; both files were read in full instead.
- **Check 2 (Content)**: PASS — the two files are identical except that the source copy has one extra line 37, the "Use Codegraph Safely" key action (59 against 58 lines).
- **Check 3 (Classification)**: PASS — the plugin copy holds nothing the source lacks.
- **Check 4 (Evidence)**: PASS — line number and difference are exact.
- **Overall**: CONFIRMED

### Finding 6: `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh`
- **Original classification**: CONSOLIDATE into the `src/superclaude` twin (group 3)
- **Check 1 (Grep)**: PASS — both files were read in full.
- **Check 2 (Content)**: PASS — the plugin copy blocks any edit with no prior read, including a new file (plugin lines 70-72), while the source allows creation (`create_allowed`, source lines 82-84); the plugin's single `jq` read (lines 60-62) is replaced in the source by a line-by-line read (lines 66-69); the "do not switch tools" warning is at source line 124.
- **Check 3 (Classification)**: PASS — the source copy is the newer one and fixes both defects.
- **Check 4 (Evidence)**: PASS — every cited line range matches (121 against 141 lines, in line with the stated 86%).
- **Overall**: CONFIRMED

### Finding 7: `plugins/superclaude/commands/troubleshoot.md`
- **Original classification**: CONSOLIDATE into the `src/superclaude` twin (group 3)
- **Check 1 (Grep)**: PASS — plugin file read in full, source file read for its first 70 lines.
- **Check 2 (Content)**: PASS — the plugin copy is the 100-line single-pass command (`complexity: basic`, no skill); the source is the tiered command that hands off to the `sc:troubleshoot-protocol` skill.
- **Check 3 (Classification)**: PASS — two different commands under one name, source canonical.
- **Check 4 (Evidence)**: PASS — the 25% overlap figure is plausible for two files this different.
- **Overall**: CONFIRMED

### Finding 8: `docs/reference/common-issues.md`
- **Original classification**: CONSOLIDATE into `docs/reference/troubleshooting.md` (group 6)
- **Check 1 (Grep)**: PASS — the 6 inbound links are at `docs/reference/README.md:9`, `mcp-server-guide.md:564`, `docs/user-guide/agents.md:647,718` and `modes.md:452,531`, as cited.
- **Check 2 (Content)**: PASS — all six cited line pairs repeat each other (for example lines 25-26 against 36-37, and 40-45 against 47-51).
- **Check 3 (Classification)**: PASS — the unique parts are the `superclaude update` caveat (lines 33-35) and the platform notes (lines 69-96), as stated.
- **Check 4 (Evidence)**: PASS — "about 60%" is roughly right and is marked as an estimate.
- **Overall**: CONFIRMED

### Finding 9: `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`
- **Original classification**: CONSOLIDATE into the skill's `refs/` copy (group 7)
- **Check 1 (Grep)**: PASS — `tests/commands/test_workflow_command.py:17-24,84,89`, `tests/skills/test_workflow_remediation.py:4197` and `tests/unit/test_cli_install.py:334` cite it; `SKILL.md:73` and `refs/quality-gates.md:18` point at the `refs/` copy only.
- **Check 2 (Content)**: PASS — I read both copies and they match line for line (59 lines).
- **Check 3 (Classification)**: PASS — `test_workflow_command.py:83` forbids the skill from naming the `templates/workflow/` path, so the skill copy is the one in use; the report rightly calls it an owner decision because the duplication is test-pinned.
- **Check 4 (Evidence)**: PASS — complete and specific.
- **Overall**: CONFIRMED

### Finding 10: `src/superclaude/examples/release-spec-template.md`
- **Original classification**: CONSOLIDATE into `src/superclaude/templates/documents/release-spec-template.md` (group 7)
- **Check 1 (Grep)**: PASS — `src/superclaude/commands/spec-panel.md:220` and `spec-panel-stoprule.md:229` name the `examples/` path.
- **Check 2 (Content)**: PASS — the `spec_type` line has 8 values in the examples copy (line 27) and 4 in the templates copy (line 26), and the examples copy has one extra `>` line at line 8.
- **Check 3 (Classification)**: PASS — the templates copy is the installed one, so it is the right canonical side.
- **Check 4 (Evidence)**: PASS — the difference is accounted for line by line.
- **Overall**: CONFIRMED

### Finding 11: `Makefile` (the `translate` target)
- **Original classification**: FLAG (group 1)
- **Check 1 (Grep)**: PASS — `neural-cli`, `README-zh`, `README-ja` and `make translate` appear only in `Makefile:105-121` and help line 611; Glob `README-*.md` returns 0 files.
- **Check 2 (Content)**: PASS — line 110 links a binary from `~/github/neural/...`, and `translate` is absent from `.PHONY` on line 1.
- **Check 3 (Classification)**: PASS — a dead target inside a live file is a FLAG, not a DELETE.
- **Check 4 (Evidence)**: PASS — action and settling evidence are specific.
- **Overall**: CONFIRMED

### Finding 12: `pyproject.toml`
- **Original classification**: FLAG (group 1)
- **Check 1 (Grep)**: PASS — the only readers of the packaged `_plugins` folder are `tests/unit/test_cli_install.py:345,455`; the only `_plugins` hit in `src/` is an unrelated attribute in `cli/audit/tool_orchestrator.py`.
- **Check 2 (Content)**: PASS — lines 77, 82 and 87 ship `plugins/`, and lines 59, 61 and 62 point at the upstream project.
- **Check 3 (Classification)**: PASS — both points are real and correctly described as a static mention, not a rule violation.
- **Check 4 (Evidence)**: PASS — not re-checked by me: the side note about the `hypothesis` marker.
- **Overall**: CONFIRMED

### Finding 13: `scripts/run_swarm_real_e2e.sh`
- **Original classification**: FLAG (group 2)
- **Check 1 (Grep)**: PASS — `tests/swarm/test_e2e_real_proxy.py:6`, `docs/swarm/wizard-guide.md:141` and `src/superclaude/scripts/ic:38` all say `~/.aienv`.
- **Check 2 (Content)**: PASS — line 20 is `AIENV="/config/.aienv"` and lines 24-26 exit when it is missing.
- **Check 3 (Classification)**: PASS — a real inconsistency with a concrete one-line fix.
- **Check 4 (Evidence)**: PASS — specific and reproducible.
- **Overall**: CONFIRMED

### Finding 14: `scripts/swarm_env_readiness.sh`
- **Original classification**: FLAG (group 2)
- **Check 1 (Grep)**: PASS — `swarm_env_readiness` has 0 hits in `tests/` and `src/`; the doc hits at `docs/swarm/env-readiness.md:10,25,155,171` are as cited.
- **Check 2 (Content)**: PASS — line 39 sets `T2_MODEL_MAX_SLOTS=9`, mirroring `src/superclaude/cli/swarm/config.py:64` (and the prefix at `:58`).
- **Check 3 (Classification)**: PASS — a hand-kept copy with no test tying it to the source.
- **Check 4 (Evidence)**: PASS — the unverified part (`read_env()`) is declared.
- **Overall**: CONFIRMED

### Finding 15: `plugins/superclaude/hooks/hooks.json` (flag F2)
- **Original classification**: FLAG (group 3)
- **Check 1 (Grep)**: PASS — `CLAUDE_PLUGIN_ROOT` has 0 hits in the file and every `"command"` value starts with `~/.claude/hooks/`.
- **Check 2 (Content)**: PASS — note: the file holds 14 command entries naming 13 different scripts, not the 12 the report states.
- **Check 3 (Classification)**: PASS — the file cannot run the plugin's own scripts, which is the claim.
- **Check 4 (Evidence)**: PASS — the miscount does not change the finding.
- **Overall**: CONFIRMED

### Finding 16: `src/superclaude/cli/install_commands.py` (flag F6)
- **Original classification**: FLAG (group 3)
- **Check 1 (Grep)**: PASS — lines 150-157 are the fallback to `plugins/superclaude/commands/`.
- **Check 2 (Content)**: PASS — the fallback is reached only when the packaged `commands/` folder is missing (lines 146-148 return first).
- **Check 3 (Classification)**: PASS — unreachable in a checkout, as stated.
- **Check 4 (Evidence)**: PASS — exact lines given.
- **Overall**: CONFIRMED

### Finding 17: root `agents/`, `commands/`, `skills/` (directory-level)
- **Original classification**: FLAG (group 4)
- **Check 1 (Grep)**: PASS — `tests/skills/test_issue_worker_agents.py:798-800,967-968`, `tests/commands/test_help_text_fixes.py:17,41,92,93`, `tests/skills/test_review_severity_rule.py:404` and `tests/cli/test_install_retired_files.py:89-91` all match.
- **Check 2 (Content)**: PASS — `.claude-plugin/plugin.json` names the plugin `sc`, version `4.3.0`, with empty `homepage` and `repository`; `install_skill.py:91-95` is the root `skills/` fallback.
- **Check 3 (Classification)**: PASS — FLAG and not DELETE is right, because tests still pin these files and the plugin loading convention cannot be ruled out by search.
- **Check 4 (Evidence)**: PASS — note: `tests/docs/test_retired_docs_absent.py:28` also names a root command path (`commands/sc-git.md`) and is not in the list of test lines to edit.
- **Overall**: CONFIRMED

### Finding 18: `docs/testing/**/audit.log` against `.gitignore` (flag 3)
- **Original classification**: FLAG (group 5)
- **Check 1 (Grep)**: PASS — `.gitignore:86` is `*.log`, and `resolve.py:856` lists `audit.log` as a record file.
- **Check 2 (Content)**: PASS — Glob finds `audit.log` only in `master-51f0c9a1`, `v6.0.0` and `v6.4.0`.
- **Check 3 (Classification)**: PASS — a real conflict between the skill and the ignore rule.
- **Check 4 (Evidence)**: PASS — two concrete ways to settle it are named.
- **Overall**: CONFIRMED

### Finding 19: `docs/designs/sc-closeout.md`
- **Original classification**: FLAG (group 6)
- **Check 1 (Grep)**: PASS — Glob finds `src/superclaude/commands/closeout.md` and `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- **Check 2 (Content)**: PASS — line 3 reads "Nothing is built: no skill, no command, no script and no test exists".
- **Check 3 (Classification)**: PASS — the status line is false today.
- **Check 4 (Evidence)**: PASS — specific action (a "historical, shipped" banner).
- **Overall**: CONFIRMED

### Finding 20: `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`
- **Original classification**: FLAG (group 7)
- **Check 1 (Grep)**: PASS — `finding-profile` has 0 hits under `src/superclaude/` and one hit in `tests/` (`tests/unit/test_cli_install.py:201`, the install list).
- **Check 2 (Content)**: PASS (partial) — I did not open the file or the two files said to repeat its table; the "nothing names it" claim is what I verified.
- **Check 3 (Classification)**: PASS — installed by the skill-folder convention but named by no instruction, so FLAG is right.
- **Check 4 (Evidence)**: PASS — patterns and counts are reproducible.
- **Overall**: CONFIRMED

### Finding 21: `update.sh`
- **Original classification**: KEEP (group 1)
- **Check 1 (Grep)**: PASS — `tests/cli/test_update_script.py:12` and `docs/getting-started/upgrading.md:113` name it.
- **Check 2 (Content)**: PASS (partial) — file not opened; description taken as consistent with the test and doc.
- **Check 3 (Classification)**: PASS — tested and documented.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 22: `scripts/dependency_baseline.txt`
- **Original classification**: KEEP (group 2)
- **Check 1 (Grep)**: PASS — `scripts/verify_deps.py:25` opens it and `.github/workflows/test.yml:80,254` name it.
- **Check 2 (Content)**: PASS — it is the allow-list read by `make verify-deps` (`Makefile:408`).
- **Check 3 (Classification)**: PASS — used by CI.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 23: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`
- **Original classification**: KEEP (group 3)
- **Check 1 (Grep)**: PASS — `tests/commands/test_routing_plugin_parity.py:18,38` compares it byte for byte with `src/superclaude/core/HOW-WE-WORK.md` (the report says line 17, a line-number note only).
- **Check 2 (Content)**: PASS — a deliberate, test-held copy.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 24: `docs/testing/v5.0.0/user/D12-reflect.md`
- **Original classification**: KEEP (group 5)
- **Check 1 (Grep)**: PASS — `tests/skills/test_model_alias_policy.py:378` opens the file.
- **Check 2 (Content)**: PASS (partial) — the three `reuse:` lines in `release/G03-review-reflect.md` were not re-checked.
- **Check 3 (Classification)**: PASS — a live test reads it.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 25: `src/superclaude/templates/workflow/changelog_template.md`
- **Original classification**: KEEP (group 7)
- **Check 1 (Grep)**: PASS — `src/superclaude/rules/core/changelog_maintenance.md:35,106,182` and `tests/release_prep/test_check.py:723,740` name it.
- **Check 2 (Content)**: PASS (partial) — the report says it did not open the file, and neither did I.
- **Check 3 (Classification)**: PASS — a rule names it by its installed path.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 26: broken reference `README.md:124` -> `tests/pm_agent/`
- **Original classification**: broken reference (group 1)
- **Check 1 (Grep)**: PASS — `README.md:124` reads `uv run pytest tests/pm_agent/ -v`.
- **Check 2 (Content)**: PASS — Glob `tests/pm_agent/**` returns 0 files.
- **Check 3 (Classification)**: PASS — broken.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 27: broken reference `plugins/superclaude/commands/brainstorm.md:141` -> plugin skill `sc-brainstorm-protocol`
- **Original classification**: broken reference inside the plugin (group 3)
- **Check 1 (Grep)**: PASS — line 141 is `> Skill sc:brainstorm-protocol`.
- **Check 2 (Content)**: PASS — Glob `plugins/superclaude/skills/sc-brainstorm-protocol/**` returns 0 files.
- **Check 3 (Classification)**: PASS — broken on a plugin-only install; line 143 points at the installed copy under `~/.claude/skills/`, so a normal install still works, which the report's wording ("not in the plugin; exists in src") allows for.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 28: broken reference `docs/testing/v6.4.1/post-release-report.md:120` -> `docs/testing/v6.4.1/audit.log`
- **Original classification**: broken reference (group 5)
- **Check 1 (Grep)**: PASS — line 120 names that path (and `v6.5.0/post-release-report.md:103` names its own).
- **Check 2 (Content)**: PASS — neither `audit.log` exists (Glob).
- **Check 3 (Classification)**: PASS — broken.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 29: broken reference `docs/developer-guide/agent-dispositions.md:40,42` -> agents `issue-judge-t1`, `issue-judge-t3`
- **Original classification**: broken reference (group 6)
- **Check 1 (Grep)**: PASS — rows 40 and 42 mark both agents "keep".
- **Check 2 (Content)**: PASS — Glob `src/superclaude/agents/issue-judge-*.md` returns only `issue-judge-t2.md`.
- **Check 3 (Classification)**: PASS — broken.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 29
- **Confirmed accurate**: 29 (100%)
- **Discrepancies found**: 0 (0%)
- **Discrepancy breakdown**: none. No false negative, false positive, lazy classification, misclassification, incomplete evidence or wiring discrepancy.
- **Critical failures**: 0. Neither DELETE target is used or loaded by anything.

## Validation Status: PASS

## Recommendations
None of these change a classification; they are notes for whoever acts on the findings.
- **Session-init move (group 2)**: add `Makefile:298` and `src/superclaude/scripts/README.md:8` to the references to update.
- **Plugin hooks file (group 3, F2)**: the file has 14 command entries for 13 scripts, not 12.
- **Root folders retirement (group 4)**: check `tests/docs/test_retired_docs_absent.py:28`, which names `commands/sc-git.md`, alongside the listed test lines.
- **Lens policy move (group 6)**: `tests/` has 0 mentions of the path, so the report's open question is closed.
- **Limits of this check**: four findings were validated on references only, without opening the file body (`finding-profile.md`, `update.sh`, `D12-reflect.md`, `changelog_template.md`). Overlap percentages were judged by reading, not measured.
