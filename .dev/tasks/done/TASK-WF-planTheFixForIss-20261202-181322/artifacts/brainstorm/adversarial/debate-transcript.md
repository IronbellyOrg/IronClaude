# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 of 2 (standard) plus Round 2.5 (invariant probe) and Round 2.5b
- Convergence achieved: 94.3% (33 of 35 points); threshold 75%; status CONVERGED, pipeline status partial because INV-002 and INV-003 stay UNADDRESSED
- Omissions logged: [OMISSION] V1 and V2 did not answer Round 2.5b (N-1 rule for that sub-round only)
- Convergence threshold: 75%
- Focus areas: All (a) to (f)
- Advocate count: 3 (opus:architect, sonnet:analyzer, haiku:backend), spawned with the Agent tool on their own models
- Orchestrator fact checks used in the debate: `orca automations create --help` says exit code non-zero, error or timeout of `--precheck` skips the run (`skipped_precheck`); refs/claim.md:125 says since issue 949 the coordinator starts a claimed work agent with `worker-start`; `orca orchestration ask --help` says a timeout leaves the question pending.

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:architect)
Received 2026-12-02 (agent aadv-v1-opus-architect).

**Position**: V1 is the only design whose id comes from the transcript (tool_use.id, assistant record uuid), so no worker remembers an id and both channels share one key; its flaws are X-008 (a timed-out Orca ask would be settled) and C-014 (nothing notices a missing job), both fixable from V3.

**Steelman of V2**: best root-cause analysis (waiting_signal needs `orca.agent_wait`, U-004); a hashed id needs no join and no ledger; the 2 MiB backward read ending in "could not determine" answers the 256 KiB tail (U-005); only V2 flags the gateway-alias risk for the no-Opus check (U-006).

**Steelman of V3**: delivery as a reliability problem: receipt before ack, crash leaves delivery uncertain not answered, payload hash, worker self-answer never settles (U-007); stale-scan indicator is the only design that notices a deleted job (U-008); 94-minute fixture avoids paying for a wait.

**Key strengths claimed**:
1. X-001: no dependence on worker memory; blob copies have no uuid (evidence section 1). V2 needs the worker to repeat the marker text word for word; V3 needs the worker to copy a UUID.
2. X-005/C-008: precheck behaviour VERIFIED by `--help`; V2's statement is wrong; V3's no-precheck lets a Sonnet agent start up to 288 times a day.
3. C-004: refs/claim.md:125 (verified by the orchestrator): claimed sessions get a Dispatch; V2's statement is out of date.
4. X-004: only a later non-tool_result user prompt settles a marker ask; V2's "any later assistant record" would close a real ask early after an L2 nudge (WORKER-CONTRACT.md:140) or a Stop-hook block.
5. C-009: reuses `ledger.locked` (ledger.py:437) and `write_atomic` (ledger.py:463), both verified; V2 has no store.
6. U-001: detector tuple, S5 suppression stops a failed join causing a double relay.

**Weaknesses identified**:
1. V2 X-005 false (verified). 2. V2 X-001 lowercasing merges two different asks with the same words. 3. V2 X-004/X-006 later assistant record settles; only the last assistant record is checked (UNVERIFIED: one assistant record per content block). 4. V2 C-004 out of date. 5. V3 X-001 person-started sessions never run the helper, so a marker ask has no defined id. 6. V3 C-006 a "correlated owner response" cannot be seen in a session with no Dispatch, so it is re-reported forever. 7. V3 C-008 no precheck is a cost choice; `orca-ide` vs `orca` (X-012).

**Concessions**: X-008 is a real flaw (a timeout leaves the question pending; WC-3 resume is a new tool_use with no `--question` text, so the text join breaks; fix: map message_id in a timeout result to the original ask1 id, settle only on a result that carries a reply). C-014: adopt V3's scan-age check and stale indicator. C-005: adopt V2's bounded 2 MiB backward read and V3's partial-record tests. V1 risks 1, 3, 4, 6 stay UNVERIFIED.

