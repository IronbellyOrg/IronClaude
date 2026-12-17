# Diff Analysis: fix-proposal Comparison (issue 1399, coordinator restart)

## Metadata
- Generated: 2026-12-15T15:28:23Z
- Variants compared: 3 (variant-1 = devops-architect fix-1, variant-2 = system-architect fix-2, variant-3 = root-cause-analyst fix-3)
- Total differences found: 4 structural, 8 content, 3 contradictions, 8 unique contributions, 5 shared assumptions (UNSTATED, promoted)
- Categories: structural (4), content (8), contradictions (3), unique (8), shared assumptions (5)
- Debate depth: quick (Round 1 only; Round 2 and Round 2.5 skipped by the depth rule); focus: correctness, risk, test-coverage
- Taxonomy level of each point is in the last column (L1 surface, L2 structural, L3 state mechanics)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity | Level |
|---|---|---|---|---|---|---|
| S-001 | Name and home of the new verb | `superclaude coordinator-ensure decide` | `superclaude coordinator-ensure decide --project <repo> --state-dir <dir>` (name "provisional", must not clash with the planned `coordinator` group) | module `coordinator_standing.py` plus registration, verb not named | Low | L1 |
| S-002 | Answer vocabulary | `keep / wait / extras / create / unknown / ambiguous` | `keep / extras / wait-restore / create` plus `standing_id` and `owned` | `keep / wait / ambiguous / create` | Low | L1 |
| S-003 | Output shape | one verdict per project | one JSON object per project with three parts (`session`, `standing_id`, `owned`) | one answer per project | Medium | L2 |
| S-004 | Files touched | verb module, `main.py` registration, `tests/cli/`, Coder script | verb module, `tests/coordinator_ensure/`, `WORKER-CONTRACT.md` (restart and ownership rule), Coder script | verb module, registration, tests, Coder script | Medium | L2 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Variant 3 approach | Severity | Level |
|---|---|---|---|---|---|---|
| C-001 | Where "a previous coordinator exists" is read from | ccsession tab records (session id, folder, handle) plus a pin file written with `--record`, plus saved conversations | a `standing_id` file set the first time exactly one connected coordinator is seen, plus the tab files and `worker-list` | a per-project standing-record file only; tab records are explicitly not used (they are history) | High | L3 |
| C-002 | Limit of one automatic creation | a "creation spent" marker per worktree, written when the script creates | `create` allowed only while no `standing_id` exists | `create` only with no record, no coordinator tab, and no launch marker; the script writes the marker | High | L3 |
| C-003 | What happens with several candidates and no record | `ambiguous <ids>`: create nothing, log | not stated beyond `extras:[handles]` and fail closed | `ambiguous <ids with last-activity time and label>`; a person names the standing session once | Medium | L2 |
| C-004 | Ownership of ALL worktrees under one Run | out of scope | a measured `owned` list plus levels L0 (report), L1 (`run-current` then `run-use`, adopted worktrees in the run note), L2 (takeover with a new agent, owner's go per worktree), L3 (attach without a new agent: not possible with today's Orca CLI, owner decision) | out of scope, separate card | High | L2 |
| C-005 | Ask-net automation (P3, `net.py:44`) | not in the fix; one-line `--reuse-session` change named as a separate card in the alternatives | kept out; finish Sweep Engine cutover step 2 (FU-7); if re-enabled, recreate with `--reuse-session` and make `decide` skip the automation's session by id | separate card; no P3 session shown in the logs | Medium | L2 |
| C-006 | How the project Run is found | not addressed | `run-current`, falling back to `discover_project_run`, report unknown instead of guessing; notes Runs titled "Standing Ironbrain/Ironeye" are missed by `COORD-<RepoName>` | not addressed | Medium | L2 |
| C-007 | Tests and acceptance | fixture tests per verdict, the 2026-12-13 shape (zero connected, record and pin present gives `wait`), "create once, then wait"; owner check: restart and see 2471fb62 pinned and resumed | one case per `session` answer, the 2026-12-13 shape, `under_run` on a fake `worker-list`, a contract test that an unparseable Orca answer yields no launch | fake-Orca test per answer; one test pins 2026-12-13 with 30 old tab records present giving `wait` | Medium | L2 |
| C-008 | Diagnosis behind the fix | restore replays old sessions late; P1 launches fresh; one-creation limit | three actors decide alone (P1, P3, M1); no component owns identity or Run | 21 old tabs restored in bulk plus one P1 launch; each P1 launch adds a permanent tab to Orca's saved set | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 position | Variant 2 position | Variant 3 position | Impact | Level |
|---|---|---|---|---|---|---|
| X-001 | Can the ccsession tab records stand for "a previous coordinator exists"? | Yes: "`wait <session>`: a pin exists or a tab record names this worktree's folder, and no terminal is connected"; `create` needs "no tab record for the folder" | Reads the tab files too, but only as input to `standing_id` | No: "The record is not derived from ccsession tab records ... (history, E6)"; records are removed only when the conversation is gone (`ccsession:734-772`) | High | L3 |
| X-002 | When several terminals are connected and a standing session is known, what is reported | `extras <handles>` for more than one connected terminal | `extras:[handles]` | `keep` when the standing session is connected; extras are not reported | Medium | L2 |
| X-003 | Does the ask-net automation (P3) contribute duplicates? | not claimed; separate card | headline names "the ask-net job opens its own session" as one of three deciding actors; body says undetermined | "none shown": no tab created at an automation time (daemon.log has no `session-created` between 20:25:58 and 20:40:02) | Medium | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | Variant 2 | Measured `owned` list plus ownership levels L0 to L3, with L3 stated as not possible today | High |
| U-002 | Variant 2 | Run discovery from `run-current` with `discover_project_run` fallback; reports the `Standing Ironbrain/Ironeye` naming gap | Medium |
| U-003 | Variant 2 | Ask-net plan: finish Sweep Engine cutover (FU-7), recreate with `--reuse-session` if re-enabled earlier, skip the automation's session by id | Medium |
| U-004 | Variant 2 | Contract test that an unparseable Orca answer yields no launch; `WORKER-CONTRACT.md` edit for the restart and ownership rule | Medium |
| U-005 | Variant 3 | Attribution of the 22 terminals (17 creations in the 16:39 burst, all tab ids older than the restart except `c4bce4dd`); shows P1 feeds the saved-tab stock | High |
| U-006 | Variant 3 | `ambiguous` lists ids with last-activity time and label so a person names the standing session once; a clear-record command and an ask-after-bound for a stale record | Medium |
| U-007 | Variant 1 | Per-worktree "creation spent" marker; cron PATH note (call the verb by absolute path); `unknown` verdict for unreadable input; probes SC-PATH, TAB-REC, TL-all, AL-ARGS | Medium |
| U-008 | Variant 1 | Pin written only from a record-matched single connected terminal; a connected terminal with no matching record is `unknown`, never `keep` | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status | Classification | Level |
|---|---|---|---|---|---|---|
| A-001 | The standing tab (the one holding the resumed session) will come back by Orca's own restore after a restart, so `wait` ends. No variant shows Orca restores that specific tab (the only evidence is that old tabs came back hours later); the owner's acceptance names session 2471fb62 | all three say `wait` and never launch a resume | High: if it never returns, no coordinator exists until a person acts | Promoted | UNSTATED | L3 |
| A-002 | The lone connected terminal in the Coordinator worktree (or the one record-matched terminal) IS the coordinator. The ask-net session, a claim tab or a sweep session also sits in that worktree and is counted by `:65` | variants 1 and 2 pin or record from it; variant 3 records it "first seen" | High: a wrong session is pinned and later resumed | Promoted | UNSTATED | L3 |
| A-003 | The marker or record write and the launch happen in an order that gives at-most-once creation even when the boot run and the cron run overlap: the crontab line uses `flock -n`, but the "once at boot" run is not shown to use it | all three: "the script writes the marker when it creates" | High: two near-simultaneous runs could both create | Promoted | UNSTATED | L3 |
| A-004 | The Coder script can call the `superclaude` verb from cron: the verb is installed on every Coder image before the script runs, and the verb's exit code and JSON are stable across versions | all three paired change | Medium: version skew gives either no launch (fail closed) or a stale decision | Promoted | UNSTATED for variant 3 (variants 1 and 2 state SC-PATH and version skew) | L2 |
| A-005 | The three affected Coder issues (516, 531, 552) can be closed by this one branch plus a thin Coder change, without a Coder test harness change (Coder test-82 uses a fake orca) | all three | Medium | Promoted | UNSTATED | L2 |

## Summary
- Total structural differences: 4
- Total content differences: 8
- Total contradictions: 3
- Total unique contributions: 8
- Total shared assumptions surfaced: 5 (UNSTATED: 5, STATED: 0 promoted separately, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-004, X-001, A-001, A-002, A-003
- Taxonomy counts of the 20 debated diff points (S + C + X + A): L1 = 2 (S-001, S-002), L2 = 12 (S-003, S-004, C-003 to C-008, X-002, X-003, A-004, A-005), L3 = 6 (C-001, C-002, X-001, A-001, A-002, A-003). Unique contributions (U-NNN) are not debated points. All three levels have points, so the taxonomy gate asks every advocate to address at least one point of each level and forces a round only if a level ends with zero coverage.
