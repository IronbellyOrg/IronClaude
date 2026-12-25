# Batch 04 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 04

Searches reused in the profiles below (each run once, results quoted per file):

- **S1**: grep `deviation-patterns|docs/memory/reflect` in `src/ tests/ scripts/ plugins/ skills/ agents/ docs/ .github/`: 18 hits. None names a slug of this batch; the only slug-named hit is `post-release-v5.0.0`, which is not in this batch.
- **S2**: grep `docs/memory|memory/reflect` in `.github/**`, `Makefile`, `.gitignore`, `.gitattributes`, `.pre-commit-config.yaml`, `pyproject.toml`, `package.json`: 0 hits.
- **S3**: worktree folders on this machine (Glob `*/CLAUDE.md` under `/home/coder/workspaces/worktrees/IronClaude/`): `Coordinator`, `cleanup-audit`, `cleanupaudit-fable`, `issue-1220`, `issue-1247`, `issue-1264`, `issue-1402`, `issue-1685`, `issue-1720`, `issue-1728`, `issue-716`, `issue-775`. The main checkout is `/home/coder/workspaces/IronClaude`, with nothing under its `.dev/worktrees/`. No folder has the basename of any reflect slug in this batch. Other machines were not checked.
- **Reflect loading rule**: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` reads `docs/memory/reflect/deviation-patterns-{slug}.md` at the start of a run and `:603` rewrites it at the end. `:607` takes the slug from the working folder's basename and keeps 20 entries and 90 days. `:611` applies that trim only when the file is written, and `:616` says no primitive deletes a memory file. `docs/developer-guide/session-memory.md:94` documents the same.
- **Retention date**: 90 days before 2026-12-25 is 2026-09-26. No entry in any reflect file of this batch is older than that.

## Profiles

### `docs/memory/last_session.md`

| Field | Value |
|-------|-------|
| **What it does** | A session summary dated 2025-10-17, mostly in Japanese, reporting a 2,760-line PM Agent test suite and a metrics collection system as built. |
| **Nature** | one-time artifact (doc) |
| **References** | grep `docs/memory/(last_session\|next_actions\|patterns_learned\|pm_context)` in src, tests, scripts, plugins, skills, agents, docs, .github: `docs/memory/README.md:90-92` (described as "Session notes and context from previous work sessions"), its own line 280, and `src/superclaude/pytest_plugin.py:124`. The plugin hit is a docstring for a fixture that creates an empty temporary file (`:132-138`), so it does not read this file. The PM agent reads `.superclaude/memory/last_session.md` instead (`src/superclaude/agents/pm-agent.md:36`, `:110`). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | Its role is superseded by `.superclaude/memory/last_session.md` (`src/superclaude/agents/pm-agent.md:36`). No `_v2` or `_new` variant found in `docs/memory/`. |
| **Risk notes** | Removing it breaks no code or test. `docs/memory/README.md:90-92` would then describe a missing file. Leaving it misleads readers: it has no "historical" banner, unlike `pm_context.md:3`. |
| **Recommendation** | FLAG — STALE — it describes things that do not exist. `tests/pm_agent/` (lines 223, 275) is absent (Glob `tests/pm_agent/*`: 0 files). Lines 102-103 and 119 tell the reader to run `python scripts/...` and line 266 `pip install scipy`, which the project's UV-only rule forbids. Action: either delete it together with `docs/memory/README.md:90-92`, or add the same "historical 2025-10-17" status line that `pm_context.md:3` carries. A maintainer's word on whether the 2025-10 notes have record value settles it. |
| **Verification notes** | (1) Read all 321 lines. (2) Glob `tests/pm_agent/*`: 0. (3) Glob confirmed `scripts/analyze_workflow_metrics.py`, `scripts/ab_test_workflows.py` and `docs/memory/WORKFLOW_METRICS_SCHEMA.md` exist, so those three claims are true. (4) Read `pytest_plugin.py:108-146`. (5) grep of `pm-agent.md` for `.superclaude/memory/`. Not checked: whether the 94% and 60% figures were ever measured. |

### `docs/memory/next_actions.md`

| Field | Value |
|-------|-------|
| **What it does** | A to-do list dated 2025-10-17 (Japanese and English) for setting up pytest, running `tests/pm_agent/`, and starting metrics collection and A/B tests, with a timeline ending January 2026. |
| **Nature** | one-time artifact (doc) |
| **References** | Same grep as above: `docs/memory/README.md:94-96` and `src/superclaude/pytest_plugin.py:125` (docstring of a temp-file fixture, not a read of this file). The PM agent uses `.superclaude/memory/next_actions.md` (`src/superclaude/agents/pm-agent.md:37`, `:115`). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | Role superseded by `.superclaude/memory/next_actions.md` (`pm-agent.md:37`). Its content overlaps the "Next Actions" section of `docs/memory/last_session.md:213-251`. No `_v2` variant found. |
| **Risk notes** | Removing it breaks no code or test. `docs/memory/README.md:94-96` would dangle, and that README line is already wrong: it calls the file "Planned improvements and next steps for the memory system", but the file is a dated test-run plan. |
| **Recommendation** | FLAG — STALE — false or expired claims. `tests/pm_agent/` (lines 51-60, 251) is absent. `pytest.ini` (line 252) is absent at the root (Glob: 0). `docker compose exec workspace` (line 21) has no compose file at the root (Glob `docker-compose*.yml`, `compose*.y*ml`: 0). `pip install` and `python -m venv` (lines 22-27) break the UV-only rule. The timeline (lines 269-287) ended over a year ago. Action: delete with README lines 94-96, or add a historical banner and correct the README description. |
| **Verification notes** | (1) Read all 333 lines. (2) Globs for `tests/pm_agent/*`, `pytest.ini` and compose files: 0 each. (3) Both analysis scripts exist. (4) Read `pytest_plugin.py:117-145`. Not checked: the claim "pm.md specification (Line 870-1016)" at line 322; compose files outside the repository root. |

### `docs/memory/patterns_learned.jsonl`

| Field | Value |
|-------|-------|
| **What it does** | One JSON line dated 2025-10-16 recording the pattern "PM Agent uses local files in docs/memory/ instead of Serena MCP". |
| **Nature** | data (legacy record) |
| **References** | grep `patterns_learned` in src, tests, scripts, plugins, skills, agents, docs, .github: 3 hits, all in `docs/memory/README.md` (`:68` "existing records; nothing writes it", `:105`, `:133`). No code reads or writes it. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. The live error-learning store is `docs/memory/solutions_learned.jsonl` (`docs/memory/README.md:13-17`), which has a different layout. |
| **Risk notes** | No runtime, test or CI impact if removed. `docs/memory/README.md:72` and `:107` tell maintainers to leave it in place, so removing it needs those lines changed too. |
| **Recommendation** | FLAG — STALE — the single record is no longer true, because the PM agent now reads `.superclaude/memory/` (`src/superclaude/agents/pm-agent.md:34-37`), and nothing consumes the file. Action: a maintainer decides whether to keep the README's "leave in place" rule; if not, delete the file and the three README passages. Not marked DELETE because the README names it and says to keep it. |
| **Verification notes** | (1) Read the file (1 line). (2) grep `patterns_learned` across the live tree: README only. (3) Read `docs/memory/README.md:68-74, 100-107, 128-134`. (4) Ruled out dynamic loading by name: no hit for the bare name in any `.py` under src, tests or scripts. Not checked: a glob loader over `docs/memory/*.jsonl` (the README's backup command at `:119` is the only such glob I saw). |

### `docs/memory/pm_context.md`

| Field | Value |
|-------|-------|
| **What it does** | Design notes from 2025-10-17 on a token-saving, layered way for the PM Agent to load context. Line 3 labels the file as historical, unmeasured and partly superseded. |
| **Nature** | doc (historical design note) |
| **References** | `docs/memory/README.md:82-84` (described as historical), `docs/memory/token_efficiency_validation.md:62` and `:180`, and `src/superclaude/pytest_plugin.py:123` (docstring of a fixture that makes an empty temp file; line 3 of this file says the same). `.github/workflows/test.yml:249` and `README.md:151` name the `pm_context` fixture, not this file. |
| **CI/CD usage** | None for the file. S2: 0 hits. |
| **Superseded by / duplicates** | Its role as live context is superseded by `.superclaude/memory/pm_context.md` (`src/superclaude/agents/pm-agent.md:34`, `:134`). The current description of the memory system is `docs/user-guide/memory-system.md` (exists). No `_v2` variant found. |
| **Risk notes** | Removing it leaves two dangling mentions in `token_efficiency_validation.md` and one README section. No code or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — the Pass 1 doubt (stale, names missing folders) is already handled inside the file: line 3 marks it historical, and lines 26, 27 and 95 mark the missing folders as "historical; no longer in the repository". |
| **Verification notes** | (1) Read all 105 lines. (2) Checked claims: `docs/user-guide/memory-system.md` exists; `plugins/superclaude/commands/pm.md` exists; `docs/research/*` returns 0 files, matching line 27; `tests/unit/test_reflexion.py` exists; the fixture really creates empty temp files (`pytest_plugin.py:132-138`). (3) README description agrees with the file's own banner. Not checked: `docs/pdca/` absence (my Glob matched files only), and `src/superclaude/pm_agent/reflexion.py` was not opened. |

### `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P1.md`

| Field | Value |
|-------|-------|
| **What it does** | Lessons that `/sc:reflect` (the plan-review command) saved for a worktree named `OrcaCLICommandRefactor-P1`: one entry dated 2026-11-06 about weak acceptance checks in a regenerated plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern only: `SKILL.md:601`, `:603`, slug from folder basename (`:607`); documented at `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. Sibling files `-P2` and `-Specs` hold different entries (compared by reading all three). |
| **Risk notes** | No code, test or CI impact if removed. The only loss is the lesson text if a folder of this name ever runs reflect again. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder named `OrcaCLICommandRefactor-P1` exists on this machine (S3), so nothing reads it, and the 90-day trim can never run on it because it only runs on write (`SKILL.md:611`). Action: the owner decides on pruning files of retired worktrees; `orca worktree list` on every machine in use settles liveness. Not DELETE: the skill says only the user removes these (`SKILL.md:616`). |
| **Verification notes** | (1) Read all 7 lines. (2) S1 slug search. (3) S3 worktree list. (4) Entry date 2026-11-06 is inside the 90-day window. Not checked: worktrees on other machines; the cited `qa.md:9, :17`. |

### `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P2.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for a worktree named `OrcaCLICommandRefactor-P2`: one entry dated 2026-11-07 listing seven plan-defect patterns found while reviewing an "unattended mode" conversion plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found; content differs from `-P1` and `-Specs`. |
| **Risk notes** | No code, test or CI impact if removed; lesson text would be lost. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3), and the trim never runs without a write (`SKILL.md:611`). Action: same owner decision as for `-P1`; `orca worktree list` settles it. |
| **Verification notes** | (1) Read all 13 lines. (2) S1 slug search. (3) S3. (4) Entry date inside the 90-day window. Not checked: other machines; the cited `workflow.md:72`. |

### `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for a worktree named `OrcaCLICommandRefactor-Specs`: six entries from 2026-11-03 and 2026-11-04 about recurring plan defects in the Orca worker-contract and developer-guide plans. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. Some lessons recur in other files (the "0 Pass-1 ids forces Tier 2" note appears in at least six files of this batch), but no file is a copy. |
| **Risk notes** | No code, test or CI impact if removed. This is the oldest file in the batch (2026-11-03); its entries reach 90 days around 2027-02-01. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; if the lessons have lasting value, fold them into a repo-level notes file before removal. |
| **Verification notes** | (1) Read all 26 lines, 6 `##` entries. (2) S1. (3) S3. (4) Dates inside the 90-day window. Not checked: other machines; the cited skill line numbers. |

### `docs/memory/reflect/deviation-patterns-WorkerContractFollowups.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for a worktree named `WorkerContractFollowups`: one entry dated 2026-11-06 with four patterns about test assertions that pin a phrase too loosely. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; `orca worktree list` settles it. |
| **Verification notes** | (1) Read all 7 lines. (2) S1. (3) S3. (4) Date inside the 90-day window. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for a worktree named `brainstorm-reflect-panel`: 16 entries from the "shadow panel" review experiments of November 2026, mixing plan-defect patterns with notes on how the review panel tooling behaves. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. It is the largest reflect file in the batch (112 lines). |
| **Risk notes** | No code, test or CI impact if removed. It holds the most reusable material in the batch, so removal loses real notes. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory with format drift: no folder of this name on this machine (S3); the file has no title line; entries are not in date order (the 2026-11-13 entries come before the 2026-11-04-named ones) and most carry no date. That makes the "last 20, 90 days" trim (`SKILL.md:607`) ambiguous for this file. Action: the owner decides whether to move the panel-tooling notes into a tracked doc before pruning. |
| **Verification notes** | (1) Read all 112 lines, counted 16 `##` headings. (2) S1. (3) S3. (4) Latest dated entry is 2026-11-19, inside the window. Not checked: other machines; the commit ids quoted in the entries. |

### `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for a worktree named `fix-flaky-parallel-thread-test`: one entry (run id dated 2026-11-08) from a review of the Orca worktree-agent enforcement plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug, confirming the Pass 1 note). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3). The file's name is also misleading, since the content is about the Orca worktree-agent plan and not a flaky test; that is the reused worktree's name, not an error in the file. Action: same owner decision. |
| **Verification notes** | (1) Read all 10 lines. (2) S1. (3) S3. (4) Date inside the 90-day window. Not checked: `WARNING_ORDER` in `orca_worktree.py` (my grep for a module-level `WARNING_ORDER =` in src, tests and scripts `.py` files returned no hit, so that claim is unconfirmed). |

### `docs/memory/reflect/deviation-patterns-issue-1062.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1062` worktree: one entry dated 2026-12-11 from the plan review for the watcher-made operation id. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — no `issue-1062` folder on this machine (S3), and line 9 points at `.dev/reflect/pre-designSpec-20261211174528/REPORT.md`, which is not in this checkout. Action: the owner decides on pruning; confirming that issue 1062 is closed and its worktree retired settles it. |
| **Verification notes** | (1) Read all 10 lines. (2) S1. (3) S3. (4) Glob `.dev/reflect/pre-designSpec-20261211174528/*`: 0 files, while 14 sibling report folders exist. Not checked: other machines; the issue's state on GitHub. |

### `docs/memory/reflect/deviation-patterns-issue-1078-fu.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1078-fu` worktree: two entries (2026-12-13 and 2026-12-14) from two reviews of the issue 1078 follow-up plan, mostly about tests that pin exact phrases. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no `issue-1078-fu` folder on this machine (S3). Action: same owner decision; the worktree's retirement record settles it. |
| **Verification notes** | (1) Read all 15 lines. (2) S1. (3) S3. (4) Dates inside the 90-day window. Not checked: other machines; the cited `tests/skills/test_issue_protocol.py` sha pin. |

### `docs/memory/reflect/deviation-patterns-issue-1099.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1099` worktree: two entries (2026-12-22 and 2026-12-23) from two reviews of the progress-bars plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it now could drop memory for work that finished two days ago and may get a follow-up run in a folder of the same name. |
| **Recommendation** | KEEP — VERIFIED OK — two to three days old, well inside the 90-day rule, in the place the skill writes to, and both report paths it cites exist. No `issue-1099` folder is on this machine (S3), so liveness is unproven but recent. |
| **Verification notes** | (1) Read all 15 lines. (2) Glob confirmed `.dev/reflect/pre-designSpec-20261222215123/REPORT.md` and `.dev/reflect/pre-designSpecR1-20261222230433/REPORT.md` exist. (3) S1, S3. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-1105.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1105` worktree: one entry (run id dated 2026-12-11) from the review of the issue-watch status counts plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no `issue-1105` folder on this machine (S3). The content is still accurate: `AUTO_RETRY_ALLOWED = False` is at `src/superclaude/cli/issue_watch/launch.py:135`, as the entry says. Action: same owner decision. |
| **Verification notes** | (1) Read all 9 lines. (2) grep `^AUTO_RETRY_ALLOWED\s*=`: `launch.py:135`. (3) S1, S3. (4) Date inside the 90-day window. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-1273.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1273` worktree: one entry dated 2026-12-11 from the helper-style plan review, about a build target that both generates and checks a file. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no `issue-1273` folder on this machine (S3). Action: same owner decision. |
| **Verification notes** | (1) Read all 8 lines. (2) S1. (3) S3. (4) Date inside the 90-day window. Not checked: other machines; the Makefile comment the entry quotes. |

### `docs/memory/reflect/deviation-patterns-issue-1319.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1319` worktree: two entries dated 2026-12-13 from two reviews of the workflow repair-pass plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no `issue-1319` folder on this machine (S3). Action: same owner decision. |
| **Verification notes** | (1) Read all 14 lines. (2) S1. (3) S3. (4) Dates inside the 90-day window. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-1347-2.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1347-2` worktree: four entries from 2026-12-21 to 2026-12-23 covering the Sweep Engine stage 2 plan and two smaller plans. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it now could drop memory for work two days old. |
| **Recommendation** | KEEP — VERIFIED OK — recent, inside the retention rule, correctly placed, and its code claim holds: `KIND_ORDER` is defined at `src/superclaude/cli/coord_watch/changes.py:60`. No `issue-1347-2` folder on this machine (S3). |
| **Verification notes** | (1) Read all 23 lines. (2) grep `^KIND_ORDER\s*=`: `changes.py:60`. (3) Glob confirmed `.dev/reflect/pre-designSpec-20261221200802/REPORT.md` and `...210928/REPORT.md` exist. (4) S1, S3. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-1420.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1420` worktree: six entries from 2026-12-22 and 2026-12-23 on the plans to speed up the Python 3.10 CI job. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it now could drop memory for multi-stage work two days old. |
| **Recommendation** | KEEP — BROKEN REFS — recent and correctly placed, but all six "Full review:" lines (10, 19, 29, 37, 45, 51) point at `.dev/reflect/pre-TASK-WF-.../REPORT.md` files that are not in this checkout. Action: commit those reports from the `issue-1420` worktree or drop the six lines. |
| **Verification notes** | (1) Read all 51 lines, 6 `##` entries. (2) Glob for the two `designSpec*` report paths and `pre-TASK-WF-issue1420Stage*/REPORT.md`: 0 files. (3) S1, S3 (no `issue-1420` folder on this machine). Not checked: other machines; whether the reports exist on an unmerged branch. |

### `docs/memory/reflect/deviation-patterns-issue-1479.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1479` worktree: two entries dated 2026-12-20 from two reviews of the release-testing live-session plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it now could drop memory for work five days old. |
| **Recommendation** | KEEP — VERIFIED OK — recent, correctly placed, and its checkable claims hold: `.dev/issues/1479/proof/home-env.txt` exists, and `parse_flags` and `NOBLOCK` appear in `src/superclaude/skills/sc-release-testing-protocol/scripts/` (`common.sh`, `run-test.sh`). No `issue-1479` folder on this machine (S3). |
| **Verification notes** | (1) Read all 16 lines. (2) Glob for the proof file: found. (3) grep `validate_label\|parse_flags\|NOBLOCK` in src and scripts: 4 files, including `common.sh` and `run-test.sh`. (4) S1, S3. Not checked: the cited test line numbers. |

### `docs/memory/reflect/deviation-patterns-issue-1691.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lesson for the `issue-1691` worktree: one entry (run id dated 2026-12-24) about a comparison rule that misses test files skipped as a whole. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it drops a one-day-old note. |
| **Recommendation** | KEEP — VERIFIED OK — one day old and correctly placed. It has no title line, but the skill defines an entry only as a `## <run-id>` section (`SKILL.md:607`), so that is a form matter. No `issue-1691` folder on this machine (S3). |
| **Verification notes** | (1) Read all 3 lines. (2) `tests/ci_support/record.py` exists (Glob), and `skipped_files` is read by `scripts/ci_selection.py:830`. (3) S1, S3. Not checked: that `skipped_files` is written inside `record.py` itself (my grep was capped at 12 lines and showed only the `scripts/` hits). |