**Shared assumptions**: A-001 QUALIFY (measure Dispatch asks from the tool_use timestamp); A-002 QUALIFY (exclude meta, hook, system-reminder records; needs live capture; a coordinator-typed prompt is a valid answer); A-003 QUALIFY (UNVERIFIED; the `--to` guard binds only bound workers, WORKER-CONTRACT.md:69); A-004 QUALIFY (delivery = visible line; adopt V3's `[ASK-RELAY]`); A-005 ACCEPT; A-006 QUALIFY (add a case where the worker quotes the contract); A-007 ACCEPT (pin `--host local`); A-008 QUALIFY (lock and idempotent relay make overlap safe); A-009 REJECT (V1's tu: rule hit; fixed by concession).

**Proposed winners**: X-001 hybrid (V1 ids plus ledger map from timeout message ids); X-002 hybrid (5 min target, 10 min acceptance); X-003 V1 10 min, 15 if pilot shows start over 2 min; X-004 V1 plus V3 self-answer rule plus meta filter; X-005 V1; X-006 hybrid (scan every assistant record; superseded stays open until result or session end); X-007 V1 and V2; X-008 V3; X-009 V1 install-net plus V3 stale indicator; C-005 V1 states plus V2 backward read plus V3 tests; C-008 V1 precheck plus V3 health check; C-011 V1 allocation plus V3 reserve and stop after two failed cases plus V2 pilot of real model ids.

### Variant 2 Advocate (sonnet:analyzer)
Full statement saved verbatim at `round1-v2-sonnet-analyzer.md` (same directory); the reply first went to the parent session. Summary:

**Position**: the polling floor must work with zero worker cooperation; ids from transcript structure, the text hash only as a join key; strict settlement of Bash-ask and selection asks.

**Steelman of V1**: one transcript source of truth; detector tuple; only concrete Dispatch-to-transcript join with `unjoined` fallback and S5 suppression; human-prompt-only settlement; reads the precheck help correctly. **Steelman of V3**: persist-before-ack receipts; self-answer never settles; owner-visible delivery; stale-scan indicator; 94-minute fixture; error or cancel is not approval.

**Key strengths claimed**: root cause traced to rules (classify.py:227-249, probes.py:873-903); backward read with "could not determine"; text hash needs nothing from the worker; gateway-alias pilot (this session's model id is `claude-gw-tier1b`); per-case call caps (470 + 130 spare).

**Weaknesses identified**: X-001/C-001 V3 id written by a helper that a person-started session never runs (WC-16, :324); X-001 V1 join failure gives two ids; X-008/A-009 V1 settles a Bash ask on a tool_result although `ask --help` says a timeout leaves the question pending; C-007 V1 needs `stop_reason: end_turn`, evidence shows only `tool_use` (UNVERIFIED); X-004/C-006 V3 has no correlation mechanism for no-Dispatch sessions; C-008 V3 no precheck means a paid start every 5 min; X-006 V1 extra untested states; C-009 V3 four-state store is too much for the suite; X-012 V3 uses `orca-ide`.

**Concessions**: X-005 V2 was wrong (help says non-zero precheck skips the run); stop-guard exit is line 29 not 31; X-004 "any later assistant record" can settle too early; no dedupe store (C-009); C-004 V2 wrong if claim.md:125 says worker-start since issue 949 (the orchestrator verified that it does); the 5-minute coordinator turn is an assumption.

**Shared assumptions**: A-001 QUALIFY; A-002 QUALIFY; A-003 QUALIFY; A-004 ACCEPT; A-005 ACCEPT; A-006 ACCEPT; A-007 ACCEPT; A-008 QUALIFY; A-009 REJECT.

**Proposed winners**: X-001 hybrid (V1 structural ids, V2 hash as fallback join key); X-002 V2 (idle 2, mid-turn 10); X-003 V3 plus V2's 20-minute safety-net bound; X-004 V1 plus V3 self-answer rule; X-005 V1; X-006 V1 with V2 backward read; X-007 V1/V2 (selection poll-only); X-008 V3 for selections and a Bash ask is not settled while its question is still open; X-009 V1; C-005 hybrid; C-008 hybrid V1/V3; C-011 hybrid V2/V3/V1.

(Ordering note: Round 1 ran in parallel; the order of the three sections is input order, not arrival order. All three advocates answered, so no N-1 case applies; V2 needed one re-request because its first reply was misrouted.)

## Round 2: Rebuttals (sequential: V1, then V2, then V3; each sees the earlier ones)

### Variant 1 Rebuttal (opus:architect)
V1 dissents from none of the orchestrator's list of apparent agreements (X-005 V1; X-007 selection poll-only keyed by tool_use id; X-008 settle only on a reply; X-004 self-answer never settles; X-009 idempotent installer after the owner's go; C-005 hybrid; C-008 precheck plus stale indicator; C-011 hybrid with a model-id pilot).

