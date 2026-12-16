# Ledger WA4 (README.md, CHANGELOG.md) - /sc:post-release v6.4.0

Status: complete. Tree == tag v6.4.0 (f06c16c61). Baseline B = 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998.
Scratch: /tmp/pr-640/work/WA4/ (README and CHANGELOG before and after copies).

## Files changed

- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/README.md: 7 surgical edits (Highlights, upgrade paragraph, pipx tag, release-notes links, coordinator groups, Unreleased wording, release-flow bullet).
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/CHANGELOG.md: 2 corrections in the existing 6.4.0 entry and 11 added or extended entries under `## [6.4.0] - 2026-12-15` (`[Unreleased]` untouched, no heading renamed or removed).

Not touched: docs/releases/v6.4.0.md, src/, .claude/, tests/.

## README.md edits (scan row -> change)

- S1-52 (low), S1-50, S2-04, S3 R4: Highlights bullet and "Key workflow areas" bullet now say coordinator support is new in 6.4.0 and name `asks`, `contract`, `estimate`, `engine`. Verified: `uv run superclaude --help` at the tag lists all four; src/superclaude/cli/main.py:597-599 registers `engine`.
- S1-47, S2-03, S3 R1: saved-copy parenthesis now "releases up to 6.1.0 save copies of commands, rules and output styles only; from 6.4.0 core, agent and template files are saved too". Verified: src/superclaude/cli/install_keep.py:1-8 at the tag lists core, agent and template; the v6.1.0 copy of that file does not.
- S1-48, S2-01, S3 R2: `@v6.1.0` -> `@v6.4.0` (`git tag -l 'v6.*'` = v6.0.0, v6.1.0, v6.4.0).
- S1-49, S2-02, S3 R3: "`master` after 6.1.0 (untagged) also removes nine agents" -> "6.4.0 removes nine agents (no 6.2.0 or 6.3.0 was tagged)"; 6.4.0 release notes link added before the 6.1.0 and 6.0.0 links (docs/releases/v6.4.0.md exists).
- S1-51, S2-05, S3 R5: Documentation map line now says 6.4.0 is the first release after 6.1.0 and `[Unreleased]` covers changes after the latest tag (CHANGELOG `[Unreleased]` is empty).
- S2-27 (optional, low): one bullet under "In Claude Code" naming the release flow `/sc:release-prep`, `/sc:release-testing`, `/sc:release`, then `/sc:post-release`, never a worker, link docs/developer-guide/release-procedure.md (exists).
- Counts (41 commands / 45 agents / 33 skills / 20 CLI groups): README.md contains none of these numbers, so nothing to change. No scan row names a README count.
- Dependency: README links to docs/user-guide/cli-groups.md for `engine`; at my last check that file holds 3 mentions of `superclaude engine` (WA1 added the section).

## CHANGELOG.md edits (each re-read against code or a commit at the tag)

Corrections to existing text:
1. Line 9: "three command groups (asks, contract, estimate)" -> "four ... (asks, contract, estimate, engine)" (S1-45). Verified: main.py:599.
2. Launch-level guard entry, version stamp sentence (S2-14): "reads 5 at master commit 51f0c9a1" -> "then 6 for issue 1268, which added staging to the protected branches ... reads 6 at tag v6.4.0". Verified: src/superclaude/hooks/scripts/launch-level-guard.sh:10 = 6; the same line at B = 5; commit 8831e170a (issue 1268).

