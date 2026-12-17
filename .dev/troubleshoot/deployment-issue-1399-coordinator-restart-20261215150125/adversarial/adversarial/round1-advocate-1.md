### Variant 1 Advocate (general-purpose agent, persona devops-architect)

#### Position summary
Variant 1 is the only proposal whose `create` verdict needs durable evidence that no coordinator ever existed (saved conversation, tab record, pin, creation marker). Variants 2 and 3 would launch again on the first restart after deployment on an existing workspace. Variant 1 is also the smallest change, and it keeps the "close the extras by hand" warning visible. Its real gaps are an unbounded `wait`, no way to name a session when the verdict is `ambiguous`, and no ownership work.

#### Steelman
**Variant 2.** It is the only proposal that takes the owner's "coordinator owns ALL worktrees under one Run" seriously. It checks that `orca orchestration --help` has no attach verb and that `worker-start` allows one agent per worktree. It splits ownership into L0 to L3 and says L3 is not possible with today's Orca CLI. It names a real risk in Run discovery: `COORD-<RepoName>` misses Runs titled "Standing Ironbrain/Ironeye". Its test plan includes a contract test that an unparseable Orca answer yields no launch. Its `standing_id` idea, set the first time exactly one connected coordinator is seen, is a simple identity anchor. It keeps ask-net out of the fix, with a concrete plan (finish FU-7, or `--reuse-session`).

**Variant 3.** It has the best diagnosis. It attributes all 22 terminals: 17 creations in the 16:39 burst, 5 earlier, and every tab id older than the restart except `c4bce4dd` (E1, E2). It shows that each P1 launch adds a permanent tab that Orca replays later, so "the previous session" has no single answer. It is right that tab records are history: `ccsession:744-773` prunes a record only when its conversation file is gone, and closing a tab never removes it. Its `ambiguous <ids with last-activity time and label>` gives a person something to choose from. It names the stale-record risk and says a clear-record command is needed. Its evidence that no tab was created at an automation time keeps ask-net out of the story.

#### Strengths claimed
1. The `create` gate matches the owner's rule "create only if none ever existed".
   - Variant 1 requires no connected terminal, no pin, no tab record for the folder, no saved conversation in the folder's project entry, and no "creation spent" marker.
   - The advocate reports that on this host there are 301 saved `*.jsonl` files in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/` and 206 tab records under `~/.local/state/ccsession/orca-tabs` whose line 2 is `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (counts read by the advocate; not re-read by the parent).
   - Variant 3's `create` is "no record, no coordinator tab, no launch marker". Its `keep` only writes the record once exactly one coordinator is connected, so on the first restart after the fix lands, with zero connected, no standing record and no marker, it says `create`. That is the 2026-12-13 failure again, once. Variant 2 has the same hole: "`create` is allowed only while no standing id exists", and the id is set only when exactly one connected coordinator is seen.
2. Fail-closed identity. A pin is written only from a single connected terminal whose tab-record handle equals the terminal handle; a connected terminal with no matching record is `unknown`, never `keep`; unreadable input is `unknown`. The record format supports the handle match: `orca_tab_session` writes `session\nfolder\nhandle` (`ccsession:791`), and `orca_tab_reopen` already uses the same handle comparison (`ccsession:824-828`).
3. Smallest blast radius (S-004). One read-only verb, its registration, tests under `tests/cli/`, and the thin Coder change. No `src/superclaude/core/WORKER-CONTRACT.md` edit and no `worker-list` or Run discovery in the launch decision.
4. The extras warning stays visible. `extras <handles>` keeps the script's WARN (`coordinator-ensure:125`) and its rule "close the extras by hand"; the O5 pile counts in tier1-observation were all read from that WARN line. Variant 3's `keep` when the standing session is connected drops the only signal that showed the pile growing (X-002).
5. The call path is checked. It says to call the verb by absolute path from cron; the advocate reports `/usr/local/bin/superclaude` exists on this host as a symlink into `/opt/uv/tools/superclaude/bin/superclaude`, and the script exports `PATH=/usr/local/bin:...` (`coordinator-ensure:29`). A missing verb or a non-zero exit means no launch.
6. It tests the owner's limit directly: the "create once, then `wait`" sequence test sits next to the 2026-12-13 shape (zero connected, record and pin present, gives `wait`).

