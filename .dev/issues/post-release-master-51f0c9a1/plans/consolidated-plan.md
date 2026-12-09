# Consolidated plan (Wave 3 gate) — /sc:post-release master-51f0c9a1

Untagged run, anchor `51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998` (IronClaude `master` after release PRs 1229 and 1248).
Pre-tag run confirmed by Clay on 8 December 2026. Mode: ADDITIVE (prior manifests found:
`docs/testing/v5.0.0/post-release-manifest.json`, `docs/testing/v6.0.0/post-release-manifest.json`; the brief expected ground-up,
the evidence says additive). Baseline `v6.0.0` (last post-release run). Previous tag `v6.1.0` was never post-released.
Install-surface class: `package`. Inputs: scans S1 to S6 in `scans/`.

## Per-workstream decision (one-shot vs decompose)

| Workstream | Decision | Why |
|---|---|---|
| A user docs | decompose: 3 writers (WA1, WA2a, WA2b) on disjoint files | 32 + 17 + 21 + 17 stale claims across ~40 files |
| B tech docs | decompose: writers WB* after scan S5 reports | scan S5 pending when this plan was written |
| C install | one-shot: `docs/testing/master-51f0c9a1/c-e2e-run.sh`, run for real in throwaway homes | installer files changed since v6.0.0 (`install_*.py`, `main.py`, `pyproject.toml`) |
| D user guides | decompose: 13 guides, 4 writers | S6 section 6 |
| E sysop guides | decompose: 12 guides (sysop surface exists), 3 writers | S6 section 6 |

## Ownership (no file has two owners; a writer touches only its own files)

| Writer | Owns |
|---|---|
| WA1 | `README.md`, `docs/getting-started/{installation,upgrading,quick-start}.md`, `docs/reference/{common-issues,troubleshooting,README}.md`, `docs/reference/complexity-framework.md`, `docs/user-guide/{mcp-servers,codegraph}.md`, `docs/guides/reflect-cli-tools-guide.md`, `CHANGELOG.md` |
| WA2a | `docs/user-guide/{cli-groups,orchestrator-mode,observer,run-ledger}.md`, `docs/swarm/**` (not `release-notes-v1.md`: historical, report only) |
| WA2b | `docs/user-guide/{commands,flags,how-we-work,brainstorm,modes,agents,freshness-hooks,session-management}.md`, new `docs/user-guide/ccsession.md` |
| WB* | assigned after scan S5 |
| WD1..WD3, WS1..WS3 | `docs/testing/master-51f0c9a1/user/D*.md` and `docs/testing/master-51f0c9a1/sysop/E*.md` (guide id map: S6 `Unn` is guide `Dnn`, S6 `Snn` is guide `Enn`) |
| orchestrator | `docs/testing/master-51f0c9a1/{c-e2e-run.sh,c-e2e-transcript.txt,post-release-report.md,post-release-manifest.json,audit.log,README.md}` |

## Out of scope for editing (record as gaps, do not edit)

- Installed primitives and product code: `src/superclaude/**`, `plugins/superclaude/**`, `scripts/**`, `tests/**`. A defect there is a
  gap with evidence (example: `commands/help.md` says "six process levels"; `core/HOW-WE-WORK.md:13-17` has three).
- Historical records: `docs/testing/v5.0.0/**`, `docs/testing/v6.0.0/**`, `docs/designs/**`, `docs/releases/v*.md`, `docs/memory/**`,
  `.dev/**` except this run's own folder.
- Generated indexes with no generator in the repository: `PROJECT_INDEX.md`, `PROJECT_INDEX.json` (gap, not hand-edited).
- Root `VERSION` file (`3.7`; read only by `scripts/build_superclaude_plugin.py`): release-integrity note, not edited.
- A release note for what shipped after 6.1.0: belongs to the release gate; gap.

## Version wording rule (untagged run)

The code says `6.1.0` at the anchor, but the anchor is 1005 commits past tag `v6.1.0`. A claim that is true of the `v6.1.0` tag
may be false of `master`. Counts (commands, agents, skills, core files, templates, hooks) must say which they describe.
Evidence for counts: S3 (`superclaude install --list` at the anchor: 38 commands, 45 agents, 30 skills, 15 core files, 53 templates)
and the install transcript `docs/testing/master-51f0c9a1/c-e2e-transcript.txt` (counts at v6.1.0 and at the anchor, once it exists).
Conversation retention at the anchor is 90 days (`retention.py:63 MIN_DAYS = 90`); `installation.md` already says so.

## Known gaps carried to the report (so far)

G-01 `PROJECT_INDEX.md/json` is a 4.3.5-era snapshot, no generator in the repo (S4).
G-02 No release note for what shipped on master after 6.1.0; CHANGELOG `[Unreleased]` has 13 entries for 1005 commits (S4).
G-03 `commands/help.md:3,65,73,103` says six process levels; the routing guide has three (S2, S3, S6). Product-text defect.
G-04 Root `VERSION` reads `3.7` while the CLI prints 6.1.0 (carried from v6.0.0; S4, S6).
G-05 Issue-template tiers (ISSUE-TIERS, ISSUE-STANDARD, ISSUE-FULL) have no user page (S3).
G-06 Settings-defaults reference (every key the installer fills) has no page (S3), unless WA1 adds it.
G-07 Slash commands never covered by a hand guide (S6 section 5 list).
G-08 Version metadata says 6.1.0 for code 1005 commits later: release-integrity note (brief decision).
G-09 Real home shared with other sessions: install run 1 saw `~/.claude/skills/ccsession-tag/MODEL-TIERS.md` rewritten by another
     process (text not present in any ref of this repository); not caused by the script (see report).
(S5 findings and anything the writers cannot verify are added by the orchestrator at assembly.)
