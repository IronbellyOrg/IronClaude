# /sc:analyze report: coordinator items C22, C23, C24 (issues #803, #804, #805)

Command: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a716/8/analyze`
Checked on master `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9` (HEAD of this worktree), 2026-11-24.
Codegraph: index_state=fresh, checked_at=2026-11-24T21:06:16Z; degraded: none (graph rows used only to locate files; every cited line was read or grepped).

Target choice: `src/superclaude/cli/issue_watch` is the narrowest path that holds the per-repo config loader (C22), the repository list (C23) and the launch argv (C22). C24 (a spec home) has no source path; it was checked by Grep over `src/`, `docs/` and the plan files.

## Architecture findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| A1 | Medium | No coordinator command, skill or `superclaude coordinator` group exists on master, so all three items have nothing to extend yet. | `ls src/superclaude/skills src/superclaude/commands src/superclaude/cli` show no `coordinator`; Grep of `src docs tests` for `superclaude coordinator` and `sc:coordinator` returns nothing. SPEC.md:62 says NOT BUILT. |
| A2 | Medium | The per-repo config on master has no tier key and rejects unknown keys, so a tier key needs a loader change in the same PR (SPEC FR-12). | `src/superclaude/cli/issue_watch/cycle.py:59-72` (`_TOP_KEYS`), `:223` (`unknown = set(raw) - _TOP_KEYS`). |
| A3 | Medium | Tier validation already exists inside ccsession: a tier that is not defined or not on the owner's list is refused with exit 2. C22 adds a second layer (one fallback plus a record) on top of it. | `src/superclaude/skills/ccsession-tag/models.py:635-641` (`unavailable`), `ccsession:1437` (`tier-resolve ... || exit 2`), `ccsession:2273` (help lists tiers). |
| A4 | Low | The watcher's claim launch passes no tier; the agent id is fixed on purpose. | `src/superclaude/cli/issue_watch/launch.py:26-28` (`ORCA_AGENT = "claude"`, "deliberately not configurable"), `:136-157` (`launch_argv`, argv has no tier). |
| A5 | Medium | `ccsession-orca` takes no arguments, so a per-worker tier cannot be passed as a flag; how a coordinator would pass one through `worker-start` is not shown anywhere. UNVERIFIED. | `src/superclaude/skills/ccsession-tag/ccsession-orca` header ("Orca takes one executable, no arguments"); tier default comes from `CCSESSION_DEFAULT_TIER` (`models.py:1004-1043`). |
| A6 | Low | A per-repo overview store is a second registry; the plan removed the registry repository and `repos.yaml`. | SPEC.md:201 (FR-11), :597 (R-3), D15 VERDICT:77 row C5 (Reject). |
| A7 | Low | The spec home (C24) points at a file that is not in this repository and was never read by any plan debate. | D04 VERDICT:87, D05 VERDICT:85, D11 VERDICT:108, D15 VERDICT:264; issue 655 line 94 names `.dev/specs/SPEC-AGENT-WORK-COORDINATOR-20261027.md` in the IronFlow repo. |

## Recommendations

1. C22: build only after the coordinator skeleton and the per-repo loader change; record requests, not effective tiers, until the live checks U28 and U30 pass (SPEC.md:710).
2. C23: re-scope or drop; the repo list already comes from `orca repo list` and the per-repo config.
3. C24: split into an owner decision (where the spec lives) and a small doc task; do not start it before the owner names the home.

Details and priorities are in the three `findings.md` files next to this directory.