1. **X-001 one id.** A worker cannot carry a structural id (it does not know its own tool_use id or record uuid before writing). Canonical ids stay `ask1:<sid>:tu:<tool_use.id>` and `ask1:<sid>:rec:<uuid>#<n>`. If the join fails: ledger row `ask1:dispatch:<message_id>`, state `unjoined`; the poll relay skips any session whose Dispatch has an open question (S5, WORKER-CONTRACT.md:142), so there is one relay. The join is retried each pass; on success the row gets `alias=<canonical id>` and every relay checks aliases first. Resume (WC-3, :60): the timeout `tool_result` holds the message_id, so the ledger maps message_id to the ask1 id; a later Bash `tool_use` with `--resume <message_id>` maps to the same ask. A carried `[ask_id=...]` in the marker line is optional, stored as an alias only, never the id source.
2. **X-002/X-003 numbers.** Clock starts at the marker record timestamp (marker ask) or the tool_use timestamp (selection, Bash ask). Push target with an idle coordinator 5 to 6 minutes (up to 5 to return to `check --wait`, about 1 to write `[ASK-RELAY]`); poll up to 5 + 2 (`--precheck-timeout 120`) + about 3 (fresh session start and send, UNVERIFIED) = 10. Acceptance 10 minutes on both channels including a mid-turn coordinator (the automation does not depend on the coordinator). Degraded bound 15 (one run failed or skipped); beyond 15 the stale-scan indicator must already show (trigger: scan older than 10 minutes). Pilot rule: if start-plus-send exceeds 3 minutes, every limit moves up 5 (to 15 and 20). V2's 20 equals two missed runs.
3. **A-002/C-006 what ends a marker ask.** "No longer pending" is separate from "approved" (approval stays with WC-17 `check-approval`, :61). The ending record must be: `type: user`, has a uuid, content is a string or text block (not a `tool_result`), after the marker record in the `parentUuid` chain, and its text does not start with an injected prefix (`<system-reminder>`, `<command-`, `<local-command`, "Stop hook feedback", "[Request interrupted", "Caveat:"; the list is UNVERIFIED). A coordinator reply recorded in the ledger followed by its user record also counts. Safe default: anything not matched positively keeps the ask open, re-reported every 15 minutes (S4, :141); session end closes it as closed-unanswered, reported once, never answered. S3 forbids L1 to L3 while an ask is pending (:140), so a nudge cannot pose as an answer. A live capture becomes step C1b inside C1's budget (typed answer, then an injected system reminder and a hook message; only the typed answer settles).
4. **C-007 marker rule without end_turn.** `stop_reason` becomes a confirming signal only. A marker opens an ask when: it is in a text block of a `type: assistant` record with a uuid; at the start of a line, outside fenced code and outside lines starting with `>`; not followed by a later assistant record holding a `tool_use`; in a record at least 60 seconds old. Once open, only point 3 closes it.
5. **A-009**: changed from REJECT to ACCEPT; a Bash ask is settled only by a `tool_result` that carries a reply; a timeout or error result writes a message_id alias.

**Rebuttals**: V2 "failed join gives two ids": the rows differ but alias plus S5 give one relay. V2 "end_turn": accepted. V2 "extra untested states": orphaned dropped; superseded stays open (V3) and is tested with a fixture. V3 "V1 closes a selection on later activity": accepted; superseded is reported, never closed. V3 "rounded 6 down to 5": accepted. V3 A-008: the relay holds `ledger.locked` (ledger.py:437) for the whole pass and writes state `relaying` before it sends; a crash leaves the row uncertain, never answered.

