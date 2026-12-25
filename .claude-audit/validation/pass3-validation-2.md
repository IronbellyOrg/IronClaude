# Validation Report — Pass 3 (sample group 2)

**Date**: 2026-12-25
**Findings validated**: 27 / about 62 findings in group reports 08 to 14 (0 DELETE, 3 MOVE, 1 CONSOLIDATE, 14 of 54 FLAG, 6 KEEP, 3 of 7 broken-reference claims)
**Sample rate**: about 44% of the listed findings (all DELETE, MOVE and CONSOLIDATE findings; there are no DELETE findings in these 7 reports)

## Validation Results

### Finding 1: `tests/unit/test_cli_install.py`
- **Original classification**: MOVE to `tests/cli/` (group 12, optional)
- **Check 1 (Grep)**: FAIL — the report lists only `docs/developer-guide/agent-dispositions.md` as a reference to update, but my grep for `tests/unit/test_cli_install` also finds `tests/skills/test_review_severity_rule.py:536` (an allow-list keyed on this exact path), `src/superclaude/cli/install_skills.py:20`, `tests/ci_support/timings.json:4156`, `docs/designs/sc-closeout.md:515`, `docs/designs/sc-release-testing.md:222,371,638,645`, `docs/testing/release/G18-installer-doctor.md:5` and `docs/testing/release/XC-cross-cutting.md:40,55`.
- **Check 2 (Content)**: PASS — the file imports `superclaude.cli.install_*` modules (lines 22-30), as described.
- **Check 3 (Classification)**: PASS — the 10 `tests/cli/test_install_*.py` files exist and there is no name clash, so MOVE is a reasonable optional call.
- **Check 4 (Evidence)**: FAIL — a move done from the listed references would leave the path-keyed allow-list at `test_review_severity_rule.py:536` pointing at the old path.
- **Overall**: DISCREPANCY
- **Discrepancy type**: FALSE NEGATIVE (references to update are understated; not a DELETE, so not critical)

### Finding 2: `tests/unit/test_cli_doctor.py`
- **Original classification**: MOVE to `tests/cli/` (group 12, optional)
- **Check 1 (Grep)**: FAIL — the report lists only `docs/developer-guide/codegraph-integration.md:126`; my grep also finds `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1278,1335,1889,1933,1945`, `docs/testing/release/G18-installer-doctor.md:5` and `tests/ci_support/timings.json:4152`.
- **Check 2 (Content)**: PASS — it imports `superclaude.cli.doctor`, `install_commands` and `install_skills` (lines 9-15).
- **Check 3 (Classification)**: PASS — no `test_cli_doctor.py` exists elsewhere under `tests/`.
- **Check 4 (Evidence)**: FAIL — the reference list is incomplete, and `timings.json` (which does key on paths) was left unchecked.
- **Overall**: DISCREPANCY
- **Discrepancy type**: FALSE NEGATIVE (references understated; not critical)

### Finding 3: `tests/unit/test_install_ccsession.py`
- **Original classification**: MOVE to `tests/cli/` (group 12, optional)
- **Check 1 (Grep)**: FAIL — the report names no reference for this file, but my grep finds `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1278,1335,1889,1933,1945`, `docs/testing/release/G17-session-ccsession.md:5` and `tests/ci_support/timings.json:4168`.
- **Check 2 (Content)**: PASS — it imports `superclaude.cli.install_ccsession` (line 11), and its `parents[2]` paths (lines 33, 113, 336, 354, 370) still resolve from `tests/cli/`.
- **Check 3 (Classification)**: PASS — no name clash in `tests/cli/`.
- **Check 4 (Evidence)**: FAIL — the reference list is incomplete.
- **Overall**: DISCREPANCY
- **Discrepancy type**: FALSE NEGATIVE (references understated; not critical)

### Finding 4: `src/superclaude/agents/deep-research.md` into `src/superclaude/agents/deep-research-agent.md`
- **Original classification**: CONSOLIDATE (group 14)
- **Check 1 (Grep)**: FAIL — the listed referrers are true (`commands/agent.md:36,60`, `skills/sc-recommend/SKILL.md:272`, `refs/plugin-ecosystem-sources.md:23`, catalogue line 17), but the list omits `tests/agents/test_agent_frontmatter_policy.py:276` (a content-hash pin on `deep-research`) and `tests/unit/test_cli_install.py:60,356` (install file lists).
- **Check 2 (Content)**: PASS — I read all 92 lines: the title is at line 26, the fallback codes at line 71 are `tavily_missing`, `tavily_rate_limit`, `tavily_auth`, and the long file uses `tavily_unavailable` (145) and `tavily_rate_limited` (147).
- **Check 3 (Classification)**: PASS — same title, overlapping purpose and conflicting code names support CONSOLIDATE.
- **Check 4 (Evidence)**: FAIL — removing the short file as written would break three test pins the report does not name.
- **Overall**: DISCREPANCY
- **Discrepancy type**: FALSE NEGATIVE (test pins missing from the references to update; not critical)

