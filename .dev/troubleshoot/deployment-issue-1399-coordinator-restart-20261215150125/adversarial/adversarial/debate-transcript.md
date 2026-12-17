# Adversarial Debate Transcript

## Metadata
- Depth: quick (Round 1 only; Round 2, Round 2.5 invariant probe and Round 3 skipped by the depth rule: "Round 2 skipped: depth=quick", "Round 2.5 (invariant probe) skipped: --depth quick", "Round 3 skipped: depth=quick")
- Rounds completed: 1
- Convergence achieved: 80% (16 of 20 diff points)
- Convergence threshold: 80%
- Focus areas: correctness, risk, test-coverage
- Advocate count: 3 (all returned; no retries needed). Advocates are general-purpose read-only agents given the persona of their variant's source specialist.
- Orchestration note: the pipeline was run by the troubleshoot orchestrator itself (the `debate-orchestrator` agent was not spawned); advocates, scoring passes and the merge executor are separate agents.

## Round 1: Advocate Statements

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
### Variant 2 Advocate (general-purpose agent, persona system-architect)

#### Position summary
Variant 2 is the only proposal that models the project's real defect: no component stores which session is the standing coordinator or which Run it belongs to. It also does not hide the fact that the owner's "owns ALL worktrees under one Run" demand has no Orca verb behind it today. The advocate concedes that variant 3's per-project record file is a sounder way to enforce "at most one creation" than variant 2's rule, and that variant 2's `owned` part must not be able to block the session decision.

#### Steelman
**Variant 1.** The most defensive design, and the only one that tries to link an Orca terminal to a saved session. It pins a session only when "exactly one connected terminal" matches "a tab record whose handle equals the terminal handle". That fits how `ccsession` stores `session id, launch folder, terminal handle` per pane (`ccsession:728-742`). It has a per-worktree "creation spent" marker, and an `unknown` verdict for unreadable input. It keeps a connected terminal with no matching record from becoming `keep`. Its test plan names both the 2026-12-13 shape and "create once, then `wait`". It names the cron PATH problem and the missing-verb problem, and is honest that resume by `--resume <id>` is out because `orca agent launch` has no resume option.

**Variant 3.** It has the best diagnosis: of the 22 terminals, 21 are old tabs restored in bulk and only `c4bce4dd` is a launch (`tier2-root-cause-analyst-hypothesis.md` E1, E2); each P1 launch adds a permanent tab that Orca replays later, so a connected count is blind to saved tabs. It sees that tab records are history: `orca_tab_prune` removes a record only when its conversation file is gone (`ccsession:744-771`, read by the advocate). Its answer vocabulary is small; `ambiguous` lists ids with last-activity time and label so a person names the standing session once; it names the stale-record clear-command need; its tests include the "30 old tab records gives `wait`" case.

#### Strengths claimed
1. It separates three questions the other variants merge: the session decision (`session`), the identity (`standing_id`), and the Run ownership (`owned`) (variant 2, "Proposed change"). Its problem statement says three actors decide alone: P1 (`coordinator-ensure:155`), P3 (`net.py:44`, `--fresh-session`), and Orca's late restore (M1). Variants 1 and 3 model only P1 plus restore.
2. It is honest about ownership. `orca orchestration --help` lists no verb that attaches a worktree to a Run (`tier1-observation.md` O11). `WORKER-CONTRACT.md:447` says the worker "is that worktree's agent and the worktree is never left without one or used by anyone else", and `:453` allows only the claim session as agent. So levels L0 to L3 are the only claims the evidence supports. Variants 1 and 3 drop the owner's requirement from scope and give it no owner decision point.
3. It uses the existing Run rule. `WORKER-CONTRACT.md:101-103` already requires `run-current` then `run-use` after a restart; variant 2 reuses that and `discover_project_run` (`relay.py:244-267`, "Never creates or binds a Run"). It flags that the `COORD-<RepoName>` match is case-sensitive and anchored (`relay.py:231-241`), which is why Runs titled "Standing Ironbrain/Ironeye" are missed.
4. It keeps the verb read-only except for one named write: the standing-id file in `--state-dir`. The verb never launches, closes or binds anything and "fails closed on any read error". Variant 3 calls its verb read-only but has `keep` write a record when none exists; variant 1 writes a pin with `--record`.
5. Its tests pin the failure modes that matter: one case per `session` answer, the 2026-12-13 shape, the `under_run` measurement on a fake `worker-list`, and "a contract test that an unparseable Orca answer yields no launch" (the fail-closed guard against the script, `coordinator-ensure:147-150`, acting on a bad read).
6. It fixes the script contract: `keep` does nothing, `extras` logs, `wait-restore` logs loudly after a bound and never launches, and `create` keeps the P1 launch. This keeps the grace-and-recheck code already in the script.

