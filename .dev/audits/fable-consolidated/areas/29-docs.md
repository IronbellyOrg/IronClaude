# Area 29: Documents outside `docs/testing`

Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written 2026-12-25). This file holds 95 statements of the three audits about 72 files or subjects: audit 1 (cleanup audit of 2026-12-23) 30, audit 2 (code review of 2026-12-25) 4, audit 3 (three-pass cleanup audit of 2026-12-25) 61. Each statement appears here and nowhere else in the report.

Sub-issue: see CONSOLIDATED.md (Low, feature). Issue text: `.dev/audits/fable-consolidated/issues/29-docs.md`.

Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.

### `docs/agents/pm-agent-guide.md`
Audits: 1, 3 · statements: 2 · strongest grade: high · Agreement: audits 1 and 3 agree (both ask for a look).
Re-read for this report (VERIFIED): Line 5 points at `superclaude/agents/pm-agent.md`, a path that does not exist (the file is under `src/superclaude/agents/`). The three 'auto' claims were not checked.
- **C-1456** · audit 3 (Pass 1 and Pass 2) · high · `docs/agents/pm-agent-guide.md` · FLAG: STALE and BROKEN REFS. A developer should delete it (the agent file already holds the content) or fix line 5 and the three "auto" claims. A side-by-side diff with `src/superclaude/agents/pm-agent.md:540-680` would settle whether anything is unique to the guide. (full profile: `.claude-audit/pass2/batch-02.md`) *[VERIFIED for this report (see the re-read line above)]*
- **C-0103** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 52)) · look at · `docs/agents/pm-agent-guide.md` · detail guide for the project-manager agent; zero references; points to outdated path `superclaude/agents/pm-agent.md`. *[NOT RE-READ by this report]*

### `docs/designs/prd-spec-flag.md`
Audits: 3 · statements: 1 · strongest grade: high · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): The document describes a `superclaude prd` command; `src/superclaude/cli/prd` does not exist.
- **C-1457** · audit 3 (Pass 1 and Pass 2) · high · `docs/designs/prd-spec-flag.md` · FLAG: STALE and BROKEN REFS: the doc describes a CLI that does not exist. A developer should either add a "Historical: the `prd` CLI was removed" banner or delete it and reword `docs/designs/sc-issue-command.md:452`; the release note or commit that removed `superclaude prd` would settle which. (full profile: `.claude-audit/pass2/batch-03.md`) *[VERIFIED for this report (see the re-read line above)]*

### `docs/designs/spec-panel-review-loop.md`
Audits: 1, 3 · statements: 2 · strongest grade: high · Agreement: audits 1 and 3 agree (both ask for a look).
Re-read for this report (VERIFIED): Line 3 says 'Design only (nothing implemented)' while `src/superclaude/commands/spec-panel.md` and the stop-rule skill exist.
- **C-1458** · audit 3 (Pass 1 and Pass 2) · high · `docs/designs/spec-panel-review-loop.md` · FLAG: STALE and BROKEN REFS: the design shipped but its status line says nothing was built, and it names two files that no longer exist. A developer should replace line 3 with a "Historical: shipped, see `src/superclaude/commands/spec-panel.md`" banner (the form `docs/designs/orchestrator-mode.md:3` uses). Three release-test reports have raised this without a decision. (full profile: `.claude-audit/pass2/batch-03.md`) *[VERIFIED for this report (see the re-read line above)]*
- **C-0108** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 05)) · look at · `docs/designs/spec-panel-review-loop.md` · Design record; outside itself, only generated post-release records under `docs/testing/` mention it. *[NOT RE-READ by this report]*

### `docs/dev/migration-skill.md`
Audits: 3 · statements: 1 · strongest grade: high · Agreement: only audit 3 names this file.
Re-read for this report (UNVERIFIED): Lines 3-6 describe the bare-review migration in the present tense. Whether the legacy scripts are gone everywhere was not checked beyond `t2_normalize.py`, which is gone.
- **C-1459** · audit 3 (Pass 1 and Pass 2) · high · `docs/dev/migration-skill.md` · FLAG: STALE and BROKEN REFS: the migration is over but the doc speaks in the present tense about legacy shell scripts that are gone. A developer should rewrite the status block to "migration complete; the hook stays as a parity check", or retire the doc together with the hook and fix the three referrers. Whether the narrowed hook is still wanted, now that `make verify-sync` covers the skill, settles it. (full profile: `.claude-audit/pass2/batch-03.md`) *[UNVERIFIED: see the re-read line above]*