Added or extended (all under 6.4.0):
3. Launch-level guard entry, new bullet on `staging` (S2-26, S3 X7, S4 row 16): guard `identity-floor` line launch-level-guard.sh:873, pre-push hook version 4 (was 3) with `L2_PROTECTED` including `refs/heads/staging` (launch-level-pre-push.sh:19), `/sc:git` PROTECTED_BRANCHES (vcs_rules.py:36, refs/safety.md:7), `.github/branch-roles.conf`, the three workflow branch lists (test.yml:5,7; boundary-guard.yml:27; contract3-generator-constraint-lint.yml:25), `.github/rulesets/protect-staging.json`. I did not claim whether the branch exists on origin (not verifiable at the tag).
4. New `### New command-line group: superclaude engine` (S1-46, S1-02, S3 X4/X7): tick and status behaviour, exit codes, modules, cadences. Verified: engine/cli.py:38-137, engine/registry.py:13-17, sweep/module.py:382-389 (300 s), coord_watch/module.py:145-158 (needs sweep), asks/module.py:98-110 (orca-automation), coord_watch/policy.py:29 (`coord-watch`), engine/worker.py:561-586 (`skipped_overlap`, `nothing_due`, `ran`). Issues 1210, 1324, 1347 from commits 0c918ee00, 0f7f96ccd, fee220705.
5. New `### Changed: superclaude sweep, asks and issue-watch` (S1-46): 7-day Run ledger cutoff (sweep/ledger.py:101-117, sweep/commands.py:578-583), 4 MiB whole read and 32 MiB backward scan (sweep/probes.py:119-128), `ask_coverage.excluded_rows` (sweep/report.py:25, sweep/classify.py:1083-1100), quiet tick 30 min (sweep/module.py:147-152, 211-218), asks default Run `COORD-<repo>` (asks/commands.py:50-93) and `coverage_excluded` (asks/store.py:14), issue-watch operation id (commit fc3ceef8a), launch-account default false -> true (issue_watch/cycle.py:133 vs B), status discovery and skip counts (cycle.py:2446-2519). Issue numbers from commit messages.
6. New `### /sc:pr-submit: the draft merge guard ... --frozen-head and --worktree` (S2-26, S3 X7): from commands/pr-submit.md lines 8, 57-59, 85-98; commits b3e4229fc, bce0ba6ff, 1a22ee509 (issues 1047, 1276, 1366).
7. New `### Review loops: the cap is 3 fix cycles (4 reviews)` (S2-26, S3 X7, S1 C20): output-styles/pragmatic.md:320, review/merge_cmd.py (`--cap` default 4, `--round` help 1 to 4), review/ledger.py:63,149, stoprule.py:1951, unattended_report.py:306, commit 742d58c58 (issues 733, 1350). Also records the `/sc:workflow` Wave 4R change (commands/workflow.md:54, commit 4838ec1a0, issue 1319) with its own cap of 2 unchanged.
8. New `### /sc:implement --unattended` (S2-26): commands/implement.md "Unattended mode" section and skills/sc-implement-protocol/refs/unattended.md; commit 4603c338c (issue 733). I left out "no Orca call" because the skill text contradicts itself (gap 4).
9. New `### Worker Stop guard` (S3 X7): hooks/scripts/worker-stop-guard.sh (version 3, mode resolver lines 70-100, decisions.jsonl, enforce block text), hooks/hooks.json:191-198, cli/install_hooks.py:104; absent from v6.1.0 (`git ls-tree` and hooks.json grep = 0). Issues 950, 1305.
10. New `### Pragmatic output style: helpers get a helper-sized copy` (S3 X7): output-styles/pragmatic-helper.md (9,486 chars; pragmatic.md 36,122 chars at the tag), cli/pragmatic_helper.py:20 (limit 9,600), hooks/scripts/pragmatic-subagent.js:7. Issue 1273 (commit d23d1e14f).
11. New `### ccsession: Orca tab files ... are forgotten` (S2 ccsession row): skills/ccsession-tag/ccsession:744-773, 807; commit cc33050b0.
12. Closeout entry, new bullet (S2-26): terminal release after a done closeout and `--handback-clear` (commands/closeout.md:9,37-38,66,77; skills/sc-closeout-protocol/SKILL.md:67). The `--entry-key` removal is not mentioned: the flag never shipped in a tag.
13. /sc:post-release entry (issue 1386) re-verified, no change needed: skills/sc-post-release-protocol/scripts/resolve.py (subcommands tag, lineage, baseline, stub, finish; TAG_OK, TAG_DIFFERS, TAG_BAD_NAME; `.new` pair), templates/post-release-manifest.json:2-4 (schema 2, status, lineage), commands/post-release.md STOP rules and never-as-worker line 86, templates folder holds no guide templates.

