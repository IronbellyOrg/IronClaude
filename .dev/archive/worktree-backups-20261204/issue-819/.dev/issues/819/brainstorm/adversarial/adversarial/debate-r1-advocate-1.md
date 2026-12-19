# Debate round 1: advocate for Variant 1 (opus:architect)

## Position summary

Variant 1 is the best base for the W11 spec because it fits the code that exists: a reviewed-commit gate constant on the `GOVERNED_LEVELS_ALLOWED` pattern, one explicit nullable `retry_at` field through the existing `migrate` chain, a transition table in section 7.4 style, one pure `retry_due` rule function, and the only correct reading of today's id-path mismatch (the retry would never fire, not fire on every launch). It has real gaps that Variant 3 fills, chiefly the retry scope for issues no longer discovered (A-004), the per-cycle cap, and hostile reply shapes, so the merged spec should be Variant 1's structure with those Variant 3 rules added.

## Steelman

### Variant 2 (sonnet:refactorer)

Strongest version: W11 is a small feature that should cost a small diff. Every piece it needs already exists (`retry_argv`, `mark_unknown`, the stored `launch_cwd`, the kept prompt, the marker read), so the spec should add two record functions, one cycle step and one status branch, and avoid a schema bump that forces every watcher to upgrade at once. Its reuse of `last_reason` is defensible against the code: `mark_unknown` is the only writer of `"launch_unknown"` and it fires only from `pending` (VERIFIED `record.py:634-652`), so "spent means `last_reason` is not `launch_unknown`" cannot silently reopen while the entry stays `unknown`. It also contributes the cleanest negative test (`test_t14_table`: every other new state pair still raises `TransitionError`) and a sound principle in the detail guard: a reply the watcher could not parse is not the same as a lost reply. It names an explicit fallback ladder (reuse, then a `retry_spent` field) instead of over-committing.

What it gets right: next-cycle retry, marker first, save before the call, `abandoned` instead of `failed` with the `record.py:227` reasoning, path fix first as its own change, Q2 recommendation A.

### Variant 3 (haiku:qa)

Strongest version: this feature exists only to remove uncertainty, so every rule must fail closed, and the spec must not promise more than Orca has been shown to do. It is the only variant that notices that an `unknown` entry whose issue drops out of discovery is never examined again (it asks for a recovery pass over retained entries, which `cycle.py:854-858` shows is needed), the only one that caps the cycle after one replay, the only one that treats a zero-exit error envelope and a returned recovery command as hostile, and the only one that refuses to treat marker absence as proof. Its legacy rule (older `unknown` entries are inspection-only) closes a hole a plain migration opens. Its test plan (crash-boundary matrix, reply-envelope matrix, a no-fresh-relaunch property) tests the guarantee rather than a list of examples. It also gates FU-1 on a separately approved disposable issue with an observed session count.

What it gets right: almost every safety edge. Its weaker parts are structural, not safety: no transition table, no named fields beyond proposals, no file line citations, and keeping a proven failure in `unknown`.

## Strengths claimed

1. **The gate follows a pattern that already exists in the same module.** V1 3.4: "`AUTO_RETRY_ALLOWED = False`, a reviewed-commit gate like `GOVERNED_LEVELS_ALLOWED`". VERIFIED `launch.py:49-62`: that constant's docstring says "No config key or environment variable is the switch, because the config directory is not tamper-protected" and it is "Flipped only by a reviewed commit". W11 has the same threat (an untrusted config could turn on a replay), so the same mechanism is the right one. V2 has no switch; V3 says FU-1 and Q2 are release gates but names nothing in code to hold the gate closed after the code merges. FR-10 (gate closed means today's behaviour) makes the change safe to merge before FU-1 finishes.

2. **The record change is explicit and uses the existing migration seam.** V1 3.2: one nullable `retry_at`, `SCHEMA_VERSION` 3, one step in the `migrate` chain. VERIFIED `record.py:189` (`set(raw) != _ENTRY_KEYS` rejects any extra key) and `record.py:272-277` (the `MIGRATIONS` dict with the single `_migrate_1_to_2` step). Adding a key therefore requires exactly one migration function, which the code already supports. A time rather than a bool also records when the retry was spent, which `status` and the audit line need.