### `docs/developer-guide/git-standards-protocols.md`
Audits: 3 · statements: 1 · strongest grade: high · Agreement: only audit 3 names this file.
Re-read for this report (UNVERIFIED): The file links other documents by relative paths such as `../10_development_process.md` (line 52). The six missing targets were not checked one by one.
- **C-1460** · audit 3 (Pass 1 and Pass 2) · high · `docs/developer-guide/git-standards-protocols.md` · FLAG: STALE and BROKEN REFS: it documents another project's process, both indexes say not to follow it, and six of its link targets do not exist. Recommended action: delete it and remove `docs/developer-guide/README.md:76` and `documentation-index.md:46`. I did not mark it DELETE because no single successor file covers the same sections and three release reports have left it as an owner decision. (full profile: `.claude-audit/pass2/batch-03.md`) *[UNVERIFIED: see the re-read line above]*

### `docs/generated/contributor-knowledge-base/contributor-workflow.md`
Audits: 1, 2, 3 · statements: 3 · strongest grade: high · Agreement: audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict.
Re-read for this report (VERIFIED): Line 32 gives the command `make dev`; the Makefile has no `dev` target.
- **C-1461** · audit 3 (Pass 1 and Pass 2) · high · `docs/generated/contributor-knowledge-base/contributor-workflow.md` · FLAG: STALE and BROKEN REFS: it gives a setup command the Makefile does not have, and the maintained `CLAUDE.md` already covers the same ground. Decide with the bundle; if the bundle is kept, this page is the first to fix. (full profile: `.claude-audit/pass2/batch-03.md`) *[VERIFIED for this report (see the re-read line above)]*
- **C-1111** · audit 2 (code review, plugins-docs L13) · low · `docs/generated/contributor-knowledge-base/contributor-workflow.md:32` · Generated contributor guide lists a missing make target and a missing test folder. Evidence: `make dev`. Why: The 'Setup and verification' block tells the reader to run 'make dev', which the Makefile does not define, and lines 22 and 40 use 'uv run pytest tests/pm_agent/ -v' although tests/pm_agent does not exist. The page says its sources are the Makefile and CLAUDE.md, and neither contains these. Fix: Replace 'make dev' with 'make install' and the pytest path with one that exists, or regenerate the page. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-0114** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/contributor-workflow.md` · Linked only inside the stale generated bundle (`README.md:12`). *[NOT RE-READ by this report]*

### `docs/mcp/mcp-optional-design.md`
Audits: 1, 3 · statements: 2 · strongest grade: high · Agreement: audits 1 and 3 agree (both ask for a look).
Re-read for this report (UNVERIFIED): The section 'PM Agent Without MCPs' starts at line 57. The claims about missing folders and the Japanese headings were not checked.
- **C-1462** · audit 3 (Pass 1 and Pass 2) · high · `docs/mcp/mcp-optional-design.md` · FLAG: STALE and BROKEN REFS: the install paragraph is current but the "PM Agent Without MCPs" part describes folders that do not exist and behaviour the agent definition denies. A developer should cut lines 57-120 or rewrite them against `src/superclaude/agents/pm-agent.md`, and translate the Japanese headings and comments, since every other page in `docs/` is English. (full profile: `.claude-audit/pass2/batch-03.md`) *[UNVERIFIED: see the re-read line above]*
- **C-0120** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 54)) · look at · `docs/mcp/mcp-optional-design.md` · Design note on optional MCP use, partly Japanese; only `.dev/` records mention it. *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-1062.md`
Audits: 3 · statements: 1 · strongest grade: high · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): Line 9 points at `.dev/reflect/pre-designSpec-20261211174528/REPORT.md`, which is not in this checkout. Whether the worktree is retired was not checked.
- **C-1463** · audit 3 (Pass 1 and Pass 2) · high · `docs/memory/reflect/deviation-patterns-issue-1062.md` · FLAG: STALE and BROKEN REFS: no `issue-1062` folder on this machine (S3), and line 9 points at `.dev/reflect/pre-designSpec-20261211174528/REPORT.md`, which is not in this checkout. Action: the owner decides on pruning; confirming that issue 1062 is closed and its worktree retired settles it. (full profile: `.claude-audit/pass2/batch-04.md`) *[VERIFIED for this report (see the re-read line above)]*

### `docs/memory/reflect/deviation-patterns-issue-610.md`
Audits: 3 · statements: 1 · strongest grade: high · Agreement: only audit 3 names this file.
Re-read for this report (UNVERIFIED): Line 4 points at a report under `.dev/reflect/pre-issue-610-20261126032134/`. Its absence and the state of the worktree were not checked.
- **C-1464** · audit 3 (Pass 1 and Pass 2) · high · `docs/memory/reflect/deviation-patterns-issue-610.md` · FLAG: STALE and BROKEN REFS: no folder named `issue-610` exists on this host and the review report it points to is missing; confirm the worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) *[UNVERIFIED: see the re-read line above]*

