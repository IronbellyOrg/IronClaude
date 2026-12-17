# Research: Ponytail default and preserved manual access

- **Topic type:** Code analysis following `/sc:analyze`, standard depth, no depth option
- **Scope:** Shipped user defaults, settings merge, installer tests, installation guide, changelog, and the adjacent Pragmatic subagent hook at `origin/integration` commit `fb5cf075a1aefcda86a0679f71544e0a51fb66e8`.
- **Status:** Static code pass completed; current-pin runtime verification remains open.
- **Date:** 2026-12-17

Codegraph: index_state=fresh, checked_at=2026-12-17T13:18:30Z; degraded: graph:unlisted. Access: cli. Worktree root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. Readiness ran once, with no graph build running and CLI version 1.6.2. Graph lookup tools and Auggie were not exposed, so discovery, scanning and impact tracing used Glob, Grep, Read and read-only git inspection. The graph indexes this older checkout, not the requested remote branch; source differences were checked against `origin/integration` rather than treating the graph as branch evidence.

Template: scaffold copied from `/home/coder/.claude/templates/modularization-template-review/codebase-research_template.md`; the issue-protocol templates directory contains no analysis template. Findings supplies the analysis command's evaluation; Key Takeaways supplies recommendations.

---

## Findings

[CODE-VERIFIED] **Medium, requested behavior not implemented.** The shipped defaults still activate Ponytail at `lite` and leave its plugin enabled. The single production behavior change belongs in the existing mode setting, not plugin removal or a new migration hook. The v5.4.0 pin introduced by PR #1407 must remain unchanged. (`src/superclaude/cli/user_settings_defaults.json` at the checked commit; PR #1407, commit `ce3c7ceac`.)

[CODE-VERIFIED] **Existing-user boundary.** The nested-settings merge only adds keys absent from the user's map. Its one-time Playwright disable rule is separate and must not be copied to Ponytail, since the issue explicitly requires keeping existing `lite`. The plugin installer selects plugins whose setting is exactly true, so keeping Ponytail enabled also preserves its existing installation path. (`src/superclaude/cli/install_user_setup.py:230-288,406-425`.)

[CODE-VERIFIED] **Medium, stale justification.** The subagent hook reads `pragmatic-helper.md`, not `pragmatic.md`. The ladder and its guardrails remain in the full style outside the helper markers. The historical per-subagent token totals and the assumption that every subagent keeps Pragmatic's ladder after Ponytail is off are not valid current evidence. This does not authorize changing Pragmatic, which the issue excludes. The full main-session style still has the table-ending rule, but the helper does not. (`src/superclaude/hooks/scripts/pragmatic-subagent.js:7-15`; `src/superclaude/output-styles/pragmatic.md:38-41,219-254`; `src/superclaude/output-styles/pragmatic-helper.md:1-91`; PR #1313.)

[CODE-VERIFIED] **Size control is existing code, not a proposed repair.** The helper generator copies only marked blocks and rejects results above 9,600 characters. The hook tests require the emitted context to stay below 10,000 characters and explicitly detect accidentally sending the full style. Those are character limits, not token measurements. No new prompt-size mechanism is needed for this issue. (`src/superclaude/cli/pragmatic_helper.py:20-26,38-69`; `tests/hooks/test_pragmatic_subagent.py:57-75,93-106`.)