3. **Transitions are specified the way the design document already specifies them.** V1 3.2 gives T-14 and T-15 as table rows with From, Trigger, To, Fields and Function, "following section 7.4's style". V2 gives T-14 only in a sentence and V3 none. A reviewer can check each row against the existing T-1 to T-13 and each row maps to one test.

4. **One pure function holds the policy.** V1 3.4: `retry_due(entry, now) -> str | None` "returns None when due or the reason it is not. One function holds every time and state rule". This also feeds `status` (FR-8 "not possible (with why)") from the same source as the cycle, so status and behaviour cannot drift. The separate `retry_outcome_of` mapper keeps `outcome_of` (VERIFIED `launch.py:381-404`) unchanged for first launches.

5. **The only correct analysis of today's id-path mismatch.** V1 section 4: with the assumed paths wrong, `outcome_of` returns `no_operation_id` and `_unknown_id` reads the same `OPERATION_ID_PATHS` (VERIFIED `launch.py:352-373` and `launch.py:399-401`), so the stored id is null and the retry "would then never fire, rather than fire on every launch". The danger V1 names, a partial fix that finds the id but still misreads the success shape, is the real one. V2 ("a wrong path fix would make it fire on every launch") and V3 ("normal successful launches could all become unknown and trigger needless replays") describe only the partial-fix case, and V2's own wording about today's state is confused.

6. **Eligibility has time limits tied to existing constants.** V1 3.1: `RETRY_SETTLE` 10 minutes next to `BACKOFF`, and `RETRY_MAX_AGE` 24 hours matching `STALE_AGE_S` = 86400 (`cycle.py:46` as cited), "so an entry is either retried or shown as stale, never both silently". The age limit also bounds the legacy-entry exposure that V3 raises (see Concessions).

7. **The prompt is the kept prompt, never rebuilt.** V1 FR-3 and 3.4: "The prompt is not rebuilt from the current Project item"; a missing kept prompt gives `retry_no_prompt` and no retry. This matches the replay contract ("same command") and the existing status code, which reads the kept prompt (VERIFIED `cycle.py:1636`).

8. **`abandoned` for a proven failure is safe with today's examine path.** V1 3.3 sends a proven failure to `abandoned`. VERIFIED `cycle.py:1117-1128`: an `abandoned` entry with `pending_at` set still gets the marker read and otherwise `_Skip("already_dispatched")`, so it can never reach a fresh launch, and a late marker still records `claimed`. It also keeps the failure distinguishable from "still uncertain" in `status`.

9. **Operator text after a spent retry.** V1 3.4: once spent, `argv` is null and the text says to inspect in Orca, then `reset N --forfeit-guarantee` only after confirming no session runs. Today `status_report` prints a retry argv for every `unknown` entry with an id and a cwd, with no spent check (VERIFIED `cycle.py:1634-1651`); V1 fixes that and tells the person what to do instead.

## Weaknesses identified in others

1. **V2: no code switch.** With no gate, the only thing standing between a merged W11 and a live replay is that nobody merges before FU-1. The codebase already decided this is not enough for launch-affecting behaviour (`launch.py:49-62`).

2. **V2: the detail guard can exclude the main case.** V2 section 4 allows a retry only when `detail` is `timeout` or `op_unknown`. In `outcome_of` (VERIFIED `launch.py:388-395`) a lost-reply error that Orca reports with a non-zero exit becomes `exit_nonzero`, and the enrichment says the lost-reply error carries `error.data.operationId`. If FU-1 confirms that shape, the guard blocks exactly the reply W11 exists for. Also `op_unknown` is the text `agent_session_operation_unknown` (`launch.py:84`), which is Orca's refusal for an unknown id, a poor trigger for a replay.

3. **V2: implicit memory.** "Spent means `last_reason` is not `launch_unknown`" is correct today only because of the `pending`-only writer (steelman above), and `validate` checks `last_reason` as a string or null only (VERIFIED `record.py:240-242`). Any later change that writes `launch_unknown` elsewhere reopens the retry with no schema or test catching the change unless one is added. V2 itself lists this as a risk.