### `docs/swarm/post-release-metrics.md`
Audits: 1, 3 · statements: 2 · strongest grade: high · Agreement: audits 1 and 3 agree (both ask for a look).
Re-read for this report (UNVERIFIED): `docs/swarm/README.md` does not name the file. The unfilled placeholders and the two dead citations were not found by a pattern search and were not read.
- **C-1465** · audit 3 (Pass 1 and Pass 2) · high · `docs/swarm/post-release-metrics.md` · FLAG: STALE and BROKEN REFS: an orphaned handoff document with unfilled placeholders and two dead source citations; the swarm owner should say whether this review is ever run: if yes, fill the date and owner and add it to `docs/swarm/README.md`; if no, delete it. (full profile: `.claude-audit/pass2/batch-05.md`) *[UNVERIFIED: see the re-read line above]*
- **C-0129** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 55)) · look at · `docs/swarm/post-release-metrics.md` · metrics review framework from a past project phase; no live referrers, only .dev records. *[NOT RE-READ by this report]*

### `docs/Templates/__init__.py`
Audits: 1, 3 · statements: 2 · strongest grade: delete candidate · Agreement: audits 1 and 3 agree (delete).
Re-read for this report (VERIFIED): Search for `docs/Templates` and `docs.Templates`: 0 hits.
- **C-0001** · audit 1 (.claude-audit/pass1/delete.md (batch 17)) · delete candidate · `docs/Templates/__init__.py` · empty, outside package and tests, no loader found (grep: 0 references outside `.dev/`, pattern: "docs/Templates|docs\.Templates") *[VERIFIED for this report (see the re-read line above)]*
- **C-1455** · audit 3 (Pass 1 and Pass 2) · delete candidate · `docs/Templates/__init__.py` · 0-byte file, only file in its folder; no `docs/__init__.py` parent. grep `docs/Templates|docs\.Templates|import plugins` in src/, tests/, scripts/, plugins/, docs/, root files, .github/: 0 matches. Not in wheel/sdist globs (pyproject.toml:73-92). Real templates: `src/superclaude/templates/`. (source: `.claude-audit/pass1/batch-17.md`) *[VERIFIED for this report (see the re-read line above)]*

### `docs/swarm/lens-contribution-policy.md`
Audits: 1 · statements: 1 · strongest grade: delete candidate · Agreement: the audits disagree: audit 1 would delete this pointer page; audit 3 would keep the path and move the real document onto it.
Re-read for this report (VERIFIED): Nothing links to this pointer page (0 hits for `swarm/lens-contribution-policy`). The audits disagree: audit 1 would delete the pointer, audit 3 would keep the path and move the real document onto it. Audit 3's reason for keeping it is wrong in one detail: `docs/swarm/release-notes-v1.md:271` links the `docs/dev/` copy, not this file.
- **C-0002** · audit 1 (.claude-audit/pass1/delete.md (batch 55)) · delete candidate · `docs/swarm/lens-contribution-policy.md` · pointer only; successor `docs/dev/lens-contribution-policy.md`; no dynamic loading (all 5 patterns) (grep: 0 references outside .dev and docs/testing, pattern: "swarm/lens-contribution-policy") *[VERIFIED for this report (see the re-read line above)]*

### `docs/dev/lens-contribution-policy.md`
Audits: 3 · statements: 1 · strongest grade: move · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): The file exists. Four files name it: `docs/swarm/lens-contribution-policy.md`, `docs/swarm/oq-resolutions.md`, `docs/swarm/release-notes-v1.md` and `src/superclaude/cli/swarm/lenses/__init__.py:89`.
- **C-1518** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · move · `docs/dev/lens-contribution-policy.md` · `docs/dev/lens-contribution-policy.md`: MOVE to `docs/swarm/lens-contribution-policy.md`, replacing the pointer stub; 5 references to update. Evidence: profile 8. *[VERIFIED for this report (see the re-read line above)]*

### `docs/developer-guide/documentation-index.md`
Audits: 3 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 3 names this file.
Re-read for this report (UNVERIFIED): Both files exist; measured line similarity with `docs/developer-guide/README.md` is 4%, against the audit's estimate of about 55%. Treat this as a look-at item, not a merge, until someone reads both.
- **C-1517** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · merge candidate · `docs/developer-guide/documentation-index.md` · `docs/developer-guide/documentation-index.md`: CONSOLIDATE into `docs/developer-guide/README.md`. Evidence: profile 3. *[UNVERIFIED: see the re-read line above]*