[CODE-VERIFIED] **Test reach.** Two Ponytail default assertions still expect `lite`; the existing user-choice test preserves `full` and a false plugin setting. Add explicit existing-`lite` preservation coverage, retaining that opt-out coverage and the v5.4.0 pin expectations. Parameterizing existing modes to include `off` and `ultra` is a small way to cover the same merge boundary, not a new behavior. (`tests/cli/test_install_user_setup.py:122-145,179-215,247-305`; PR #1408.)

[CODE-VERIFIED] **Documentation reach.** The installation guide still describes always-on `lite`, includes `lite` in the defaults table, and separately describes manual mode changes, plugin opt-out and the band/ledger behavior. Update the default description and table, add optional migration guidance, and preserve those distinctions. The Unreleased changelog heading currently has no entries; add the new change there without rewriting the historical Ponytail installation entry. (`docs/getting-started/installation.md:448-453,504-547,549-565,591-624`; `CHANGELOG.md:5-7`, read from the checked commit.)

[CODE-VERIFIED] **Plan scope exceeds the issue's one-line description.** The work includes the defaults block, two separate assertions, an existing-user test, at least the guide's mode paragraph and settings table, and a changelog entry. That is more than five edits even before a separate migration paragraph. The issue's instruction that no written plan is needed conflicts with the installed routing rule. (`/home/coder/.claude/HOW-WE-WORK.md:16-19`; the source/test/documentation locations above.)

[UNVERIFIED] **Current vendor hook behavior is not certified.** Only the older plugin exists at `/home/coder/.claude/plugins/cache/ironclaude/ponytail/5.3.3/`. Its activation hook clears the mode and exits on `off`, its subagent hook exits on absent/off mode, and its mode tracker supports manual activation and bare-command fallback to `full`. These are useful old-version evidence, not proof for the shipped v5.4.0 commit. (`hooks/ponytail-activate.js:31-36,176-194`; `hooks/ponytail-subagent.js:17-26`; `hooks/ponytail-mode-tracker.js:105-118,132-155`, all under that older cache.)

## Gaps

- **Blocker for certifying the runtime acceptance criteria:** the current v5.4.0 vendor source and a fresh session using it were not available in this checkout. Glob over `/home/coder/.claude/plugins/cache/ironclaude/ponytail/` found only 5.3.3. This worker made no external-repository GitHub call and downloaded or executed no vendor code. The guide says its behavior was checked for v5.4.0, but documentation is not a substitute for this missing source/runtime check. A later verification must inspect the actual pinned hooks, start with the default off, check session and subagent context, and activate Ponytail manually.
- **External deployment claim not checked:** the issue's Coder image paths, commit `5c1a684e`, once-per-version installation behavior and retention-only managed settings are outside the supplied IronClaude repository evidence. Their present state is Not known yet. Do not treat the issue's historical Coder snapshot as a new deployment verification.
- **No new efficacy measurement:** the old byte/token estimates, overlap percentages and debate scores do not establish present behavior or quality. The historical vendor benchmark files were read in the older cache; their results do not test this configuration. The optional three-task comparison is not one of the required acceptance criteria and its pass margin is Not known yet.
- **No executed verification:** no tests, build, lint, synchronization, new Claude session, migration command or paid model comparison ran. This is a read-only static pass. No source, installed settings, GitHub state or git index was changed.
- The 122-entry PR result did not hit the PR-level limit, but many individual changed-file arrays contain exactly 100 paths. All titles and supplied file paths were screened; the full supplied default-branch commit log and a path-limited git history were used to avoid assuming those arrays were exhaustive. No post-creation commit in the targeted history implemented Ponytail-off defaults.

## Key Takeaways

1. Keep the requested outcome: set only the default mode to `off`, keep the plugin enabled, preserve existing choices and the current pin, and do not change Pragmatic or band/ledger behavior.
2. Use a checked written plan for the complete edit scope, rather than the issue's stale one-line shortcut. The change is one installation/defaults area despite reading adjacent hook code; it is not a cross-subsystem implementation or a data migration.
3. Update the two default expectations, cover existing `lite` explicitly, update the guide and Unreleased notes, then run the issue's named installer tests and repository regression checks in the implementation worktree. This pass does not claim those checks passed.
4. Verify the actual v5.4.0 hooks and fresh-session behavior before marking the session/subagent and manual-activation criteria complete. Include absence of Ponytail rules when off and successful manual activation; do not require all plugin features to stop.
5. Treat the old claim that Pragmatic supplies every subagent with the same simplicity ladder as obsolete. Record that quality risk without broadening this issue to restore or trim Pragmatic.
6. Estimated implementation and validation effort: 6 hours, medium under the claim rubric. Working allowance: 1 hour to recheck the pinned behavior, 1 hour for defaults and tests, 1.5 hours for documentation and notes, 1.5 hours for fresh/existing-profile checks, and 1 hour for regression execution and result review. This is an estimate, not measured elapsed time; the optional benchmark is excluded.