**V1 now changes**: alias mechanism for timeout, resume and failed joins; Bash ask settles only on a reply; limits 10 and 10 with degraded 15 and a pilot rule; positive-match settlement with step C1b; marker rule without end_turn; superseded stays open, orphaned dropped; V3's `relaying`/uncertain receipt states and stale indicator; A-009 ACCEPT. Unchanged: structural ids, ledger reuse, install command with the precheck after the owner's go, the C1 to C6 budget.

### Variant 2 Rebuttal (sonnet:analyzer)
1. **Id.** V1's design passes the "zero worker cooperation" test (marker ids from the assistant uuid, selection and Bash ids from tool_use.id, message_id alias closes the `--resume` gap). V2 **drops the text hash**: its only use would be a Dispatch whose join fails while the poll still reads that transcript, and there V1's byte-equal text match plus S5 suppression and the later alias already give one relay; with no tab-map entry the poll cannot read the transcript either. Lowercasing also merges distinct asks (conceded).
2. **Numbers.** Drops the 20-minute bound. Adopts acceptance 10 on both channels, degraded 15, pilot rule +5 (limits 15 and 20 if automation start plus send exceeds 3 minutes). The pilot runs before the paid cases because the 3-minute start is UNVERIFIED. V2's "2-minute idle push" stays as the logged C4 expected value (about 1 to wake plus 1 to write `[ASK-RELAY]`), not a gate; the pass gate is 10.
3. **Settlement.** Accepts positive-match settlement and withdraws "any later assistant record". Residual risks: (a) answered too early: a coordinator nudge typed with `orca terminal send` is a plain user record with no prefix; V1 relies on S3 (:140) which binds the coordinator, not a person or another script; other unprefixed injections: background-task notices, Monitor or wake prompts, a bare "continue"; the prefix list is UNVERIFIED so C1b must capture all of them live. (b) left open forever: a real answer beginning with "Caveat:" or "<"; bounded by the 15-minute re-report and session end; the row prints the timestamp of the last user record. (c) wording: "no longer pending", never "approved" (WC-17 stays the approval path).
4. **Marker rule.** Accepts line start, outside fences, not a quote line, 60 s old. Changes one thing: "no later assistant tool_use" is too weak (the marker could sit mid-turn). Require the marker in the last assistant text-bearing record with no later assistant record of any kind before a human user record; if one exists, mark the row "worker moved on", keep it open and report once. Do not assume one record per content block (UNVERIFIED). Backward read: 256 KiB chunks from the end of the file, up to 8 (2 MiB), carrying the partial first line across chunks; stop at the first chunk where the last assistant record and everything after it is in view; only for sessions whose first tail lacks the candidate; respects the 90 s budget (probes.py:169); out of budget gives "could not determine". Report line: "ask coverage unknown: reason (tail incomplete, budget, partial JSON)", counted in the summary, never shown as "no ask", never relayed as an ask, never clears an existing ledger row.
5. **Paid suite.** C0 pilot 20 calls (real model ids behind `claude-gw-tier1b`, precheck PATH and cwd, automation start-plus-send time); C1 70 (including C1b: typed answer, then injected reminder, hook message, a nudge text; only the typed answer settles), C2 100, C3 50, C4 70, C5 90, C6 90 = 490; spare 110; at most 2 retries, only for infrastructure failure, each only if spare is at least that case's cap. Limits C1, C4, C5 10 minutes, degraded 15. Admit a case only if spent + that case's expected cost + in-flight reserve is at most 22 USD; hard stop at 22 (3 USD for the session in flight). Calls: count `api-request` records, cross-check assistant records, use the higher; stop admitting at 540. Stop rules: any `message.model` containing opus; a model id not resolved by the pilot (fail closed); `hasUnknownModelCost` true; two failed cases; acceptance needs all six passes.

**V2 now changes**: drops the hash and the 20-minute bound; adopts structural ids, aliases, ledger and `--check` precheck (V1); positive-match settlement; stale-scan indicator (V3); the marker rule above; C-004 corrected; the suite numbers above.