4. **V2: success sets `last_reason="launched"`, erasing the retry trace.** After a successful replay nothing in the entry says a retry happened, so `status` and an auditor cannot tell a replayed launch from a first one.

5. **V3: no transition table and no named functions.** "Reservation and result transitions" are prose only; the implementer must invent the edges and their tests. The design's own convention is a table (section 7.4).

6. **V3: keeping a proven failure in `unknown` hides it.** A definite failure and an unresolved reply look the same by state; only a sub-category tells them apart. `abandoned` with `pending_at` already behaves safely (`cycle.py:1117-1128`), so V3's reason for avoiding it ("another terminal state") does not apply: `abandoned` is an existing state, not a new one.

7. **V3: saved host and request identity is new surface with no proven need.** The store and cron live on one host (V1 U8). Storing host identity and a request hash widens the schema and the migration for a multi-host case the watcher does not support.

8. **V3: no time constants.** It drops the settle wait and defers the age rule to FU-1, so an implementer has no number to build and test against.

## Concessions

1. **A-004 is a real hole in V1.** V1 hooks the retry into the `launched`/`unknown` branch of `_examine` (`cycle.py:1117-1128`), and candidates come only from discovered issues (VERIFIED `cycle.py:854-858`). An `unknown` entry whose issue leaves discovery is never retried. V3's recovery pass is better on this point. Mitigation if the hook stays: `status` still prints the manual retry for such entries, which is today's behaviour, so nothing unsafe happens; but the goal ("leaves `unknown` without a person") is not met for them.

2. **V1 does not state a per-cycle cap.** `cycle.py:874-875` halts the cycle after a launch-step outcome when `c.launching` is set, so a `_retry` step that sets it would inherit "one per cycle", but V1 never says so. V3's explicit rule should be adopted.

3. **V1 misses hostile reply shapes.** V3's "zero-exit error is not success", "never run a recovery command returned as text" and "valid id in wrong envelope" rows are missing from V1's table.

4. **Legacy entries.** V1's migration adds `retry_at: null` to every entry, so an `unknown` entry written before the upgrade becomes eligible. `RETRY_MAX_AGE` bounds this to entries under 24 hours and the gate stays False until FU-1, but V3's "legacy entries are inspection-only" is the cleaner rule.

5. **Marker read failure.** V1 does not say what an unreadable marker read does to the retry. V3's "defers without spending" is right.

6. **Test plan.** V3's crash-boundary matrix and no-fresh-relaunch property are stronger than V1's example list.

7. **Docs list.** V1 omits FR-015 and C20 from its doc changes although its own Q2 depends on them; V2 and V3 list them.

8. **Schema bump cost.** An older watcher cannot read schema 3 (V1 section 8 says so). V2's no-bump option is cheaper to roll out.

## Shared assumptions

- **A-002 (marker absent after a wait means no session runs): QUALIFY.** The marker read is a cheap shortcut, not a safety proof: a session can start and fail before posting, or post late. V1's settle wait only makes the shortcut more often right. The safety proof must remain Orca's replay contract (U1), which is why V1 keeps the gate False until FU-1. The spec should say this in words, as V3 FR-2 does ("Marker absence is not proof that no session exists").

