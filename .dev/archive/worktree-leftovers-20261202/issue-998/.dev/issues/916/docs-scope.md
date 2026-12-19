# Issue 916, follow-up: text made stale by moving the 12 sonnet agents to claude-gw-tier1b

Date: 2026-12-01. Repo: IronbellyOrg/IronClaude. Branch: clayphi/issue-916-docs, local only, started from clayphi/issue-916-tiers (pull request 1020, not merged yet; its branch is not touched). Base for the later pull request: integration, after 1020 is merged and this branch is rebased onto origin/integration.

## Why

Pull request 1020 moves the 12 agents that said `model: sonnet` to `model: claude-gw-tier1b` (audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser). Some text outside that pull request's edit list now says the old thing. This follow-up corrects only that text.

## Scope (documentation only, no behaviour change)

1. `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, the paragraph at line 68 ("Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID ... the other agent, skill and command files that have a frontmatter `model:` line name an alias"). After 1020 it is false: the 12 agents above also pin `claude-gw-tier1b`, and 32 agents say `inherit`. Rewrite it so it says the issue workers, the issue judges and those 12 agents pin a picker ID, the two `opus` owner exceptions and any remaining alias agents name an alias, and the rest say `inherit`. Read the test first (allow-lists and the rule for ordinary agents) and state only what it enforces.
2. The cleanup-audit text that calls the audit agents Sonnet. Eight lines in three files: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` lines 68, 95 and 114; `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` lines 77, 78 and 79; `src/superclaude/commands/cleanup-audit.md` lines 46 and 56. Replace "Sonnet" with wording that stays true when the model changes, for example "the model set in the agent file" or plain "audit agents". Do NOT write a picker id (for example `claude-gw-tier1b`) in these files: `test_tier_ids_appear_only_in_allowed_paths` rejects picker ids outside the allowed paths. Read each line and change only what the move makes false; keep every other word.
3. `tests/skills/test_model_alias_policy.py`, `test_cleanup_audit_docs_match_the_audit_scanner_pin`: it only rejects the word "Haiku" in those cleanup-audit files. Make it also reject "Sonnet" (same file list), update its docstring, keep the name. It must fail on the pre-edit text of item 2 and pass after it.
4. `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 414 (the paragraph beginning "The optional `model:` field"): it says the test requires `opus`, `sonnet`, `haiku` or `inherit` except the allow-listed issue workers. Read the test and the agent files, then make the sentence true: ordinary agents may also name a known ccsession tier picker id (the 12 agents above do), the issue workers and judges and the two `opus` exceptions are allow-listed, and the plugin copies carry their source's model line (the parity test from pull request 1020). Keep the last two sentences (the Agent call's `model` parameter and the rule for skills).
5. Report only, no edit: `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 11.3 (around lines 1219-1233) picks a model class for `confidence-calibrator` per call, and section 7.1 starts `reflect-reviewer` with per-call model aliases. A per-call model beats the agent file, so those two paths do not use tier 1b. That is a design choice of the reflect protocol, not stale text, and changing it would change behaviour. The plan must leave both sections as they are and the pull request description must list this as a decision for the owner.

## Constraints

- Edit only the files named in items 1 to 4, and `.dev/issues/916/` for evidence. Any `plugins/superclaude/` mirror of an edited file is synced by the repository's own sync step if one exists; check with `grep -rl` before assuming there is none.
- No picker id and no undated native model id is added to the cleanup-audit files, the developer guide or any text outside the allowed paths.
- Do not touch the 1020 branch, any agent file, any `model:` line, `effort:`, `tools:` or `permissionMode:` line.
- Edit `src/superclaude/`, never `.claude/`. Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`.
- Local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, the tests that cover the cleanup-audit and issue-protocol text (find them with grep on the file names), `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`. Use an empty `XDG_CONFIG_HOME` for pytest and `uv run --with ruff pytest` for tests that call `python -m ruff`.
- Commit locally on `clayphi/issue-916-docs`. Do not push. Do not open a pull request. Do not merge.

## Outside the plan (done by the agent afterwards)

When 1020 is merged: rebase this branch onto origin/integration, re-run the gates, then open the pull request with `/sc:pr-submit --monitor 3` and handle every review comment. Until then the branch stays local.