### Variant 3 Rebuttal (haiku:backend)
1. **Identity.** Withdraws the carried occurrence UUID as the id source: it cannot name a supported case that record uuid plus marker index, or tool_use id plus session id, fails to identify. Carried ids become optional aliases only; aliases persist atomically and an alias reused for a conflicting payload is refused. S5 suppression is a temporary failed-join guard, not proof that two asks are the same; the join is retried and unresolved association is shown.
2. **Timing.** Adopts 10 on both channels, degraded 15, irrespective of coordinator occupancy (5 schedule + 2 precheck + 3 startup/publication = 10, the scan inside the precheck allowance). A scan older than 10 minutes means unhealthy coverage. The pilot's +5 rule may be declared before the cases; it cannot turn a failed 10-minute case into a pass afterwards. Targets, not measured guarantees.
3. **Settlement.** Concedes V1's record filter only with the wording "ordinary reply observed; no longer pending, never approved" and with unresolved provenance reported; no general mechanism exists for correlated owner identity in a no-Dispatch session. A prefix blacklist does not exclude an unprefixed nudge; no transcript-only rule separates identical bytes typed by a person from bytes injected by a process (S3, WORKER-CONTRACT.md:140, binds the coordinator, not scripts). C1b test, run BEFORE the genuine answer: open an unrelated yes/no ask, inject a bare `continue` with `orca terminal send`, scan and assert the ask stays pending; then give a genuine answer and assert closure. Bare continuation or nudge text is ambiguous, not a substantive answer. Source identification stays UNVERIFIED.
4. **Receipt store (minimum).** Delivery state `open|relaying|delivered|uncertain` kept separate from resolution `pending|reply_observed|cancelled|closed_unanswered`. Fields: canonical id, aliases, immutable payload hash, source session/record/tool reference, source timestamp, last observation, delivery state/time/channel receipt, resolution evidence reference. One locked transition before send; uncertain after a crash. Dropped: detector-class hierarchy, orphan and superseded state machines, per-attempt history, event sourcing.
5. **Paid suite.** Agrees with V2's 490 planned calls plus 110 spare, at most two infrastructure retries, two failed cases stop, six passes, resolved non-Opus models, unknown-cost stop. 22 USD is the admission ceiling with an in-flight reserve; 25 USD stays the absolute limit. Expected case cost alone cannot enforce a ceiling, so admission must retain a conservative bounded in-flight cost, or budget enforcement is reported UNVERIFIED; the pilot verifies request accounting.
6. **Health surface.** The dedicated observer workspace's existing Orca card comment (`orca worktree set --comment`, verified by the orchestrator: `--comment <text>` "Comment stored in Orca metadata"). The model-free precheck or adapter writes `last complete scan <UTC>; stale after <UTC+10m>` after complete successful scans, including empty ones that skip the paid agent; never on mere invocation, partial coverage or errors. Coordinator startup and wakes check job existence and scan age. A static comment does not raise an alarm when the job dies; V3 withdraws any stronger claim. M2 fails if stopping or deleting the job leaves no independently visible last-success and expiry evidence, or if failed or partial scans refresh success.

**V3 now changes**: drops UUID allocation, unconditional paid starts and implicit correlation guarantees; retains conservative receipts, visible-delivery evidence and explicit coverage failures.

## Round 2.5: Invariant Probe
Independent fault-finder (a sonnet agent that advocates for no variant). Full table in `invariant-probe.md`: 14 findings; 4 HIGH UNADDRESSED (INV-001 to INV-004) blocked convergence and went to the advocates as Round 2.5b.