### `docs/reference/common-issues.md`
Audits: 3 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 3 names this file.
Re-read for this report (UNVERIFIED): Both files exist; measured line similarity with `docs/reference/troubleshooting.md` is 34%, against the audit's estimate of about 60%. The merge was not tested by a full read.
- **C-1516** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · merge candidate · `docs/reference/common-issues.md` · `docs/reference/common-issues.md`: CONSOLIDATE into `docs/reference/troubleshooting.md`. Evidence: profile 1. *[UNVERIFIED: see the re-read line above]*

### `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P1.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1466** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P1.md` · FLAG: STALE: orphaned per-worktree memory: no folder named `OrcaCLICommandRefactor-P1` exists on this machine (S3), so nothing reads it, and the 90-day trim can never run on it because it only runs on write (`SKILL.md:611`). Action: the owner decides on pruning files of retired worktrees; `orca worktree list` on every machine in use settles liveness. Not DELETE: the skill says only the user removes these (`SKILL.md:616`). (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P2.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1467** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P2.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3), and the trim never runs without a write (`SKILL.md:611`). Action: same owner decision as for `-P1`; `orca worktree list` settles it. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1468** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; if the lessons have lasting value, fold them into a repo-level notes file before removal. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-WorkerContractFollowups.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1469** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-WorkerContractFollowups.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; `orca worktree list` settles it. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1470** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md` · FLAG: STALE: orphaned per-worktree memory with format drift: no folder of this name on this machine (S3); the file has no title line; entries are not in date order (the 2026-11-13 entries come before the 2026-11-04-named ones) and most carry no date. That makes the "last 20, 90 days" trim (`SKILL.md:607`) ambiguous for this file. Action: the owner decides whether to move the panel-tooling notes into a tracked doc before pruning. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1471** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). The file's name is also misleading, since the content is about the Orca worktree-agent plan and not a flaky test; that is the reused worktree's name, not an error in the file. Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-1078-fu.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1472** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-1078-fu.md` · FLAG: STALE: orphaned per-worktree memory: no `issue-1078-fu` folder on this machine (S3). Action: same owner decision; the worktree's retirement record settles it. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-1105.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1473** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-1105.md` · FLAG: STALE: orphaned per-worktree memory: no `issue-1105` folder on this machine (S3). The content is still accurate: `AUTO_RETRY_ALLOWED = False` is at `src/superclaude/cli/issue_watch/launch.py:135`, as the entry says. Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-1273.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1474** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-1273.md` · FLAG: STALE: orphaned per-worktree memory: no `issue-1273` folder on this machine (S3). Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-1319.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1475** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-1319.md` · FLAG: STALE: orphaned per-worktree memory: no `issue-1319` folder on this machine (S3). Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1476** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3), and the name uses the old long worktree form, so a new worktree for issue 305 would be called `issue-305-...` differently and would not read it. Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1477** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). The `validate_label` function it discusses still exists in `src/superclaude/skills/ccsession-tag/ccsession`, so the lesson is still about live code. Action: same owner decision. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1478** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md` · FLAG: STALE: orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; `orca worktree list` settles it. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/workflow_metrics.jsonl`
Audits: 3 · statements: 1 · strongest grade: medium · Agreement: only audit 3 names this file.
- **C-1479** · audit 3 (Pass 1 and Pass 2) · medium · `docs/memory/workflow_metrics.jsonl` · FLAG: STRUCTURAL ISSUE: the file breaks the only two scripts that read it; decide the fate of the file and both scripts together: either remove all three plus `WORKFLOW_METRICS_SCHEMA.md` and the README sections, or put the record on one line so it is valid JSON Lines. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/developer-guide/agent-dispositions.md`
Audits: 2, 3 · statements: 3 · strongest grade: broken reference · Agreement: the code review and the cleanup audit name different faults here; no conflict.
- **C-1533** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · broken reference · `docs/developer-guide/agent-dispositions.md:40` · `docs/developer-guide/agent-dispositions.md:40` and `:42` -> agents `issue-judge-t1` and `issue-judge-t3`, listed as "keep"; `src/superclaude/agents/issue-judge-t1.md` and `issue-judge-t3.md` do not exist (Glob `src/superclaude/agents/*.md`). *[NOT RE-READ by this report]*
- **C-1109** · audit 2 (code review, plugins-docs L11) · low · `docs/developer-guide/agent-dispositions.md:40` · Agent disposition table still marks two removed agents as kept. Evidence: `| issue-judge-t1 | keep | Tier 1 judge of related issues for /sc:issue --create; it is named by 4 callers and no defect is tracked. | 'skills/sc-issue-protocol/SKILL.md', 'skills/sc-issue-protocol/refs/create.md', 'skills/sc-issue-protocol/refs/tiers.md', 'skills/sc-issue-protocol/templates/related-issues.md' | 5: 'tests/agents/test_agent_frontmatter_policy.py', 'tests/skills/test_issue_judge_agents.py', 'tests/skills/test_issue_protocol.py' ... | no |`. Why: README.md line 75 says release 6.5.0 removed the agents issue-judge-t1 and issue-judge-t3, and src/superclaude/agents/ holds only issue-judge-t2.md. The table rows at lines 40 and 42 still say 'keep' for both, and the opening paragraph's count of 46 agents does not match the 58 agent files now in the source folder. Fix: Mark the two rows as removed with the release that removed them and correct the count in the first paragraph. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1520** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/developer-guide/agent-dispositions.md` · `docs/developer-guide/agent-dispositions.md`: FLAG, table is behind the tree (two removed agents marked keep, 14 agents missing). Evidence: profile 4. *[NOT RE-READ by this report]*

### `docs/designs/surgical-remediation.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1480** · audit 3 (Pass 1 and Pass 2) · low · `docs/designs/surgical-remediation.md` · FLAG: STALE: the design shipped and was then changed by issue 1319, but only one line was updated. A developer should put a "Historical: shipped, current rule in the sc-workflow-protocol skill's `refs/remediation.md`" banner at the top; no content needs moving. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0109** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/designs/surgical-remediation.md` · Says "planning only, no code", but `remediate.py` now exists; only release records mention it. *[NOT RE-READ by this report]*

### `docs/generated/contributor-knowledge-base/README.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1481** · audit 3 (Pass 1 and Pass 2) · low · `docs/generated/contributor-knowledge-base/README.md` · FLAG: STALE: the index is incomplete and fronts a snapshot that was never regenerated. Decide for the seven files as one set: regenerate from the current tree or delete the folder. If deleted, adding the seven paths to `_RETIRED` in `tests/docs/test_retired_docs_absent.py` follows the pattern already used for the sibling page. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0110** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/README.md` · Stale bundle entry page (overview says version 4.2.0, project is 6.5.0); no outside links. Decide bundle together. *[NOT RE-READ by this report]*

### `docs/generated/contributor-knowledge-base/architecture-guide.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1482** · audit 3 (Pass 1 and Pass 2) · low · `docs/generated/contributor-knowledge-base/architecture-guide.md` · FLAG: STALE: decide with the rest of the bundle (see the README profile); on its own this page is the least wrong of the seven. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0111** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/architecture-guide.md` · Linked only inside the stale generated bundle (`README.md:10`); earlier cleanups still edited it. *[NOT RE-READ by this report]*

### `docs/generated/contributor-knowledge-base/cli-api-inventory.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1483** · audit 3 (Pass 1 and Pass 2) · low · `docs/generated/contributor-knowledge-base/cli-api-inventory.md` · FLAG: STALE: an inventory that omits 15 of 17 subpackages and all 16 registered command groups is wrong as an inventory. Regenerate or delete with the bundle. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0112** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/cli-api-inventory.md` · Dated 2026-03-09; only linked from `visual-architecture-summary.md:462`. *[NOT RE-READ by this report]*

### `docs/generated/contributor-knowledge-base/components-guide.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1484** · audit 3 (Pass 1 and Pass 2) · low · `docs/generated/contributor-knowledge-base/components-guide.md` · FLAG: STALE: same snapshot problem as the CLI inventory; decide with the bundle. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0113** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/components-guide.md` · Linked only inside the stale generated bundle (`README.md:11`). *[NOT RE-READ by this report]*

### `docs/generated/contributor-knowledge-base/repository-overview.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1485** · audit 3 (Pass 1 and Pass 2) · low · `docs/generated/contributor-knowledge-base/repository-overview.md` · FLAG: STALE: the Pass 1 note is confirmed: the version it quotes is wrong. Decide with the bundle. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0115** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/repository-overview.md` · States version 4.2.0; linked only inside the bundle (`README.md:9`). *[NOT RE-READ by this report]*

### `docs/generated/contributor-knowledge-base/visual-architecture-summary.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1486** · audit 3 (Pass 1 and Pass 2) · low · `docs/generated/contributor-knowledge-base/visual-architecture-summary.md` · FLAG: STALE: an unlinked diagram page of an older tree; decide with the bundle. It is the only page that links `cli-api-inventory.md`, so the two go together. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0116** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/generated/contributor-knowledge-base/visual-architecture-summary.md` · No document links to it; only a release inventory lists it. Strongest removal candidate. *[NOT RE-READ by this report]*

### `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1487** · audit 3 (Pass 1 and Pass 2) · low · `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md` · FLAG: STALE: the naming rule and its own examples disagree, and no file in the folder follows the rule. A developer should either fix lines 25-32 to the naming actually in use (`<name>-guide.md`) or remove this file and the template together. Whether anyone still writes these guides settles it. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0117** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md` · Authoring instructions for release guides; no document, code or test points to it, only a release inventory. *[NOT RE-READ by this report]*

### `docs/guides/RELEASE-GUIDE-TEMPLATE.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1488** · audit 3 (Pass 1 and Pass 2) · low · `docs/guides/RELEASE-GUIDE-TEMPLATE.md` · FLAG: STALE: it stands or falls with the instructions file; take the same decision for both. If kept, no change is needed in the template itself. (full profile: `.claude-audit/pass2/batch-03.md`) *[NOT RE-READ by this report]*
- **C-0118** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 53)) · look at · `docs/guides/RELEASE-GUIDE-TEMPLATE.md` · Template referenced only by the instructions file above (line 34); keep or remove both together. *[NOT RE-READ by this report]*

### `docs/memory/WORKFLOW_METRICS_SCHEMA.md`
Audits: 2 · statements: 1 · strongest grade: low · Agreement: only audit 2 names this file.
- **C-1112** · audit 2 (code review, plugins-docs L14) · low · `docs/memory/WORKFLOW_METRICS_SCHEMA.md:203` · Memory documents show bare python and pip commands that the repository rules forbid. Evidence: `python scripts/analyze_workflow_metrics.py --period week`. Why: The repository CLAUDE.md says never to run 'python script.py', 'python -m' or 'pip install' directly, and a hook (block-bare-python.sh) rejects such calls. This file, docs/memory/last_session.md (lines 102, 103, 119) and docs/memory/next_actions.md (lines 22, 25, 27, 92, 131) present those forms as the commands to run. Fix: Rewrite the examples as 'uv run python scripts/...' and 'uv pip install ...', or mark the three files as historical records. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*

### `docs/memory/last_session.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1489** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/last_session.md` · FLAG: STALE: it describes things that do not exist. `tests/pm_agent/` (lines 223, 275) is absent (Glob `tests/pm_agent/*`: 0 files). Lines 102-103 and 119 tell the reader to run `python scripts/...` and line 266 `pip install scipy`, which the project's UV-only rule forbids. Action: either delete it together with `docs/memory/README.md:90-92`, or add the same "historical 2025-10-17" status line that `pm_context.md:3` carries. A maintainer's word on whether the 2025-10 notes have record value settles it. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*
- **C-0121** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 54)) · look at · `docs/memory/last_session.md` · Session notes dated 2025-10-17; listed at `docs/memory/README.md:90`; the PM agent uses `.superclaude/memory/` instead. *[NOT RE-READ by this report]*

### `docs/memory/next_actions.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1490** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/next_actions.md` · FLAG: STALE: false or expired claims. `tests/pm_agent/` (lines 51-60, 251) is absent. `pytest.ini` (line 252) is absent at the root (Glob: 0). `docker compose exec workspace` (line 21) has no compose file at the root (Glob `docker-compose*.yml`, `compose*.y*ml`: 0). `pip install` and `python -m venv` (lines 22-27) break the UV-only rule. The timeline (lines 269-287) ended over a year ago. Action: delete with README lines 94-96, or add a historical banner and correct the README description. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*
- **C-0122** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 54)) · look at · `docs/memory/next_actions.md` · Old to-do list dated 2025-10-17; listed at `docs/memory/README.md:94`; test fixture only creates empty namesakes. *[NOT RE-READ by this report]*

### `docs/memory/patterns_learned.jsonl`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1491** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/patterns_learned.jsonl` · FLAG: STALE: the single record is no longer true, because the PM agent now reads `.superclaude/memory/` (`src/superclaude/agents/pm-agent.md:34-37`), and nothing consumes the file. Action: a maintainer decides whether to keep the README's "leave in place" rule; if not, delete the file and the three README passages. Not marked DELETE because the README names it and says to keep it. (full profile: `.claude-audit/pass2/batch-04.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-331-github-issue-watcher.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1492** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/reflect/deviation-patterns-issue-331-github-issue-watcher.md` · FLAG: STALE: no folder with this name exists on this host, so nothing can read it; a developer should confirm the issue 331 branch is merged and its worktree retired (`orca worktree list`, `git branch -a`), then delete this file with the other orphaned slugs in one change. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-339-orchestrator-mode.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1493** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/reflect/deviation-patterns-issue-339-orchestrator-mode.md` · FLAG: STALE: no folder with this name exists on this host; confirm the issue 339 worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1494** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md` · FLAG: STALE: no folder with this name exists on this host; confirm the issue 394 worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-438.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1495** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/reflect/deviation-patterns-issue-438.md` · FLAG: STALE: no folder named `issue-438` exists on this host; confirm the worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-618.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1496** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/reflect/deviation-patterns-issue-618.md` · FLAG: STALE (unconfirmed): no folder named `issue-618` exists on this host, but the notes are 3 days old; check whether issue 618 is still open and has a worktree elsewhere before touching it, and keep it if so. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/memory/reflect/deviation-patterns-issue-774.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1497** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/reflect/deviation-patterns-issue-774.md` · FLAG: STALE: no folder named `issue-774` exists on this host; confirm the worktree is retired, then delete with the other orphaned slugs. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*

### `docs/memory/token_efficiency_validation.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1498** · audit 3 (Pass 1 and Pass 2) · low · `docs/memory/token_efficiency_validation.md` · FLAG: STALE: the report describes things that do not exist; a developer should delete it and remove `docs/memory/README.md:86-88`, or move it to an archive folder and update that entry. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*
- **C-0124** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 54)) · look at · `docs/memory/token_efficiency_validation.md` · Calls itself a historical, unmeasured 2025-10-17 record; listed at `docs/memory/README.md:86`. *[NOT RE-READ by this report]*

### `docs/reference/pm-agent-autonomous-reflection.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1499** · audit 3 (Pass 1 and Pass 2) · low · `docs/reference/pm-agent-autonomous-reflection.md` · FLAG: STALE: the document describes sections that no longer exist and is indexed as current; reword `docs/reference/README.md:18` to say "historical design, 2025-10-17", or move the file to an archive folder and update the three links. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*
- **C-0125** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 55)) · look at · `docs/reference/pm-agent-autonomous-reflection.md` · calls itself a historical 2025 design, not current behavior; still linked (docs/memory/README.md:225). Keep in reference? *[NOT RE-READ by this report]*

### `docs/releases/v6.3.0.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1500** · audit 3 (Pass 1 and Pass 2) · low · `docs/releases/v6.3.0.md` · FLAG: STALE: published notes for a release that never happened; delete the file (v6.4.0.md carries the content), after confirming `git tag -l v6.3.0` prints nothing. (full profile: `.claude-audit/pass2/batch-05.md`) *[NOT RE-READ by this report]*
- **C-0126** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 55)) · look at · `docs/releases/v6.3.0.md` · published notes tell users to install a v6.3.0 tag never made (upgrading.md:10); tests glob it (test_check.py:721). *[NOT RE-READ by this report]*

### `docs/designs/issue-881-run-evidence-handover/README-paragraph.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0104** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 52)) · look at · `docs/designs/issue-881-run-evidence-handover/README-paragraph.md` · paragraph on saving worktrees; only `.dev` mentions, though the neighbouring script is tested. *[NOT RE-READ by this report]*

### `docs/designs/issue-pipeline-guard-g2-no-to.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0105** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 52)) · look at · `docs/designs/issue-pipeline-guard-g2-no-to.md` · design record for a worker message-guard change; only `.dev` mentions. *[NOT RE-READ by this report]*

### `docs/designs/issue-watcher-chain-map.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0106** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 52)) · look at · `docs/designs/issue-watcher-chain-map.md` · map from issue filing to merge; mentioned only by itself and generated release-test records. *[NOT RE-READ by this report]*

### `docs/designs/orchestrator-mode-review-3.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0107** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 52)) · look at · `docs/designs/orchestrator-mode-review-3.md` · third design review, verdict FAIL; no live references; keep-or-archive as design history. *[NOT RE-READ by this report]*

### `docs/mcp/mcp-integration-policy.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0119** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 54)) · look at · `docs/mcp/mcp-integration-policy.md` · MCP server policy with current codegraph content; only `.dev/` records mention it. *[NOT RE-READ by this report]*

### `docs/memory/pm_context.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0123** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 54)) · look at · `docs/memory/pm_context.md` · Calls itself historical, partly superseded 2025-10-17 design notes; still listed at `docs/memory/README.md:82`. *[NOT RE-READ by this report]*

### `docs/swarm/observability-procedure.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0127** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 55)) · look at · `docs/swarm/observability-procedure.md` · operating procedure; linked only by operator-runbook.md:35 and post-release-metrics.md:173, not the swarm index. *[NOT RE-READ by this report]*

### `docs/swarm/operator-runbook.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0128** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 55)) · look at · `docs/swarm/operator-runbook.md` · workflow runbook; only referrer is post-release-metrics.md:174, itself unlinked. *[NOT RE-READ by this report]*

### `docs/swarm/rollback-procedure.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0130** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 55)) · look at · `docs/swarm/rollback-procedure.md` · rollback steps for a past migration; only referrer is operator-runbook.md:36. *[NOT RE-READ by this report]*

### `docs/user-guide/cli-groups.md`
Audits: 2 · statements: 1 · strongest grade: nit · Agreement: only audit 2 names this file.
- **C-1124** · audit 2 (code review, cross-cutting observation, docs) · nit · `docs/user-guide/cli-groups.md` · Current documentation matched the command line program in every scripted check. Every 'superclaude <group> <subcommand>' pair and every '--option' found in docs/user-guide, docs/getting-started, docs/reference, docs/developer-guide, docs/guides, docs/swarm, docs/eval, docs/mcp, README.md and CONTRIBUTING.md was looked up in src/superclaude/cli. All were found, apart from names the documents themselves mark as removed (for example 'superclaude mcp --uninstall' and 'superclaude uninstall'). Mentions of removed groups (sprint, roadmap, prd, cli-portify, tasklist, cleanup-audit) occur only in release notes, the changelog and the per-release test records under docs/testing, which are history. The check was a text search, so an option that exists on one subcommand but is documented on another would not be caught. Fix: No action; recorded so the reader knows what the search covered. Files: `docs/user-guide/cli-groups.md`, `docs/getting-started/installation.md`, `docs/getting-started/upgrading.md` *[NOT RE-READ; one reviewer, no second reader]*

### `docs/designs/sc-closeout.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1523** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/designs/sc-closeout.md` · `docs/designs/sc-closeout.md`: FLAG, status line says nothing is built; command and skill exist. Evidence: profile 6. *[NOT RE-READ by this report]*

### `docs/designs/sc-issue-command.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1524** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/designs/sc-issue-command.md` · `docs/designs/sc-issue-command.md`: FLAG, same defect. Evidence: profile 6. *[NOT RE-READ by this report]*

### `docs/dev/sync-discipline.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1525** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/dev/sync-discipline.md` · `docs/dev/sync-discipline.md`: FLAG, decide with `docs/dev/migration-skill.md`. Evidence: profile 7. *[NOT RE-READ by this report]*

### `docs/memory/`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1527** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/memory/` · `docs/memory/` (folder): FLAG, runtime output of reflect and the error-learning class is tracked under `docs/`. Evidence: profile 10. *[NOT RE-READ by this report]*

### `docs/onboarding/ironclaude-onboarding.html`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1529** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/onboarding/ironclaude-onboarding.html` · `docs/onboarding/ironclaude-onboarding.html`: FLAG, no live link, stale per its own release record. Evidence: profile 12. *[NOT RE-READ by this report]*

### `docs/reference/diagnostic-reference.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1519** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/reference/diagnostic-reference.md` · `docs/reference/diagnostic-reference.md` and `docs/developer-guide/testing-debugging.md`: FLAG, merge into one page after a full read. Evidence: profile 2. *[NOT RE-READ by this report]*

### `docs/swarm/README.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1526** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/swarm/README.md` · `docs/swarm/README.md`: FLAG, document map omits 5 files. Evidence: profile 9. *[NOT RE-READ by this report]*

### `docs/user-guide/agents.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1522** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/user-guide/agents.md` · `docs/user-guide/agents.md` and `docs/developer-guide/technical-architecture.md`: FLAG, agent count 44 vs 58 in the tree; "42 slash commands" vs 46. Evidence: profile 5. *[NOT RE-READ by this report]*

### `docs/user-guide/commands.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1521** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/user-guide/commands.md` · `docs/user-guide/commands.md`: FLAG, `/sc:decide` missing; the count line (44), its own table (45) and the tree (46) disagree. Evidence: profile 5. *[NOT RE-READ by this report]*

### `docs/user-guide/mcp-installation.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1528** · audit 3 (Pass 3, Group 06: Documentation outside `docs/testing/`) · note · `docs/user-guide/mcp-installation.md` · MCP server table in 4 documents: FLAG, make `docs/user-guide/mcp-installation.md` the one place. Evidence: profile 11. *[NOT RE-READ by this report]*