- **A-003 (a lost reply, including the watcher's own 120-second kill, leaves an operation id): QUALIFY.** Nothing unsafe follows if it is false: V1 FR-1 and U3 already exclude an entry whose stored `operation_id` is null, and `_unknown_id` only returns an id parsed from a complete JSON object (VERIFIED `launch.py:361-373`), so a killed process with no printed id yields null and no retry. The cost is coverage, not safety: the timeout case may never be retryable. FU-1 must include one run where the watcher itself kills the call, and the spec should list it as a separate unverified assumption.

- **A-004 (an `unknown` entry is examined every cycle until it leaves `unknown`): REJECT.** Candidates are built only from discovered issues (VERIFIED `cycle.py:854-858`), so the assumption is false. The merged spec should either add V3's bounded recovery pass over retained `unknown` entries (with the full approval and origin recheck) or state plainly that an undiscovered entry is not retried and stays with the manual path.

## Per-point positions

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | V1 | 60 | Numbered sections and subsections make citations ("3.3", "FR-7") unambiguous in review comments. |
| S-002 | V1 | 65 | V1 3.4 cites line ranges per file (`cycle.py:1117-1128`, `1271-1318`, `1634-1651`); V3 gives paths only. |
| S-003 | V1 | 80 | Only V1 gives T-14/T-15 as rows with From, Trigger, To, Fields, Function, matching design 7.4. |
| S-004 | V1 | 60 | V1's 8 rows include U8 (single host) and U7 (Q2 form); V3's list has better wording on fallbacks but fewer items. |
| S-005 | none | 55 | Placement of Q2 has no effect on content; all three ask the same question with answer lines. |
| C-001 | V1 | 70 | `record.py:189` exact key set forces a schema step either way for a new field; V1's one nullable time is the smallest explicit form; V3 adds host and request identity with no proven need. |
| C-002 | V1 (= V2) | 60 | `abandoned` with `pending_at` already gets the marker read and skip (`cycle.py:1117-1128`), so it is safe and keeps definite failure distinct from uncertainty. |
| C-003 | V1 | 80 | `launch.py:49-62`: reviewed-commit constant is the codebase's chosen gate because config is not tamper-protected. |
| C-004 | hybrid (V1 base + V3 deferral rules) | 70 | V1 has the fullest list with numbers; V3 adds "unreadable marker or approval defers without spending"; V2's detail guard may exclude `exit_nonzero` lost replies (`launch.py:394-395`). |
| C-005 | V3 | 70 | `cycle.py:854-858`: candidates come only from discovered issues, so V1's examine hook misses retained entries. |
| C-006 | V3 | 75 | Only V3 states one replay per cycle and no other dispatch after it; V1 relies implicitly on `cycle.py:874-875`. |
| C-007 | V3 | 60 | V1 and V3 both require the same id; V3 also requires a consistent success envelope and says only a marker gives `claimed`. |
| C-008 | V3 | 75 | Only V3 covers zero-exit error envelopes and returned recovery text; V1 covers id mismatch only, V2 nothing. |
| C-009 | hybrid | 55 | V1 adds operator text for a spent retry (inspect, then `reset --forfeit-guarantee`); V3 adds the useful "deferred" state. |
| C-010 | V3 | 60 | Legacy inspection-only is a sound fail-closed rule; the host-identity half is weaker given the single-host store (V1 U8). |
| C-011 | V1 | 55 | "Decide after FU-1 tries both" is the option a careful owner would pick; V2's "close W11 as not done" is also clear. |
| C-012 | V3 | 70 | Crash-boundary matrix and a no-fresh-relaunch property test the invariant, not single examples. |
| C-013 | V3 | 60 | V3 includes FR-015, Q2 and runbook section 10; V1 omits FR-015 and C20 though its Q2 rests on them. |
| C-014 | V1 | 85 | `_unknown_id` reads the same `OPERATION_ID_PATHS` (`launch.py:352-373`), so today the id is null and the retry never fires. |
| X-001 | V1 | 85 | Same evidence as C-014; `outcome_of` returns `no_operation_id` at `launch.py:399-401` and `_unknown` stores the null id. |
| X-002 | V1 (= V2) | 60 | `abandoned` is an existing state already guarded by the examine branch; `failed` is rejected with `launches` 1 (`record.py:227-228`). |
| X-003 | V1 | 80 | `validate` checks `last_reason` only as str or null (`record.py:240-242`), so a meaning carried there is held by convention, not by the store. |
| X-004 | V3 | 65 | `cycle.py:854-858`; a bounded recovery pass with a fresh approval recheck reaches entries V1 and V2 never see. |
| A-002 | V3 | 70 | V3 FR-2 alone says marker absence is not proof; safety must rest on Orca's replay (U1), not on the marker. |
| A-003 | none | 60 | All three exclude a null id, and `_unknown_id` only parses complete JSON (`launch.py:361-373`), so the failure mode is lost coverage, not danger. |
| A-004 | V3 | 75 | `cycle.py:854-858`: undiscovered issues are never examined; only V3's recovery pass handles them. |
