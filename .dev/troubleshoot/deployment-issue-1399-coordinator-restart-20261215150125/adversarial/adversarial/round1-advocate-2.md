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
