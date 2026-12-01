persona: refactorer
model_class: opus
reviewer_confidence_self_reported: 0.8

# Reviewer 3 (refactorer): pre-execution audit of the issue 916 plan

## Verdict

FAIL. One Blocking finding (F1). The 32 files are the right ones, the order works, and the only plugin mirror check is handled.

## Findings

F1. Blocking (Decision). Plan line 32 (acceptance) and line 28 (caller list); `artifacts/codegraph-grounding.md:22-26`. Task 1 requires the inventory to say only `merge-executor` among the 32 has a caller that can override `model: inherit`. False: (1) `troubleshoot-analyst`: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406` ("preserve its ... model override"), `:414` ("If `--models` overrides per-tier, apply"), flag defined at `src/superclaude/commands/troubleshoot.md:55`. (2) `implement-retry-adviser`: `src/superclaude/skills/sc-implement-protocol/refs/retry.md:71`, `:172`, `:176-179` (advisers launch on `opus` or their rung's alias); `docs/reference/model-aliases.md:180` confirms. Consequence: the executor either writes a false "no other override" or fails the check; the inventory is wrong about 2 of the 32 changed agents; the live proof could pick one of them and get a wrong result. Fix: add both callers to line 28 and change line 32 to name `merge-executor`, `troubleshoot-analyst` and `implement-retry-adviser`.

F2. Medium. Plan line 132 (Task 11 test run) covers only `tests/skills`, `tests/agents`, `tests/commands`. About 16 files in `tests/audit/` read `rf-qa.md`, `rf-qa-qualitative.md`, `rf-team-lead.md`, `rf-analyst.md` and their `.claude/agents/` copies; `tests/troubleshoot/test_diagnostic_worker_contract.py:33-43` checks the `troubleshoot-analyst` frontmatter; `tests/unit/test_cli_install.py`. Spot checks show no break (`test_severity_floor_unweakened.py:145-151`, `test_dnsp_all_agents_fail_bypass.py:376-394` find text by heading/anchor; `assert_profile` accepts an extra key). A break would first show in CI, which runs the full suite (`.github/workflows/test.yml:47`).

F3. Medium. Plan lines 104 and 132. CI runs `ruff format --check src/ tests/` (`.github/workflows/test.yml:106`; pre-commit hook `.pre-commit-config.yaml:126-134`); the plan runs only `make lint` (`ruff check .`, `Makefile:48-50`), which does not check formatting. The new test could pass every plan check and fail CI on formatting.

F4. Note. Plan lines 75, 81, 97: "Depends on" lines are incomplete (Task 6 depends only on Task 1 but its `grep -L` check needs Tasks 2 to 5; Task 8 depends only on Task 6 but needs Tasks 2 to 6). `/sc:implement` runs tasks in file order (`sc-implement-protocol/SKILL.md:97`, `:115`), so no effect when run.

F5. Note. Plan line 110: Task 9 says to read "line 17" of `docs/reference/model-aliases.md` first; line 17 is about launcher tier access. Lines 3, 50, 150 mention issue 916's migration. Only the pointer is wrong.

## What I checked

The 32 files (50 files, 49 agents, 17 with a model line, 32 match Tasks 2 to 6; every agent starts with `---`, no CRLF, no nested `model:` key); the completeness test can work (`_frontmatter_value`/`_frontmatter_model` at `test_model_alias_policy.py:117-130`, `inherit` in `ALIASES` line 24, README excluded because it has no frontmatter); plugin copies (only `test_task_workspace_lifecycle.py:919-922` and `test_workflow_reviser_readonly.py:52-54` require byte equality; `make verify-sync` `Makefile:166-279` does not compare plugin copies); Task 10 grep matches exactly 12; `tools:` lines are YAML lists so a trailing `model: inherit` keeps the frontmatter valid; repository staging rules agree with CLAUDE.md. Not finished [INFERRED]: other callers passing a per-call model to the rest of the 32 (rf-*, deep-research); full bodies of `tests/audit` tests; issue 932 and HTTP 400 facts in Task 10.

reviewer_model_self_report: opus-class