### Finding 5: `plugins/superclaude/hooks/hooks.json`
- **Original classification**: FLAG (group 08)
- **Check 1 (Grep)**: PASS — the plugin file has 14 commands against 24 in the source file (10 missing), `CLAUDE_PLUGIN_ROOT` has 0 matches under `plugins/superclaude/hooks/`, and line 123 registers `auggie-flag-clear.sh`.
- **Check 2 (Content)**: PASS — every command points at `~/.claude/hooks/...`, and `.claude-plugin/plugin.json` (12 lines) names no hooks.
- **Check 3 (Classification)**: PASS — the drift is real and the action is specific.
- **Check 4 (Evidence)**: PASS — the installer reads only the source file (`install_hooks.py:547-549`).
- **Overall**: CONFIRMED

### Finding 6: `src/superclaude/hooks/auggie-projects.txt.example`
- **Original classification**: FLAG (group 08)
- **Check 1 (Grep)**: PASS — `install_hooks.py:111` maps it to `auggie-projects.txt`.
- **Check 2 (Content)**: PASS — the file is exactly two lines, `/config/workspace/InfraDocs` and `/config/workspace/IronClaude`.
- **Check 3 (Classification)**: PASS — one machine's paths shipped as a seed is a real issue.
- **Check 4 (Evidence)**: PASS — the action and the settling question are stated.
- **Overall**: CONFIRMED

### Finding 7: `src/superclaude/rules/core/anti_sycophancy.md`
- **Original classification**: FLAG (group 09 F1, also group 14)
- **Check 1 (Grep)**: PASS — a case-insensitive grep for `sycophan|flatter` gives 0 hits inside the file, and the links at `ib_agent_core.md:46,291`, `quality_gates.md:44` and `context_embedding.md:91` exist.
- **Check 2 (Content)**: PASS — line 2 reads `title: "Anti-Hallucination Controls and Task Completion Standards"`, the same title as `anti_hallucination_task_completion_rules.md`.
- **Check 3 (Classification)**: PASS — FLAG is right; the path is linked and test-named, so DELETE would be wrong.
- **Check 4 (Evidence)**: PASS — the same-hash pair is listed at `pass3/inputs/exact-duplicates.md:178-180` (I did not recompute the hash).
- **Overall**: CONFIRMED

### Finding 8: `src/superclaude/cli/install_hooks.py` (`validate_session_id`)
- **Original classification**: FLAG (group 09 F6, group 08)
- **Check 1 (Grep)**: PASS — `validate_session_id` has 1 hit in `src/` (the definition at line 611) and 7 in `tests/cli/test_install_hooks.py`, with none in `scripts/` or `plugins/`.
- **Check 2 (Content)**: PASS — the function is defined at `install_hooks.py:611`.
- **Check 3 (Classification)**: PASS — a helper used only by tests is a fair minor FLAG.
- **Check 4 (Evidence)**: PASS — the counts match the report exactly.
- **Overall**: CONFIRMED

### Finding 9: `src/superclaude/cli/audit/` (package: no production caller)
- **Original classification**: FLAG, "Reachable: no" (group 10, already tracked in Pass 1/2)
- **Check 1 (Grep)**: PASS — my importer grep over `src/`, `scripts/`, `plugins/`, `Makefile`, `pyproject.toml` and `.github/` gives the same 4 hits: 2 inside the package (`wiring_analyzer.py:29`, `wiring_gate.py:29`) and 2 for `issue_watch`'s own `audit` module (`issue_watch/cli.py:30`, `cycle.py:27`).
- **Check 2 (Content)**: PASS — `main.py` has no `audit` registration (only `issue_pipeline` at 592 and 594), and there is no `audit/__main__.py`.
- **Check 3 (Classification)**: PASS — no entry point, Makefile target or `python -m` call names the package, and a grep for `cli.audit`, `cli/audit` and `superclaude audit` over `src/superclaude` outside the package gives 0.
- **Check 4 (Evidence)**: PASS — the pattern and count are reproducible.
- **Overall**: CONFIRMED