### `docs/memory/reflect/deviation-patterns-issue-1700.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-1700` worktree: two entries (run ids dated 2026-12-24) from two failed plan reviews for late answers and task notices. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it drops one-day-old memory for a plan that failed review twice and is likely to be reviewed again. |
| **Recommendation** | KEEP — VERIFIED OK — one day old, correctly placed, two well-formed entries. No `issue-1700` folder on this machine (S3). |
| **Verification notes** | (1) Read all 13 lines. (2) S1 slug search. (3) S3. (4) Checked the entry format against `SKILL.md:607`. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-1741.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lesson for the `issue-1741` worktree: one two-sentence entry (run id dated 2026-12-24) recording a failed plan review with 9 blocking findings. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Loaded by pattern: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601` and `:603`; documented at `docs/developer-guide/session-memory.md:94`. Not named anywhere (S1: 0 hits for this slug). |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it drops a one-day-old note for a plan that is likely to be reviewed again. |
| **Recommendation** | KEEP — VERIFIED OK — one day old and correctly placed. No title line, which is a form matter only. No `issue-1741` folder on this machine (S3). |
| **Verification notes** | (1) Read all 3 lines. (2) S1 slug search. (3) S3. (4) Checked the entry format against `SKILL.md:607`. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-305-pr-submit-conflicts` worktree: one entry dated 2026-11-04 from the conflict-resolution plan review, about task ordering and dependency edges. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3), and the name uses the old long worktree form, so a new worktree for issue 305 would be called `issue-305-...` differently and would not read it. Action: same owner decision. |
| **Verification notes** | (1) Read all 9 lines. (2) S1. (3) S3. (4) Date inside the 90-day window. Not checked: other machines; the cited `sc-implement-protocol SKILL.md:79, :97`. |

