# Reviewer 3 card (refactorer, opus)

Saved by the orchestrator from the reviewer's returned message (F1 to F6 from the first message, F7 onward from the resent tail).

## Findings

**F1. Blocking (Decision). Affected action: the Task 8 acceptance check.** The Task 8 grep cannot see the line-50 sentence it is meant to remove. Line 50 says "waiting for issue #932". The pattern `waits? for` matches only "wait for" or "waits for", and none of the other alternatives match line 50 either. So the grep prints nothing even if line 50 is never rewritten, while spec item 4 requires that sentence to be rewritten.
- Evidence: plan TASK-WF-tiersScope-20261201-064958.md:107; docs/reference/model-aliases.md:50; source.md:18.
- Fix: change the pattern to `wait(s|ing)? for \[?issue #?932`. That changes the check, which then fails until line 50 is fixed.
- Confidence: 0.7.

**F2. Medium (follow-up candidate).** Line 39 of the page says the "cleanup-audit pin ... guards remain unchanged". Task 3 changes what that guard expects, so line 39 becomes false. Line 45 says "No production model field changes here", which reads as stale once 13 model fields change. Task 8 points the executor at lines 3, 33, 50 and 194 only, and its checks do not cover lines 39 or 45. The spec names only the sentences pull request 979 added, so nothing named depends on these two lines.
- Evidence: docs/reference/model-aliases.md:39, :45; plan:104, :107.
- Fix: add lines 39 and 45 to Task 8's reading list.
- Confidence: 0.6.

**F3. Medium.** The plan allows edits under `src/superclaude/agents/` only. The spec allows all of `src/superclaude/`. Three cleanup-audit texts still describe the five audit agents as "(Sonnet)". After Task 3 the test meant to keep those docs in line with the audit-scanner setting only checks that they do not say "Haiku", so it still passes while the docs say Sonnet and the agent names tier 1b. The plan's narrower scope stops anyone from fixing this.
- Evidence: plan:21 vs source.md:25; src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68, :95; src/superclaude/commands/cleanup-audit.md:46; tests/skills/test_model_alias_policy.py:323-330.
- Graded Medium, not Blocking: tier 1b's first model is a Sonnet model in this workspace, so the text is stale rather than plainly false.
- Confidence: 0.5.

**F4. Medium, consumer-unknown. This is about the spec's premise, not a gap between the plan and the spec.** The spec says "behaviour does not change: `sonnet` resolves to `claude-gw-tier1b`". That holds only inside a ccsession tier workspace. Outside one, `sonnet` keeps Claude Code's own default, and an agent pinned to a gateway tier stops with E-TIER-UNAVAILABLE, as the test file's own comment says about the issue workers. The issue-worker pins carry that warning on the docs page; Task 8 adds no such warning for the 12 newly pinned agents. The exact failure for these 12 agents is UNVERIFIED.
- Evidence: source.md:7; docs/reference/model-aliases.md:17; tests/skills/test_model_alias_policy.py:26-28.
- Fix: decide whether the docs should state this limit.
- Confidence: 0.5.

**F5. Medium (follow-up).** The developer guide says the policy test allows only `opus`, `sonnet`, `haiku` or `inherit` in agent files, apart from the issue workers. It was already out of date since pull request 935. After this change, 12 ordinary agents contradict it directly. The file is outside both the spec's and the plan's edit lists.
- Evidence: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414.
- Confidence: 0.7.

**F6. Medium.** The new plugin-parity test has no guard for finding zero files. If `plugins/superclaude/agents/` is moved or renamed, the test finds nothing and passes. The repo's other parity tests guard against this.
- Evidence: plan:91 says "hard-codes no count" but asks for no non-empty check; tests/agents/test_tavily_tool_parity.py:51 (`assert files, "... (vacuous; M1)"`).
- Fix: add `assert files`.
- Confidence: 0.6.

**F7. Note.** The plan drops the spec's "(README excluded)" from the new test. There is no plugin README today, and a future one would compare "no model line" with the source README's "no model line", so the outcome is the same. Evidence: source.md:16; plan TASK-WF-tiersScope-20261201-064958.md:91. Confidence 0.8.

**F8. Note.** Task 1 drops the spec's instruction to re-check `refs/retry.md` lines 187 and 189. Those lines are for `implement-retry-adviser`, which is not one of the 12, so nothing changes. The plan also adds the plugin skills and commands folders to the sweep; that only finds more, so it is harmless. Evidence: source.md:17. Confidence 0.7.

**F9. Note (reuse).** Task 1 writes a new sweep script. The part-1 script already runs the same per-name sweep over skills and commands, and could be reused with the 12 names plus `src/superclaude/cli`. Evidence: .dev/issues/916/sweep-callers.sh:2-5. Confidence 0.6.

## Checked, no defect
- The 12 `model: sonnet` sources each have exactly one `model:` line. The counts of 32 `inherit` sources and 52 agent files with a model line are right, and the final staged count of 33 (12 + 1 + 20) is right.
- The parity test would pass after Tasks 2 to 6:
  - `plugins/superclaude/agents/` holds 22 `.md` files plus `__init__.py` and no README, and every plugin file has a source with the same name.
  - All plugin files use plain line endings and start with `---`.
  - Only `implement-retry-adviser` (inherit) and `workflow-reviser` (sonnet) have a model line today.
  - All 20 sources named in Task 6 say `inherit`, and no file on either side has a nested `model:` key that `_frontmatter_model` could misread.
- The only test asserting `sonnet` for these agents is test_model_alias_policy.py:325, which the plan handles. The two byte-equality tests (for `workflow-reviser` and `implement-retry-adviser`) are handled.
- The `pm-agent` allow-list in test_review_severity_rule.py matches by line text, not line number, so an added frontmatter line does not break it. The `pm-agent` checks in test_help_text_fixes.py are also unaffected.
- `test_tier_ids_appear_only_in_allowed_paths` scans `src/` only, and `src/superclaude/agents/` is allowed there.
- No hash of any of these agent files is pinned. The install code and `scripts/build_superclaude_plugin.py` do not read model lines or compare plugin copies with sources, and `make verify-sync` compares `src/` with `.claude/` only.
- The plan's line numbers are right: test lines 325 and 186, doc lines 3, 33, 50 and 194 (the plan rightly replaced the spec's stale 150 with 194). Every test folder the plan names exists.

## Self-assessed confidence
0.7