#### Weaknesses identified in other variants
1. Variant 3 first-run create (C-001, C-002). The record file is empty on every existing workspace, so the first no-terminal run after deployment creates a session. Variant 3's own risk text admits records can be stale or missing but does not close this.
2. Variant 3's bootstrap is not defined. "On the owner's workspace the first record is 2471fb62" has no seeding command; "a person names one once" has no verb either; the "clear-record command" appears only as a risk.
3. Variant 3 hides the pile (X-002). `keep` when the standing session is connected reports nothing about extra connected tabs; the only visible sign that 22 terminals were open was the WARN line.
4. Variant 2 has no creation marker. `create` is allowed while no standing id exists, and the id appears only when exactly one connected coordinator is seen. If a launched session is not yet connected, or is closed before a run observes it, the next 5-minute run can create again. Variants 1 and 3 both write a marker.
5. Variant 2's three-part output (S-003) couples unrelated reads. It says the verb "fails closed on any read error" and also reads `worker-list` for `owned`, so a failed ownership read blocks the session decision. Its own L3 says attaching an existing agent to a Run "is not possible with today's Orca CLI", so `not_under_run` is a measurement with no fix behind it.
6. Variant 2's headline overclaims ask-net. It names the ask-net job as one of three deciding actors, but O11 shows the job `enabled: false` and variant 3 found no `session-created` between 20:25:58 and 20:40:02. Variant 2 also proposes "make `decide` skip the automation's session by id", which is unverified.
7. Variant 2 edits `src/superclaude/core/WORKER-CONTRACT.md` (S-004), an installed core file other projects read, adding a document change to a launch-decision fix.

#### Concessions
- `wait` has no bound and no alert. Variant 1 says only "logs once per run" and "log loudly"; the script runs every 5 minutes, so that is a log line every 5 minutes and nothing that tells a person. If Orca never restores the tab there is no coordinator indefinitely. Variants 2 and 3 both add "alert / ask a person after a bound". This is the biggest gap under A-001.
- No way to name a session for `ambiguous <ids>`. On this host 206 records name the Coordinator folder (advocate-reported). With no pin, no extras closed and several candidates, the verdict is `ambiguous` forever. A pin appears only from exactly one connected terminal, so for the owner's check ("see 2471fb62 pinned and resumed") the extras must first be closed by hand. Variant 1 lists ids only; variant 3 lists last-activity time and label (C-003).
- Stale-record block with no clear command. Variant 1's own risk line says a stale record "can block creation forever".
- A hole in the verdict table: a saved conversation but no record, no pin and no connected terminal is not covered.
- No ownership (C-004, C-006): the owner's "coordinator owns ALL worktrees under one Run" is left out entirely, not even noted with an L-level like variant 2's; Run discovery is not touched.
- The verb does not deliver resume; it depends on Orca restoring the tab. The diagnosis is thin next to variant 3's (C-008).
- Marker write order is not specified. The advocate reports that the boot run (`aidev-startup:198`) and the cron line share one `flock` file, so overlapping runs are serialized (advocate-reported, UNVERIFIED by the parent at this point; checked below). A failed launch after a write-ahead marker would still spend the one creation, and a marker written after the launch would not give at-most-once; variant 1 does not say which.
- The pin can pick the wrong session: the ask-net session, a claim tab or a sweep session in the same worktree can be the lone connected terminal with a matching record. Variant 1 does not check the session name or title.
- The shell script is untested; the test plan covers the verb and not the script.