#### Weaknesses identified in other variants
1. Variant 1: the tab-record evidence cannot carry "a previous coordinator exists" (C-001, X-001). Its `create` needs "no tab record for the folder", and `wait` fires when "a tab record names this worktree's folder". `orca_tab_prune` (`ccsession:744-771`) keeps a record whenever its conversation file exists; after the 2026-12-14 closures, records for the Coordinator folder survive (variant 3 E6). One record per pane also means ask-net sessions, claim tabs and sweep sessions in that folder count. Variant 1 itself lists "a record exists can block creation forever on a stale record" as a risk and gives no escape.
2. Variant 1: the creation-spent marker is per worktree, not per project (C-002). It does not say how a worktree that is renamed or recreated carries the marker. `worktree create` is P2 (`coordinator-ensure:102`), and the script's own state key is a hash of the worktree id (`:122`).
3. Variant 3: the record is created from a first-seen terminal (C-001, A-002). `keep` says "exactly one coordinator is connected and no record exists (it then records it)". Nothing in that rule tells the coordinator from other Claude terminals; the script's own count (`:65`) filters only on `worktreeId`, `agentIdentity == "claude"` and `connected`. Variant 3 seeds `2471fb62` by hand for the owner's workspace and has no rule for other workspaces.
4. Variant 3 makes the pile invisible (X-002). It reports `keep` when the standing session is connected and does not report extras. The issue's symptom is the pile (O5: 22, then 18 connected sessions in one worktree); the script's current WARN at `:125` is a log line that told a person to close the extras, and variant 3 drops that signal.
5. Variant 3's diagnosis is stronger than its fix (C-008). Its own "If I'm wrong" says the real defect may be missing cleanup of saved tabs, the card is calibrated 0.50 with "resume path ... unverified", and "closing extra tabs stays a person's step", so after its fix the stock of old tabs still replays. The fix limits creation and nothing else.
6. All variants are silent on the resume the owner asked for. Variant 1 explicitly leaves it out, variant 3 says "not attempted", and variant 2's `wait-restore` also relies on Orca. Only variant 2 puts a bound and an alert on that wait ("an alert after a bound, never a silent launch").

#### Concessions
1. Variant 2's creation limit is weaker than variants 1 and 3 (C-002, A-003). `create` is allowed only while no `standing_id` exists, but the id is set only when exactly one connected coordinator is seen. `coordinator-ensure:156` removes the grace marker after a successful launch, so if a launched session is not connected at the next run, or two runs overlap, nothing records "creation spent" and a second `create` can follow. Variant 3's launch marker written by the script is the right addition; variant 2 should adopt it.
2. Variant 2 fails closed on any read error for the whole verb. If the `worker-list` read fails, the `owned` part fails, and under its own wording the session decision is blocked as well. `owned` should be reported separately and must never gate `session`.
3. Variant 2's headline over-claims P3. The headline lists "the ask-net job opens its own session" as a deciding actor, but the body says it is undetermined; the job is `enabled: false` (O11), and variant 3 found no `session-created` at an automation time.
4. Variant 2 does not say what happens with several candidates and no standing id (C-003). It gives `extras:[handles]` and fail closed, without variant 3's ids with last-activity time and label or variant 1's `ambiguous`; a person cannot name the standing session once from that output.
5. Scope. Its output has three parts and it changes `WORKER-CONTRACT.md`, which makes it the largest change. It also puts the tests in a new `tests/coordinator_ensure/` folder; a Glob found `tests/cli/` with the existing registration tests and no `tests/coordinator_ensure/` yet. The owner may prefer a narrower fix first.
6. First-seen identity has the same A-002 hole as variant 3. Variant 2's mitigation, "key on the pane's tab file and the saved session, never on the title", is not specified as a procedure.