### Finding 10: `src/superclaude/cli/audit/credential_scanner.py` and `wiring_whitelist.yaml` (non-import ties)
- **Original classification**: FLAG note "Correction to Pass 1/2" and KEEP for `credential_scanner.py` (group 10)
- **Check 1 (Grep)**: PASS — `settle.sh:195` names `credential_scanner.py` in a comment, `tests/skills/test_closeout_protocol.py:32` imports it, and `tests/unit/test_cli_install.py:73` lists `audit/wiring_whitelist.yaml`.
- **Check 2 (Content)**: PASS — the only reader of the whitelist is `audit/wiring_config.py`, imported only by `audit/wiring_gate.py:29`.
- **Check 3 (Classification)**: PASS — both ties are test pins, not production imports, as the report says.
- **Check 4 (Evidence)**: PASS — every `path:line` matched.
- **Overall**: CONFIRMED

### Finding 11: `src/superclaude/cli/review/__init__.py`
- **Original classification**: FLAG, low (group 10)
- **Check 1 (Grep)**: PASS — a glob of `review/*_cmd.py` returns 11 files and neither `lint_cmd.py` nor `estimate_cmd.py`.
- **Check 2 (Content)**: PASS — lines 19-33 list 13 names including `lint_cmd` (24) and `estimate_cmd` (25), and lines 34-39 skip a missing module.
- **Check 3 (Classification)**: PASS — two dead names in a loader list is a real, low-severity issue.
- **Check 4 (Evidence)**: PASS — the action is specific.
- **Overall**: CONFIRMED

### Finding 12: `src/superclaude/cli/estimate/collect.py`
- **Original classification**: FLAG (group 11)
- **Check 1 (Grep)**: PASS — `truncated` and `ORCA_CLI_COMMAND` have 0 hits in the file, and `sweep/probes.py:68` says never bare `orca`.
- **Check 2 (Content)**: PASS — line 108 runs `["orca", "worktree", "list", ...]` directly.
- **Check 3 (Classification)**: PASS — it conflicts with a stated rule, and the report says plainly that the failure was not run.
- **Check 4 (Evidence)**: PASS — the screen-reader warning is at `install_user_setup.py:294-295` (cited as 291-294; a line-number note only).
- **Overall**: CONFIRMED

### Finding 13: `src/superclaude/cli/coord_standing/owned.py`
- **Original classification**: FLAG (group 11)
- **Check 1 (Grep)**: PASS — not a grep claim; both cited line ranges were read.
- **Check 2 (Content)**: PASS — `owned.py:128-130` returns when the reply has no `page` object, while `sweep/ledger.py:307-312` falls back to `result.nextCursor` with the Orca 1.4.295 and issue 1599 comment.
- **Check 3 (Classification)**: PASS — the behaviour gap between the two copies is real.
- **Check 4 (Evidence)**: PASS — the settling evidence (one live reply) is named.
- **Overall**: CONFIRMED

### Finding 14: `tests/pipeline/test_release_gate_validation.py`
- **Original classification**: FLAG 1 (group 12)
- **Check 1 (Grep)**: PASS — not a grep claim; the cited lines were read.
- **Check 2 (Content)**: PASS — line 130 hard-codes `/config/workspace/SuperClaude_Framework/.dev/releases/complete/v.2.11-roadmap-v4/tasklist/artifacts`, and lines 132-135 skip when it is absent.
- **Check 3 (Classification)**: PASS — a test that depends on another machine's folder is correctly flagged.
- **Check 4 (Evidence)**: PASS — the method runs past line 139 (cited as 123-139; a line-number note only).
- **Overall**: CONFIRMED

### Finding 15: `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`
- **Original classification**: FLAG F1 (group 13)
- **Check 1 (Grep)**: PASS — `SKILL.md:73`, `refs/quality-gates.md:18`, `workflow_after_merge_rule.yaml:4`, `test_workflow_criteria_citation.py:20,120`, `test_workflow_launch_context.py:3,20` and `test_cli_install.py:289,334,421` all match.
- **Check 2 (Content)**: PASS — `exact-duplicates.md:121-124` lists the `refs/` copy, the `templates/workflow/` copy and the plugin copy under hash `49a30ced5d71`.
- **Check 3 (Classification)**: PASS — both copies have live readers, so FLAG (not DELETE) is right.
- **Check 4 (Evidence)**: PASS — the report missed one more referrer, `tests/skills/test_workflow_remediation.py:4197`, which I did not open and which may be the equality test the report says would settle it (note only).
- **Overall**: CONFIRMED