Style: added entries follow the file's `### <title> (issue N)` heading plus `-` bullets; no em dashes or en dashes.

## Scan rows declined or only partly applied

- S1-46 "asks: 90 s check budget": not applied. Not verified as a delta item: asks/net.py:20 `PRECHECK_TIMEOUT_S = 120`, asks/module.py:103 `timeout_s=120.0`; relay.py:39 only mentions the sweep's own 90 s budget.
- S1-50 wording "coordinator support since 6.1.0": declined. The groups first appear in the 6.4.0 tag (v6.1.0 has no asks, contract or estimate), so README says "new in 6.4.0" (as S2-04 proposed).
- S3 R4 wording "an engine whose tick nothing runs yet": declined. The package does not start the tick, but docs/developer-guide/sweep-engine-runbook.md:22 records a host cron line running it since 2026-12-14. CHANGELOG says "a cron line on the host does".
- S3 R5 wording "covers changes after 6.4.0": replaced by "after the latest tag" (S1-51), which stays true after the next release.
- S2-26 items not added (outside the assigned list; each needs more reading): adversarial 30-criterion rubric and `validate_scoring.py`; coordinator merge-gate review rule; sweep cadence and `latest.json` beyond the quiet tick.
- S4 rows: none names README.md or CHANGELOG.md for an edit.

## New gaps found (workstream, gap, evidence, remedy)

1. A (release note): docs/releases/v6.4.0.md still says "three new command groups" (lines 2, 54, 65, about 82), says "Launch-level guard (version 2)" at line 97 with no note that the stamp is 6, and omits engine, the review cap, the Stop guard, the pr-submit flags and merge guard, `/sc:implement --unattended` and `staging` protection. Not edited (published). Remedy: owner decides whether to amend the note or point readers to CHANGELOG.md.
2. A (release notes folder): docs/releases/v6.3.0.md exists (title "six new commands, three new command groups ...", dated 2026-12-14, commit 33e95433b "prepare 6.3.0") but no v6.3.0 tag exists and CHANGELOG says none was tagged. Remedy: owner decides to delete it, mark it unreleased, or fold it into v6.4.0.md.
3. Product text, not edited: src/superclaude/skills/sc-implement-protocol/refs/unattended.md:27 says to still send `worker_done` while line 146 lists "any Orca call" as forbidden (commands/implement.md repeats the second); and src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:248 `CAP_SENTENCE` still says "2 fix cycles (3 reviews)" while pragmatic.md:320 says 3 (4 reviews) (plan seed, restated). Remedy: product owner reconciles.
4. (same as 3, first part) the Orca-call contradiction is why the implement entry omits "Orca call".
5. Carried forward (plan seeds): PROJECT_INDEX 4.3.5, VERSION 3.7, package.json 4.1.7. README.md:224 already discloses the PROJECT_INDEX age.

## Tests

Command, same before and after: `uv run pytest tests/docs tests/pr_submit/test_conflict_sync_protocol.py tests/commands/test_worktrees_command.py tests/release_prep tests/audit/test_full_docs_audit.py tests/skills/test_post_release_contract.py -q -p no:cacheprovider`
These are the tests that read the real README.md or CHANGELOG.md (tests/docs/test_post_release_docs.py, tests/docs/test_retired_docs_absent.py, tests/pr_submit/test_conflict_sync_protocol.py, tests/commands/test_worktrees_command.py) plus the release-prep and post-release suites that touch the changelog format.
- Before (README.md and CHANGELOG.md temporarily replaced by `git show v6.4.0:` copies, then restored and compared byte for byte): 673 passed, 1 skipped.
- After (my edits): 673 passed, 1 skipped.
Not run: the full suite (other writers edit docs in parallel; that is the orchestrator's gate).
