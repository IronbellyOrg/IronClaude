# Round 2: Advocate for Variant B (analyzer lens), rebuttals

Blind debate, round 2 of up to 3, sequential (A has gone, B now, then C). Variants are named only A, B and C. Items marked CODE-VERIFIED were read by this advocate in this worktree (origin/integration 55fb2a574) on 2026-12-04 during this round. Facts taken from other advocates are attributed to them and not re-labelled.

Files read this round for fact checks: `src/superclaude/cli/asks/relay.py` (whole), `src/superclaude/cli/asks/net.py` (header, `create_args`), `src/superclaude/cli/sweep/commands.py` (whole, incl. `run`), `src/superclaude/cli/sweep/probes.py` (`bind_run`, the trusted-Run loop in the collection), `src/superclaude/cli/sweep/scope.py` (`ledger_entry_in_scope`), `src/superclaude/cli/sweep/report.py` (`to_json` keys, `_waiting_a`), `src/superclaude/cli/sweep/classify.py` (`_rule_terminal_ask` return, `waiting_a`/`waiting_b`), `src/superclaude/cli/sweep/models.py` (`waiting_a` comment), `src/superclaude/core/WORKER-CONTRACT.md` ("The wait.", "Per type", "The sweep.", "Ask safety net", WC-16), `docs/designs/orchestrator-mode.md` (WC-16), `.dev/issues/757/worker-brainstorm/risk-tests/results.md` (T0, T0-cron, T3), `.../risk-tests/scripts/t0_cron.py`, `scripts/merged_pr_log.py` (docstring), `scripts/merged_pr_log_orca_automation.md`, `scripts/worktree_cleanup_orca_automation.md`.

## 1. Responses to criticisms of B

Verdicts: COUNTERED, PARTLY COUNTERED or CONCEDED.

### From A's advocate, Round 1 (section 4, B items 1 to 5)

**A-R1-1. The primary path rests on an unverified sender. PARTLY COUNTERED.** B already conceded in Round 1 that the precheck must send with `--from <recorded coordinator handle>`. New point: T0-cron is not only a cron result, it is a result for any process not traceable to a terminal. `results.md` says "The earlier stripped-environment test had worked only because that process was still traceable to this terminal", and the same untraceable cron process was accepted 3/3 once it passed `--from` (CODE-VERIFIED, T0-cron rows). An Orca precheck with `--from` is the same case unless Orca changes its environment. What stays open is that environment: the repo's own automation notes load `~/.aienv` and `~/.env` before running anything in a precheck ("load the workspace environment", `scripts/merged_pr_log_orca_automation.md`, "Command to run (precheck shape)", marked "not re-verified here"), which hints the precheck may start with a thin environment. So LC1 is still needed, but it now tests a narrow thing.

**A-R1-2. It shrinks the precheck's time margin and couples two duties. PARTLY COUNTERED.** `SWEEP_TIMEOUT_S = 110` is a cap with the comment "the sweep's own budget is 90 s; the precheck's outer limit is 120 s" (CODE-VERIFIED); the measured sweep is 14 to 20 s (T1) and a send took 0.4 s (T0a). The normal margin is therefore about 95 s, not 10 s. I accept A's Round 2 gate as the decider: 20 or more real precheck runs with the change step, 99th percentile under 60 s, plus a hard skip when less than 30 s remain and a catch-all around the step.

**A-R1-3. Every later check grows the ask relay module. CONCEDED.** The check moves into its own package (`coord_watch`), and `check()` would call one function. This keeps `asks/relay.py`, whose docstring defines S14 semantics, unchanged apart from that call.

**A-R1-4. Manual runs skip the change check. COUNTERED as minor.** The next scheduled tick compares current state against the delivered baseline, so nothing is lost; the wake is at most one tick later.

**A-R1-5. The 15-minute health limit is unsupported. CONCEDED** in substance; B already marked it "UNVERIFIED until LC5". See K5.

### From A's advocate, Round 2