### Round 2.5b: advocate answers to the HIGH and MEDIUM findings
- **[OMISSION] Advocate V1 (opus:architect)** did not answer Round 2.5b. The one retry the protocol allows had already been spent on Round 1 for another advocate; the parent session asked at 20:12Z to continue without further waiting. N-1 rule applied for Round 2.5b only (V1 stays in the debate and in scoring).
- **[OMISSION] Advocate V2 (sonnet:analyzer)** did not answer Round 2.5b; same handling.
- **Advocate V3 (haiku:backend)** answered (summary):
  - INV-001 ADDRESSED: suppress only an ask that has a durable delivery receipt for its canonical id or alias, never a whole session merely because its Dispatch question is open; no receipt permits poll fallback; join reconciliation expires before the delivery deadline; C4 tests a lost push plus an open question.
  - INV-002 UNVERIFIED, C0: send with `orca orchestration send --to run:<validated-run-id> --type escalation --subject "Ask relay" --body "<id and question>" --json` (orchestrator check: `send --help` says a sender in no Run must use `run:<id>` or `dispatch:<id>`, and `escalation` is a valid `--type`). C0 executes it from the real fresh automation session under existing permissions, without permission bypass, and observes coordinator receipt; mailbox receipt is not owner-visible delivery; halt on an unattended permission prompt.
  - INV-003 UNVERIFIED, C0/C5: record separate evidence for precheck completion, fresh-session start, permitted send, recipient receipt and owner-facing output; C5 disables coordinator consumption and still needs owner-facing output within the bound; delivery means availability on the verified owner-facing surface, not attention; unmarked prose, unbound permission prompts and ExitPlanMode are excluded from decision-2 coverage; a failed gate means degraded or unknown coverage, never success.
  - INV-004 ADDRESSED as a build rule, C0 verifies execution: exit non-zero only for a complete successful empty scan; exit 0 for asks, unknown coverage, errors or lock contention; outer precheck timeout 120 s, sweep budget 90 s, internal watchdog 110 s returning 0, at most 2 s waiting for the receipt lock; kill or host failure can still bypass the wrapper, so skipped and error history and stale health are exposed rather than promising fail-open under SIGKILL.
  - INV-006 ADDRESSED: all case caps include observer and coordinator requests; the 110 spare permits only retries that fit; divergent counters take the higher count and block admission until explained; C0 verifies counters.
  - INV-007 ADDRESSED: pin the literal standalone marker syntax in the contract and rendered prompts; fixture tests for styled markers, quoting, unbalanced fences and truncated records; unsupported styled prose is documented non-coverage.
  - INV-009 ADDRESSED: ask-specific sidecar lock, not the Run ledger's fixed lock filename; expired `relaying` becomes `uncertain`; retry with the same id, reported duplicate-possible, never answered; C6 crash and concurrency fixture.
  - INV-010 UNVERIFIED, C0/C5: arithmetic is 1 (marker age) + 5 + 2 + 3 = 11 before jitter; ten is not proven; predeclare 15 if the pilot cannot demonstrate the ten-minute path; never relax after a failed case.
  - INV-012 ADDRESSED: relay project-local evidence outward; never message or answer a person-started source session; C1 verifies.
  - INV-013 ADDRESSED: moved-on asks stay pending; reported at first sight and every 15 minutes, keyed to the original id.
  - INV-014 UNVERIFIED, C0: resolve the actual served model and cost before admission; a hidden alias or unknown cost stops the suite and is a surfaced blocker.

### Orchestrator settlement of INV-001 to INV-004 (on the evidence available; the merged spec states each check)
| ID | Settled as | Reason |
|----|-----------|--------|
| INV-001 | ADDRESSED | Concrete rule in merged spec 1.6: poll suppression for a Dispatch ask lapses 10 minutes after the Dispatch question was first seen unless a delivery receipt exists in the ledger for its canonical id or alias; test in C4 (lost push plus open question). Evidence: S5 text WORKER-CONTRACT.md:142. |
| INV-002 | UNADDRESSED | The send verb is named (`orca orchestration send --to run:<id> --type escalation`, verified against `send --help`), but no evidence shows that a fresh unattended automation session is allowed to run it, nor which owner-visible surface it prints to. Named pilot case C0 supplies it; it cannot be closed before the pilot runs. |
| INV-003 | UNADDRESSED | The merged spec gives each of the six gates a pass or fail check (precheck ran, session started, send permitted, recipient received, owner-facing output, dead-coordinator path) but none has run (`orca automations list` is empty), and no owner-visible surface for a dead coordinator exists besides a passive card comment. The claim "this design alone gets every ask to the owner" is not shown. |
| INV-004 | ADDRESSED | Concrete checkable rule in merged spec 4.3: exit 0 on unrelayed ask OR coverage unknown OR scan failed OR lock contention; non-zero only on a complete scan that found nothing; `--precheck-timeout 120` against the 90 s sweep budget (probes.py:169), watchdog 110 s returning 0, at most 2 s lock wait. Residual SIGKILL bypass is documented, with stale-scan health as the signal. |
INV-006, INV-007, INV-009, INV-012, INV-013 are settled as ADDRESSED by V3's rules (adopted unchanged in the merged spec); INV-010 and INV-014 stay UNVERIFIED gates (C0 and C5); INV-005, INV-008, INV-011 were already addressed.