#### Shared assumptions
- **A-001 QUALIFY.** Nothing shows Orca restores the standing tab on a schedule. Variant 3's own evidence is restores 2 to 20 hours late, possibly person-triggered. The owner's rule accepts "no new session if one exists", so `wait` is right, but it needs a bound and an alert.
- **A-002 QUALIFY.** The lone connected terminal in the worktree is not necessarily the coordinator. Pinning needs a record match plus a check of title or prompt (`COORD-<Repo>`). All three variants leave this open.
- **A-003 QUALIFY.** The boot run and the cron run share one lock (advocate-reported: `aidev-startup:198` runs `flock -n ${aidev_coord_lock} ...` and the cron line at `:191` uses the same file), so overlap is serialized. At-most-once still depends on writing the marker before the launch, and that is not specified.
- **A-004 QUALIFY.** `/usr/local/bin/superclaude` is on the script's PATH here. Version skew and a missing verb must yield no launch (fail closed), which variants 1 and 2 state and variant 3 does not.
- **A-005 QUALIFY.** One branch plus a thin Coder change can address resume and the creation limit; it cannot close the ownership half or the saved-tab stock. Whether Coder issues 516, 531 and 552 close depends on what the owner counts as done.

#### Per-point positions
| point | superior approach (1, 2, 3, or none) | one-line evidence |
|---|---|---|
| S-001 | 1 | The verb is named and fully specified; variant 2 says "name provisional" and warns it may clash with the planned `coordinator` group |
| S-002 | 1 | Only `unknown` fail-closed and `ambiguous` as verdicts; variant 3 has no verdict for unreadable input |
| S-003 | 1 | One verdict per project; variant 2's `owned` reads `worker-list` yet L3 says ownership is "not possible today", and a failed ownership read blocks the session decision |
| S-004 | 1 | No `WORKER-CONTRACT.md` edit and no `worker-list` dependency; variant 2 touches the core doc |
| C-001 | 1 | Gates `create` on pin, record, saved conversation and marker (301 `*.jsonl` and 206 records on this host, advocate-reported); variants 2 and 3 can `create` on first deploy |
| C-002 | 1 | Marker plus the durable checks; variant 3 has a marker but no durable checks; variant 2 has no marker |
| C-003 | 3 | `ambiguous <ids with last-activity time and label>` lets a person choose; variant 1 lists ids only |
| C-004 | 2 | Only variant 2 measures ownership and states what Orca can and cannot do (L3 not possible); variant 1 is silent |
| C-005 | none | All three defer; evidence is `enabled: false` (O11) and no tab at an automation time (variant 3), and variant 2's "skip by id" is unverified |
| C-006 | 2 | Only variant 2 addresses Run discovery (`run-current`, `discover_project_run`, "Standing Ironbrain/Ironeye"), and only if ownership is in scope |
| C-007 | 1 | "Create once, then `wait`" and the 2026-12-13 shape test the owner's limit; variant 2's unparseable-answer contract test is the best part of its plan |
| C-008 | 3 | Variant 3 attributes all 22 terminals with daemon.log lines (E1, E2); variant 1's diagnosis is one sentence |
| X-001 | 1 | Records are poor for identity but the only durable evidence of "none ever existed"; variant 3 is right on identity only |
| X-002 | 1 | `extras <handles>` keeps the WARN at `coordinator-ensure:125`; variant 3's `keep` drops it |
| X-003 | 3 | No `session-created` between 20:25:58 and 20:40:02, and the job is `enabled: false`; variant 1 makes no claim, variant 2 overclaims |
| A-001 | none | QUALIFY: wait needs a bound and an alert; variants 2 and 3 have one and variant 1 does not |
| A-002 | none | QUALIFY: none of the three checks the session title or prompt before pinning |
| A-003 | none | QUALIFY: boot run and cron share one `flock`; marker order unspecified in all three |
| A-004 | 1 | QUALIFY: variants 1 and 2 state SC-PATH and version skew; variant 3 does not |
| A-005 | none | QUALIFY: resume and the creation limit can be fixed together; ownership and the saved-tab stock cannot |

Not checked by this advocate: the Coder test harness (test-82 fake orca) and any Orca restore code; no claim about when Orca restores a tab.