### Finding 16: `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json`
- **Original classification**: FLAG F4 (group 13)
- **Check 1 (Grep)**: PASS — `golden-resolution` over `src/`, `tests/`, `scripts/` and `docs/` hits only `tests/review/review_panel_golden.py:1`, `test_decide_panels.py:3,33` and `test_decide_seat_files.py:24`.
- **Check 2 (Content)**: PASS — the report states it did not read the file; I confirmed that `resolve.py:65-70` loads panel files by exact name (`<name>.json`), not by folder listing, so no product code reads this one.
- **Check 3 (Classification)**: PASS — test material in a shipped skill folder is a fair FLAG.
- **Check 4 (Evidence)**: PASS — the open question (a folder-listing loader) is named, and my read answers it as "none in `resolve.py`".
- **Overall**: CONFIRMED

### Finding 17: `src/superclaude/agents/rf-qa.md`
- **Original classification**: FLAG (group 14)
- **Check 1 (Grep)**: PASS — `task-builder` appears at `rf-qa.md:83,339,349` and `rf-qa-qualitative.md:84`, and a glob for `src/superclaude/skills/task-builder/**` returns 0 files.
- **Check 2 (Content)**: PASS — `install_retired_data.py:39,98` lists `task-builder` as retired, which supports the "absent skill" claim.
- **Check 3 (Classification)**: PASS — a pointer to a retired skill in a live agent is correctly flagged.
- **Check 4 (Evidence)**: PASS — line numbers match.
- **Overall**: CONFIRMED

### Finding 18: `src/superclaude/commands/agent.md`
- **Original classification**: FLAG (group 14)
- **Check 1 (Grep)**: PASS — `sc:agent` has 0 hits in `src/superclaude/hooks/`, `plugins/superclaude/hooks/`, `plugins/superclaude/scripts/`, `src/superclaude/scripts/` and `src/superclaude/cli/*.py`.
- **Check 2 (Content)**: PASS — line 12 reads "this plugin launches `/sc:agent` automatically at session start".
- **Check 3 (Classification)**: PASS — the line claims an automatic start that nothing performs.
- **Check 4 (Evidence)**: PASS — the plugin copy carries the same lines 36 and 60, so "fix both copies" is right.
- **Overall**: CONFIRMED

### Finding 19: `src/superclaude/hooks/scripts/run-ledger-record.sh`
- **Original classification**: KEEP (group 08)
- **Check 1 (Grep)**: PASS — `install_hooks.py:93` lists it and `docs/user-guide/run-ledger.md:49,54` documents it.
- **Check 2 (Content)**: PASS — it is absent from all 24 commands of the source `hooks.json`, as the report says ("registered by hand").
- **Check 3 (Classification)**: PASS — installed and documented, so KEEP.
- **Check 4 (Evidence)**: PASS — `install_hooks.py:92` states that `hooks.json` does not register it.
- **Overall**: CONFIRMED