## Scoring Matrix (per diff point after Round 2 and 2.5b)

Winner column names the variant or the hybrid that carries the final text. Confidence is the share of the three advocates (V1, V2, V3) whose final stated position agrees.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| C-001 / X-001 ask id | V1 structural ids plus alias map; V3 carried id as optional alias; V2 hash dropped | 100% | V2 and V3 withdrew; blob copies have no uuid (evidence section 1); a worker cannot know its own tool_use id |
| C-002 / X-002 Dispatch limit | V1 hybrid: acceptance 10, target 5 to 6 | 100% | V2 keeps 2 as an expected value only; V3 accepts 10 |
| C-003 / X-003 poll limit mid-turn | V1/V3: 10 on both channels, degraded 15, pilot +5 | 100% | The automation does not depend on the coordinator |
| C-004 claimed sessions | V1 | 100% | refs/claim.md:125 verified: worker-start since issue 949 |
| C-005 / X-006 pending selection | V1 states plus V2 2 MiB backward read plus V3 persistence; superseded stays open; orphaned dropped | 100% | 21 MB real transcript has 298 KB records (probe), so the tail alone fails |
| C-006 / X-004 what ends a marker ask | V1 positive-match rule plus V3 never-approved wording plus V3 self-answer rule | 100% | V2 withdrew "any later assistant record"; V3 conceded no general correlation exists; prefix list stays UNVERIFIED (C1b) |
| C-007 marker rule | V1 (without end_turn) plus V2 last-text-record rule plus V3 standalone syntax | 100% | end_turn is not evidenced (evidence section 1 shows only tool_use) |
| C-008 / X-005 / X-009 job | V1 command, precheck and installer; V3 health check | 100% | `automations create --help` verified: non-zero precheck skips the run |
| C-009 ledger | V1 reuse of `write_atomic`; V3 state set; separate sidecar lock | 100% | `ledger.locked` shares a fixed lock file name (ledger.py:443); INV-009 |
| C-010 location of detector | V1 (pure module in sweep, relay outside); V3 minimal | 100% | sweep stays read-only |
| C-011 / X-010 paid suite | V2 numbers, V3 reserve, V1 stops | 100% | 490 plus 110 spare, 22 USD admission, 25 hard cap |
| C-012 case design | V2 C3 typed text plus V3 C1b order | 100% | Typed text via `orca terminal send` stands in for a grey suggestion |
| C-013 delivery definition | V3 | 67% (V1 uses ledger time) | Visible output, not mailbox acceptance; owner-visible surface unverified |
| C-014 / M2 health | V3 card comment | 100% | `orca worktree set --comment` verified; passive only |
| X-007 selection channel | V1/V2 poll-only | 100% | AskUserQuestion is not an Orca message |
| X-008 settlement of Bash ask | V3 (reply only); alias on timeout | 100% | `ask --help`: timeout leaves the question pending |
| X-011 C4 limit | 10 (V2 expected 2) | 100% | |
| X-012 executable | `orca` (V3's `orca-ide` check noted) | 100% | repo and contract use `orca` |
| A-001 turn end clock | QUALIFY: tool_use or record timestamp | 100% | |
| A-002 human prompt | positive match, UNVERIFIED prefix list, C1b | 100% | |
| A-003 unbound sender allowed | UNRESOLVED | 0% | All three: UNVERIFIED; C0 |
| A-004 delivery surface | V3 definition | 100% | |
| A-005 | ACCEPT | 100% | evidence section 1 |
| A-006 | QUALIFY: syntax narrows, fixtures pin | 100% | |
| A-007 | ACCEPT with `--host local` | 100% | |
| A-008 | QUALIFY: lock, not trust | 100% | |
| A-009 | ACCEPT (the diff-analysis label was wrong; the help text confirms the pending state) | 100% | |

Points: C 14 + X 12 (X-001 to X-006, X-008 to X-010 merged into the C rows above where they coincide) + A 9 = 35 distinct points counted; 33 agree on the superior approach, 2 do not: A-003 (the send route and permission of an unbound automation agent) and the owner-visible surface in C-013 (no verified surface; passive card comment only).

## Convergence Assessment
- Points resolved: 33 of 35
- Alignment: 94.3%
- Threshold: 75%
- Status: CONVERGED by the debate metric. Per the protocol, HIGH UNADDRESSED invariants block a clean success: INV-002 and INV-003 remain, so the pipeline status is partial.
- Unresolved points: A-003, C-013 (owner-visible surface)
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential) plus Round 2.5 and 2.5b. Round 3 not run (depth standard).

