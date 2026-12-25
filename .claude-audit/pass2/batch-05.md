# Batch 05 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 05

Shared evidence used by several profiles (searched once, cited below as "CI grep"):

- **CI grep**: pattern `workflow_metrics|ab_test_workflows|analyze_workflow_metrics|docs/memory|post-release-metrics|master-51f0c9a1|complexity-consumer-inventory` over `Makefile`, `pyproject.toml`, `package.json`, `.pre-commit-config.yaml`, `.gitignore`, `.github/**`, `README.md`, `KNOWLEDGE.md`, `CHANGELOG.md`: 0 matches. Pattern `docs/memory|docs/testing|docs/releases|docs/swarm|docs/reference` over `Makefile`: 0 matches, and over `.github/`: 0 matches.
- **Worktree check**: the Orca worktree folder `/home/coder/workspaces/worktrees/IronClaude/` holds 12 checkouts (found by Glob `*/pyproject.toml`): `Coordinator`, `cleanup-audit`, `cleanupaudit-fable`, `issue-1220`, `issue-1247`, `issue-1264`, `issue-1402`, `issue-1685`, `issue-1720`, `issue-1728`, `issue-716`, `issue-775`. Glob `{issue-331*,issue-339*,issue-394*,issue-438*,issue-610*,issue-618*,issue-774*}/pyproject.toml` under `/home/coder/workspaces`: 0 files. Other hosts and other people's clones were not checked.
- **Reflect loader**: `/sc:reflect` reads and rewrites `docs/memory/reflect/deviation-patterns-{slug}.md`, where the slug is the basename of the current folder (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:601`, `:603`, `:607`). Retention is applied only inside a file when that same slug writes again (`SKILL.md:611`). Nothing removes a file whose folder is gone.

## Profiles

### `docs/memory/reflect/deviation-patterns-issue-331-github-issue-watcher.md`

| Field | Value |
|-------|-------|
| **What it does** | Notes from one `/sc:reflect` run on 2026-11-08 for the issue 331 worktree (the issue-watch poller): three recurring patterns and three process notes. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it. Grep `deviation-patterns` over `src/ tests/ scripts/ plugins/ docs/ skills/ agents/`: only the generic `<slug>` pattern, for example `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601`, `docs/developer-guide/session-memory.md:94`, `tests/skills/test_worker_contract.py:2625`. It is read only by a checkout folder named exactly `issue-331-github-issue-watcher`. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. 45 sibling `deviation-patterns-*.md` files exist; none shares this slug. |
| **Risk notes** | Removing it affects only a future reflect run in a folder with this exact name, which would start with no memory. No test or code reads this file by name. |
| **Recommendation** | FLAG — STALE — no folder with this name exists on this host, so nothing can read it; a developer should confirm the issue 331 branch is merged and its worktree retired (`orca worktree list`, `git branch -a`), then delete this file with the other orphaned slugs in one change. |
| **Verification notes** | Read the whole file (9 lines). Checked the loader rule in `SKILL.md:595-611`. Ran the worktree check (no match). Checked that `src/superclaude/cli/issue_watch/cycle.py`, which the note cites, still exists. Did not check other hosts. |

### `docs/memory/reflect/deviation-patterns-issue-339-orchestrator-mode.md`

| Field | Value |
|-------|-------|
| **What it does** | Notes from one `/sc:reflect` run on 2026-11-12 for the issue 339 worktree (sweep Phase 1): the verdict, three recurring patterns and two reviewer notes. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it (same grep as above). Read only by a folder named `issue-339-orchestrator-mode` (`SKILL.md:601`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the 331 file: only a future run in a same-named folder would lose its memory. |
| **Recommendation** | FLAG — STALE — no folder with this name exists on this host; confirm the issue 339 worktree is retired, then delete with the other orphaned slugs. |
| **Verification notes** | Read the whole file (9 lines). Checked the loader rule. Ran the worktree check (no match). The note cites no repository path that can be checked. |

### `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md`

| Field | Value |
|-------|-------|
| **What it does** | Notes from one plan review on 2026-11-07 for the issue 394 worktree (the launch-level hook): the verdict and three recurring plan defects. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it (same grep). Read only by a folder named `issue-394-launch-level-hook` (`SKILL.md:601`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the 331 file. |
| **Recommendation** | FLAG — STALE — no folder with this name exists on this host; confirm the issue 394 worktree is retired, then delete with the other orphaned slugs. |
| **Verification notes** | Read the whole file (8 lines). Ran the worktree check (no match). Checked that `tests/skills/test_issue_orca_worktree.py`, which the note cites at line 1011, still exists (the line number itself was not re-checked). |

### `docs/memory/reflect/deviation-patterns-issue-438.md`

| Field | Value |
|-------|-------|
| **What it does** | Notes from one plan review on 2026-11-08 for the issue 438 worktree (`/sc:issue --create` issue type and Complexity field): the verdict and three recurring plan defects. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it (same grep). Read only by a folder named `issue-438` (`SKILL.md:601`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the 331 file. |
| **Recommendation** | FLAG — STALE — no folder named `issue-438` exists on this host; confirm the worktree is retired, then delete with the other orphaned slugs. |
| **Verification notes** | Read the whole file (8 lines). Ran the worktree check (no match). Verified the note's technical claims still hold: `WRITE_VERB_CLASSIFICATION` occurs 6 times in `tests/skills/test_worker_contract.py`; `tests/commands/test_issue_command.py` and `tests/skills/test_issue_worker_agents.py` exist. |

### `docs/memory/reflect/deviation-patterns-issue-610.md`

| Field | Value |
|-------|-------|
| **What it does** | One paragraph from a pre-execution review on 2026-11-26 for the issue 610 worktree: a manual skill check must prove which copy of a skill actually ran. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it (same grep). Read only by a folder named `issue-610` (`SKILL.md:601`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the 331 file. Its only pointer to the full review is broken (see below), so the note cannot be traced back. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — no folder named `issue-610` exists on this host and the review report it points to is missing; confirm the worktree is retired, then delete with the other orphaned slugs. |
| **Verification notes** | Read the whole file (4 lines). Ran the worktree check (no match). Glob `pre-issue-610*/**` and `*610*/*` under `.dev/reflect/`: no `pre-issue-610-20261126032134` folder (other run folders are present, so the folder itself is readable). The heading does not carry the slug, unlike the other files. |

### `docs/memory/reflect/deviation-patterns-issue-618.md`

| Field | Value |
|-------|-------|
| **What it does** | Notes from two plan reviews on 2026-12-22 for the issue 618 worktree (one version source for ruff): nine patterns and two process notes. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it (same grep). Read only by a folder named `issue-618` (`SKILL.md:601`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Written 3 days before this audit, so the work may still be open on another host. Deleting it too early would cost the next reflect run in that worktree its memory. |
| **Recommendation** | FLAG — STALE (unconfirmed) — no folder named `issue-618` exists on this host, but the notes are 3 days old; check whether issue 618 is still open and has a worktree elsewhere before touching it, and keep it if so. |
| **Verification notes** | Read the whole file (15 lines). Ran the worktree check (no match). Verified one cited path: `tests/pr_submit/test_static_grep.py` exists. Issue state on GitHub was not checked (no network tool used). |

### `docs/memory/reflect/deviation-patterns-issue-774.md`

| Field | Value |
|-------|-------|
| **What it does** | One entry from a pre-execution review on 2026-12-03 for the issue 774 worktree: the verdict (FAIL, four blocking findings) and one pattern about docs-only plans touching pinned contract lines. |
| **Nature** | data (per-worktree memory file written by a skill) |
| **References** | No file names it (same grep). Read only by a folder named `issue-774` (`SKILL.md:601`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the 331 file. |
| **Recommendation** | FLAG — STALE — no folder named `issue-774` exists on this host; confirm the worktree is retired, then delete with the other orphaned slugs. |
| **Verification notes** | Read the whole file (8 lines). Ran the worktree check (no match). The note points to "task package artifacts/reflect-1/REPORT.md" without a full path, so that pointer could not be checked. |

### `docs/memory/token_efficiency_validation.md`

| Field | Value |
|-------|-------|
| **What it does** | A 2025-10-17 report claiming the PM Agent's token-saving design was implemented, with checkmarks and estimated savings. Line 6 now says it is historical and was never measured. |
| **Nature** | doc (historical report) |
| **References** | One inbound mention: `docs/memory/README.md:86` (with the description at `:88`). Grep `token_efficiency_validation` over `src/ tests/ scripts/ plugins/ docs/ skills/ agents/ .github/`: no other file. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. It overlaps `docs/memory/pm_context.md`, which `docs/memory/README.md:84` also labels a historical 2025-10-17 note. |
| **Risk notes** | Removing it leaves a dead entry at `docs/memory/README.md:86-88`. No code, test or automation reads it. |
| **Recommendation** | FLAG — STALE — the report describes things that do not exist; a developer should delete it and remove `docs/memory/README.md:86-88`, or move it to an archive folder and update that entry. |
| **Verification notes** | Read the whole file (196 lines). Claims checked: (1) `plugins/superclaude/commands/pm.md` is 112 lines (counted), so the cited ranges `pm.md:121-147`, `225-289`, `429-453` and `592-793` (lines 35, 46, 54, 63) cannot exist: false. (2) `docs/research/llm-agent-token-efficiency-2025.md` (lines 61, 179): missing, Glob `docs/research/*2025*` returns nothing. (3) "System implemented" for workflow metrics (line 46): false, `docs/memory/README.md:46` says no tracked code writes the file. (4) `docs/memory/pm_context.md` exists: true. The file's own line 6 admits points 1 to 3. |

### `docs/memory/workflow_metrics.jsonl`

| Field | Value |
|-------|-------|
| **What it does** | One sample metrics record dated 2025-10-17 (`session_id: test_initialization`). Nothing writes to this file. |
| **Nature** | data |
| **References** | Read by `scripts/ab_test_workflows.py:271` and `scripts/analyze_workflow_metrics.py:332`. Described at `docs/memory/README.md:42`, `:104`, `:139` and `docs/memory/WORKFLOW_METRICS_SCHEMA.md:5`, `:53`. No writer: `docs/memory/README.md:46`. |
| **CI/CD usage** | None (CI grep: 0 matches). Neither reader script is called from `Makefile`, `.github/`, `src/` or `plugins/`. The only other mention of either script is a constants list at `tests/skills/test_decide_pipeline_suite.py:705`, `:710`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | The file is not in the format its two readers need. It is one JSON object spread over 16 lines, and both readers call `json.loads` on each line with no error handling (`scripts/analyze_workflow_metrics.py:37-39`, `scripts/ab_test_workflows.py:38-40`). Line 1 is a lone `{`, so both scripts would stop with a parse error on the first line. This is read from the code; the scripts were not run. `docs/memory/README.md:107` says not to delete or rewrite the file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the file breaks the only two scripts that read it; decide the fate of the file and both scripts together: either remove all three plus `WORKFLOW_METRICS_SCHEMA.md` and the README sections, or put the record on one line so it is valid JSON Lines. |
| **Verification notes** | Read the whole file (16 lines). Read both loaders. Grep `workflow_metrics` over the live tree (matches only in `docs/memory/`, `docs/reference/` and the two scripts). Checked the record still carries `mindbase_used`, which `WORKFLOW_METRICS_SCHEMA.md:53` says was replaced. |

### `docs/reference/complexity-consumer-inventory.md`

| Field | Value |
|-------|-------|
| **What it does** | A research page for issue 1546, re-read on 2026-12-23: 61 rows listing every place that rates or passes a complexity, depth, tier or size word, plus a proposed shared rating contract. It states "Proposal, not built" and lists pending owner choices. |
| **Nature** | doc (research and proposal) |
| **References** | None found. Grep `complexity-consumer-inventory|complexity_consumer_inventory` over `src/ tests/ scripts/ plugins/ docs/ skills/ agents/`: 13 matches, all inside the file itself. It is not in the index `docs/reference/README.md` (lines 14-28), which lists seven other complexity and review-panel pages. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. It links to `complexity-framework.md` and `review-panel-callers.md` and says it does not restate them. |
| **Risk notes** | Removing it loses two-day-old research for an open decision. It will go stale as cited files change; it says so itself (line 16) and carries a re-check runbook (line 1026). |
| **Recommendation** | KEEP — VERIFIED OK — current research for an open issue whose checked claims are true; no file links to it, so it is kept on the documentation convention, and a row for it should be added to `docs/reference/README.md` after line 26. |
| **Verification notes** | File is 265 KB; read lines 1-40 and all 50 headings, not every row. Claims checked: (1) `docs/reference/complexity-framework.md:343` holds "read the band" and "never score again": true. (2) `scripts/analyze_workflow_metrics.py:8-10` is the script's own usage text: true. (3) `src/superclaude/core/ISSUE-TIERS.md` exists: true. (4) `docs/reference/review-panel-callers.md` exists: true. |

### `docs/reference/pm-agent-autonomous-reflection.md`

| Field | Value |
|-------|-------|
| **What it does** | A 2025-10-17 design document (partly in Japanese) for a PM Agent confidence check, self-check and token budget. Line 5 now says it is historical and that none of its figures was measured. |
| **Nature** | doc (historical design) |
| **References** | `docs/reference/README.md:18`, `docs/memory/README.md:225`, `docs/user-guide/memory-system.md:201` (grep `pm-agent-autonomous-reflection` over the live tree). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | No superseding file found. The working code it relates to is `src/superclaude/pm_agent/` (`confidence.py`, `self_check.py`, `reflexion.py`, `token_budget.py`, all present). |
| **Risk notes** | Removing or moving it breaks the three links above. The index row at `docs/reference/README.md:18` presents it as a current contract ("How the PM agent reflects on its own work and saves tokens"), which contradicts the file's own line 5. |
| **Recommendation** | FLAG — STALE — the document describes sections that no longer exist and is indexed as current; reword `docs/reference/README.md:18` to say "historical design, 2025-10-17", or move the file to an archive folder and update the three links. |
| **Verification notes** | Read lines 1-120 and 290-339 of the file. Claims checked: (1) `pm.md` lines 870-1016 (lines 56-60, 292): false, the file is 112 lines. (2) `docs/research/llm-agent-token-efficiency-2025.md` and `docs/research/reflexion-integration-2025.md` (lines 296, 301): both missing (Glob `docs/research/*2025*`: nothing). (3) `src/superclaude/pm_agent/` helpers exist: true. (4) "No tracked code writes `workflow_metrics.jsonl`" (line 320): consistent with `docs/memory/README.md:46`. |

### `docs/releases/v6.3.0.md`

| Field | Value |
|-------|-------|
| **What it does** | Release notes dated 2026-12-14 for a version 6.3.0, marked `content_status: Published`, with an install command that names the tag `v6.3.0`. |
| **Nature** | doc (release notes) |
| **References** | None found. Grep `6\.3\.0` over `src/ tests/ scripts/ plugins/` and the guides under `docs/`: no link to this file. The other hits say the version was never tagged: `docs/getting-started/upgrading.md:10`, `:32`; `docs/releases/v6.4.0.md:58`; `CHANGELOG.md:207`; `docs/user-guide/agents.md:42`. Test hits (`tests/release_prep/test_check.py:51` and others) use "6.3.0" as fixture text, not this file. |
| **CI/CD usage** | None for this file. The release scripts read only the notes of the version being released, by a path built from the version: `scripts/release_prep.py:548`, `:1026`; `src/superclaude/skills/sc-release-protocol/scripts/release.sh:1014`, `:1091`. The current version is 6.5.0. |
| **Superseded by / duplicates** | Superseded by `docs/releases/v6.4.0.md`, which says at line 58 that it "carries the work that was prepared as 6.3.0". The two files share the same structure and most entries; 6.4.0 adds `/sc:release`. |
| **Risk notes** | A reader who follows this file runs `pipx install --force git+https://github.com/IronbellyOrg/IronClaude@v6.3.0` (lines 59, 131) against a tag that the upgrade guide says was never made. No code or test depends on the file. |
| **Recommendation** | FLAG — STALE — published notes for a release that never happened; delete the file (v6.4.0.md carries the content), after confirming `git tag -l v6.3.0` prints nothing. |
| **Verification notes** | Read the whole file (153 lines). Claims checked: (1) "`CHANGELOG.md` under 6.3.0" (lines 36, 122, 152): false, the changelog headings are 6.5.0, 6.4.1, 6.4.0, 6.1.0, 6.0.0. (2) Tag `v6.3.0` (lines 59, 131, 135): contradicted by `docs/getting-started/upgrading.md:10`; the tag list itself was not read (no shell tool). (3) "Previous release v6.1.0" (line 41): `docs/releases/v6.1.0.md` exists. (4) Compared the header with `docs/releases/v6.4.0.md:1-67`. Grepped every `docs/releases` use in `scripts/`, `src/`, `tests/`: all build the path from a version, none lists the folder. |

### `docs/swarm/post-release-metrics.md`

| Field | Value |
|-------|-------|
| **What it does** | Defines seven measures to review two weeks after the `superclaude swarm` release (success rates, worker counts, timings), all computed by hand from each job's output files. |
| **Nature** | doc (one-time handoff deliverable, "OPS-006") |
| **References** | None found. Grep `post-release-metrics|OPS-006` over `src/ tests/ scripts/ plugins/ docs/ skills/ agents/`: only the file itself (lines 3, 165). It is not in the document map of `docs/swarm/README.md:178-187`. |
| **CI/CD usage** | None (CI grep: 0 matches). The file says itself that no export pipeline and no collection script ships (lines 13-20). |
| **Superseded by / duplicates** | No superseding file found. `docs/swarm/observability-procedure.md` and `docs/swarm/operator-runbook.md` cover debugging and operation, not this review. |
| **Risk notes** | Removing it breaks nothing. The review it defines was never scheduled in this file: the date and owner are still placeholders (`<set on M9 exit: release_date + 14 days>` at line 123, `<release owner — named at M9 exit>` at line 127). |
| **Recommendation** | FLAG — STALE and BROKEN REFS — an orphaned handoff document with unfilled placeholders and two dead source citations; the swarm owner should say whether this review is ever run: if yes, fill the date and owner and add it to `docs/swarm/README.md`; if no, delete it. |
| **Verification notes** | Read the whole file (176 lines). Claims checked: (1) the contract fields `workers_requested`, `workers_succeeded`, `amalgamation_mode`, `merged_path`, `caller_metadata` exist at `src/superclaude/cli/swarm/models.py:885-887`: true. (2) `src/superclaude/cli/swarm/{reduce,models,logging_}.py` exist: true. (3) `.dev/releases/complete/MultiModelSwarm/tasklist/phase-9-tasklist.md` (line 166) and `.dev/releases/complete/MultiModelSwarm/merged-requirements.compressed.md` (lines 15, 168): missing, Glob `complete/MultiModelSwarm*/**` under `.dev/releases`: nothing. (4) `docs/swarm/observability-procedure.md`, `operator-runbook.md`, `monitoring-patterns.md` exist: true. |

### `docs/testing/master-51f0c9a1/README.md`

| Field | Value |
|-------|-------|
| **What it does** | Index of the post-release record for the untagged master commit `51f0c9a1` (2026-12-08): lists the report, manifest, log, install script, transcript and the 25 hand-test guides. |
| **Nature** | doc (index of a frozen test record) |
| **References** | `docs/testing/v6.4.0/README.md:3` names this folder as its baseline, and `:14`, `:15` name its guides. `docs/getting-started/upgrading.md:44`, `:414` cite the folder's transcript. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Later records exist: `docs/testing/v6.4.0/` (has its own README), `v6.4.1/`, `v6.5.0/`. They add to this record and do not replace it. |
| **Risk notes** | Removing the folder breaks the baseline pointer in `docs/testing/v6.4.0/README.md:3`, the two citations in `upgrading.md`, and the 54 mentions in `docs/testing/v6.4.0/post-release-manifest.json`. |
| **Recommendation** | KEEP — VERIFIED OK — a frozen historical record that later records and the upgrade guide still cite; the stated policy is that older guide folders stay as history (`docs/releases/v6.4.0.md:103`, `docs/testing/v6.4.0/README.md:5`). |
| **Verification notes** | Read the whole file (23 lines). Checked every file it lists exists (Glob `docs/testing/master-51f0c9a1/**`: 13 user guides, 12 sysop guides, 6 record files). Grepped `master-51f0c9a1` across `docs/` (401 occurrences in 78 files). |

### `docs/testing/master-51f0c9a1/audit.log`

| Field | Value |
|-------|-------|
| **What it does** | The run header and result header of the `51f0c9a1` post-release run: mode, per-workstream counts, the 33-row gap list and the duration. |
| **Nature** | one-time artifact (run log kept as a record) |
| **References** | `docs/testing/master-51f0c9a1/README.md:9` and `docs/testing/master-51f0c9a1/post-release-report.md:169`. The post-release script treats `audit.log` as one of the three record files of a run folder: `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856`. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | `docs/testing/v6.4.0/audit.log` is the same kind of file for the next run. Its result block repeats lines 1-11 of this folder's `post-release-report.md`. |
| **Risk notes** | Removing it leaves two dead mentions inside the same folder. It holds absolute paths of a worktree (`/home/coder/workspaces/worktrees/IronClaude/post-release-master-51f0c9a1/`, lines 6, 16, 17) that is not among the 12 checkouts on this host. |
| **Recommendation** | KEEP — VERIFIED OK — part of a frozen run record that is kept as history; the dead absolute paths are what the run wrote at the time. |
| **Verification notes** | Read the whole file (22 lines). Checked `resolve.py:853-878` for how record files are used. Ran the worktree check for `post-release-master-51f0c9a1` (not present). |

### `docs/testing/master-51f0c9a1/c-e2e-run.sh`

| Field | Value |
|-------|-------|
| **What it does** | The install test script of the `51f0c9a1` run: four scenarios (new user, upgrade from 6.1.0, upgrade from 5.0.0, `./update.sh` from a clone), each in a throwaway home under `/tmp`. |
| **Nature** | script (version-pinned test record) |
| **References** | `docs/testing/master-51f0c9a1/README.md:20`; `docs/testing/master-51f0c9a1/post-release-report.md:97`, `:171`; `docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md:8`; `docs/testing/v6.4.0/c-e2e-run.sh:3`; `docs/testing/release/e2e-install.sh:4` (names its origin). |
| **CI/CD usage** | None (CI grep: 0 matches). The script that automation does use is `docs/testing/release/e2e-install.sh`, called from `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh:18` and tested by `tests/skills/test_release_testing_e2e_install.py`. |
| **Superseded by / duplicates** | Superseded for real use by `docs/testing/release/e2e-install.sh`; copied forward as `docs/testing/v6.4.0/c-e2e-run.sh` and `docs/testing/v6.4.1/c-e2e-run.sh`. |
| **Risk notes** | Removing it breaks the repeat instructions at this folder's `README.md:17-21` and the citation in guide D01. The script is pinned to one commit (`ANCHOR` at line 24) and stops if that commit is not in the clone (line 32). |
| **Recommendation** | KEEP — VERIFIED OK — the record of how the saved transcript was produced; the canonical successor exists and is the one wired to automation, so this copy stays only as history. |
| **Verification notes** | Read the whole script (262 lines). Confirmed it writes only under a `mktemp` folder in `/tmp` and reads the real home (lines 14-16, 65-76). Grepped `e2e-install|c-e2e-run` over `src/ tests/ scripts/ plugins/` and the docs to find the successor and its callers. The script was not run. |

### `docs/testing/master-51f0c9a1/post-release-report.md`

| Field | Value |
|-------|-------|
| **What it does** | The report of the `51f0c9a1` post-release run: what was scanned, updated and created, the install result, the reviews and a 33-row gap list. |
| **Nature** | doc (frozen run report) |
| **References** | `docs/testing/v6.4.0/user/D14-review-cli.md:3`, `D15-spec-panel-stoprule.md:3`, `D16-git-modular-ops.md:3` cite it by path; `docs/testing/master-51f0c9a1/README.md:7`. `resolve.py:856` names `post-release-report.md` as a record file. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Later reports exist for later anchors: `docs/testing/v6.4.0/post-release-report.md`, `v6.4.1/`, `v6.5.0/`. Each covers its own delta, so they do not replace this one. |
| **Risk notes** | Removing it breaks three citations in the v6.4.0 user guides. Many of its gap rows describe a state that has since changed (for example "no release note for the 1005 commits after v6.1.0"; `docs/releases/v6.4.0.md` now exists). |
| **Recommendation** | KEEP — VERIFIED OK — a dated record that three v6.4.0 guides cite; its out-of-date gap rows are history, not instructions. |
| **Verification notes** | Read lines 1-60 of the report (the header, summary, integrity findings and the start of the coverage table), not the rest. Checked the three inbound citations by grep `master-51f0c9a1/post-release-report`. Checked that `docs/testing/v6.0.0/post-release-report.md`, its stated baseline, exists. |

### `docs/testing/master-51f0c9a1/sysop/E01-ccsession-tier-policy.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for the per-user model tier policy of ccsession, written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | `docs/testing/v6.4.0/sysop/E01-ccsession-tier-policy.md:5` ("Supersedes: ... That guide stays as a historical record"); indexed at `docs/testing/master-51f0c9a1/post-release-manifest.json:2634`. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E01-ccsession-tier-policy.md`. |
| **Risk notes** | Removing it breaks the Supersedes pointer in the v6.4.0 guide. Following it today gives wrong results: the v6.4.0 guide says Tier 4 now has four slots and a three-slot fixture makes every later step fail (`v6.4.0/sysop/E01...:5`). |
| **Recommendation** | KEEP — VERIFIED OK — superseded and kept on purpose as history, with a pointer from its successor. |
| **Verification notes** | Read lines 1-40. Read the successor's lines 1-11 and compared the Supersedes lines. Confirmed the manifest index entry by grep. |

### `docs/testing/master-51f0c9a1/sysop/E02-ccsession-model-data-publishing.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for publishing ccsession model data, written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | `docs/testing/v6.4.0/sysop/E02-ccsession-model-data-publishing.md:5` (Supersedes line); `docs/testing/master-51f0c9a1/post-release-manifest.json:2635`. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E02-ccsession-model-data-publishing.md`. |
| **Risk notes** | Removing it breaks the Supersedes pointer. It expects model data version `2026-11-30.1` (line 5); the v6.4.0 guide for E01 names `2026-12-10.1` as the bundled version. |
| **Recommendation** | KEEP — VERIFIED OK — superseded and kept on purpose as history, with a pointer from its successor. |
| **Verification notes** | Read the header lines (1, 3, 5) by grep, not the full guide. Confirmed the successor's pointer and the manifest index entry by grep. |

### `docs/testing/master-51f0c9a1/sysop/E03-issue-watch.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for the `issue-watch` command group (7 subcommands at the anchor), written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | `docs/testing/v6.4.0/sysop/E03-issue-watch.md:5` (Supersedes line); `docs/testing/master-51f0c9a1/sysop/E04-issue-pipeline.md:646`; `docs/testing/master-51f0c9a1/post-release-manifest.json:2636`. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E03-issue-watch.md`. |
| **Risk notes** | Removing it breaks the Supersedes pointer and the cross-reference from E04 in the same folder. |
| **Recommendation** | KEEP — VERIFIED OK — superseded and kept on purpose as history, with a pointer from its successor. |
| **Verification notes** | Read the header lines (1, 3, 5) by grep, not the full guide. Confirmed the three inbound references by grep `master-51f0c9a1/sysop/E03`. |

### `docs/testing/master-51f0c9a1/sysop/E04-issue-pipeline.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for the `issue-pipeline` command group (20 subcommands at the anchor), written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | `docs/testing/v6.4.0/sysop/E04-issue-pipeline.md:5` (Supersedes line); `docs/testing/master-51f0c9a1/post-release-manifest.json:2637`. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E04-issue-pipeline.md`. |
| **Risk notes** | Removing it breaks the Supersedes pointer in the v6.4.0 guide. |
| **Recommendation** | KEEP — VERIFIED OK — superseded and kept on purpose as history, with a pointer from its successor. |
| **Verification notes** | Read the header lines (1, 3, 5) by grep, not the full guide. Confirmed the successor's pointer and the manifest index entry by grep. |

### `docs/testing/master-51f0c9a1/sysop/E05-sc-issue-claim-create-criteria.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `/sc:issue` claim, create and acceptance criteria, written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | Only its own folder's index: `docs/testing/master-51f0c9a1/post-release-manifest.json:2638`. Grep `master-51f0c9a1/sysop/E05` over the live tree: no other file. The successor says "Carried forward from the 51f0c9a1 guide" without a path (`docs/testing/v6.4.0/sysop/E05-sc-issue-claim-create-criteria.md:3`). |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E05-sc-issue-claim-create-criteria.md`, re-issued in full with changed steps 9 and 16. |
| **Risk notes** | Removing it alone leaves a dead index row in the folder's manifest; no document outside the folder points at it. |
| **Recommendation** | KEEP — VERIFIED OK — the Pass 1 note is confirmed (no outside file names the path), but the file is one piece of a frozen record that is kept whole as history; any removal should be decided for the whole folder, not this file. |
| **Verification notes** | Read the header lines (1, 3, 7) by grep, not the full guide. Grepped the exact path across `src/ tests/ scripts/ plugins/ skills/ agents/ docs/`. Read the successor's line 3. |

### `docs/testing/master-51f0c9a1/sysop/E06-launch-level-guard.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for the launch-level guard, the pre-push hook and job identity, written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | Only its own folder's index: `docs/testing/master-51f0c9a1/post-release-manifest.json:2639`. Grep `master-51f0c9a1/sysop/E06` over the live tree: no other file. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E06-launch-level-guard.md`, which records three changes at line 3: guard version stamp 6, pre-push version stamp 4, and `staging` as a fourth protected branch. |
| **Risk notes** | Removing it alone leaves a dead index row. Following it today would expect older version stamps and three protected branches. |
| **Recommendation** | KEEP — VERIFIED OK — superseded, kept as part of a frozen record; decide removal for the whole folder, not this file. |
| **Verification notes** | Read the header lines (1, 3, 7) by grep and two body matches (lines 39, 46), not the full guide. Grepped the exact path across the live tree. Read the successor's line 3. |

### `docs/testing/master-51f0c9a1/sysop/E07-orca-worker-hooks.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for the Orca worker hooks, written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | Only its own folder's index: `docs/testing/master-51f0c9a1/post-release-manifest.json:2640`. Grep `master-51f0c9a1/sysop/E07` over the live tree: no other file. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E07-orca-worker-hooks.md`. |
| **Risk notes** | This guide states a behaviour that is now wrong: it says `worker-stop-guard.sh` never blocks (lines 5, 10), and the successor says the hook is version 3 and blocks, "the old guide said it never blocks, which is wrong at this tag" (`v6.4.0/sysop/E07...:3`). Removing it alone leaves a dead index row. |
| **Recommendation** | KEEP — VERIFIED OK — superseded and factually out of date, but kept as part of a frozen record whose successor already names the error; decide removal for the whole folder. |
| **Verification notes** | Read the header lines (1, 3, 7) and the `never block` matches (lines 5, 10) by grep, not the full guide. Grepped the exact path across the live tree. Read the successor's line 3. |

### `docs/testing/master-51f0c9a1/sysop/E08-observe.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `superclaude observe`, written against commit `51f0c9a1`. |
| **Nature** | doc (version-pinned hand-test guide) |
| **References** | Only its own folder's index: `docs/testing/master-51f0c9a1/post-release-manifest.json:2641`. Grep `master-51f0c9a1/sysop/E08` over the live tree: no other file. |
| **CI/CD usage** | None (CI grep: 0 matches). |
| **Superseded by / duplicates** | Superseded by `docs/testing/v6.4.0/sysop/E08-observe.md`, which says at line 3 that the observe code has no difference between the two anchors and only version strings changed, so the two guides are near-duplicates. |
| **Risk notes** | Removing it alone leaves a dead index row. The successor's step at line 210 relies on a terminal run that was done only when this older guide was written. |
| **Recommendation** | KEEP — VERIFIED OK — a near-duplicate of its successor, kept as part of a frozen record; decide removal for the whole folder, not this file. |
| **Verification notes** | Read the header lines (1, 3, 7) by grep, not the full guide. Grepped the exact path across the live tree. Read the successor's lines 3, 7 and 210. |

## Broken References Found

- [ ] `docs/memory/reflect/deviation-patterns-issue-610.md:4` -> `.dev/reflect/pre-issue-610-20261126032134/REPORT.md` — the full review the note points to is not in this checkout
- [ ] `docs/swarm/post-release-metrics.md:166` -> `.dev/releases/complete/MultiModelSwarm/tasklist/phase-9-tasklist.md` — the source of the deliverable
- [ ] `docs/swarm/post-release-metrics.md:168` (also `:15`) -> `.dev/releases/complete/MultiModelSwarm/merged-requirements.compressed.md` — the parent spec
- [ ] `docs/releases/v6.3.0.md:36` (also `:122`, `:152`) -> `CHANGELOG.md` section "6.3.0" — the changelog has no such section
- [ ] `docs/releases/v6.3.0.md:59` (also `:131`, `:135`) -> git tag `v6.3.0` — never tagged per `docs/getting-started/upgrading.md:10` (tag list not read directly)
- [ ] `docs/memory/token_efficiency_validation.md:35` (also `:46`, `:54`, `:63`) -> `plugins/superclaude/commands/pm.md` lines 121-793 — the file is 112 lines (the document admits this at line 6)
- [ ] `docs/memory/token_efficiency_validation.md:61` (also `:179`) -> `docs/research/llm-agent-token-efficiency-2025.md` — missing (admitted in the document)
- [ ] `docs/reference/pm-agent-autonomous-reflection.md:56` (also `:292`) -> `plugins/superclaude/commands/pm.md` lines 870-1016 — the file is 112 lines (admitted at line 5)
- [ ] `docs/reference/pm-agent-autonomous-reflection.md:296` and `:301` -> `docs/research/llm-agent-token-efficiency-2025.md`, `docs/research/reflexion-integration-2025.md` — both missing (admitted in the document)
- [ ] `docs/testing/master-51f0c9a1/audit.log:6` (also `:16`, `:17`; `post-release-report.md:5-6`) -> `/home/coder/workspaces/worktrees/IronClaude/post-release-master-51f0c9a1/...` — absolute paths of a worktree that is no longer on this host (historical record)

## Remaining / Not Audited

- (none)

Limits of what was read: `docs/reference/complexity-consumer-inventory.md` (265 KB) was read at its first 40 lines and headings only; the sysop guides E02 to E08 were read at their header lines and a few targeted matches; `post-release-report.md` at its first 60 lines. No shell tool was available, so nothing was run: the git tag list, GitHub issue states and the two metrics scripts were not executed. Worktrees were checked on this host only.

## Summary

- KEEP: 13 | MOVE: 0 | DELETE: 0 | FLAG: 12 | Broken references: 10

Systemic note for Pass 3: `docs/memory/reflect/` holds 45 per-worktree files and nothing ever removes a file once its worktree is gone; the seven FLAGs above are instances of that one gap.