### Finding 20: `src/superclaude/cli/install_keep.py`
- **Original classification**: KEEP (group 09)
- **Check 1 (Grep)**: PASS — the importers are at `install_agents.py:11`, `install_commands.py:11`, `install_core.py:12`, `install_templates.py:24` and `install_user_setup.py:38`, exactly as cited.
- **Check 2 (Content)**: PASS — the imported names are `backup_if_differs` and `same_content`, matching the description.
- **Check 3 (Classification)**: PASS — five production importers.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 21: `src/superclaude/cli/swarm/atomic.py`
- **Original classification**: KEEP (group 10)
- **Check 1 (Grep)**: PASS — the importers are at `swarm/normalize.py:81`, `swarm/reduce.py:108`, `swarm/commands.py:1101`, `issue_pipeline/approval_record.py:34` and `issue_watch/record.py:526,1400`, all as cited.
- **Check 2 (Content)**: PASS — `write_prepared_bytes` is defined at line 14.
- **Check 3 (Classification)**: PASS — six production call sites.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 22: `src/superclaude/execution/__init__.py`
- **Original classification**: KEEP (group 11)
- **Check 1 (Grep)**: PASS — `cli/swarm/dispatch.py:116` imports `superclaude.execution.parallel`, which runs this package file.
- **Check 2 (Content)**: PASS — `intelligent_execute` (41), `quick_execute` (194) and `safe_execute` (213) are defined here and have 0 callers outside the file in `src/`, `scripts/` and `tests/`.
- **Check 3 (Classification)**: PASS — needed as the package file that holds `parallel.py`.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 23: `tests/ci_support/lanes.yaml`
- **Original classification**: KEEP (group 12)
- **Check 1 (Grep)**: PASS — `tests/ci_support/lanes.py:22` loads it and `tests/conftest.py:19` names it as the exclusion source.
- **Check 2 (Content)**: PASS — line 14 holds the `tests/sprint/test_property_based.py` entry and line 13 says it is stale.
- **Check 3 (Classification)**: PASS — a live data file with one stale entry.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 24: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`
- **Original classification**: KEEP (group 13 F3)
- **Check 1 (Grep)**: PASS — the skill name appears at `commands/spec-panel-stoprule.md:16,274` and `docs/reference/review-panel-callers.md:72,85` (the cited line 14 does not carry the name; a line-number note only).
- **Check 2 (Content)**: PASS — the file exists; I did not read its body.
- **Check 3 (Classification)**: PASS — a live command names it.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 25: `src/superclaude/cli/eval/artifact_layout.py:109` -> `schemas/suite.schema.json`
- **Original classification**: Broken reference (group 10)
- **Check 1 (Grep)**: PASS — a glob shows `eval/schemas/` holds only `__init__.py` and `summary.schema.json`, and the file sits at `eval/suites/suite.schema.json`.
- **Check 2 (Content)**: PASS — line 109 is a docstring that says "see schemas/suite.schema.json".
- **Check 3 (Classification)**: PASS — a wrong path in a docstring, with no runtime effect.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 26: `tests/ci_support/lanes.yaml:14` -> `tests/sprint/test_property_based.py`
- **Original classification**: Broken reference (group 12)
- **Check 1 (Grep)**: PASS — a glob for `tests/sprint/**` returns 0 files.
- **Check 2 (Content)**: PASS — the entry is at `lanes.yaml:14` and the comment at `tests/conftest.py:18`.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 27: `src/superclaude/commands/spec-panel.md:430-431` -> `/sc:code-to-spec`
- **Original classification**: Broken reference (group 14)
- **Check 1 (Grep)**: PASS — `code-to-spec` appears only at `spec-panel.md:430-431` and `spec-panel-stoprule.md:436-437`, and a glob for a `code-to-spec` command or skill returns 0 files.
- **Check 2 (Content)**: PASS — both files show it as a working example.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 27
- **Confirmed accurate**: 23 (85%)
- **Discrepancies found**: 4 (15%)
- **Discrepancy breakdown**: FALSE NEGATIVE on references to update: 4 (3 MOVE, 1 CONSOLIDATE). FALSE POSITIVE 0, LAZY 0, MISCLASSIFICATION 0, wiring types 0.
- **Critical fails**: 0. The 7 reports contain no DELETE finding, and I confirmed the "no DELETE" lines by checking that every sampled file has a live referrer.
- **Group 10 check on `src/superclaude/cli/audit`**: confirmed. No importer outside the package in `src/`, `scripts/` or `plugins/`, no entry point in `pyproject.toml`, no `Makefile` target, no registration in `main.py`. The only outside ties are two test pins.

## Validation Status: PASS
- Discrepancy rate is 15%, below the 20% limit, and there is no critical fail.

## Recommendations
- **Fix before anyone acts on the 3 MOVE findings**: the references to update must also cover `tests/skills/test_review_severity_rule.py:536` (path-keyed allow-list), `tests/ci_support/timings.json:4152,4156,4168`, `src/superclaude/cli/install_skills.py:20`, and 6 documents under `docs/architecture/`, `docs/designs/` and `docs/testing/release/`.
- **Fix before anyone acts on the CONSOLIDATE finding**: add `tests/agents/test_agent_frontmatter_policy.py:276` (hash pin) and `tests/unit/test_cli_install.py:60,356` (install file lists) to the references to update.
- **Pattern**: all four discrepancies are the same miss. The comparator listed prose referrers but did not grep `tests/` and `docs/` for the full path before recommending a move or merge. Pass 1's own summary (recommendation 5, "name the test pins") already warned about this.
- **Not checked by me**: I ran no code and no tests, did not recompute file hashes (I relied on `pass3/inputs/exact-duplicates.md`), did not search `.dev/`, and did not open `tests/skills/test_workflow_remediation.py:4197`.