**B-4.2 rebuttal (budget cannot differ by caller). ACCEPTED.** CODE-VERIFIED in `sweep/commands.py` `run`: `budget = probes.Budget()` with no argument, and the command's only options are `--run`, `--window`, `--root` and `--output`. The budget half of my A-004 objection fails. What remains true: the 90 s total can cut different reads on different runs, and `scope` can differ by caller (N1 below). I move A-004 from REJECT to QUALIFY (delta table).

**N1, N2, N3 against B.** N2 and N3 are conceded; N1 is confirmed and extended. Details in section 3.

### From C's advocate, Round 1

**C-4.1. A and B keep a model-backed path and collect twice on an ask tick. CONCEDED on wording, COUNTERED on direction.** B's "one sweep per tick" holds only on ticks with no ask (B's own Round 1 concession 5; CODE-VERIFIED, `send()` calls `_scan`). But the paid path exists only for asks, is the owner-approved S14 design ("Ask safety net (issue 980, decision 4)"), and C's replacement puts the 10-minute owner-visible relay on new code. The merged spec should say "one sweep per tick, plus the ask relay's own sweep on ticks with an ask".

**C-4.2. A and B do not meet the literal "no new report file". PARTLY COUNTERED.** A literal reading needs an S14 change first: `coverage_unknown()` reads `Path(payload["report_path"]).read_text(...)` and returns True ("fail open") when it cannot (CODE-VERIFIED). See K3.

**C-4.4. B's sequence rule is not a durable pending-event protocol. PARTLY CONCEDED.** B gives eventual delivery of current state, which is what a level-triggered receiver needs. C is right that an uncertain send followed by new changes yields two ids for overlapping content. B adopts persist-before-send with `supersedes` and `duplicate_possible` (K2).

**C-4.6. B suppresses a confirmed disappearance indefinitely. CONCEDED.** A row that is gone on 2 complete ticks is often a finished worker or a removed worktree, which is wake material under the brief ("new worker result, merged PR"). Fix: a `row_gone` change wakes on its own after 2 complete ticks, never from a partial tick, and is worded "gone from the sweep", never "dead" (WC-16: "A missing heartbeat is absence, never death", CODE-VERIFIED).

**C-4.8. B overstates the lack of reliability benefit from cron. PARTLY CONCEDED.** An alarm outside Orca is in a different failure domain, and that has value. But a cron job that sends its wake through Orca is not that alarm. The benefit belongs to C's independent alarm, which still has no named channel, not to cron as the wake scheduler. Keep the alarm as an owner-gated open item.

**C, X-008 and C concession 9.** C agrees that a side-effect send from the precheck is possible with the asks-only exit code kept. No response needed.

**C, A-004 (pin the whole collection profile). ACCEPTED.** Pin `scope.root`, `scope.runs`, `window` and `schema_version`; a mismatch is "input unusable", never a change.

## 2. Clusters K1 to K7

### K1. Scheduler and fate of the ask net (C-001, X-001, X-002, X-008)

**Steelman (A, with C).** The only measured sender is cron with `--from` (3/3). A precheck that overruns 120 s is skipped by Orca and takes that tick's S14 relay with it, so any new work in the precheck puts the most time-critical duty at risk for a non-critical one. C adds that a scheduler outside Orca at least lets an outside alarm exist.

**Answer.** The risk is real but measurable, and both sides now name the same measurement. A's own "what would change my mind" is LC1 from a real precheck plus 20 or more precheck runs with p99 under 60 s. Those checks are cheap and owner-gated, and they can run before the code that hooks the check in is written. So the merged spec does not have to pick a default on belief: it can let the gate pick. One more option the debate missed: the repo documents Orca automations whose precheck does model-free work and "exit[s] non-zero so Orca starts no agent session" (`scripts/merged_pr_log_orca_automation.md` and `scripts/worktree_cleanup_orca_automation.md`, "Command to run (precheck shape)"; the second adds "A run that exits this way shows as `skipped_precheck`; that this happens in this Orca build is UNVERIFIED"). A separate Orca automation for the watcher would keep S14 untouched (A's goal) and keep the schedule in Orca's store (B's single survival story for A-003). I list it as a third candidate, not a pick, because its skip behavior is unverified.

