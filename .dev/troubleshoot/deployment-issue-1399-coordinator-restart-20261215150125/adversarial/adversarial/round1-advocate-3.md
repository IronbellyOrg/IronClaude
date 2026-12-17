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