#### Shared assumptions
- **A-001: QUALIFY.** All three assume Orca brings the standing tab back, so `wait` ends. Variant 3's E1/E2 show only that old tabs come back hours later. Variant 2's `wait-restore` has an alert after a bound, which variants 1 and 3 mention only as a risk or as "ask a person after a bound".
- **A-002: REJECT.** The lone connected Claude terminal in the Coordinator worktree is not necessarily the coordinator. The script counts by worktree id only (`coordinator-ensure:65`), and ask-net, claim and sweep sessions share the folder. A standing id needs a tab-file match (variant 1's handle match), not the first terminal seen.
- **A-003: REJECT.** The cron run is under `flock -n`, but the "once at boot" run is not shown to use it. A marker written before the launch is needed, and none of the three specifies the order. The advocate concedes variant 2 is the weakest here.
- **A-004: ACCEPT.** A fail-closed missing verb is the right default (variants 1 and 2 state it); variant 3 should state it too.
- **A-005: QUALIFY.** The Coder issues can be closed only for the creation limit and the pile. The Run-ownership demand needs an owner decision (variant 2's L3), so a thin Coder change cannot close all of them.

#### Per-point positions
| point | superior approach (1, 2, 3, or none) | one-line evidence |
|---|---|---|
| S-001 | none | Names are provisional; only the clash with the planned `coordinator` group matters (variant 2 notes it). |
| S-002 | 3 | Smallest vocabulary; variant 2 adds `wait-restore`, variant 1 adds `unknown`, both mostly renames. |
| S-003 | 2 | Three-part output keeps ownership out of the session verdict, if `owned` cannot gate `session` (concession 2). |
| S-004 | 1 | `tests/cli/` exists with registration tests (Glob); variant 2's `tests/coordinator_ensure/` is a new folder. |
| C-001 | 3 | Per-project record, not derived from tab records (`ccsession:744-771` shows records survive); needs a first-seen guard. |
| C-002 | 3 | Script writes a launch marker, giving a hard limit of 1; variant 2's rule depends on the id being seen. |
| C-003 | 3 | `ambiguous` with last-activity time and label lets a person name the session once. |
| C-004 | 2 | Only variant 2 treats the owner's ownership demand, with L3 stated as not possible (`WORKER-CONTRACT.md:447, 453`). |
| C-005 | 2 | Finishes Sweep Engine cutover first and uses `--reuse-session` if re-enabled; the job is `enabled: false` (O11). |
| C-006 | 2 | Takes the Run from `run-current`, falls back to `discover_project_run`; flags the case-sensitive prefix (`relay.py:231-241`). |
| C-007 | 2 | Includes the unparseable-Orca-answer contract test; variant 3's 30-record case is a close second. |
| C-008 | 3 | Log-based attribution (17 + 5 = 22) is better evidence than variant 2's actor model. |
| X-001 | 3 | Tab records are history (`ccsession:744-771`), so they cannot stand for "a coordinator exists". |
| X-002 | 2 | Reports `extras:[handles]`, so the pile stays visible; variant 3 drops the `:125` signal. |
| X-003 | 3 | No `session-created` at an automation time, and the job is `enabled: false`; variant 2's headline over-claims. |
| A-001 | 2 | QUALIFY; variant 2 adds an alert after a bound. |
| A-002 | 1 | REJECT; variant 1's handle-to-record match is the only guard on identity. |
| A-003 | 3 | REJECT; marker-before-launch is explicit in variant 3 and variant 1, absent in variant 2. |
| A-004 | 2 | ACCEPT; variant 2 states version skew and "a missing verb must mean no launch". |
| A-005 | 2 | QUALIFY; only variant 2 says the ownership part needs an owner decision. |

Not checked by this advocate: Orca runtime behaviour, including whether a saved Claude tab is restored at boot or later; `ccsession-orca` and `main.py` were not read, and the `tests/cli/` finding comes from a file listing only.
### Variant 3 Advocate (general-purpose agent, persona analyzer)

#### Position summary
Variant 3 is the only one whose diagnosis the advocate could reconcile with the logs line by line. It also finds the point that matters most for "at most one automatic creation": each launch by the script adds a permanent tab that Orca replays later. Its fix has real gaps: first deploy, hidden extras, and no way to map a connected terminal to a session id without tab records. The advocate would adopt variant 3's standing record and one-time naming, add variant 1's `unknown` verdict and tab-record guard on `create`, and take variant 2's ownership levels as a separate card.

#### Steelman
**Variant 1.** It needs no new long-lived state: it reads the Orca terminal list, the worktree list and the ccsession tab records, and writes only a pin. It is the only variant with an `unknown` verdict for unreadable input. It pins only from a connected terminal whose handle matches a tab record, which guards against pinning an ask-net or claim tab. Blocking `create` while any tab record or saved conversation exists for the folder is close to the owner's words, "create one only if none ever existed". Variant 1 admits that risk itself. It notes that cron needs the verb by absolute path, and it has a clear "create once, then `wait`" test.

**Variant 2.** It is the only variant that faces the owner's demand that the coordinator owns all worktrees under one Run. It says plainly what Orca cannot do today: no verb attaches a worktree to a Run (L3, "not possible with today's Orca CLI"), which matches the `orca orchestration --help` read in tier1-observation O11. It adds Run discovery with a fallback and flags the "Standing Ironbrain/Ironeye" naming gap. It has a contract test that an unparseable Orca answer must never launch. Its `standing_id` is the same idea as variant 3's record, and it ships with a measured ownership report.

#### Strengths claimed
1. The attribution reconciles with the raw log. The advocate recounted `/home/coder/.config/orca/logs/daemon.log` 10618-10662: 17 Coordinator creations (8 with commandLength 70 and 9 with 105). The five earlier tabs are at :10577, :10588, :10596, :10601 and :10604, so 5 + 17 = 22. The kills at :10670-10713 are 22 sessions: 21 Coordinator tabs plus `serve-d1171983`, which leaves only `c4bce4dd`, the script's own launch at :10577-10578. Tier 1's "13" is stale.
2. Each launch by the script feeds the saved-tab stock. `daemon.log:9080` shows tab `d44dfb55` created 2026-12-09T07:15:02.812Z and `daemon.log:9144` shows `55b7d960` at 2026-12-09T21:00:03.466Z, matching the "starting one" lines in tier1-observation O4 (07:15:02 and 21:00:03). Both reappear in the 16:39 burst (:10648, :10651). This is why a creation limit of one matters, and only variant 3 shows it.
3. It names the real obstacle to "resume the previous session". With about 20 saved tabs, each with its own session, there is no single "previous". Variant 3 has an `ambiguous <ids, last-activity time, label>` answer so a person names the standing session once. Variant 1 has no such path: with more than one connected terminal it returns `extras` and never pins.
4. The creation limit is explicit: `create` requires no record, no coordinator tab and no launch marker, and the script writes the marker. Variant 2 allows `create` while no `standing_id` exists, and `standing_id` is set only "the first time exactly one connected coordinator is seen"; if a launched session never shows as connected, variant 2 can create again.
5. It pins the right regression test: "nothing connected, a record present, 30 old tab records present gives `wait`, never `create`", the shape of 2026-12-13 (after the 20:25:28 restart at :10568, nothing connected and a P1 launch at 20:40:02).
6. It states its limits and its own falsifier (closing the old tabs and resume by id are not covered; "If I'm wrong" names missing cleanup of saved tabs). The calibrator re-read the citations and found them matching.

#### Weaknesses identified in other variants
1. Variant 1 gives the owner's acceptance check something the fix does not deliver. It says resume by `--resume <id>` "is not part of this fix", because `orca agent launch` has no resume option, then lists the owner check as "see 2471fb62 pinned and resumed". Resume depends only on Orca restoring the tab.
2. Variant 1's join key is fragile. The tab record's handle is rewritten only when the session-start hook runs (`ccsession:791-792`, early return at :792), and `orca_tab_reopen` needs the recorded handle to differ from the live one (`ccsession:828`). Right after a restore, a connected terminal may not match any record, and variant 1 answers `unknown`. The cases where variant 1 fails closed are the cases that need an answer.
3. Variant 1 treats tab records as proof of existence. `orca_tab_prune` (`ccsession:744-773`) removes a record only when its conversation file is gone, so a tab closed by hand leaves its record. Variant 1 names this risk but does not resolve it, so a stale record blocks `create` forever.
4. Variant 2 couples two jobs in one verb. Session choice and `owned` share one output and the verb "fails closed on any read error", so a failing `worker-list` read could block the session verdict. Its own L3 level says the ownership demand cannot be delivered with today's Orca CLI.
5. Variant 2 overstates the ask-net job (P3). The headline names it as one of three deciding actors; `orca automations list` shows `ironclaude-ask-net` `enabled: false` (tier1-observation O11); between `daemon.log:10576` (20:25:58) and :10577 (20:40:02) there is no `session-created`, although `lastRunAt` is 20:26:28Z. Variant 2's own body says "undetermined".
6. Variant 2 widens the change: a `WORKER-CONTRACT.md` edit and a new test directory for a script bug. Its diagnosis never reconciles the 22 terminals with `daemon.log`, so it misses that the script's own launches refill the saved set.
7. Variants 1 and 2 report `extras` while a standing session exists, matching the script's WARN at `/usr/local/bin/coordinator-ensure:125`. Variant 3 gives that up (see Concessions).

#### Concessions
1. Bootstrap gap. On the first run after deploy, with no record, nothing connected and a restart in the last 10 minutes, variant 3 answers `create` even though about 20 saved tabs exist, which breaks "no new session if one exists". Its rule "no record, no coordinator tab, no launch marker" does not look at tab records, saved conversations or earlier P1 logs. A fix is to use tab records and saved conversations only as a block on `create` (variant 1's idea), never as the identity.
2. `keep` hides extras. With 22 connected and the standing session among them, variant 3 says `keep`; replacing `coordinator-ensure:117-157` drops the WARN at :125 unless the script keeps counting.
3. The join from terminal to session id is unspecified. "The standing session is connected" needs a map from terminal to session id, and the only source read is the tab records; variant 3 says the record is "not derived from ccsession tab records", so it hides that dependency.
4. The "read-only" verb writes. It records "exactly one coordinator connected and no record exists", and it needs a clear-record command plus a "name one" command that are not designed.
5. The sole connected tab may not be the coordinator. `live_sessions` (`:65`) counts any connected Claude terminal in the worktree, and the "first seen" record has no guard against recording an ask-net, claim or sweep tab.
6. Marker order and failed launches. "The script writes the marker then" does not say before or after the launch. After a failed launch (`:156`, `bad`), a marker written first spends the only creation; written after, an overlapping run can double-create.
7. No `unknown` verdict or fail-closed rule for a missing verb or an unparseable Orca answer.
8. Evidence gaps. The calibrator capped it at 0.50 ("uncited" and "no_prereg_falsifier"). `serve-43ef958f` is tied to the Coordinator worktree only by arithmetic, 14 of the 22 terminals left no session file, and the restore trigger is unobserved. The `user-resume` admission records (:10587, :10600, :10632) hint at a person-triggered restore, which would weaken `wait`.
9. It does not shrink the pile. The calibration and the falsifier both say the real defect may be missing cleanup of saved tabs; variant 3 only stops the stock from growing through the script.

#### Shared assumptions
- **A-001: QUALIFY.** In the logs, no restore happened inside the 600 s grace. After the 20:25:28 restart (:10568) the next tab is the script's own launch at :10577, and the next restore is 22:41:17. If the standing tab never comes back, `wait` never ends. The verb must alert after a bound and never launch. The owner decides the trade-off.
- **A-002: QUALIFY.** `:65` counts any connected Claude terminal by worktree. A sole connected terminal needs a check that it holds the standing session before it is pinned or recorded.
- **A-003: QUALIFY.** The cron line uses `flock -n` (O2), but the boot run is not shown to take the lock (script header :24). The marker must be written under the same lock, before the launch, and released or marked failed when the launch fails (:156). (Parent check: the boot run does take the same lock, see the Parent verification note in the debate transcript.)
- **A-004: QUALIFY.** The Coder image may run the script before the verb exists. A missing verb or a non-zero exit must mean "launch nothing". Variants 1 and 2 say this; variant 3 does not, and it should.
- **A-005: QUALIFY.** Coder issue 531 (resume instead of fresh start) cannot be closed by any of the three, because none resumes. They can close the "duplicates" part. The Coder fake-orca tests also need updating because `:117-157` is replaced.

#### Per-point positions
| point | superior approach (1, 2, 3, or none) | one-line evidence |
|---|---|---|
| S-001 | 1 | Variant 1 names the verb; variant 2's name is "provisional" and variant 3's is unnamed. |
| S-002 | 1 | Only variant 1 has `unknown`/fail-closed; variant 3 has no equivalent. |
| S-003 | none | Variants 1 and 3 tie on one answer per project; variant 2 couples session choice to `owned`. |
| S-004 | none | Variants 1 and 3 touch the same files; variant 2's extra `WORKER-CONTRACT.md` edit is unneeded for the fix. |
| C-001 | 3 | The identity must be explicit; tab records (`ccsession:744-773`) outlive closed tabs and cannot name one of about 20. The bootstrap gap is conceded. |
| C-002 | none | Variants 1 and 3 both have a separate marker. Variant 2 sets `standing_id` only on first sighting, so a launch never seen connected can be repeated. |
| C-003 | 3 | Variant 3's `ambiguous` lists id, last activity and label for a one-time naming; variant 1 has no pin path when more than one is connected. |
| C-004 | 2 | Only variant 2 measures ownership and states L3 as impossible (tier1-observation O11). |
| C-005 | 3 | `daemon.log:10576-10577` shows no session-created at the automation time and O11 shows the job disabled; variant 2's headline overstates it. |
| C-006 | 2 | Only variant 2 covers `run-current` with a `discover_project_run` fallback and the "Standing Ironbrain/Ironeye" gap. |
| C-007 | none | Union: variant 1's "create once, then wait", variant 2's unparseable-answer test, variant 3's 30-record shape. |
| C-008 | 3 | Recounted `daemon.log` 17 + 5 = 22; `daemon.log:9080` and `:9144` match the 12-09 launches. |
| X-001 | 3 | For identity, the records cannot name one of about 20 (`ccsession:759-770`). For "ever existed", variant 1's guard is right; use it only on `create`. |
| X-002 | 1 | Variants 1 and 2 keep the extras report (script `:125`); variant 3 drops it. |
| X-003 | 3 | No `session-created` between `daemon.log:10576` and `:10577`; the job is disabled (O11). |
| A-001 | none | QUALIFY: no restore inside the grace in the logs (:10568 to :10577), so `wait` needs a bounded alert. |
| A-002 | none | QUALIFY: `:65` counts any connected Claude terminal; the pin needs a session check. |
| A-003 | none | QUALIFY: `flock -n` covers cron only (O2); the marker order and failed launch are unspecified in all three. |
| A-004 | 1 | QUALIFY: variants 1 and 2 state the version-skew fail-closed rule; variant 3 does not. |
| A-005 | none | QUALIFY: no variant resumes, so issue 531 stays open; the Coder fake-orca tests need an update. |

Not checked by this advocate: no Orca command was run; whether the Orca terminal-list JSON carries a `handle` field (variant 1's join relies on it); whether the boot run of the script takes the lock.


## Parent verification of claims made in Round 1

- **A-003 premise checked and corrected.** The diff analysis (A-003) and the advocates for variants 2 and 3 assumed the "once at boot" run of coordinator-ensure is not under the lock. `/usr/local/bin/aidev-startup:188` defines `aidev_coord_lock="${HOME}/.aidev/coordinator-ensure.lock"`, `:191` puts the cron line under `/usr/bin/flock -n ${aidev_coord_lock}`, and `:198` starts the boot run as `COORD_WAIT_SECS=600 nohup /usr/bin/flock -n "${aidev_coord_lock}" "${aidev_coord_bin}"`. So the cron run and the boot run share one non-blocking lock and cannot overlap (the advocate for variant 1 was right). What stays open for A-003 is the order of the creation-marker write against the launch and what a failed launch (`coordinator-ensure:156`, `bad`) does to the marker.
- Advocate-reported counts not re-read by the parent (marked in the statements): 301 saved `*.jsonl` files and 206 tab records for the Coordinator folder on this host (variant 1 advocate); `daemon.log:9080` and `:9144` creation times (variant 3 advocate).
- Variant 1's advocate states the pile signal (WARN at `coordinator-ensure:125`) is the only place the O5 counts came from; that is consistent with tier1-observation O5.

## Scoring Matrix

Positions are those of the three advocates in order (advocate 1 / advocate 2 / advocate 3); "none" means no variant is better as written. Agreement: unanimous = all three agree; majority = two agree; split = no two agree. Taxonomy level from diff-analysis.md.

| Diff Point | Level | Positions (A1 / A2 / A3) | Agreed | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|---|---|
| S-001 | L1 | 1 / none / 1 | yes (majority) | Variant 1 | 70% | The verb is named and fully specified; variant 2 says its name is provisional |
| S-002 | L1 | 1 / 3 / 1 | yes (majority) | Variant 1 | 65% | Only variant 1 has the `unknown` fail-closed verdict |
| S-003 | L2 | 1 / 2 / none | no (split) | unresolved | 50% | Variant 2's `owned` measurement is useful but must never gate the session answer (conceded by its own advocate) |
| S-004 | L2 | 1 / 1 / none | yes (majority) | Variant 1 | 70% | Smallest blast radius; `tests/cli/` exists; variant 2's contract edit is wider |
| C-001 | L3 | 1 / 3 / 3 | yes (majority) | Variant 3 | 75% | Tab records outlive closed tabs (`ccsession:744-773`) and cannot identify the standing session; variant 1's records-as-blocker use survives for `create` only |
| C-002 | L3 | 1 / 3 / none | no (split) | unresolved | 50% | All agree a launch marker is needed; variant 2 has none; variant 1 adds durable checks, variant 3 adds none |
| C-003 | L2 | 3 / 3 / 3 | yes (unanimous) | Variant 3 | 95% | `ambiguous` with last-activity time and label lets a person name the session once |
| C-004 | L2 | 2 / 2 / 2 | yes (unanimous) | Variant 2 | 95% | Only variant 2 addresses ownership and states what Orca cannot do (L3) |
| C-005 | L2 | none / 2 / 3 | no (split) | unresolved | 50% | All defer P3; whether it needs a plan or only a note is disputed |
| C-006 | L2 | 2 / 2 / 2 | yes (unanimous) | Variant 2 | 95% | `run-current` with fallback, and the Standing-name gap |
| C-007 | L2 | 1 / 2 / none | no (split) | unresolved | 50% | Best plan is the union of the three test lists |
| C-008 | L2 | 3 / 3 / 3 | yes (unanimous) | Variant 3 | 95% | Log-reconciled attribution (17 + 5 = 22) |
| X-001 | L3 | 1 / 3 / 3 | yes (majority) | Variant 3 | 72% | See C-001 |
| X-002 | L2 | 1 / 2 / 1 | yes (majority) | Variant 1 | 65% | Reporting extras (script `:125`) keeps the pile visible; variants 1 and 2 do, variant 3 does not |
| X-003 | L2 | 3 / 3 / 3 | yes (unanimous) | Variant 3 | 95% | No `session-created` at an automation time; job disabled |
| A-001 | L3 | none / 2 / none | yes (majority, none) | none: QUALIFY | 70% | `wait` needs a bound and an alert; variant 2 has one, variants 1 and 3 name it as a gap |
| A-002 | L3 | none / 1 / none | yes (majority, none) | none: REJECT/QUALIFY | 75% | A sole connected terminal is not necessarily the coordinator; a title or session check is needed before pinning or recording |
| A-003 | L3 | none / 3 / none | yes (majority, none) | none: QUALIFY | 70% | Overlap is covered by the shared lock (parent-verified); marker order and failed-launch handling are not specified by any variant |
| A-004 | L2 | 1 / 2 / 1 | yes (majority) | Variant 1 | 65% | Variants 1 and 2 state fail-closed on a missing verb; variant 3 does not |
| A-005 | L2 | none / 2 / none | yes (majority, none) | none: QUALIFY | 70% | The thin Coder change can close the creation limit and duplicates; resume (Coder 531) and ownership need more |

## Convergence Assessment
- Points resolved: 16 of 20
- Alignment: 80%
- Threshold: 80%
- Status: CONVERGED (exactly at the threshold; the taxonomy gate is satisfied: L1 has 2 agreed points, L2 has 9 of 12, L3 has 5 of 6; the invariant-probe gate is not applied because Round 2.5 was skipped by depth)
- Unresolved points: S-003, C-002, C-005, C-007 (carried to the refactoring plan as explicit decisions)
- Omissions: none; every advocate answered A-001 to A-005 with ACCEPT, REJECT or QUALIFY and gave a position for all 20 points.