**Resolution (B's single-job aim, A's gate and fallback, C's retirement as a follow-up).** "The change check is one function in a new `coord_watch` package, exposed as `superclaude coord-watch tick`. Before it is hooked to a scheduler, two owner-gated checks run: LC1 (an Orca precheck sends `--type status --from <recorded handle> --payload ...` and a waiting `check --wait` wakes) and a timing run (20 or more ask-net precheck runs with the step, p99 under 60 s). If both pass, `asks relay --check` calls the function on its in-memory payload as a side effect: exit code asks-only, wrapped in a catch-all, skipped when less than 30 s remain. If either fails, a crontab line runs `coord-watch tick` with `--from`. The ask net stays installed and is not retired in this issue; retiring it is a separate issue gated on C's FR-009 handover test."

**Compared with A.** Same gate, same fallback, same fate of the net. Difference: A fixes cron as the default now and allows the precheck later; I let the gate pick before hookup, so the issue does not build and install a crontab path it may then remove.

**What would change my mind.** A crontab survival result: if a hand-installed crontab line is shown to survive a workspace restart (A-003) and the Orca automation is shown not to, cron wins regardless of LC1.

### K2. Pending event semantics (C-010, X-005)

**Steelman (C).** After an uncertain send the old event may already be stored; replacing it with a new id makes overlapping content arrive under two unrelated ids, which event-id dedupe cannot catch. An immutable payload persisted before send gives each change a stable retry identity.

**Answer.** True, and cheap to make visible. The harm is bounded because the coordinator re-reads state before acting (B's U-007) and its actions are keyed by its own ids ("one run-notes line per message ID before it sends `--ack`", CODE-VERIFIED in "The wait."). A queue of old states has no reader.

**Resolution (A's single slot, C's write order and flags, B's level-triggered receiver).** I take A's Round 2 text as written: one pending event, persisted before the first send, retried under the same id while nothing new arrives; on new changes, one combined event against the delivered baseline with a new id, `supersedes` and `duplicate_possible: true` after any uncertain attempt; the receiver dedupes by event id, treats the list as a hint and re-reads state. One addition: the pending slot and the baseline are written under the same lock in one atomic write, so a crash cannot leave a pending event that names a baseline the file no longer holds.

**Compared with A.** Agree, plus the single-write rule.

**What would change my mind.** A change kind the coordinator acts on from the message body without re-reading state (same as A).

### K3. Quiet-tick report versus the ask coverage check (X-004, C-006)

**Steelman (C).** The brief says "no new report file". Reading it as "no new coordinator-facing output" changes the goal instead of meeting it, and the sweep command publishes unconditionally, so the honest fix is to split collection from publication.

**Answer.** Correct about the text, but the literal goal cannot be met in this issue without an S14 change first, because ask coverage is read from the published report (`coverage_unknown()`, CODE-VERIFIED). One new point against A's resolution: A's tick runs its own pinned `sweep run` when `latest.json` fails the test. CODE-VERIFIED in `run`: "Only the default folder gets latest.json and the trim: a folder given by --output below it is a place a person may keep reports". So A's fallback either publishes into the default folder, writing a second report and moving `latest.json` to a different scope than the net's (see N1), or publishes into a subfolder that is never trimmed. Either way it adds report files on ticks where nothing changed, which is the exact thing C objects to.

**Resolution (B's reading, A's coordinator-side reduction, no watcher-owned sweep, owner confirmation).** "Quiet ticks add no report: the watcher never runs a sweep of its own and prints nothing; the ask net's existing report per tick is pre-existing S14 behavior and is not counted as new. When the input is unusable the tick records `input_unusable` toward the health limit and waits for the next net tick. On a change wake the coordinator reads `latest.json` when it passes the profile test and runs `/sc:sweep` only when it does not. The owner confirms this reading in chat; a follow-up issue moves ask coverage into the sweep JSON and adds a no-publish mode."

**Compared with A.** Agree on reading, coordinator reduction, owner confirmation and follow-up. Differ: no fallback sweep in the watcher (A keeps one).

**What would change my mind.** The owner requiring the literal reading in this issue; then C's split, with coverage moved into JSON first, becomes Phase A work.

### K4. Input source and code location (C-002, S-002)

**Steelman (A).** `latest.json` is already published every 5 minutes by the net; with a profile pin it is a valid shared input and lets the watcher live outside the S14 module. A separate package keeps the sweep package's three writers and the ask relay unchanged.

**Answer.** I concede the package (S-002) and the budget point (section 1). The input follows K1: if the precheck hosts the check, the in-memory payload is strictly better (no file read, no age window, no cross-caller question); if cron hosts it, `latest.json` under the profile pin is the only input that keeps one producer.

**Resolution (A's package without a detector interface, input by K1 outcome, C's state rules).** "Code lives in a new `coord_watch` package (commands, state, fingerprint, one notify module), with no detector interface until a second check is built. Input is the payload `check()` already holds when the precheck hosts the check, else `<root>/.dev/sweeps/latest.json` accepted only when `schema_version` is known, `observed_at` is at most 600 s old, and `scope.root`, `scope.runs == [run]` and `window` equal the recorded binding. The baseline is the package's own XDG state file under C's missing, invalid and recover rules."

**Compared with A.** Agree on package, pin and state rules. Differ: input depends on K1 rather than always `latest.json`, and no fallback sweep (K3).

**What would change my mind.** N1's live count: if `scope.runs == [run]` fails on most net ticks and the net cannot be pinned (N1 fix c refused), neither input works, and C's own pinned collector becomes the only clean source.

### K5. Cadence approvals (C-005, X-003)

**Steelman (C).** Recorded owner approvals must not be replaced by advocates' preferences; 25/55 and 3/45 were approved together, and T3 never simulated a 5-minute tick.

**Answer.** Agreed on process. On substance, 55 minutes was the T3 result for a 25-minute watchman ("55 min: 0.18% in one seed", `DECISIONS-2.md`, per A's Round 2 check), and none of the variants now builds that watchman.

**Resolution (B's values, C's process).** I take A's Round 2 text: waits stay 3 and 45 minutes as approved; the watcher rides the 5-minute tick; the health limit of 15 minutes is a proposal that replaces 55 only after the owner confirms it in chat and a T3 re-run for a 5-minute tick shows an acceptable false-alarm rate; until then `status` uses 55.

**Compared with A.** Agree.

**What would change my mind.** A T3 re-run showing 15 minutes above the 0.18% rate the owner accepted (then propose 20 or 25).

### K6. Wake marker and event id (C-009)

**Steelman (C).** An id built from root, Run, epoch, sequence, kind and fingerprint survives recovery and separates an A-to-B-to-A return from a retry; one envelope keeps asks and changes together.

**Answer.** C's id inputs are better than B's readable `<run>:<seq>:<fingerprint>`, which collides across a recovery epoch. The envelope is not needed while the net keeps sending `[ASK-RELAY]`, and the contract recognizes a relay only by its first body line (CODE-VERIFIED, "Per type"). But excluding `asks` from the fingerprint does not stop a double notice: terminal-ask rows enter `waiting.a` and change class (new defect D1).

**Resolution (A and B's marker, C's id inputs, D1's exclusion, the measured `source` value).** "The wake is a `status` whose first body line is `[SWEEP-CHANGE] <event_id>`; `event_id` is 16 hex characters of SHA-256 over root, Run, epoch, `seq` and the canonical change list; the payload also carries `run`, `epoch` and `seq` as separate fields for reading. Payload `source` is `coord-watch`, the value T0-cron already sent and saw delivered (`t0_cron.py`, `--payload '{"source":"coord-watch","version":1,"test":true}'`, CODE-VERIFIED). Own-project `asks` and rows whose `rule` is `terminal_ask` are left out of the decision set, and entering `terminal_ask` is not a change kind; leaving it is."

**Compared with A.** Agree, plus the terminal-ask exclusion and the readable fields.

**What would change my mind.** Retirement of the ask net; then asks travel with the watcher and C's envelope, with a consumer rule placed before the `[ASK-RELAY]` clause, is right.

### K7. Contract text consistency (S-003)

**Steelman (A).** Every variant left a sentence contradicting its own rule; B's edit 3 also drops the 5-minute throttle and B's WC-16 text calls the outside job "The sweep".

**Answer.** Conceded (N2, N3). One refinement: the 5-minute throttle in "The sweep." bounds the heartbeat sweep (`worker-list`, `worktree ps --agent-wait`, one `stat` per contract path), not reading a file. A `[SWEEP-CHANGE]` wake therefore can act on `latest.json` at once even when the heartbeat sweep is throttled; this is the cheaper half of the N4 fix.

**Resolution (A's exact texts, B's edit set and timeout rule, A's sentence-level test, unthrottled change read).** I take A's Round 2 text with two changes: (1) the `[SWEEP-CHANGE]` clause in "Per type" says the coordinator reads `latest.json` and acts at once, independent of the 5-minute throttle, which applies only to "The sweep."; (2) a throttled heartbeat sweep re-arms the wait with the time left in the window (A's N4 fix). The outside job is named "`superclaude sweep run`" or "the sweep report", never "The sweep". Test each replaced sentence verbatim in both files.

**Compared with A.** Agree, plus the unthrottled change read.

**What would change my mind.** A decision to sync the whole WC-16 paragraph, which would make A's whole-paragraph test valid.

## 3. Check of A's new defects N1 to N6

**N1 (net's sweep not pinned to a Run or root). CONFIRMED and EXTENDED. CODE-VERIFIED.** `run_sweep()` adds `--run` only "when given", and `check()` calls `_scan` with the default `run_sweep`, so no Run and no `--root` are passed. In `run`, with no `--run` the command calls `probes.bind_run`; any `BindingError` (both "no Run bound" and "Orca unavailable") falls back to the Run ledger filtered by `ledger_entry_in_scope`. The collection then keeps a ledger Run as trusted when one of its listed workers has a path inside the project ("The Run is trusted from here on: bound, named with --run, or tied."), and `scope.runs` becomes those trusted Runs. Several old Runs of the same project can therefore stay in scope. Extension A missed: the same payload makes `single_run()` return None, and `send()` then fails every relay with "no single Run to send to" (CODE-VERIFIED). So N1 is also an existing S14 risk, not only a watcher input risk. The root is found "from the current folder", which in a precheck is whatever folder Orca starts it in (UNVERIFIED). I agree with A's fixes (a) to (c); for (c), the Run and root come from the binding the watcher records at `bind`, read by `check()`, and when no binding exists `check()` behaves exactly as today.

**N2 (B drops the 5-minute throttle). CONFIRMED, CONCEDED. CODE-VERIFIED.** The wait's `--types` list ends with `heartbeat`, and "The sweep." begins "After every wake or timeout, at most once every 5 minutes". B's edit 3 removes "at most once every 5 minutes", so each heartbeat would trigger a full heartbeat sweep.

**N3 (B calls the outside job "The sweep"). CONFIRMED, CONCEDED, with a nuance. CODE-VERIFIED.** The current WC-16 already places the net loosely ("The one exception is the ask safety net under 'Terminal asks (S14)' in 'The sweep'"), and B copied that placement; but B's "The sweep runs outside every session" goes further and names the outside job as the heartbeat sweep, which WC-16 says `/sc:sweep` "does not replace". Fixed in K7.

**N4 (a throttled change wake can wait 45 minutes). CONFIRMED by rule reading.** It is sharper under B's timeout rule: an idle coordinator runs no pass on a timeout, so its last pass came from the previous wake, and two watcher ticks about 5 minutes apart with any jitter fall inside the throttle window. Fix: K7 (the change read is not throttled, and a throttled heartbeat sweep re-arms the wait with the time left).

**N5 (payload visibility never measured). PARTLY REFUTED. CODE-VERIFIED.** `results.md` T0a: a send from a detached, cron-like process "woke a waiting `check --wait` ... Subject, body and payload arrived intact". So the payload is in what the wait command returns. What is unmeasured is the model session acting on it ("The coordinator's real wait (Claude session handling the message) was not exercised"), which LC4 covers. Repeating `source`, `version` and `run` in the body is harmless but not required; the first line already carries the event id.

**N6 (cron output and exit codes go nowhere). CONFIRMED by reasoning** for A, C and B's cron fallback. For the precheck path, how Orca keeps precheck output is unknown. B's FR-011 (every finished tick stamps `last_tick_at` and outcome in the state file) is the right fix for both paths; add A's bounded log for stderr.

## 4. New defects

**D1. A terminal ask also fires a change wake, so excluding `asks` does not prevent a double notice. Affects A and B (and A's K6 resolution). CODE-VERIFIED (code path), effect by reasoning.**
`_rule_terminal_ask` in `classify.py` returns class waiting, rule `"terminal_ask"` and waiting kind `"a"`. The result's `waiting_a` takes every row whose `waiting_kind == "a"`; only the Markdown renderer `_waiting_a` filters terminal asks out ("A terminal ask has no contract question"). `to_json` writes `"waiting": {"a": [... result.waiting_a], ...}`. So with B's fingerprint (per-row `class`, `waiting_kind`, `rule`; top-level ids under `waiting`) or A's, a new terminal ask is a new decision and a class change: it wakes `[SWEEP-CHANGE]` on first sight, while the ask net relays the same ask as `[ASK-RELAY]`. The coordinator then gets two wakes for one ask and, if it acts on the state table after re-reading `latest.json`, may relay the ask to the person a second time, against "One ask, one relay". Fix (in K6): rows whose `rule` is `terminal_ask` are left out of the decision set, and entering `terminal_ask` is not a change kind; leaving it (answered, or the session moved on) is.

**D2. "Decision id" is a row id, so a second decision on a row that stays waiting is invisible. Affects A, B and C. CODE-VERIFIED (field meaning), effect by reasoning.**
`models.py` declares `waiting_a: tuple[str, ...]  # row ids` and the same for `waiting_b`; the JSON has no other decision identity. Every variant's "new decision on first sight" therefore means "a row joined `waiting`". A worker that has one question answered and asks another while its row stays in `waiting` with the same rule produces no change: `evidence` and `detail` are excluded as free text. Fix: either add a stable token of the decision itself to the identity (which JSON field carries it for `waiting.a` and `waiting.b` rows is UNVERIFIED, so this needs a code read during planning), or state the limit in the "does NOT save" section and have LC3 count how often it happens.

**D3. A watcher-owned fallback sweep adds report files or moves `latest.json`. Affects A. CODE-VERIFIED.**
In `run`, `latest.json` and the history trim apply only to the default folder ("Only the default folder gets latest.json and the trim"). A's fallback `sweep run --run <run> --root <root>` into the default folder writes a second report and swaps `latest.json` to the pinned scope, so the file alternates between the net's scope (possibly several Runs, N1) and the watcher's, and the coordinator's re-read sees whichever wrote last. Into a subfolder via `--output`, the reports are never trimmed: one per tick while the net is lapsed, 288 a day. It is also a second producer, against the agreed C-006 principle "one producer: no second sweep". Fix (in K3): no watcher-owned sweep; an unusable input counts toward health; the net is pinned under N1 (c).

**D4. Missed evidence: a merged-PR reader and a model-free Orca precheck pattern already exist in the repo. Affects all three (and B's E20). CODE-VERIFIED (files exist and say so), behavior UNVERIFIED.**
`scripts/merged_pr_log.py` reads pull requests through `GH_TOKEN` ("token that can read pull requests in both orgs (required)"). B's E20 ("No `coord-watch`, merged-PR or claim-without-worktree code") is too strong for merged PRs: there is a reader, outside the sweep allowlist and needing a token in the scheduler's environment. Phase B should start from it, and its credential question is the real gate. Second, `scripts/merged_pr_log_orca_automation.md` and `scripts/worktree_cleanup_orca_automation.md` define Orca automations whose precheck does the work and "exit[s] non-zero so Orca starts no agent session", calling this "the shape the workspace's existing scheduled jobs use (not re-verified here)". That is a third scheduler option for K1 that none of the variants listed, and its environment loading (`~/.aienv`, `~/.env`) is a hint for what LC1 must check.

**D5. B's own fingerprint lists `worktrees` identity as UNVERIFIED although the field is in the JSON. Affects B (minor). CODE-VERIFIED.**
`to_json` writes `worktrees[]` with `path`, `status_read`, `uncommitted`, `unpushed`, `branch` and more. The worktree identity is `path`; the merged spec should name it and say which worktree fields are included (a removed worktree is a material change; `uncommitted` flips are likely noise and should be excluded until LC3 shows otherwise).

## 5. Delta table versus Round 1

Only rows whose pick changed or whose confidence moved by 15 points or more.

| Point | Round 1 pick | Round 2 pick | Reason (max 20 words) |
|---|---|---|---|
| S-002 | B: module called from `check()` (70) | HYBRID: A's `coord_watch` package, no detector interface (80) | Conceded A-R1-3: later checks would grow the S14 module |
| C-001 | HYBRID: B precheck primary, cron fallback (65) | HYBRID: LC1 plus timing gate picks precheck or cron before hookup (65) | Both sides now name the same measurement; let it decide |
| X-001 | HYBRID: B precheck primary (60) | HYBRID: same gate as C-001 (65) | Same as C-001 |
| C-002 | B: in-memory payload (75) | HYBRID: input follows K1, `latest.json` with profile pin if cron (60) | Input choice depends on the scheduler, not on its own merits |
| C-006 | B: reuse `check()`'s sweep (75) | HYBRID: one producer, no watcher-owned fallback sweep (D3) (60) | A's fallback sweep is a second producer and report writer |
| C-008 | A (70) | HYBRID: A plus confirmed disappearance wakes on its own (C) (80) | C-4.6 conceded: a finished worker can vanish without another wake |
| C-009 | B: readable id (60) | HYBRID: marker A/B, C's id inputs, terminal-ask rows excluded (D1) (75) | Readable id collides across epochs; terminal asks fire a second wake |
| C-010 | HYBRID: no queue, recompute (70) | HYBRID: one persisted pending slot, `supersedes`, `duplicate_possible` (75) | C's uncertain-send overlap is real; flags make it visible |
| C-013 | B (70) | B plus kept throttle, unthrottled change read, throttled re-arm (85) | N2 and N4 conceded and fixed |
| C-014 | HYBRID: C plus A's decision rewake (65) | C (90) | A conceded silent re-baseline; C's rules cover everything else |
| A-004 | REJECT | QUALIFY | Budget cannot differ by caller (`Budget()`, no option); pin scope, Run, window, schema |

## Summary

B concedes the in-relay module, the dropped throttle and the "The sweep" naming, disappearance suppression, and its non-durable pending rule; it keeps the single-job aim but lets an LC1-plus-timing gate pick the scheduler. New defects: terminal asks fire a second wake (D1), decision ids are row ids (D2), A's fallback sweep is a second producer (D3), and missed repo evidence for merged-PR reads and model-free Orca prechecks (D4).