### `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-315-ccsession-name-prompt` worktree: one entry dated 2026-11-05 from the review of the session-naming question plan. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3). The `validate_label` function it discusses still exists in `src/superclaude/skills/ccsession-tag/ccsession`, so the lesson is still about live code. Action: same owner decision. |
| **Verification notes** | (1) Read all 9 lines. (2) grep `validate_label` in src and scripts: found in `ccsession-tag/ccsession`. (3) S1, S3. (4) Date inside the 90-day window. Not checked: other machines. |

### `docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md`

| Field | Value |
|-------|-------|
| **What it does** | Reflect lessons for the `issue-326-git-pm-workflows` worktree: one entry (run id dated 2026-11-26) from the review of a 38-task plan for the git command and the implement commit step. |
| **Nature** | data (generated cross-session memory, tracked) |
| **References** | Not named anywhere (S1: 0 hits for this slug). Loaded by pattern: `SKILL.md:601`, `:603`, `:607`; `docs/developer-guide/session-memory.md:94`. |
| **CI/CD usage** | None. S2: 0 hits. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No code, test or CI impact if removed. |
| **Recommendation** | FLAG — STALE — orphaned per-worktree memory: no folder of this name on this machine (S3). Action: same owner decision; `orca worktree list` settles it. |
| **Verification notes** | (1) Read all 9 lines. (2) S1. (3) S3. (4) Date inside the 90-day window. Not checked: other machines; the cited test files `test_task_workspace_lifecycle.py` and `test_implement_severity_static.py`. |