### Variant 3 Advocate (haiku:backend)
Received after the 19:42Z re-request (agent aadv-v3-haiku-backend).

**Position**: Choose V3's durable occurrence identity, correlated answers and crash-aware receipts, with V1's precheck and idempotent installer. Mailbox acceptance is not visible delivery; worker activity is not an owner answer.

**Steelman of V1**: worker-independent identity for existing transcript events (record uuid plus marker position, or tool_use id); read-only detector separate from the writing relay; installer and precheck avoid a paid observer when nothing needs delivery.

**Steelman of V2**: best root cause (no question content in the transcript; unbound sessions fall to person-session states); bounded backward recovery with an explicit unknown result; the gateway-alias warning against a simple no-Opus string check.

**Key strengths claimed**:
1. C-001/X-001: one carried occurrence id across channels and retries; identical later questions get another id (avoids V2 text merging and V1 unjoined ids).
2. C-009/C-013: persist before ack, admit crash uncertainty; replay with the same logical id.
3. X-004/X-008: worker self-answer never settles; cancellation is not approval (WORKER-CONTRACT.md:61 needs a reply to the worker's own ask).
4. C-005/X-006: retain across scans and restarts; the 94-minute answer proves age and activity never settle.
5. C-011/C-012: visible delivery as acceptance, observer costs included, in-flight reserve, six passes, delayed-answer fixture.

**Weaknesses identified**:
1. X-004/X-006: V2 settles a marker on assistant activity or session end; V1 closes a selection on later assistant activity. Those are movement, not answers.
2. X-008: V1 treats any matching Bash tool_result as answered; `ask --help` (independently run): timeout leaves the question pending; WORKER-CONTRACT.md:60 requires resuming the same message id.
3. X-001: V1's failed join loses the shared id; V2's normalized hash merges repeated wording.
4. X-005: V2's claim about the precheck help is wrong (independently run).
5. X-002/X-003: V1 rounds 5 plus relay down to 5; V2 assumes coordinator turns of at most 5 minutes; neither establishes its bound.

**Concessions**: the UUID helper does not exist and workers must copy the id (worker-cooperation dependency); add V1's structural fallback for legacy markers. Withdraws "no precheck": combine V1's precheck with separately recorded scan health. Installer ownership, overlap exclusion, response correlation and owner-visible publication are unfinished (UNVERIFIED build obligations). Use an existing status surface for stale scans, not a new dashboard project.

**Shared assumptions**: A-001 QUALIFY (completed marker turns give the clock; pending tool calls use the tool_use time); A-002 REJECT (a non-tool_result user record alone does not prove an authorized reply); A-003 QUALIFY (unbound observer publication needs live proof); A-004 QUALIFY (needs a verified owner-facing surface); A-005 ACCEPT; A-006 REJECT (require standalone final-line syntax; reject quotes and code examples; test false positives); A-007 QUALIFY (locking dedupes only processes sharing the same store); A-008 REJECT (help proves no non-overlap guarantee; enforce a shared claim or lock); A-009 ACCEPT (the diff table's "contradicted" label is misleading: the help confirms it).

**Proposed winners**: X-001 hybrid V3/V1 (carried id plus structural legacy fallback and aliases); X-002 V3 (10 min push acceptance target); X-003 V3 (15 min busy-coordinator ceiling, needs independent publication); X-004 V3; X-005 V1; X-006 V3; X-007 hybrid (selection poll-only unless an adapter carries the canonical id); X-008 V3; X-009 V1; C-005 hybrid V3/V2; C-008 hybrid V1/V3; C-011 hybrid V3/V2.
