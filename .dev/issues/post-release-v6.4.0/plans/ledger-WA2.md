# Ledger WA2 (post-release v6.4.0, user docs batch 2)

## Files changed
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/user-guide/commands.md: header date and tag wording, 41-command count paragraph, "new in 6.4.0" wording (3 places + status lines), pr-submit `--worktree` (syntax, new "Worktree" paragraph, example), implement worker mode (syntax lines, 5 option rows, "Worker mode" paragraph), workflow `--remediate` forced-route sentence, sweep `latest.json`/cadence sentence, spec-panel-stoprule worker syntax line, "at `master`" -> "at tag `v6.4.0`" in two places (help.md "six process levels", reflect option count).
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/user-guide/flags.md: workflow `--remediate` row and Medium-pass sentence, implement 5 worker rows + pointer, pr-submit `--worktree` row (placed after `--frozen-head`, a test pins `--frozen-head` right after `--merge-guard`), closeout `--dispatch` fix and `--handback-clear` row, new Release-Testing and Release flag sections.
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/getting-started/quick-start.md: version 6.1.0 -> 6.4.0.
- Unchanged after check: docs/user-guide/how-we-work.md, docs/user-guide/brainstorm.md, docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md, docs/guides/reflect-cli-tools-guide.md.

## Scan rows applied (re-verified against source at the tag)
- S2-06 (quick-start version; src/superclaude/__init__.py version 6.4.0).
- S2-07, S2-08 (commands.md header and count; 41 commands counted by S2 and the tag).
- S2-09 (coordinator x3 and spec-panel-stoprule wording "new in 6.4.0"; tag-accurate: no 6.2.0 or 6.3.0 tag).
- S2-18, S2-19 (workflow Medium pass; src/superclaude/commands/workflow.md:44,54).
- S2-20 (sweep; src/superclaude/commands/sweep.md:22).
- S2-21 (pr-submit `--worktree`; src/superclaude/commands/pr-submit.md:8,28,40,58).
- S2-22 (implement worker flags; src/superclaude/commands/implement.md:7,48-50,65-69,99-112; refs/unattended.md section 2 and scripts/unattended_report.py:306 REVIEW_CAP = 4).
- S2-23 (closeout `--dispatch` and `--handback-clear` in flags.md; commands.md closeout section was already correct).
- S2-24 (stoprule worker syntax; src/superclaude/commands/spec-panel-stoprule.md:32).
- S2-25 (flag sections for /sc:release and /sc:release-testing; commands/release.md:34-37, release-testing.md:35-38).
- S3 rows naming commands.md/flags.md: X5 (counts: done via S2-08), X2 (workflow cap wording): kept "at most 2 fix cycles" (workflow's own cap, remediation.md:21 R1), not changed.
- Extra, found by me: commands.md said `help.md` "at `master`" and reflect option list "at `master`"; now tag wording. Verified `superclaude reflect run --help` still lists 17 options besides --help.

## Rows declined or not mine
- S2-01..05, S2-26 (CHANGELOG part), S2-27: README.md / CHANGELOG.md, owned by WA4.
- S2-10..13, S2-17: docs/developer-guide/..., owned by WB1.
- S2-14: CHANGELOG.md / docs/releases/v6.4.0.md: WA4 (CHANGELOG), release note not edited.
- S2-15, S2-16: product text under src/ (not edited); see gaps.
- "15 phase 1 commands" and "23 unattended" counts: neither appears in any of my files (grep); no action.
- brainstorm.md:61-62 (S2 UNVERIFIED rows): now verified. `--interactive` refused: src/superclaude/commands/brainstorm.md:155; `quality_tier: skipped` for deep research: brainstorm.md:156. No edit needed.
- how-we-work.md, RELEASE-GUIDE-INSTRUCTIONS.md, reflect-cli-tools-guide.md: S2/S3 say no row; I grepped for stale counts, versions and master wording and found none. Reflect default base `integration` and `--max-fix-iterations` default 2 confirmed live.

## New gaps (not edited)
- Product text: src/superclaude/commands/release-prep.md:14 says "eight named legs"; scripts/release_prep.py:4 says nine. Remedy: edit src, make sync-dev (S2-15).
- Product text: src/superclaude/core/HOW-WE-WORK.md:379 "15 phase 1 commands" vs 13 (S2-16); the plugin mirror must follow byte for byte.
- Product text: src/superclaude/commands/help.md:3,65,73,103 still say "six process levels" while the table has three. commands.md describes this at the /sc:help section.
- commands.md still has "UNVERIFIED" none added. S2 list of unread script bodies (release.sh, promote.sh, file-tests.sh, record.sh, settle.sh terminal, merge-guard.md) was not walked by me either: the release, release-testing and closeout sections were left as S2 judged them OK from command and skill files.
- implement "at most 4 reviews" in my text comes from refs/unattended.md section 2 (`over-cap`: review number outside 1 to 4) and unattended_report.py:306; stated in the doc as the panel's limit.

## Tests run
- `uv run pytest tests/pr_submit tests/commands tests/skills/test_workflow_remediation.py tests/skills/test_implement_unattended.py tests/skills/test_workflow_archive.py tests/docs tests/skills/test_issue_protocol.py tests/cli/reflect/test_docs_cli_parity.py tests/unit/test_cli_install.py tests/recommend -q`: 4627 passed, 17 skipped.
- First run had 1 failure (tests/pr_submit/test_merge_guard_protocol.py::test_the_user_guides_document_the_frozen_head_flag, row order in flags.md); fixed by moving the `--worktree` row after `--frozen-head`; passes.