## Broken References Found

- [ ] `docs/memory/last_session.md:223` -> `tests/pm_agent/` — test folder the summary says was built; also cited at line 275
- [ ] `docs/memory/next_actions.md:51` -> `tests/pm_agent/` — commands to run a test folder that does not exist; also lines 54-60 and 251
- [ ] `docs/memory/next_actions.md:252` -> `pytest.ini` — listed as ready; not at the repository root
- [ ] `docs/memory/reflect/deviation-patterns-issue-1062.md:9` -> `.dev/reflect/pre-designSpec-20261211174528/REPORT.md` — "Full review" pointer
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md:10` -> `.dev/reflect/pre-TASK-WF-designSpec-20261222-080533-20261222081259/REPORT.md` — "Full review" pointer
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md:19` -> `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/REPORT.md` — "Full review" pointer
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md:29` -> `.dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-183103-20261222184158/REPORT.md` — "Full review" pointer
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md:37` -> `.dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-192102-20261222192417/REPORT.md` — "Full review" pointer
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md:45` -> `.dev/reflect/pre-TASK-WF-issue1420Stage3-20261223-034103-20261223034541/REPORT.md` — "Full review" pointer
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md:51` -> `.dev/reflect/pre-TASK-WF-issue1420Stage3R-20261223-040531-20261223040759/REPORT.md` — "Full review" pointer

Cross-cutting note for the orchestrator: all 14 flagged reflect files share one cause. The reflect skill names its tracked memory file after the working folder, and worktree folders are named per issue, so every finished worktree leaves a file that nothing reads again and that the 90-day trim never touches (it runs only on write, `SKILL.md:611`). `docs/memory/reflect/` holds 39 such files in total. One decision on that rule covers all of them.

## Remaining / Not Audited

- (none)

## Summary

- KEEP: 8 | MOVE: 0 | DELETE: 0 | FLAG: 17 | Broken references: 10

Not checked, and a risk to the 14 worktree-liveness flags: worktrees on other machines or workspaces, and the open or closed state of the issues on GitHub. I had no shell, so liveness rests on the folder listing of this machine only.
