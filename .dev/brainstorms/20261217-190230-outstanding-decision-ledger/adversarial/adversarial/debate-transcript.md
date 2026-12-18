# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 3 (Round 1 statements, Round 2 rebuttals, Round 2.5 invariant probe, Round 3 final positions forced by the invariant gate)
- Convergence achieved: 97.4% (76 of 78 diff points; S-010 and X-014 unresolved by vote, settled in Round 3)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (Variant A, B, C; blind mode)
- Agreement rule: a point is agreed when at least 2 of 3 advocates name the same non-TIE winner (rounds/convergence-round-1.md, convergence-round-2.md)
- Taxonomy coverage (AD-5): L1 8 points, L2 26 points, L3 44 points; all levels covered after Round 1
- Invariant gate (AD-1): 7 HIGH UNADDRESSED after Round 2.5; all 7 closed with a concrete rule in Round 3 (see invariant-probe.md); gate released
- Process notes: advocate C's Round 2 session stalled before its stance table; a second session was started to complete the two missing sections and both wrote to the same file; the final file was checked: 78 unique rows, no duplicate sections, no TODO

## Round 1: Advocate Statements

### Variant A Advocate

## Round 1: Advocate for Variant A (architect persona)

### Position summary (1-3 sentences)
Variant A gives the best skeleton for the merge: a minimal flat record (6-key envelope), a closed set of status-changing events plus an open set of annotations, closing rules enforced in the fold and not only at write time, one shared view function, and engine-driven replication with no new store. A is wrong or weak on four concrete points (the change-only carrier, new asks not counting as a change, truncating owner words, and the `ledger` key in `asks.json`), and the merge should take B's or C's answer there.

### Steelman of Variant B
B is the only variant that traces today's flow from detection to close with `file:line` evidence (RC-1 to RC-10) and builds each decision on a verified fact. Its strongest point is X-008: `coord_watch` is not a proven carrier. I checked it. `docs/developer-guide/sweep-engine.md:9` says "the watcher has not seeded yet ... so it has sent no wake", and `coord_watch/observation.py:80-83` keeps terminal asks out of the decision set on purpose ("not through a terminal ask"). A change-only view that needs that watcher therefore needs an unproven send and a change to the watcher's decision set. B instead runs one command at the moments the coordinator already runs `asks net-status`, which adds no wake and no module, and fits the 45 s asks budget (`asks/module.py:225`, verified: "100 (sweep) + 45 + 60 (coord_watch) + 30 overhead = 235 s of the 240 s tick"). B is also right that the chat closer should read the owner's words from the transcript record itself, never from a CLI argument, so the stored answer cannot be the agent's paraphrase. B's deterministic, readable `event_id` (`asked:<ask_id>`) makes idempotency a string compare, and B is the only variant to flag that a zero-text reply may not be allowed by Claude Code (R6) and to plan a live check for it. Its "Falsified by" clause per decision is the best review aid in any variant.

### Steelman of Variant C
C takes the threat model most seriously, and on the key question it is right. `_is_human_reply` (`sweep/asks.py:76-85`, verified) rejects only `isMeta`, tool results, six injected prefixes and five nudges; text an agent types into a worker terminal would pass unless the host marks it. So "an ordinary user-role JSON record is insufficient" (C) is a true statement about the current code, and A and B both rely on an unproven deny-list. C also refuses to truncate verbatim owner words, which the issue's whole point (keep the owner's exact answer) requires. Its time-to-answer rule (null plus a reason, never from scan time, never clamped on clock skew) is the only correct one for a scoring table. Its completeness rule ("a previously imported source that disappears is missing evidence, not empty success") and its dashboard answer contract (idempotent `response_id`, distinct refusal results, client keeps input when the source is unavailable) are the most production-ready parts of any variant. C's privacy stance (0600 files, symlinks rejected) is also correct for a file that holds an owner's private answers.

### Strengths claimed (numbered, evidence)
1. **Extension scaffolding that keeps the fold stable.** A section 3.2 splits events into a closed status-changing set (`asked`, `answered`, `withdrawn`, version bump to change) and an open annotation set (`flagged`, `decided`, unknown names kept and ignored). Section 3.5 states when `v` bumps and when it does not, and section 14 names one registry `EVENTS` with a `closes` flag. NFR-005 makes it testable: "Adding a new annotation event needs edits in one registry dict and one test file only, with no fold change". Three consumers (coordinator, dashboard, Decide) will add fields over several releases; B has no such rule beyond "readers ignore unknown event names" and C stops all writes on an unknown major version.
2. **Authority enforced in the fold, not only at the writer (U-001).** A D5: "an `answered` or `withdrawn` event that breaks the table is ignored for status and shown as `flagged` `invalid_close`", with invariant I6. This is defence in depth for REQ-989004: the dashboard writer (issue 727) and the Decide writer (issue 917) will be written later by other people, and a forgotten check in either still cannot close an entry. B enforces only at the writer (plus a static grep); C has one trusted writer but no read-side check.
3. **Minimal syntax that fits the owner's words.** The seed asks for "Minimal frontmatter and syntax". A's envelope is six flat keys (`v, seq, ev, id, at, by`) with no nesting; C's needs about eight common keys plus nested `evidence` and `data`, a SHA-256 `event_id` and a UUID `worktree_id` (X-013).
4. **No-conflict file layout.** A D3 gives each worktree its own file name (`.dev/decisions/<worktree-name>.jsonl`), so two branches never touch the same path; C uses the same basename `.dev/decisions.jsonl` in every worktree, which conflicts the moment two branches commit it.
5. **Engine-driven replication with bounded loss.** A's mirror is written by the asks module each tick, so a worktree removed without closeout loses at most one tick (300 s) of events, and the mirror-is-a-byte-prefix rule (U-006, R6) means a damaged or edited source never overwrites good history. C's import is done by the coordinator session "on every check", which is a prompt-driven step, not a scheduled one.
6. **Reader never returns empty on damage.** A section 4 "Reading": the reader returns `(events, problems)`, "never returns an empty ledger because of a problem", and the view's first line names the damage. This directly fixes the weakness the seed calls out in `read_store` (`asks/store.py:48-60`, verified: it returns `{"version": ..., "asks": {}}` on any parse error). B stops the reader at the first bad interior line (exit 3), so one bad byte hides every outstanding decision; C blocks the whole source.
7. **Matching window that mirrors today's settle rule.** A section 6 defines the candidate set as asks after the previous human record and before H, "exactly the set the current settle rule (`sweep/asks.py:118-121`) would drop at once" (verified: line 120 drops any marker ask followed by any human reply). That makes the change a narrow, testable replacement of existing behaviour.
8. **Decide hidden by default to protect the measurement (U-004) and no stored score (U-005).** A section 9: hiding recommendations while an ask is open stops the deployment-week human time from being biased; agreement is computed by the scorer, never stored, which matches the owner's frozen-scorer rule.
9. **Settles REQ-989006 before code.** FR-017 writes the closing table and matching rules into `WORKER-CONTRACT.md` under S14 before any code lands, which is exactly what the seed's last constraint asks.
10. **Open items scoped to what they block.** O-1 "blocks M2 for `session` closures, not the rest", with a concrete research step (diff the keys of one typed and one `orca terminal send` record). This keeps the rest of the design shippable while the human-origin question is answered.

### Weaknesses identified in B and C (numbered, evidence)
1. **B: the empty-list notice contradicts the seed and itself (X-001).** B section 6 prints "`No outstanding decisions.` once, when the list became empty", while B 3.7 rejects "a fixed 'nothing changed' line (that is the empty-decision notice the owner wants gone)". The seed success criterion says "without ... an empty-decision notice".
2. **B: the prefix fix overclaims (X-019).** B section 5 says `[COORD-TYPED]` "removes RC-8 whatever Claude Code records for typed text", but B's own R2 rates "the coordinator types text without `[COORD-TYPED]`, and that text closes a marker ask" as medium probability, high impact. A prompt rule cannot remove a code gap.
3. **B: one damaged interior line hides every decision.** B section 11: "Unreadable line before the last: the reader stops, `outstanding` exits 3". The owner then sees no list at all until someone repairs the file.
4. **B: roll-up as the only truth needs the tick to write into the Coordinator checkout from wherever cron runs**, and B itself marks the cron `--root` UNVERIFIED (R1). B also contradicts itself on global state (X-018): it rejects `asks.json` because it "lives outside any repo", then stores its last-shown state in `$XDG_STATE_HOME`.
5. **B: `asked_at` falls back to `asks.json` `first_seen`**, which is discovery time, so the human time to answer can be wrong without any marker (C's null-with-reason is correct).
6. **B: sub-bullet count error (X-014).** 3.7 says "one sixth sub-bullet"; section 7 says "A fifth sub-bullet". `pragmatic.md:41` (verified) says "the four sub-bullets below", so fifth is right and 3.7 is wrong.
7. **C: automatic worker-session closure is blocked on a capability that may never exist.** C's Acceptance F requires "an actual host input-origin capture" before enabling it. No such receipt exists in Claude Code or Orca today as far as any variant checked. The result: the main channel the issue names ("an owner answer typed ... in a worker session") would never close automatically. A's route (close when the predicate passes, else write `unverified_source` and let the owner decide, O-1) keeps the feature useful while staying honest.
8. **C: "direct reply context" is undefined in transcript terms (X-007).** Claude Code user records have no reply-to field; C requires it even when exactly one ask is open, so in practice every free-text answer would be flagged.
9. **C: Dispatch identity contradicts the detector (X-020).** Acceptance A wants a Dispatch copy "sharing the marker's identity", but `sweep/asks.py` builds distinct `rec:` and `tu:` ids (per diff analysis, lines 140, 198, 317).
10. **C: torn tail refuses all appends (X-003).** "Do not append a newline to a fragment ... refuse append" means one crash mid-write stops recording every later owner answer for that worktree until an operator repair. A and B keep the bytes and write `\n` first, so the fragment becomes one counted bad line and recording continues.
11. **C: weight against the "minimal syntax" constraint** (X-013) and an import performed by the coordinator session on each check (prompt-driven, not scheduled), plus "never ... commit" which conflicts with the owner's request that the roll-up be saved in the `Coordinator` branch.
12. **C: no CLI names.** Contract operations only (`observe_question`, `submit_answer`, ...), so the plan must invent the surface later; A and B name it.

### Concessions (A's real weaknesses)
1. **The change-only carrier is the wrong choice today (X-008, C-017).** A D6 puts the view inside `coord_watch`. Verified: the watcher has never seeded or sent a wake (`sweep-engine.md:9`) and excludes terminal asks from its decision set (`observation.py:80-83`). B's command at the existing `net-status` moments is the safer v1 carrier. A's pending-slot idea (advance the baseline only after an accepted send) should be kept and moved onto B's command.
2. **New asks must count as a change (X-012).** A excludes new asks because `[ASK-RELAY]` already announced them. The seed's criterion is "only when the list changed", and a new ask changes the list. The double-notice worry is real, but the fix is to let the relay count as the presentation, not to leave new asks out of the fingerprint.
3. **Truncating owner words is wrong (X-004).** A cuts `words` and `q` over 32 KiB. The ledger exists to keep the owner's exact words; refuse and flag (B, C) instead.
4. **The `ledger` key in `asks.json` creates a circular discovery path (X-021).** A R3 says the keys can be rebuilt from `asked` lines, but those lines are found only through the keys. Drop the key; discover sources from registered worktrees or sweep rows (C's approach), which also keeps `asks.json` unchanged.
5. **Tracked but never staged is incoherent (X-016).** A section 4 says the JSONL files "are tracked" while D3 says feature branches do not stage them. The merge should say: only the `Coordinator` copy is committed, and worktree files are gitignored or left untracked by rule (B's O-3 leaves this to the owner).
6. **The fingerprint has no consumer (X-017).** A section 7 defines a sha256 fingerprint and then feeds `coord_watch` per-row changes. With B's command as carrier, the fingerprint becomes the real state and this is resolved.
7. **The chat closer takes `--words` from the agent (C-012).** A checks it is a verbatim substring of the cited record, which is safe but weaker than B's "read the text from the record, never from an argument". Take B's form; keep A's record uuid requirement.
8. **The exemption includes a direct request from the person (X-002).** That widens the style rule beyond automated checks. B and C are right to keep person-started turns on ordinary formatting.
9. **No path safety or file modes (C-036).** A states neither `O_NOFOLLOW` nor 0600; B and C do, and the tick writes into other worktrees, so this is a real gap.
10. **Relay refused in v1 (X-009).** WC-3 clause (c) "has no release gate" (`WORKER-CONTRACT.md:63`, verified). Refusing it is stricter than the contract. A's workaround (coordinator records as `chat`) covers the coordinator's own chat but not a relay recorded by another agent.

### Shared assumptions
- A-001 QUALIFY - flock plus one `write` is safe on a local disk for lines of any length only because the lock serialises writers; the merge must state local-disk-only (C), handle short writes and fsync (A, C), and bound lock wait with a retryable error.
- A-002 QUALIFY - the id is stable for one record and marker index, but transcript compaction is UNVERIFIED; the merge must treat a changed payload under one id as a flagged conflict (A `payload_conflict`, C conflict) and test the id across a re-read of a compacted tail.
- A-003 REJECT - a wrongly matched closure needs a path: an owner-confirmed correction event or C's "new ask that references the prior one"; first-wins with no correction leaves a wrong record with no fix but a file edit, which A's own I4 forbids.
- A-004 QUALIFY - the coordinator is a model session; keep display prompt-driven only for v1, but put the change test in code (`--if-changed` exit codes, B U-017) so a session that runs the command cannot print an unchanged list.
- A-005 QUALIFY - unverified for Claude Code; adopt B's live check before release and B's fallback (owner picks one fixed word) if a zero-text reply is refused.
- A-006 REJECT - the record times are not guaranteed (Dispatch asks, missing times, skew); the merge must return null plus a reason (C), never fall back to discovery time.
- A-007 QUALIFY - one tick (300 s) of lag is acceptable only if stated and bounded; the coordinator's chat closer and an on-request view should not wait on the tick, and the spec must say an answered item can be listed for at most one tick.

### Point stance table
| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 60 | Commit pin `checked_at` makes every citation reproducible; otherwise headers equivalent. |
| S-002 | A | 60 | Only skeleton with both a Storage section and a Test plan; B lacks storage section. |
| S-003 | B | 70 | "Falsified by" gives each decision a concrete overturning test. |
| S-004 | B | 80 | RC-1..RC-10 trace with file:line; neither A nor C has one. |
| S-005 | A | 55 | A's section has labelled sub-rules; C's is fuller but flat paragraphs; B has none. |
| S-006 | A | 60 | Table with "Ties to" column maps every requirement to a REQ id at a glance. |
| S-007 | TIE | 55 | A and B number risks; C unnumbered but honest about estimates. |
| S-008 | A | 60 | Invariants I1-I6 each stated as a test assertion plus edge-case table. |
| S-009 | A | 55 | Named files plus runnable acceptance commands; B's three-layer proof also strong. |
| S-010 | TIE | 60 | A and B give full one-line examples; C omits envelope. |
| S-011 | A | 60 | Each open item names exactly what it blocks. |
| S-012 | B | 70 | file:line on nearly every claim, inline UNVERIFIED markers. |
| C-001 | C | 55 | Worktree truth without A's circular `ledger` key; B's roll-up truth depends on unverified cron root. |
| C-002 | A | 65 | Closed status set plus open annotation set keeps fold stable as consumers grow. |
| C-003 | B | 55 | Flat envelope with readable event_id; A lacks event key, C too heavy. |
| C-004 | B | 65 | Deterministic readable string id; C's SHA opaque, A rescans under lock. |
| C-005 | A | 60 | Per-name files never collide across branches; C's shared basename conflicts. |
| C-006 | A | 60 | Engine tick mirror bounds loss to one tick; C relies on coordinator session. |
| C-007 | B | 55 | Coordinator commits, ledger code never stages; owner asked for Coordinator-branch record. |
| C-008 | A | 60 | Window since previous human record mirrors `sweep/asks.py:120` settle rule exactly. |
| C-009 | B | 55 | Short `q-` code is quotable by a person; full ask ids are impractical. |
| C-010 | B | 60 | Each named code closes its own ask; simplest correct rule. |
| C-011 | TIE | 55 | A and B both flag and close nothing; B keeps answer as evidence. |
| C-012 | B | 65 | Words read from the record, never an argument; no agent paraphrase possible. |
| C-013 | A | 60 | Closes when predicate passes, else `unverified_source` flag; C blocks the main channel. |
| C-014 | TIE | 65 | A and B agree tool_result never closes; C contradicts detector ids. |
| C-015 | TIE | 55 | All require owner words; differences minor. |
| C-016 | A | 55 | First wins plus explicit owner flag-resolution procedure with `match: confirmed`. |
| C-017 | B | 65 | Watcher unseeded (`sweep-engine.md:9`), excludes terminal asks (`observation.py:80-83`). |
| C-018 | C | 60 | New asks change the list per seed; C's fingerprint excludes age and scan time. |
| C-019 | A | 55 | Advance baseline only after accepted send; C's receipts heavier, B stores on print. |
| C-020 | TIE | 70 | A and C print nothing; B's one-time notice violates seed. |
| C-021 | B | 60 | Smallest edit: one sub-bullet, extend existing test; A renames six qualifiers. |
| C-022 | B | 65 | Turn started by automation only; person-started turns stay ordinary. |
| C-023 | B | 55 | Extending `superclaude asks` avoids a second command group for one feature. |
| C-024 | A | 55 | One in-process function with versioned schema; C's completeness fields worth adding. |
| C-025 | C | 60 | Idempotent response_id and distinct refusal results; client keeps input. |
| C-026 | B | 55 | Provisional nullable fields fit unlanded 917; C over-specifies an unread format. |
| C-027 | A | 60 | Hiding recommendations protects deployment-week human time measurement. |
| C-028 | C | 60 | Separate `classified` event with taxonomy_version; 1298 scope unclear. |
| C-029 | C | 65 | Null plus reason, never scan time, no clamping on skew. |
| C-030 | C | 60 | Refuse, never truncate owner words; warn at 75 percent. |
| C-031 | TIE | 60 | A and B keep bytes and continue; C halts all recording after one crash. |
| C-032 | A | 60 | Reader never empty, keeps reading, names damage; B and C hide everything. |
| C-033 | C | 55 | Explicit evidence-preserving repair procedure; A's doctor is close second. |
| C-034 | B | 60 | Rename damaged file, label possible duplicates; fixes RC-4 without blocking relay. |
| C-035 | C | 60 | fsync plus dir sync, short writes handled, never two locks held. |
| C-036 | C | 60 | Registered identity, symlinks rejected, 0600/0700; A states none. |
| C-037 | A | 55 | Writing closing rules into S14 before code is what REQ-989006 asks. |
| C-038 | A | 55 | Concrete concurrency and latency numbers tied to tick budget; C's are heavier. |
| X-001 | A | 80 | Seed forbids empty-decision notice; A prints nothing, B prints one. |
| X-002 | B | 60 | Exemption limited to automated turns; A's direct-request inclusion widens style rule. |
| X-003 | A | 55 | Leading newline keeps recording alive; fragment kept as one counted bad line. |
| X-004 | C | 70 | Verbatim owner words are the point; truncation loses them (B also refuses). |
| X-005 | C | 55 | Worktree truth plus replayable roll-up, without A's asks.json key. |
| X-006 | C | 65 | `_is_human_reply` checks only isMeta, prefixes, nudges (`sweep/asks.py:76-85`). |
| X-007 | A | 55 | Window rule is the available reply context; C's "reply context" undefined in transcripts. |
| X-008 | B | 70 | Watcher has never seeded or sent a wake (`sweep-engine.md:9`). |
| X-009 | C | 60 | WC-3 clause (c) has no release gate; C keeps relay limit checks. |
| X-010 | B | 55 | Owner asked for roll-up on Coordinator branch; privacy needs a stated check. |
| X-011 | C | 60 | Only C read 1298; A and B assume its scope. |
| X-012 | B | 65 | Seed: show list when it changed; a new ask changes it. |
| X-013 | A | 70 | Six flat keys meet "minimal frontmatter and syntax"; C nests evidence and data. |
| X-014 | TIE | 80 | Intra-B count error; A and C have no such defect. |
| X-015 | C | 55 | C states corrections are new asks; A's "fix with new event" lacks a mechanism. |
| X-016 | B | 60 | B stages nothing and leaves worktree commit to owner; A contradicts itself. |
| X-017 | B | 65 | B's fingerprint drives `--if-changed`; A's fingerprint has no consumer. |
| X-018 | A | 60 | B rejects global state for truth, then stores view state globally. |
| X-019 | C | 60 | C refuses to treat a prefix filter as proof of human origin. |
| X-020 | A | 70 | A keeps `rec:` and `tu:` ids distinct as the detector builds them. |
| X-021 | C | 60 | Discovery from registered worktrees avoids A's circular key lookup. |
| A-001 | C | 60 | States local-disk-only, short writes, fsync, retryable lock timeout. |
| A-002 | C | 55 | Changed hash under one id is a conflict; new question needs new id. |
| A-003 | C | 55 | Only variant naming a correction path: new ask referencing the prior one. |
| A-004 | TIE | 50 | All rely on the model printing output; B's exit codes help most. |
| A-005 | B | 70 | Only B flags zero-text reply as UNVERIFIED and plans a live check. |
| A-006 | C | 65 | Null plus reason when a time is missing or negative. |
| A-007 | TIE | 55 | No variant bounds or states the one-tick lag. |

### Unique contributions worth keeping
- U-001 - fold-enforced authority table (`invalid_close`): a later writer that skips a check still cannot close an entry.
- U-002 - closed status-event set, open annotation set, one `EVENTS` registry with `closes`, explicit version-bump rule.
- U-003 - closer must cite the owner's record uuid; combine with B's rule that the text is read from that record.
- U-004 - Decide results hidden while an ask is open, so human time is not biased (owner decides, O-3).
- U-005 - agreement computed by the scorer, never stored in the ledger (frozen-scorer rule).
- U-006 - mirror kept when it is not a byte prefix of its source (`mirror_diverged`).
- U-007 - `doctor --audit` listing every session closure with its record text for owner spot checks.
- U-008 - flag resolution by owner naming the question in chat, `match: confirmed`.
- U-009 - text view cap of 20 rows plus "and N more", same as `BOOTSTRAP_LINES`.
- U-011 - root-cause trace RC-1..RC-10 as the plan's background section.
- U-012 - replace the S14 15-minute re-report rule with a change-only rule, with the owner's go.
- U-013 - tick-budget argument for writing inside the asks module (235 of 240 s used, `asks/module.py:225`).
- U-014 - "Falsified by" clause per decision.
- U-016 - rename a damaged `asks.json` instead of overwriting it; label later rows `duplicate_possible`.
- U-017 - `--if-changed` exit codes 0 changed, 1 unchanged, 3 damaged; never store a fingerprint on damage.
- U-018 - three-layer proof that automated events never close (static grep, property test, fold test).
- U-019 - input-origin receipt as the target gate, but with A's fallback: close if proven, else `unverified_source` flag for the owner.
- U-021 - a previously imported source that disappears is missing evidence, not empty success.
- U-023 - a reply that asks for context is never an answer event.
- U-024 - negative response time returns null plus a warning, never clamped.
- U-025 - dashboard answer contract with idempotent `response_id` and distinct refusal results.
- U-026 - failed and timed-out Decide attempts recorded; missing numbers are null, not zero.
- U-027 - separate `classified` event with `taxonomy_version`.

### Variant B Advocate

## Round 1: Advocate for Variant B (analyzer persona)

### Position summary
Variant B is the only variant that starts from a traced root cause (RC-1 to RC-10), and that trace is what should set the merged design's skeleton: one roll-up in the Coordinator checkout as the truth that survives worktree retirement, the writer inside the existing `asks` tick (no budget for a new module), a change-only view that does not depend on `coord_watch` (which has never sent a wake), a short quotable code `q-<6 hex>`, and removal of the written 15-minute re-report rule. B is wrong or weak on the empty-list notice, on the claim that a prefix alone makes typed text detectable, on durability (no fsync, no recovery procedure) and on one global view-state file. The merge should take B's skeleton and import A's and C's safety mechanics.

Code re-checked for this round (read in this worktree): `src/superclaude/cli/sweep/asks.py:35-44,76-85,115-121`; `src/superclaude/cli/asks/store.py:48-60`; `src/superclaude/cli/asks/module.py:224-225`; `src/superclaude/cli/coord_watch/observation.py:80-83`; `docs/developer-guide/sweep-engine.md:7,9,52-55`; `src/superclaude/core/WORKER-CONTRACT.md:60-63,155-157,165`; `src/superclaude/output-styles/pragmatic.md:41-45`; a grep for the sweep qualifier in `pragmatic.md` (hits at lines 123,128,130,139,150,167); issue 1298 title read with `gh issue view 1298 --repo IronbellyOrg/IronClaude`.

### Steelman of Variant A
Strongest form: Variant A is the best-engineered extension surface. It separates a closed set of status-changing events (`asked`, `answered`, `withdrawn`) from an open set of annotations (`flagged`, `decided`) in one registry with a `closes` flag, so a new consumer (dashboard, Decide) can add events without touching status logic, and the fold itself, not only the writer, enforces the closing-authority table: an `answered` line whose channel/recorder pair is not a table row is ignored and shown as `invalid_close` (A sections 3.4, 5.2). That is defence in depth against a future writer that forgets a check, which is exactly REQ-989004. A is also honest about the injection question: it does not claim it solved, it names a concrete research step (capture one typed and one `orca terminal send` prompt and diff the record keys, open item O-1) and a fallback (`unverified_source` flag, owner decides). Its candidate window C(H) ("every ask after the previous human record and before H", section 6) is defined as exactly the set today's settle rule drops at `sweep/asks.py:118-121`, so the change is provably no broader than current behaviour. It is the only variant that noticed the six `Except for the sweep chat-summary exception above,` qualifiers in `pragmatic.md` (I confirmed six hits at lines 123, 128, 130, 139, 150, 167) that would make a second exception contradict the rest of the style file. It hides Decide recommendations from the owner while the ask is open so the deployment-week human-time measurement is not biased (section 9), and it refuses to store scores in the ledger because eval scorers must be frozen. Unique per-worktree names prevent merge conflicts if files are ever committed on feature branches.

What it gets right that B lacks: fold-enforced authority, a closed/open event registry, a recovery tool (`decisions doctor`), fsync on append, the style cross-reference rename, the Decide-hiding bias argument, and a disciplined treatment of the origin question as open research.

### Steelman of Variant C
Strongest form: Variant C is the only variant that treats the trust boundary as the central risk and refuses to paper over it. Its claim that "an ordinary user-role JSON record is insufficient: an automated terminal injection can look identical" is the correct default on the code evidence: `_is_human_reply` (`sweep/asks.py:76-85`) rejects only `isMeta`, tool results, six fixed prefixes (`:35-42`) and five nudges (`:44`); nothing in it can tell a person's keystrokes from `orca terminal send --text`. C makes origin proof a release gate (acceptance F) with an adversarial unprefixed-injection fixture rather than an assumption. C also has the most rigorous storage contract: fsync plus directory sync, short-write handling, never two locks at once, byte caps with refusal not truncation, a 75 percent warning, and completeness semantics in which a previously imported source that disappears is "missing evidence, not empty success". Its presentation model separates a visible-presentation receipt from a mailbox receipt, so a lost send cannot advance the "last shown" state. It handles time honestly (null plus reason, never clamped, never derived from scan time) and records failed and timed-out Decide attempts with missing numbers as null, which a scoring table needs. C actually read issue 1298 and found it is about plain-language documents, not category or complexity; I confirmed the title ("Every document or summary written for a human user gets a plain-language section that assumes no prior context"), so A and B both repeated a false premise from the seed. C's privacy point (owner answers are private; never auto-commit) is the right caution if the fork is public.

What it gets right that B lacks: trust-boundary realism, durability rules, completeness semantics, time and Decide-attempt rigour, the 1298 correction, the dashboard answer contract (idempotent `response_id`, distinct refusal results), and "a reply that asks for context is never an answer".

### Strengths claimed
1. **Root-cause trace (B section 2, RC-1..RC-10).** Each broken link is tied to a line I re-read: the settle loop throws the answer away at the moment it is seen (`sweep/asks.py:118-121`: `if any(_is_human_reply(r) for r in records[last + 1 :]): continue`), so the answer evidence must be returned by a new function, not inferred later; one human reply settles every earlier marker ask (same line, RC-9); `read_store` returns an empty ledger on any bad file (`store.py:48-60`, RC-4); and repetition is a written rule, "A pending ask is re-reported every 15 minutes" (`WORKER-CONTRACT.md:157`, RC-5). Neither A nor C found RC-5, yet it directly contradicts the seed's change-only criterion (REQ-989005): building a change-only view while the contract still orders a 15-minute re-report leaves the owner's complaint in place.
2. **Truth that survives retirement (B 3.1).** Worktrees are retired after merge. A truth that lives only in a worktree depends on a mirror or import having run before retirement; B makes the Coordinator roll-up the truth and writes it first, so a crash between the two appends loses only the projection, which the next tick repairs (B 3.3). A needs a closeout refresh and a rebuild-from-git story; C needs the coordinator to run imports and a completeness-unknown state precisely because its truth can vanish.
3. **Writer placement fits the measured budget (B section 2, U-013).** `asks/module.py:225`: "100 (sweep) + 45 + 60 (coord_watch) + 30 overhead = 235 s of the 240 s tick"; `sweep-engine.md:55` states the same validator rule. A new module cannot fit, so the writer belongs in the asks module. All three end up there, but only B shows why it is forced.
4. **Change-only view not built on an unproven carrier (B 3.6).** `sweep-engine.md:7` and `:9` say the watcher "has not seeded and has sent no wake" on this host, and `coord_watch/observation.py:80-83` deliberately excludes terminal asks from its decision set ("not through a terminal ask"). A and C put the owner's most visible behaviour on a path that has never fired and require changing that exclusion. B reuses moments the coordinator already acts at: "Every coordinator start, wake and wait timeout runs `superclaude asks net-status`" (`WORKER-CONTRACT.md:165`). No second wake is added, which respects the seed constraint.
5. **A pointer the owner can actually type (B 3.4, C-009).** The existing ask id is `ask1:<session>:rec:<uuid>#<n>`; no person will quote that. A's fallback is to quote it or an `[ask_id=x]` alias; C adds no pointer at all. B's `q-<6 hex>` on the relay body's second line turns the common ambiguous case (two open asks, one reply) into an explicit pointer.
6. **The answer text is read from the record, never passed as an argument (B 3.5, FR-005).** A's chat CLI takes `--words "<verbatim>"` and checks it is a substring; that still lets a model choose and possibly trim the words. B removes the copy entirely: the command reads the person's record itself. This is the strongest form of "verbatim answer" in any variant.
7. **Relay channel kept (X-009).** WC-3 clause (c) is a valid channel today with no release gate (`WORKER-CONTRACT.md:63`: "until then clauses (a) and (c) count, and clause (c) has no release gate"). A refuses `--channel relay` in v1, dropping a channel the contract grants.
8. **Falsifiable decisions (S-003, U-014).** Every B decision carries a "Falsified by" test; this makes the debate and the plan checkable.
9. **Targeted proof for REQ-989004 (U-018).** Static grep of the closing writers, a property test over every injected prefix and nudge, and a fold test over non-closing events. That is the requirement most likely to regress silently.
10. **Damaged `asks.json` keeps delivery alive (C-034, U-016).** Renaming instead of overwriting preserves evidence and still relays, with `duplicate_possible` labelling; C's "stop that relay attempt" turns one bad file into asks that never reach the owner.
11. **Minimal syntax (X-013).** Flat envelope of six keys with plain words (`event`, `ask_id`, `answer`), `v: 1` as the whole frontmatter, readable deterministic `event_id` strings. C's nested `data` and `evidence`, SHA-256 ids and UUID worktree ids strain the owner's "minimal frontmatter and syntax"; A's abbreviations (`q`, `ch`, `cx`, `cands`) are short but opaque to the owner reading the file.

### Weaknesses identified in A and C
1. **A: a new ask is not a change (X-012).** A's FR-011 sends a watcher change "never for a new ask". The seed criterion is "prints only the outstanding decisions, only when the list changed"; a new ask changes the list. A's reason (the `[ASK-RELAY]` already showed it) concerns the coordinator's inbox, not what the owner sees.
2. **A: the exemption covers direct person requests (X-002).** A's sub-bullet exempts "a direct request from the person to see outstanding decisions". The seed scopes the exemption to automatic checks, and `pragmatic.md:41-45` keeps person-run replies ordinary. B and C agree on this; A widens it.
3. **A: truncates verbatim owner words (X-004).** "`words` and `q` over 32 KiB are cut with a trailing `…[cut N bytes]`" contradicts the seed's "verbatim answer". B and C refuse instead.
4. **A: live-source discovery is circular (X-021).** The outstanding set reads "every live source file listed in `asks.json` `ledger` keys", while R3 says lost keys are rebuilt from `asked` lines that are only found through those keys; and `read_store` empties the file on damage (`store.py:48-60`). B's single roll-up has no discovery step.
5. **A: internal inconsistencies.** X-015 (errors fixed by a new event, but no correction event exists), X-016 (JSONL "tracked" yet feature branches never stage it), X-017 (a fingerprint is defined that nothing consumes once `coord_watch` uses per-row changes).
6. **A and C: rest the change-only view on `coord_watch`** (X-008), which by `sweep-engine.md:9` has never seeded or sent a wake, and whose decision set excludes terminal asks on purpose (`observation.py:80-83`). Changing that exclusion changes a shipped module's semantics for a second purpose.
7. **C: blocks the common case (X-007, C-013).** C keeps a free-text reply ambiguous "even when only one question is open" unless a "direct reply context" exists, and blocks all automatic worker-session closure until the host supplies origin receipts that no code supplies today. In practice almost every worker-session answer would stay outstanding, which is the very complaint of issue 989 (answered items stay listed).
8. **C: "answers rather than asks" needs judgment (C-008).** Deciding whether a reply answers or asks for context is a semantic classification; C gives no deterministic rule, so it is either a model call (forbidden as a closing rule by C itself) or a heuristic.
9. **C: refuses appends after a torn tail (X-003, C-031).** A crash fragment blocks the whole source for writes and closing until an operator repair. For a log whose job is to keep owner answers, an availability stop on a crash artifact loses new answers; writing `\n` first keeps every byte and isolates the bad line.
10. **C: never commits the roll-up (X-010).** The owner asked for "a roll-up on the `Coordinator` branch" (seed). A file that is never committed is not on a branch, only in a checkout. The privacy concern is real, but it is a question for the owner, not a reason to silently drop the requirement.
11. **C: stops relaying on a damaged `asks.json` (C-034).** An ask that is never relayed is worse for the owner than a labelled possible duplicate.
12. **C: presentation receipts assume a capability that does not exist (C-019).** No code or host feature proves "visible rendering" of a coordinator reply; C's `presented` receipt has no producer.
13. **C: dispatch identity contradiction (X-020).** C requires a Dispatch copy to share the marker's identity, but the detector builds `rec:` and `tu:` ids as distinct schemes; C's own FR-003 says reuse detector identities.
14. **C: strains minimal syntax (X-013)** with nested envelope, SHA-256 `event_id`, UUID `worktree_id` and required origin receipts on every closing line.

### Concessions
1. **Empty-list notice (X-001, C-020).** B prints `No outstanding decisions.` once when the list becomes empty and on the first empty run. That is the empty-decision notice the owner wants gone, and B's own 3.7 rejects "a fixed 'nothing changed' line" for that reason. B is wrong here; adopt C's rule: accept the empty fingerprint durably, print nothing.
2. **Prefix does not "remove RC-8" (X-019, X-006).** `[COORD-TYPED]` depends on every typer obeying a prompt rule; B's own R2 rates the failure medium probability, high impact. Other automations and agents can also type into worker terminals. The claim must be downgraded to a mitigation, and A's O-1 research step plus C's adversarial unprefixed-injection fixture should gate automatic worker-session closure. Until O-1 is answered, B's worker-session closes should carry A's `unverified_source` flag.
3. **Durability gaps (C-035, C-033).** B states no fsync and defines no recovery procedure. Adopt C's fsync, short-write handling and "no two locks at once", and A's `doctor` tool.
4. **Global view state (X-018).** `decisions-view.json` is one file under `$XDG_STATE_HOME/superclaude/` holding one `rollup` path. Two coordinators on two projects would overwrite each other's fingerprint and reprint lists. It must be keyed per roll-up root (for example under the engine's per-root state folder `engine/<root-key>/`, `sweep-engine.md:33`).
5. **Time fallback (C-029).** B's `asked_at` falls back to `asks.json` `first_seen`, which is discovery time and inflates or deflates human time. C's "null plus reason, never from scan time" is right.
6. **Issue 1298 premise (X-011).** B says category and complexity wait for 1298; that issue is about plain-language documents (title confirmed). C is right.
7. **Hash mismatch stores an `answered` line that is not applied (C-011).** A naive reader of the file could apply it. A's `flagged qh_mismatch` with the words kept in the flag is cleaner.
8. **Sub-bullet count error (X-014).** B says "sixth" in 3.7 and "fifth" in section 7; the style has four sub-bullets today (`pragmatic.md:42-45`), so "fifth" is correct.
9. **No storage section (S-005)** and no fold-level authority enforcement (U-001 is better than B's writer-only check).
10. **Damaged-reader behaviour (C-032).** B stops at an unreadable line and prints only an error; A's "keep reading, count problems, header line" keeps the owner's list visible and is the better default.
11. **Style cross-references (C-021).** B missed the six qualifiers A found; B's edit alone would leave six sentences saying the sweep exception is the only one.

### Shared assumptions
- A-001 QUALIFY - safe only with flock plus one write per line plus fsync and short-write retry on a local filesystem; `write_atomic` is not an append, so the merge must specify C's append contract and state "local disk only".
- A-002 QUALIFY - the id is built from session, record uuid and marker index, stable for re-reads of the same record; compaction or a rewritten transcript is UNVERIFIED, so the merge needs A's `payload_conflict` / C's conflict rule instead of assuming stability.
- A-003 REJECT - a wrong closure must be correctable inside the ledger; adopt A's owner-named `confirmed` resolution plus C's "new ask referencing the old one", with the wrong closure kept as history.
- A-004 QUALIFY - enforcement is by prompt in every variant; B ties it to the existing net-status moments (`WORKER-CONTRACT.md:165`), and the merge should add a live check that a changed list is printed (B 3.6 falsifier).
- A-005 QUALIFY - UNVERIFIED in Claude Code; B's R6 live test must run before release, with an owner-chosen one-word fallback if a zero-text reply fails.
- A-006 REJECT - Dispatch asks and missing record times break it; time to answer must be null plus a reason when either time is missing or negative (C), never a discovery-time fallback (my concession 5).
- A-007 QUALIFY - up to one 300 s tick of lag is acceptable only if stated and bounded in the spec, and the chat CLI path closes immediately; the view should not claim freshness beyond the last complete scan.

### Point stance table
TIE means the variants named in the Evidence cell are equal on that point.

| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 60 | Commit pin `checked_at` makes every file:line claim re-checkable. |
| S-002 | A | 55 | Most complete skeleton including storage; B lacks a storage section. |
| S-003 | B | 65 | "Falsified by" gives each decision a concrete overturning test. |
| S-004 | B | 75 | Only variant tracing detect-to-close with verified file:line links. |
| S-005 | A | 60 | A's dedicated storage section is complete and concise; B has none. |
| S-006 | A | 55 | Table with "Ties to" column gives best requirement traceability. |
| S-007 | TIE | 55 | A=B: numbered risk rows aid cross-reference; C only adds estimate caveat. |
| S-008 | A | 60 | Six invariants plus edge-case table, each stated as a test assertion. |
| S-009 | A | 55 | Runnable acceptance checks per REQ; B's three-layer proof should be added. |
| S-010 | TIE | 65 | A=B: full one-line examples; C's fragments with "H" are not valid records. |
| S-011 | A | 60 | Each open item names exactly what it blocks. |
| S-012 | B | 70 | file:line on nearly every claim, inline UNVERIFIED markers. |
| C-001 | B | 55 | Worktrees retire; Coordinator roll-up as truth survives without import or rebuild steps. |
| C-002 | A | 60 | Closed status set plus open annotation set with versioning rule. |
| C-003 | B | 55 | Six flat plain-word keys; A abbreviations opaque; C nested envelope. |
| C-004 | B | 55 | Readable deterministic ids; add C's same-key-different-body conflict rule. |
| C-005 | B | 55 | Unique source names plus one roll-up file simplest to fold. |
| C-006 | B | 60 | Engine writes central copy first; C depends on coordinator model running imports. |
| C-007 | B | 55 | Seed asks roll-up on Coordinator branch; B commits nothing automatically, owner decides worktree commits. |
| C-008 | B | 55 | Never guesses, needs no unavailable reply-context data; A's window decides faster but riskier. |
| C-009 | B | 65 | Full ask ids are untypeable; short code makes explicit pointers practical. |
| C-010 | B | 55 | Each named code closes its own ask; C's span mapping needs judgment. |
| C-011 | A | 55 | Flag with words kept; B's unapplied `answered` line traps naive readers. |
| C-012 | B | 55 | Text read from record, no words argument; relay supported per WC-3 (c). |
| C-013 | A | 60 | Research step O-1 plus `unverified_source` flag; B overclaims, C blocks indefinitely. |
| C-014 | A | 55 | Same rule as B plus explicit path: coordinator records owner words first. |
| C-015 | B | 55 | Withdrawal needs person's words and covers all channels with evidence. |
| C-016 | A | 55 | First wins plus defined owner flag-resolution procedure (`confirmed`). |
| C-017 | B | 60 | `coord_watch` never sent a wake (sweep-engine.md:9) and excludes terminal asks. |
| C-018 | TIE | 60 | B=C: new ask changes the list per seed; A excludes it. |
| C-019 | B | 55 | Printed output is the reply; C's visible receipt has no producer. |
| C-020 | C | 70 | Seed forbids empty notice; C accepts empty hash silently, B prints notice. |
| C-021 | A | 65 | Six sweep qualifiers exist (pragmatic.md:123-167); A renames them and pins count. |
| C-022 | B | 60 | Automated-turn trigger, exit codes named, person replies stay ordinary. |
| C-023 | B | 55 | Extending `superclaude asks` keeps one surface, no new package. |
| C-024 | A | 60 | Named versioned view with problems and skipped_newer suits three consumers. |
| C-025 | C | 55 | Idempotent response_id and distinct refusal results make a sound future contract. |
| C-026 | B | 55 | `config` distinguishes two pipelines per ask; add C's failed/timed_out status. |
| C-027 | A | 65 | Hiding Decide output while open avoids biasing measured human time. |
| C-028 | C | 60 | Issue 1298 is about plain language; separate `classified` event later. |
| C-029 | C | 65 | Null plus reason; never derived from discovery time; skew handled. |
| C-030 | C | 55 | Refuse never truncate, plus 75 percent warning; B also refuses. |
| C-031 | TIE | 60 | A=B: leading newline isolates fragment and keeps writing owner answers. |
| C-032 | A | 55 | Keep reading, count problems, header line; list stays visible. |
| C-033 | A | 55 | Concrete `doctor` tool and keep-bytes recovery; B defines none. |
| C-034 | B | 60 | Rename keeps evidence and keeps relaying; C stops relays entirely. |
| C-035 | C | 60 | fsync, directory sync, short writes, never two locks held. |
| C-036 | C | 55 | Exactly one registered Coordinator checkout check plus symlink refusal. |
| C-037 | B | 60 | Removes written 15-minute re-report rule (WORKER-CONTRACT.md:157) contradicting change-only. |
| C-038 | B | 55 | Targets REQ-989004 directly with static, property and fold tests. |
| X-001 | C | 70 | No automatic empty-decision notice, per seed; B contradicts itself. |
| X-002 | TIE | 65 | B=C: direct person request keeps ordinary formatting; A widens exemption. |
| X-003 | TIE | 60 | A=B: write newline first; refusing appends loses later owner answers. |
| X-004 | TIE | 70 | B=C: refuse oversize; A truncates verbatim owner words. |
| X-005 | B | 55 | Roll-up truth survives retirement without rebuild or completeness-unknown states. |
| X-006 | C | 60 | `_is_human_reply` only checks isMeta, prefixes, nudges; cannot prove human origin. |
| X-007 | B | 55 | A=B practical; C leaves nearly every single-ask answer open. |
| X-008 | B | 60 | sweep-engine.md:9: watcher not seeded, no wake ever sent. |
| X-009 | C | 55 | Relay counts under WC-3 (c); C binds it to Run ownership as contract requires. |
| X-010 | TIE | 55 | A=B: seed wants roll-up on branch; privacy question goes to owner. |
| X-011 | C | 70 | Issue 1298 title confirms plain-language documents, not category. |
| X-012 | TIE | 65 | B=C: new ask changes the list; seed says show when changed. |
| X-013 | TIE | 60 | A=B: flat envelope meets minimal syntax; C nested and hashed. |
| X-014 | TIE | 70 | A=C: no count error; B says sixth and fifth sub-bullet. |
| X-015 | C | 60 | C defines correction as new ask with reference; A has no correction event. |
| X-016 | B | 55 | B leaves worktree commit to owner instead of contradictory tracked-but-unstaged rule. |
| X-017 | B | 65 | B's fingerprint is consumed by `--if-changed`; A's has no consumer. |
| X-018 | C | 55 | Watcher state is per-root; B's single global view file clashes across projects. |
| X-019 | A | 60 | A treats origin as open research; B overclaims prefix removes RC-8. |
| X-020 | TIE | 60 | A=B: rec and tu ids stay distinct, consistent with detector. |
| X-021 | B | 65 | Single roll-up needs no discovery through damageable asks.json keys. |
| A-001 | C | 60 | Only C states local disk, fsync, short writes, lock discipline. |
| A-002 | C | 55 | Changed content under one id is a conflict needing a new identity. |
| A-003 | C | 55 | Corrected decision as new ask referencing the old; pair with A's resolution. |
| A-004 | B | 55 | Ties the command to existing net-status moments (WORKER-CONTRACT.md:165). |
| A-005 | B | 70 | Only B flags zero-text reply UNVERIFIED with live test and fallback. |
| A-006 | C | 65 | Null plus reason when time missing or negative. |
| A-007 | TIE | 50 | None bounds the lag; all close only on the next tick. |

### Unique contributions worth keeping
- U-001 (A) - fold enforces the closing-authority table; a forgetful future writer still cannot close an entry.
- U-002 (A) - closed status-event set, open annotation set, one registry with `closes`, versioning rule.
- U-003 (A) - chat closer cites the owner's record uuid; merge with B's rule that the text is read from that record, not passed in.
- U-004 (A) - Decide results hidden while an ask is open, so human time is not biased.
- U-005 (A) - agreement scores computed by the frozen scorer, never stored in the ledger.
- U-007 (A) - `doctor` and `--audit` listing every session closure with its record text for spot checks.
- U-008 (A) - owner flag-resolution procedure with `match: confirmed`.
- U-009 (A) - text view capped at 20 rows plus "and N more".
- U-011 (B) - root-cause trace RC-1..RC-10 kept in the spec as the rationale for each fix.
- U-012 (B) - replace the S14 15-minute re-report rule with the change-only rule, with the owner's go.
- U-013 (B) - tick-budget argument placing the writer in the asks module.
- U-014 (B) - "Falsified by" clause per decision.
- U-015 (B) - `[COORD-TYPED]` prefix, kept only as a mitigation beside A's O-1 research and C's origin gate.
- U-016 (B) - rename a damaged `asks.json`, label later rows `duplicate_possible`.
- U-017 (B) - `--if-changed` exit codes 0, 1, 3; a damaged roll-up never stores a fingerprint.
- U-018 (B) - three-layer proof that automated events never close.
- U-019 (C) - adversarial unprefixed-injection fixture and origin proof as a release gate for automatic worker-session closure.
- U-021 (C) - completeness semantics: a vanished source is missing evidence, not empty success.
- U-022 (C) - same key with different body is a conflict kept outside the log; changed question needs a new identity.
- U-023 (C) - a reply asking for context is never an answer (as a flag reason, not a silent closure rule).
- U-024 (C) - negative response time gives null plus warning, never clamped.
- U-025 (C) - dashboard answer contract with idempotent `response_id` and distinct refusal results.
- U-026 (C) - Decide attempts include failed and timed-out runs; missing numbers null, not zero.
- U-027 (C) - separate `classified` event with `taxonomy_version`.
- U-028 (C) - size warning at 75 percent of caps, no automatic rotation.

Not wanted: U-006 (byte-prefix mirror rule) and U-010 (pre-commit warning) only matter if the roll-up is a folder of mirrors; U-020 (`presented` visible receipts) has no producer in code or host today and should wait until one exists.

### Variant C Advocate

## Round 1: Advocate for Variant C

### Position summary
Variant C is the strongest base for preserving exact answers, refusing false consent and recovering from interrupted writes. Its proof requirements are honest release blockers, not working capabilities; the merge should retain them while borrowing Variant A's read-time authority checks and Variant B's smaller integration surface.

### Steelman of Variant A
Variant A's strongest argument is that accepting an event and trusting it later are separate security boundaries. Its “Closing authority table” and “Extension scaffolding” make the reader reject an unauthorized closure even if a future writer forgets a check. Its small set of status-changing events, separate annotations and shared reader also keep future consumers from redefining what an answer means. Its separate worktree filenames and byte-prefix mirrors give maintainers a concrete recovery model. Those are real strengths, especially the read-time authority check, which Variant C should adopt explicitly.

Variant A's proposal was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/blind/variant-A.md. References below identify its named sections, not a claim that its proposed commands already exist.

### Steelman of Variant B
Variant B's strongest argument is operational: extend the existing ask feature, keep one central answer log that survives worktree removal, and inspect each broken link before adding machinery. Its “Root-cause analysis” correctly separates disappearance from an answer and notices that repeated reporting is required by the written worker contract. Its “Falsified by” clauses make design choices testable. Reading answer text directly from its source record is better than trusting an agent's copied command argument. Its warning that the watcher has not yet produced a wake on this host is a legitimate release concern, not a reason to pretend the watcher is already proven.

Variant B's proposal was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/blind/variant-B.md. Variant C's proposal was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/blind/variant-C.md. The governing seed brief was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/seed-brief.md. The comparison being judged was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/diff-analysis.md.

### Strengths claimed
1. **It separates a human sender from an automated writer.** Variant C, “Authorized closers and human origin” and “Closing authority and matching rules”, says the prefix filter is “a rejection filter, not proof of a human sender.” The current predicate checks record role, metadata, tool-result blocks and text, not a trusted input-origin record (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:76-85). This proves a gap in the checked predicate, not that a particular live terminal injection has already exploited it. C correctly blocks automatic closure until the host proof exists.
2. **It gives retries a precise meaning.** Variant C, “Storage and write contract”, says “Same key and same semantic body returns the original event” and treats changed content as a conflict. Synchronizing before success, handling short writes, and importing unchanged events with consecutive source numbers make interrupted recording and copying recoverable without a second synchronization database.
3. **It refuses to turn broken evidence into an empty answer history.** Variant C preserves incomplete bytes and blocks writes on corruption. The existing delivery reader really does return an empty store after malformed input (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/store.py:48-60). C also stops that malformed delivery state from causing a fresh relay attempt, rather than merely labeling a repeat.
4. **It distinguishes reaching a mailbox from reaching the person.** Variant C, “Change-only presentation and its durable state”, requires a visible-presentation receipt and keeps uncertain sends uncertain. The existing watcher advances its baseline on an accepted send (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/coord_watch/pending.py:5-12). C identifies the extra acknowledgement needed for a last-shown claim instead of silently reusing a delivery acknowledgement.
5. **It preserves the meaning of an exact answer.** Variant C refuses oversized input instead of shortening it, requires a separate question-to-answer mapping for a multi-answer message, and rejects context requests as answers. Its “Dashboard and Decide interfaces” also keeps a retrying dashboard response tied to its original response identity and question hash, and keeps failed recommendation attempts separate from human answers.
6. **Its normal automatic output matches the brief.** Variant C, “Change-only presentation”, shows changed nonempty lists and accepts an empty state without printing a notice. New questions affect its list hash, while age, scans and recommendations do not. That is closer to the requested current outstanding list than only reacting to closures.

### Weaknesses identified in A and B
1. **Variant A's and Variant B's prefix rules cannot prove human origin.** Variant A, decision on closers, builds a predicate on the current filter; Variant B, “Closing authority and matching rules”, claims its mandatory coordinator prefix “removes RC-8 whatever Claude Code records for typed text.” An omitted prefix still passes the checked predicate. Variant B itself admits this in its second risk. A contract telling senders to mark their text is useful defense, but is not independent evidence that an unmarked message is human.
2. **Their one-open-question fallback accepts unrelated conversation.** Variant A, matching rule for one candidate, and Variant B, matching step 4, close on the sole eligible open ask. A person asking “Why?” is not an answer to the pending choice. C's direct-reply-context requirement and explicit exclusion of requests for context better fit “closes exactly the matched entry.” The existing broad settlement rule really does drop a marker after any later accepted human record (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:118-121); carrying that rule into answer history preserves the original mismatch.
3. **Variant A destroys the promised text fidelity.** “Storage, placement, locking, recovery” cuts long questions and owner words. A transcript reference does not make the saved answer verbatim, and the transcript can later be unavailable. C and B correctly refuse instead.
4. **Both make a torn record look more committed by appending a newline.** A valid JSON object missing its final newline could become a status-changing line on the next append. C explicitly calls that fragment uncommitted and requires preserved-evidence repair. B's permission to continue appending after an unreadable interior line also leaves new acknowledgements behind an unreadable history.
5. **Their automatic views each violate part of the brief.** Variant B, “Change-only presentation” and its empty-ledger example, prints an empty-decision notice. Variant A's watcher deliberately ignores new asks, although the outstanding list changed. A relay can be a separate delivery, but that does not by itself establish a confirmed current-list presentation.
6. **Their durability and discovery stories are incomplete.** Variant A reads live source locations from the corruptible delivery index, then proposes rebuilding those locations from the very logs it must first locate. Variant B's central-first design survives source retirement better, but it makes the Coordinator checkout a prerequisite for recording a local answer, and assumes the engine root is that checkout. C makes the local durable answer independent of replication and explicitly marks missing imported sources.
7. **Recording a relay needs more than a recorder name.** Variant B's relay table requires a coordinator argument and a transcript record but does not validate the original owner input. Variant A refuses relay in version 1. C offers the strongest scoped evidence contract while keeping separate approval routes separate. Its Run-ownership restriction should remain limited to routes where the worker contract requires it, not silently redefine every ordinary question.

### Concessions (C's real weaknesses)
1. **Automatic closure is not ready to ship.** C requires an input-origin adapter and a visible-presentation proof without providing either. These are valid safety requirements, but until real host checks pass, C does not meet the chat and worker-session closure success criterion. The direct-reply context it requires is also not demonstrated as available. No proposal proves live receipt support here.
2. **The one-record time requirement is missed.** C's answer data contains neither the ask creation time nor the derived response duration. “Record schema v1” calculates duration by joining the asked event to the answer evidence. A derived row can supply it, but the seed asks for computation from one record. A's answer record carries both times. The merge should put both trusted source times, or a checked nullable duration with its reason, on the accepted answer record.
3. **The correction path is missing.** A new ask does not undo a wrongly matched old closure or remove a false historical answer. C explicitly excludes correction and reopening. The merged contract needs a scoped, append-only correction that preserves original evidence; otherwise all three can permanently retain a wrong answer.
4. **Watcher ownership is underspecified.** C proposes updating watcher state after coordinator presentation. The current state file is written while the engine tick holds its lock, with the engine as the single writer (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/coord_watch/state.py:1-9). “Existing lock discipline” does not explain how a coordinator-side receipt reaches that owner. A concrete acknowledgement handoff is needed, not an independent writer. C must also prove that incomplete sweep coverage cannot indefinitely suppress a complete ledger-only change.
5. **It leaves repeated-report prose intact.** C's shared-writer exception does not replace the worker contract's instruction “A pending ask is re-reported every 15 minutes” (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md:157), also repeated in its terminal-ask state row. B correctly identifies this conflict and proposes a scoped rule change.
6. **The dispatch-copy wording has the canonical identity backwards, but the comparison overstates the missing mechanism.** C's acceptance check says the Dispatch copy shares the marker identity. The actual detector suppresses the marker copy and retains the tool-use identity in the same exchange (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:338-370). The merge should reuse that existing identity, not demand a new detector or a text join in the ledger. The comparison's claim based only on the two identity constructors misses the filtering step.
7. **Its storage rules are larger than the minimal first version needs.** Full-file validation on every append, several evidence objects, hashes, source numbering and presentation events need measured cost. The stated five-second target is a proposed test, not evidence. Some fields can stay in optional adapter-owned data. C also needs an explicit policy for late recommendations after canonical-source retirement, because its unavailable-source rule can otherwise prevent recording them.
8. **Some recovery contracts are unfinished.** C preserves conflicting inputs outside the log without naming the private holding format or retry lifecycle. Its flag keys omit the flag reason, so two different problems for the same source can become an artificial key conflict. It should reuse the existing ask commands where practical rather than leave all operator operations unnamed. Full valid record examples would be more useful than fragments, and the process note about an earlier edit refusal does not belong in the merged design.

### Shared assumptions
A-001 QUALIFY - Concurrent append safety requires every writer to use the same sidecar lock on a supported local filesystem, handle short writes and synchronize before success. One write call alone is not the proof; host filesystem behavior and crash tests remain unverified.
A-002 QUALIFY - Reuse the existing canonical detector identity, including its Dispatch-copy suppression, but test overlapping scans and transcript compaction before promising lifetime stability. A changed question under an old identity must remain a conflict.
A-003 REJECT - A wrong closure needs an explicit owner-authorized correction in the same history. Creating another ask does not correct the false historical match.
A-004 QUALIFY - The coordinator remains responsible for presenting the computed view, but a prompt is not enforcement. Only confirmed visible output may advance last-shown state; an uncertain presentation remains pending. C's proposed receipt mechanism still needs proof.
A-005 QUALIFY - Silent automatic checks are required by the brief, but the actual output surface must demonstrate a successful zero-text turn. None of these documents establishes that live behavior.
A-006 REJECT - Missing and inconsistent source times are possible. Preserve them, return a null duration with a reason, and satisfy the separate one-record requirement without substituting discovery time.
A-007 REJECT - Unstated tolerance for a scan interval is not a correctness guarantee. Specify observation time and a bounded healthy detection delay, refresh evidence before rendering, and label incomplete views; do not call an old view current.

### Point stance table
| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 90 | Metadata pins the checked commit without changing ledger syntax. |
| S-002 | TIE | 95 | All cover the requested design sections; heading numbers do not change correctness. |
| S-003 | B | 95 | Decisions include evidence and a concrete condition that would overturn them. |
| S-004 | B | 95 | Root-cause table separates detection, delivery, evidence loss and false closure. |
| S-005 | C | 95 | Storage section collects locking, retries, replication and evidence-preserving repair. |
| S-006 | A | 90 | Requirement table directly links each obligation to the seed criteria. |
| S-007 | C | 85 | Risk estimates are explicitly estimates, not measured rates. |
| S-008 | A | 85 | Separate numbered invariants are easier to turn into test assertions. |
| S-009 | C | 85 | Acceptance checks cover origin proof, corruption, import and presentation boundaries. |
| S-010 | TIE | 85 | A/B show envelopes; all examples still use placeholder hashes rather than complete valid fixtures. |
| S-011 | B | 85 | Focused owner questions avoid C's unrelated edit-process note. |
| S-012 | B | 90 | Dense source citations and explicit unchecked claims make independent verification easier. |
| C-001 | C | 90 | Local answer truth stays independent of the corruptible delivery index. |
| C-002 | A | 90 | Closed status-changing vocabulary and open annotations avoid blocking on harmless extensions. |
| C-003 | TIE | 80 | C supplies stronger evidence fields; B better fits minimal syntax. |
| C-004 | C | 90 | Semantic-key retry checks distinguish duplicates from conflicting reuse. |
| C-005 | TIE | 80 | C gives one local file; A's distinct filenames avoid branch collisions if committed. |
| C-006 | C | 95 | Local durability then replayable import avoids a central dependency for recording. |
| C-007 | C | 90 | Private answer files are not automatically published or committed. |
| C-008 | C | 95 | Direct answer context prevents unrelated human conversation closing the sole open question. |
| C-009 | C | 90 | Existing identities avoid relay-body changes and short-code collision policy. |
| C-010 | C | 95 | Each explicit question-to-answer mapping saves its own exact answer span. |
| C-011 | C | 90 | Expected question hash is checked before closure; conflicting identity reuse cannot replace content. |
| C-012 | C | 95 | Trusted origin proof is stronger than prefixes or a caller-supplied coordinator name. |
| C-013 | C | 95 | Unproved origin blocks closure instead of silently treating filtered text as human. |
| C-014 | TIE | 85 | Keep detector-canonical tool-use identity; no Dispatch result alone proves an owner answer. |
| C-015 | C | 90 | Withdrawal requires scoped owner evidence and the expected question hash. |
| C-016 | TIE | 85 | First valid closure is reasonable; none provides a sufficient false-closure correction path. |
| C-017 | C | 80 | Existing watcher avoids another notifier; acknowledgement ownership and host readiness remain unresolved. |
| C-018 | C | 95 | Hash includes newly outstanding questions and displayed changes, excluding scan noise. |
| C-019 | C | 95 | Visible presentation is distinct from mailbox acceptance or command printing. |
| C-020 | C | 100 | Empty state is saved without an automatic empty-decision notice. |
| C-021 | C | 90 | Narrow addition plus all cross-reference updates preserves existing sweep formatting rules. |
| C-022 | C | 90 | Only successful automatic checks qualify; stale sources, failures and ordinary conversation remain ordinary. |
| C-023 | B | 85 | Extending existing ask commands is smaller than a new package or unnamed operator operations. |
| C-024 | C | 95 | Shared reader reports source sequences, completeness and problems, not just rows. |
| C-025 | C | 95 | Stable response identity, expected hash and distinct failures define a safe retry contract. |
| C-026 | B | 80 | Optional provisional recommendation fields fit the seed better than C's required external configuration detail. |
| C-027 | A | 90 | Explicit default hiding protects the human comparison from recommendation exposure. |
| C-028 | C | 85 | Later versioned classification does not rewrite original question evidence. |
| C-029 | TIE | 95 | A meets one-record timing; C handles missing or negative times. Merge both. |
| C-030 | C | 95 | Refusal preserves exact words; bounded files and warning thresholds make resource exhaustion explicit. |
| C-031 | C | 95 | Missing newline stays uncommitted instead of becoming accepted evidence on the next append. |
| C-032 | C | 95 | Corruption blocks mutation and closing; last verified history remains available as degraded evidence. |
| C-033 | C | 90 | Preserved original, validated replacement and same-key replay define an explicit repair boundary. |
| C-034 | C | 95 | Malformed delivery state stops relay; labeling a possible duplicate does not prevent one. |
| C-035 | C | 95 | Short-write handling, synchronization and no nested locks provide the strongest durability contract. |
| C-036 | TIE | 85 | B/C restrict paths and permissions; C's exact Coordinator lookup still needs integration proof. |
| C-037 | B | 95 | Explicitly removes the contradictory fifteen-minute repeat rule; C only addresses shared writes. |
| C-038 | TIE | 85 | A adds concurrency load; B adds generated authority cases; C adds crash-boundary checks. |
| X-001 | C | 100 | C durably accepts empty lists without printing the forbidden empty notice. |
| X-002 | TIE | 85 | B/C keep ordinary direct-reply formatting; the exemption is for automated checks. |
| X-003 | C | 95 | A missing newline is not permission to commit uncertain answer bytes. |
| X-004 | TIE | 100 | B/C refuse oversized input rather than shorten the owner's verbatim answer. |
| X-005 | C | 90 | Acknowledged import before retirement combines local answer authority with retained Coordinator history. |
| X-006 | C | 95 | Existing filter checks text and metadata, not independent human-origin proof. |
| X-007 | C | 95 | A sole open question still does not make a context request an answer. |
| X-008 | C | 75 | Reuse watcher machinery, but prove ledger changes can pass its currently unseeded path. |
| X-009 | C | 90 | Owner-source evidence and preserved narrower routes are stronger than relay refusal or a name argument. |
| X-010 | C | 90 | Saving answers in a checkout does not authorize committing private answer text. |
| X-011 | TIE | 50 | C disputes taxonomy attribution; issue body was not independently checked in this round. |
| X-012 | TIE | 100 | B/C include new questions in the changed outstanding list. |
| X-013 | B | 90 | Smaller envelope and existing ask surface better fit minimal syntax. |
| X-014 | TIE | 95 | A/C avoid B's inconsistent fifth-versus-sixth sub-bullet wording. |
| X-015 | TIE | 95 | No variant actually specifies correcting a false historical closure. |
| X-016 | C | 90 | No automatic commit avoids A's tracked-but-never-staged source-file ambiguity. |
| X-017 | C | 90 | A single durable last-shown hash has an explicit consumer and confirmation rule. |
| X-018 | C | 90 | Existing watcher state carries project/Run scope instead of one global view-state filename. |
| X-019 | C | 95 | A mandatory prefix cannot prove an unprefixed record came from a person. |
| X-020 | TIE | 95 | Detector already suppresses marker copies; C must retain Dispatch identity, not marker identity. |
| X-021 | C | 90 | Registered worktrees locate sources without depending on corruptible delivery-index pointers. |
| A-001 | C | 85 | Local-disk boundary, short-write handling and sync qualify the shared append assumption. |
| A-002 | TIE | 85 | No variant proves identity stability through compaction; existing Dispatch suppression narrows the alleged gap. |
| A-003 | TIE | 95 | All lack an owner-authorized correction of the original false closure. |
| A-004 | C | 80 | Presentation receipts improve the contract, but actual output enforcement remains unproved. |
| A-005 | B | 90 | B explicitly requires a live silent-turn check before release. |
| A-006 | C | 95 | Missing or negative source times yield null and a reason rather than invented latency. |
| A-007 | TIE | 95 | None states an acceptable end-to-end answer-observation delay or proves immediate freshness. |

### Unique contributions worth keeping
U-001 - Keep Variant A's read-time authority validation so a future defective writer cannot silently close a question.
U-002 - Keep Variant A's separation of status-changing events from harmless annotations; unknown closing semantics must stop mutation.
U-003 - Keep Variant A's source-record lookup and exact-text check, with C's additional origin proof.
U-004 - Keep Variant A's default separation of recommendations from the human's outstanding-question view during comparison trials.
U-005 - Keep Variant A's separation between recorded evidence and scorer-computed agreement; do not store mutable scores as answers.
U-006 - Keep Variant A's refusal to overwrite divergent replicas, adapted to C's unchanged-event import contract.
U-007 - Keep Variant A's explicit integrity inspection and closure audit, without assuming the proposed command exists today.
U-008 - Keep Variant A's explicit owner-message route for resolving ambiguous matches, with full source evidence.
U-011 - Keep Variant B's end-to-end broken-link trace, after correcting any claim that contradicts current code.
U-012 - Keep Variant B's scoped replacement of the existing repeated-report rule, not a broad rewrite of worker approvals.
U-013 - Keep Variant B's existing-module budget constraint and measure the added work before release.
U-014 - Keep Variant B's concrete tests that would overturn each design choice.
U-015 - Keep Variant B's coordinator-text prefix only as an additional rejection signal, never proof of human origin.
U-016 - Keep Variant B's preservation of damaged delivery bytes, but combine it with C's refusal to relay from broken state.
U-017 - Keep Variant B's distinct damaged-versus-unchanged command outcomes; move last-shown advancement to confirmed presentation.
U-018 - Keep Variant B's generated automated-input tests and non-closing reader tests; add unprefixed injection and origin-proof cases.
U-019 - Keep Variant C's real-host human-origin release gate and explicit limit against hostile same-user processes.
U-020 - Keep Variant C's durable pending presentation and distinction between visible output and mailbox receipt.
U-021 - Keep Variant C's missing-source completeness warning; retain imported history rather than report empty success.
U-022 - Keep Variant C's retry identity and conflicting-body refusal, after defining flag keys and private conflict preservation.
U-023 - Keep Variant C's rule that a person's request for context is not an answer.
U-024 - Keep Variant C's missing-time and clock-skew warnings, together with a self-contained answer timing record.
U-025 - Keep Variant C's dashboard response identity, expected question hash and distinct refusal results; preserve client input on failure.
U-026 - Keep Variant C's failed-attempt history and missing-not-zero measurements as optional adapter data until external contracts settle.
U-027 - Keep Variant C's later, versioned classification without inventing category values.
U-028 - Keep Variant C's early size warning and explicit no-deletion rule; treat the proposed thresholds as unmeasured design choices.

Verification limits: This round read all requested source documents and checked selected detector, delivery, watcher and worker-contract code. It did not run tests, inspect live host receipts, confirm the external taxonomy issue, measure performance or exercise dashboard writes. The main release risk is enabling automatic closure or suppression before origin and visible-presentation evidence actually work.

## Round 2: Rebuttals

### Variant A Advocate

## Round 2: Advocate for Variant A (architect persona), rebuttals

### Responses to criticisms

Code re-read for this round: `src/superclaude/cli/sweep/asks.py:30-129` and `:300-373`; `src/superclaude/cli/coord_watch/pending.py:1-40`; `docs/developer-guide/sweep-engine.md:1-60`; `src/superclaude/output-styles/pragmatic.md:38-47`; `src/superclaude/core/WORKER-CONTRACT.md` lines 63, 157, 165 (by grep); the seed brief lines 17, 29, 35, 44, 46, 58; `.dev/issues/989/issue-summary.md` lines 15 and 48 (by grep). New data checks are in "New evidence".

1. **A puts the change-only view on `coord_watch`, an unproven carrier (B weakness 6; X-008, C-017).** Concession, now stronger than in Round 1. `sweep-engine.md:9` says the watcher "has not seeded yet (its first scan is never complete on this host), so it has sent no wake". This is a standing condition, not a delay. The merge should use B's command at the existing net-status moments (`WORKER-CONTRACT.md:165`: "Every coordinator start, wake and wait timeout runs `superclaude asks net-status`").
2. **A does not count a new ask as a change (B 1, C 5; X-012, C-018).** Concession. `issue-summary.md:48` (REQ-989005) says "show only outstanding decisions, on change or request". A new ask changes the list.
3. **A's exemption covers a direct request from the person (B 2; X-002).** Partial concession, with one correction to the critics. REQ-989005 says the list is shown "on change or request", so printing the list on request is in scope. And the existing sweep exception already covers a person's request inside an established coordinator assignment (`pragmatic.md:43`: "A person requesting sweep in a session whose coordinator assignment is independently established neither removes that assignment"), so A was not inventing a new kind of exemption. But seed line 58 asks for the exemption "for automated checks ... narrowly", and the requirement targets "repetitive DONE/NEXT tables", which one request is not. Merged rule: a request always prints the full list (changed or not) with ordinary formatting; only the automated turn is exempt (B, C).
4. **A truncates owner words over 32 KiB (B 3, C 3; X-004, C-030).** Concession. Refuse and flag, never cut (B, C).
5. **A finds live sources through `asks.json` `ledger` keys, which is circular (B 4; X-021).** Concession. `read_store` empties a bad file (`asks/store.py:48-60`, verified in Round 1). Discover sources from registered worktrees and sweep rows (C) and drop the key.
6. **A's correction story has no mechanism (B 5; X-015, A-003).** Concession. "An error is fixed with a new event" (A D2) names no event. The fix fits A's own registry rule: add a status-changing `corrected` event (closed set, so a `v` bump), written only from the owner's own words naming the question; the wrong closure stays as history.
7. **A says the JSONL files are tracked but feature branches never stage them (B 5; X-016).** Concession. See X-010 below for the merged rule.
8. **A's fingerprint has no consumer (B 5; X-017).** Concession. With B's command as the carrier, the fingerprint is the state the command compares.
9. **A's and B's prefix lists cannot prove human origin (C 1; X-006, C-013).** Concession on the claim, and the new evidence below shows the gap is real on this host today, not only possible. A's design already holds the right fallback: when typed and injected text "cannot be told apart (O-1), write `unverified_source` flag and owner decides". O-1 is now answered "cannot be told apart", so under A's own rule no worker-session reply closes an entry by itself in v1. That is C's outcome (the entry stays open) plus A's owner-confirm route (U-008), which C lacks.
10. **A's and B's one-open-question rule closes on unrelated talk such as "Why?" (C 2; X-007, C-008).** Concession on the outcome for worker sessions, for the reason in item 9: a sole open ask plus a free-text reply gives a flagged candidate, not a closure. C's "a reply that asks for context is never an answer" can be made deterministic without a model: a reply whose last non-space character is `?`, or a nudge from `_NUDGES` (`sweep/asks.py:44`), is never a candidate. C's "direct reply context" is still undefined in transcript terms and should not be required.
11. **A's newline-first repair commits a torn record (C 4; X-003, C-031).** Rejected, with a mechanism. The fragment's writer never reported success, so its caller retries. With a deterministic event key (B's readable `event_id` or C's semantic key), the retry finds the same key and same body and returns the existing line (C's own retry rule), so turning the fragment into a full line adds nothing false: every field in it was validated before the write began. Refusing every append instead (C) stops recording all later owner answers for that worktree until a person repairs the file, which is the loss the ledger exists to prevent. Merged rule: write `\n` first, then append a `flagged` `torn_tail` annotation naming the repaired line's `seq`, so the audit shows it; if the repaired line does not parse, it is a counted problem line (A).
12. **A's durability story is incomplete (C 6).** Concession on discovery (item 5). On durability A already states one `os.write` then `fsync` (diff C-035); add C's short-write loop, directory sync and "never two locks held".
13. **A refuses relay in v1 (B 7, C 7; X-009).** Concession. `WORKER-CONTRACT.md:63`: "clause (c) has no release gate". Relay closes under C's evidence rule; the new evidence shows relays are already typed into worker terminals as ordinary prompts.
14. **A's abbreviations (`q`, `ch`, `cx`, `cands`) are opaque to the owner (B 11; X-013).** Concession. B's plain-word flat keys (`event`, `question`, `answer`) meet "minimal frontmatter and syntax" equally well and read better for an owner who works in plain English. A's flat six-key shape stays; B's names replace A's.
15. **A's per-worktree file names only matter if worktree files are committed (B, unique-contributions note).** Partly conceded. If worktree files are never committed (item 7), same-basename conflicts cannot happen. Distinct names still matter in the roll-up folder, which holds one mirror per source (C-005 below).

### Updated assessment of Variant B and Variant C

**Variant B.** B's advocate conceded the empty-list notice, the prefix overclaim, the missing fsync and recovery, the global view-state file, the `first_seen` time fallback and the 1298 premise. After those concessions B's remaining skeleton is the best carrier and integration surface: one command on the existing `superclaude asks` group, run at the net-status moments, with exit codes 0 changed, 1 unchanged, 3 damaged. Two B points rise in my view this round. First, B's root-cause RC-8 (a relay typed into a terminal looks human) is confirmed by live data below, not just by reading the predicate. Second, B's removal of the 15-minute re-report rule is a real conflict I underrated: `WORKER-CONTRACT.md:157` still says "A pending ask is re-reported every 15 minutes", which no change-only view can satisfy while that sentence stands. I move C-037 to B. B's roll-up-as-truth (C-001, X-005) still has the weakness its own advocate names: recording a local answer would depend on the Coordinator checkout being reachable.

**Variant C.** C's central claim, that a user-role record cannot prove a person typed it, is now proven on this host (new evidence item 1), so X-006 moves from a code reading to a measured fact. C's advocate made honest concessions (no shipped origin receipt, no visible-presentation producer, the Dispatch identity written backwards, the 15-minute rule left in place, no correction path). Two C defenses did not hold: the torn-tail refusal (item 11 above: the retry key makes newline-first safe) and the claim that C's `presented` receipt is needed now (no producer exists; see C-019 below for a way to give it one later). C's defense of "never commit" partly holds, for a reason none of the Round 1 transcripts stated: the fork is public (new evidence item 3).

**Net change.** Variant A should no longer be the skeleton for carrier, naming or matching. It remains the best source for the event registry, fold-side authority checks, the reader that never returns empty, the owner flag-resolution route and the Decide hiding rule. The merge is B's carrier and naming, C's trust boundary and storage contract, A's fold and registry.

### New evidence (only if new)

1. **Claude Code records Orca-injected terminal text as human-typed (answers A's O-1, settles X-006).** I read the 300 most recently changed transcripts under `/home/coder/.claude/projects/`; 150 of them carry the host's `origin` field. User records there carry `origin.kind`, `promptSource` and `turnOrigin`. Tally of plain-text user records in those 150 files:
   - 214 records that start "You have N (new) orchestration message(s)" (Orca's orchestration notice typed into the terminal) have `origin.kind: "human"`, `promptSource: "typed"`, `turnOrigin: "human"`, `isMeta: null` (one example checked field by field in `-home-coder-workspaces-worktrees-IronClaude-Coordinator/2471fb62-497b-40bb-8f15-efa296348b43.jsonl`).
   - One `[ASK-RELAY]` record, one `[SWEEP-CHANGE]` record and three records starting "The owner said on 2026-12-14" (a coordinator relay) also carry `human` / `typed`.
   - The host does mark other automated input: 5,153 task notifications (`origin.kind: "task-notification"`), 139 peer messages (`peer`), and scheduled prompts (`promptSource: "system"`, `turnOrigin: "scheduled"`, for example 714 records starting "Coordin").

   Consequence: no field the host writes today separates a person's keystrokes from `orca terminal send` or an orchestration notice. `_is_human_reply` (`sweep/asks.py:76-85`) rejects none of these shapes: "You have" is not in `_INJECTED_PREFIXES` (`:35-42`), so by the settle rule at `:120` an Orca orchestration notice settles every earlier marker ask in that session today. This contradicts `WORKER-CONTRACT.md:157` ("a coordinator message ... settle[s] nothing"). Limits: one host, a sample of recent files, field meanings inferred from values (no host documentation read), and the `isMeta` value of scheduled prompts not checked.
2. **A cheap, real filter exists even though origin proof does not.** Rejecting user records whose `origin.kind` is present and not `human`, or whose `promptSource` is present and not `typed` or `suggestion_accepted`, removes task notifications, peer messages and scheduled prompts. It does not remove typed injection (item 1), so it is a mitigation like B's prefix, never proof.
3. **The fork is public.** `gh repo view IronbellyOrg/IronClaude` returns visibility `PUBLIC`. The remote has no `Coordinator` branch, but it holds a pushed `ironbelly/coordinator-records-20261214` branch, so coordinator records have been pushed before. `git check-ignore` matches neither `.dev/decisions/x.jsonl` nor `.dev/decisions.jsonl`, so nothing stops a commit or push of owner answers today. This changes X-010 and C-007.
4. **REQ-989005 includes "on request".** `issue-summary.md:48`: "show only outstanding decisions, on change or request, without repetitive DONE/NEXT tables or empty-decision notices." This bears on X-002 (response item 3).
5. **The watcher's unseeded state is a standing condition.** `sweep-engine.md:9`: "its first scan is never complete on this host". Round 1 quoted only "has not seeded yet".

### Recommendation on each UNRESOLVED point

The 23 unresolved ids from `convergence-round-1.md`, contradictions first.

| ID | Recommended merged behavior | Source variant(s) |
|---|---|---|
| X-002 | An automated turn whose check exits 0 or 1 is exempt from DONE / NEXT (exit 1 prints nothing). A person's request always prints the full current list, changed or not, inside an ordinary reply with DONE / NEXT. The sub-bullet says "automated turn" in the style of `pragmatic.md:42`. | B, C (trigger); A (request prints the list, per REQ-989005 "or request") |
| X-003 | Next append writes `\n` first, then a `flagged` `torn_tail` annotation naming the repaired line's `seq`; a repaired line that does not parse counts as one problem line. Safe because the retry of the failed write finds the same event key and same body and returns the existing line. | A, B (newline first); C (retry key rule) |
| X-004 | Never truncate. An event over the cap is refused with `event_too_large`, the refusal is flagged with the ask id, and the size is warned at 75 percent of each cap. | B, C |
| X-007 | In a worker session a sole open ask plus a free-text reply gives a `flagged` `unverified_source` candidate holding the words, never a closure, until host origin proof exists. A reply ending in `?` or a nudge is never a candidate. The owner confirms with one chat message naming the question (`match: confirmed`). Chat and dashboard closers name the ask explicitly, so the rule does not apply there. | C (stays open); A (flag and owner-confirm route, U-008) |
| X-010 | The coordinator commits the roll-up on its local `Coordinator` branch with its next commit (the owner asked for a roll-up "in the `Coordinator` branch", seed line 35). No ledger code stages, commits or pushes. Files are 0600. Because the fork is public, pushing any branch that holds `.dev/decisions/` needs the owner's explicit go, and the plan adds a pre-push guard that refuses such a push. Worktree source files stay untracked by rule; A's pre-commit warning (U-010) flags `.dev/decisions/` staged on any branch other than `Coordinator`. (An ignore entry is not used: `info/exclude` is shared by every worktree of the repo, Coordinator included.) | B (commit locally); C (never push, 0600); A (U-010); new evidence item 3 |
| X-012 | A new ask changes the fingerprint and prints the list. The `[ASK-RELAY]` that announced it does not count as presentation. | B, C |
| X-013 | Flat envelope of six plain-word keys: `v`, `event`, `event_id`, `ask_id`, `at`, `by`; plain-word event fields (`question`, `answer`, `channel`). No nested `data` or `evidence` objects beyond one `evidence` object on closing events. | B (names); A (flat six keys) |
| X-014 | The style edit adds a fifth sub-bullet (`pragmatic.md:41` says "the four sub-bullets below"). | A = C |
| X-020 | Reuse the detector's identity as built: a marker that copies a Bash `orchestration ask` question in the same exchange is already suppressed and keeps the `tu:` id (`sweep/asks.py:344-370`). No separate correlation step. | A, B (C conceded) |
| A-004 | Change test in code: `asks outstanding --if-changed` compares the stored fingerprint and exits 0 changed, 1 unchanged, 3 damaged; a damaged read never stores a fingerprint. The contract line at `WORKER-CONTRACT.md:165` adds this command to the start, wake and wait-timeout moments. The 15-minute re-report sentence at `:157` is replaced (owner go). Display by the model stays a prompt rule, checked by B's live falsifier. Optional later upgrade: the command prints a view id, and the next run counts the view as shown only if an assistant record in the coordinator's own transcript contains that id; otherwise the old fingerprint stays (gives C's presentation receipt a real producer, with A's pending-slot idea). | B; C and A for the upgrade |
| A-007 | State the bound: an answer typed in a worker session is observed within one sweep cadence (300 s, `sweep-engine.md:51`) after a sweep that ends `success` or `degraded`. Every view prints the scan time it is based on, and an incomplete scan is labelled. Chat and dashboard closers write at once and do not wait for the tick. | C (observation time, labels); A, B (immediate chat closer) |
| C-005 | Source file `<worktree>/.dev/decisions/<worktree-name>.jsonl`. Roll-up is a folder `.dev/decisions/` in the Coordinator checkout holding one byte mirror per source plus `Coordinator.jsonl`. Replication is a byte copy with a prefix check, so no merge, dedupe or reordering is needed and each source's history stays byte-identical. | A (folder of mirrors); A, B (source naming) |
| C-006 | The asks module copies each grown source over its mirror in the tick (prefix check, `mirror_diverged` flag otherwise); `/sc:closeout` copies once more before retire and refuses to retire while source and mirror differ. A vanished source whose mirror exists is "missing evidence", never empty success. Recording never depends on the Coordinator checkout. | A (tick copy, closeout copy); C (completeness, closeout equality check) |
| C-008 | Order: (1) a selection ask's own `tool_result`; (2) an explicit pointer the owner can type, B's `q-<6 hex>` code on the relay body, or the `[ask_id=x]` alias; (3) otherwise A's window (asks after the previous human record and before the reply) gives the candidate set; any match from a worker-session free-text record is a flagged candidate (X-007). Reject records by the host filter in new evidence item 2 and by C's "asks for context" rule. | B (pointer code); A (window); C (context rule) |
| C-011 | A stale question hash writes `flagged` `hash_mismatch` holding the words and both hashes; no `answered` line is written. A changed question under one id is a conflict that needs a new ask id. | A (flag only); C (conflict rule) |
| C-014 | A Dispatch ask's `tool_result` never closes. The coordinator records the owner's chat words with the chat closer before replying to the Dispatch ask. | A (explicit path), B (same rule) |
| C-015 | Withdrawal needs the owner's own words naming the question (pointer, code or full id) through any channel allowed to close, plus a `reason`; an answer after a withdrawal is flagged as a terminal-state conflict and changes nothing. | C (naming, conflict); B (reason, all channels) |
| C-019 | v1: the command stores the fingerprint when it prints (B). The transcript-checked view id from A-004 is the named upgrade path; mailbox acceptance never counts as presentation. | B; C (receipt idea), A (pending slot) |
| C-021 | Rewrite line 41 to name two exceptions, rename the six `Except for the sweep chat-summary exception above` qualifiers and the test's `_QUALIFIER`, and pin the count of exceptions in the existing sweep test. | A (concrete rename list, confirmed by B's advocate at `pragmatic.md` lines 123-167); B (extend existing test) |
| C-031 | As X-003. | A, B; C retry key |
| C-038 | Tests: B's three-layer proof for REQ-989004 (static grep, property test, fold test) plus a fixture built from the real record shape in new evidence item 1 (an orchestration notice with `origin.kind: "human"`, `promptSource: "typed"`) that must never close; C's crash injection at each write boundary; A's concurrency load (4 processes x 500 appends). | B first; C; A |
| S-007 | Numbered risk rows (A, B) with C's label that probabilities are design estimates. | C content, A and B numbering |
| S-010 | One full, valid one-line example per event type, with real hashes computed by the test fixture rather than placeholders. | A, B examples; C's point on placeholders |

### Shared assumptions revisited

- **A-004 (the coordinator model runs the view command and prints its output). Round 1: TIE. Now: QUALIFY, winner B.** Nothing in code can force a model to show text, and no variant changes that. What code can do is make the change decision itself deterministic (B's `--if-changed` exit codes and fingerprint) and tie the command to moments the contract already names (`WORKER-CONTRACT.md:165`), so the model's only job is to print what the command printed. C's visible-presentation receipt has no producer today; the transcript-checked view id (recommendation table, A-004) is a concrete producer the plan can add later, reusing the coordinator's own transcript, which the sweep already reads. The 15-minute re-report sentence (`WORKER-CONTRACT.md:157`) must be replaced in the same change, or the model is told to repeat by one rule and to stay quiet by another.
- **A-007 (one tick of lag is acceptable). Round 1: QUALIFY, TIE. Now: REJECT as an unstated assumption, winner C.** C's advocate is right that "acceptable" without a bound is not a requirement. The merged spec must state: worker-session observation within one sweep cadence of 300 s after a sweep that ends `success` or `degraded`; every view carries its scan time and labels incomplete coverage; chat and dashboard closers write immediately. The new evidence lowers the stakes: because worker-session replies become flagged candidates needing one owner confirmation (X-007), the main closing path is the chat closer, which has no tick lag.
- **A-003 (no in-ledger correction is needed). Unchanged REJECT, but the recommendation is now concrete.** Add a status-changing `corrected` event in the closed set (a `v` bump under A's registry rule), written only from the owner's own words naming the question, keeping the wrong closure in history. C's "new ask referencing the old one" stays for a changed question, not for a wrong match.
- **SA-4 (code can recognise a person's typed record). Changed from "unverified" to "false on this host".** New evidence item 1. Automatic worker-session closure is off in v1; the host-field filter and B's prefix are mitigations only; C's unprefixed-injection fixture becomes a test built from a real record shape.
- A-001, A-002, A-005, A-006: no change from Round 1 (QUALIFY, QUALIFY, QUALIFY, REJECT).

### Point stance table

| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 60 | Commit pin `checked_at` makes every citation reproducible. |
| S-002 | A | 55 | Skeleton with both Storage section and Test plan; B lacks storage. |
| S-003 | B | 70 | "Falsified by" gives each decision a concrete overturning test. |
| S-004 | B | 80 | RC trace; RC-8 now confirmed by transcript data showing injected text recorded as typed. |
| S-005 | A | 55 | Labelled storage sub-rules; C fuller but flat; B has none. |
| S-006 | A | 60 | "Ties to" column maps every requirement to a REQ id. |
| S-007 | C | 55 | CHANGED: honest "estimates" label is substance; numbering is trivial to add. |
| S-008 | A | 60 | Invariants I1-I6 stated as test assertions plus edge table. |
| S-009 | A | 55 | Named files plus runnable acceptance checks per requirement. |
| S-010 | TIE | 60 | A and B give full examples; merge needs real hashes from fixtures. |
| S-011 | A | 60 | Each open item names exactly what it blocks. |
| S-012 | B | 70 | file:line on nearly every claim, inline UNVERIFIED markers. |
| C-001 | C | 55 | Worktree file truth; recording never depends on Coordinator checkout reachability. |
| C-002 | A | 65 | Closed status set plus open annotations; `corrected` fits its version rule. |
| C-003 | B | 60 | Flat plain-word envelope with readable event_id. |
| C-004 | B | 60 | Readable deterministic event_id; add C's same-key-different-body conflict. |
| C-005 | A | 55 | Folder of byte mirrors: replication is copy plus prefix check, no merge. |
| C-006 | A | 55 | Tick copy bounds loss, closeout copy before retire; add C's completeness rule. |
| C-007 | B | 60 | Commit locally on Coordinator; fork is PUBLIC, so never push without owner go. |
| C-008 | B | 55 | CHANGED: typable `q-` pointer becomes main path once free-text worker replies only flag. |
| C-009 | B | 60 | Short code is quotable by a person; full ids are not. |
| C-010 | B | 60 | Each named code closes its own ask. |
| C-011 | A | 60 | CHANGED: flag with words kept; B's advocate conceded unapplied `answered` traps readers. |
| C-012 | B | 65 | Text read from cited record; add host-field filter rejecting notices. |
| C-013 | A | 60 | O-1 answered "cannot tell apart"; A's unverified_source flag plus owner-confirm route applies. |
| C-014 | A | 60 | CHANGED: same rule as B plus explicit chat-closer path before Dispatch reply. |
| C-015 | C | 55 | CHANGED: owner must name question; answer after withdrawal is a flagged conflict. |
| C-016 | A | 55 | First wins plus owner flag-resolution `match: confirmed`. |
| C-017 | B | 75 | `sweep-engine.md:9`: watcher first scan "never complete on this host". |
| C-018 | C | 60 | New asks change the list; fingerprint excludes age and scan time. |
| C-019 | B | 55 | CHANGED: only store-on-print is producible in v1; transcript-checked view id later. |
| C-020 | C | 65 | CHANGED: A and C both silent; C also durably accepts empty state. |
| C-021 | A | 60 | CHANGED: six sweep-only qualifiers (pragmatic.md 123-167) would contradict a second exception. |
| C-022 | B | 65 | Automated turn only; person requests print list with ordinary formatting. |
| C-023 | B | 55 | Extending `superclaude asks` avoids a second command group. |
| C-024 | A | 55 | One versioned view function; add C's completeness fields. |
| C-025 | C | 60 | Idempotent response_id and distinct refusal results. |
| C-026 | B | 55 | Provisional nullable fields fit unlanded issue 917. |
| C-027 | A | 60 | Hiding recommendations protects the human-time measurement. |
| C-028 | C | 60 | Separate `classified` event with taxonomy_version; 1298 is not taxonomy. |
| C-029 | C | 65 | Null plus reason, never scan time, no clamping. |
| C-030 | C | 60 | Refuse, never truncate owner words; warn at 75 percent. |
| C-031 | A | 55 | CHANGED: newline-first safe because retry finds same key and body; add `torn_tail` flag. |
| C-032 | A | 60 | Reader keeps reading, names damage, never returns empty. |
| C-033 | C | 55 | Evidence-preserving repair procedure; A's doctor close second. |
| C-034 | B | 60 | Rename damaged file, label possible duplicates, keep relaying. |
| C-035 | C | 60 | fsync, directory sync, short writes, never two locks held. |
| C-036 | C | 60 | Registered identity, symlinks rejected, 0600/0700. |
| C-037 | B | 60 | CHANGED: `WORKER-CONTRACT.md:157` "re-reported every 15 minutes" contradicts change-only; must be replaced. |
| C-038 | B | 60 | CHANGED: authority proof matters most; predicate fails on real orchestration-notice records. |
| X-001 | C | 70 | CHANGED: A and C silent; C adds durable empty-state acceptance. |
| X-002 | B | 60 | Automated turns exempt; requests print list ordinarily per REQ-989005 "or request". |
| X-003 | A | 55 | Retry with deterministic key makes repaired fragment harmless; refusal stops all recording. |
| X-004 | C | 70 | Verbatim owner words are the point; refuse never cut. |
| X-005 | C | 55 | Worktree truth plus replayable roll-up and missing-evidence rule. |
| X-006 | C | 90 | 214 Orca notices recorded `origin.kind: human`, `promptSource: typed`; predicate accepts them. |
| X-007 | C | 55 | CHANGED: unprovable origin means sole-open free text stays open; A's flag route added. |
| X-008 | B | 75 | Watcher unseeded as standing condition (`sweep-engine.md:9`). |
| X-009 | C | 60 | Clause (c) has no release gate; relays already typed into worker terminals. |
| X-010 | B | 60 | Owner asked Coordinator-branch roll-up; public fork means local commit, no automatic push. |
| X-011 | C | 70 | Issue 1298 title is plain-language documents (confirmed by B's advocate). |
| X-012 | B | 65 | REQ-989005: show on change; a new ask changes the list. |
| X-013 | B | 60 | CHANGED: plain-word flat keys meet minimal syntax and read better than A's abbreviations. |
| X-014 | TIE | 80 | Intra-B count error; "fifth" is right per `pragmatic.md:41`. |
| X-015 | C | 55 | C names a mechanism; merge adds a `corrected` event. |
| X-016 | B | 60 | Stages nothing; A contradicts itself on tracked files. |
| X-017 | B | 65 | B's fingerprint drives `--if-changed`; A's has no consumer. |
| X-018 | C | 60 | CHANGED: view state must be per root, as engine and watcher state already are. |
| X-019 | C | 65 | Prefix cannot prove origin; typed injection recorded identical to keystrokes. |
| X-020 | A | 60 | Detector suppresses marker copy, keeps `tu:` id (`sweep/asks.py:344-370`); C conceded. |
| X-021 | C | 60 | Discover sources from registered worktrees, not damageable asks.json keys. |
| A-001 | C | 60 | Local disk only, short writes, fsync, bounded lock wait. |
| A-002 | C | 55 | Changed body under one id is a conflict needing new id. |
| A-003 | C | 55 | Only C names any mechanism; merge adds owner-only `corrected` event. |
| A-004 | B | 60 | CHANGED: change decision in code via exit codes at existing net-status moments. |
| A-005 | B | 70 | Only B flags zero-text reply UNVERIFIED with live check. |
| A-006 | C | 65 | Null plus reason when time missing or negative. |
| A-007 | C | 55 | CHANGED: lag must be bounded (300 s cadence), scan time shown, chat closer immediate. |

### Variant B Advocate

## Round 2: Advocate for Variant B (analyzer persona), rebuttals

### Responses to criticisms

Read for this round: the three Round 1 files, A's Round 2 file, `convergence-round-1.md`, `diff-analysis.md`, `blind/variant-B.md` (all 309 lines). Code and host re-checked: `src/superclaude/cli/sweep/asks.py:30-129` and `:336-373`; `docs/developer-guide/sweep-engine.md:1-60`; `src/superclaude/core/WORKER-CONTRACT.md:155-165` (and line 63 by grep); `src/superclaude/output-styles/pragmatic.md:41-45`; the host crontab; `git worktree list` of the main checkout; one Coordinator transcript tallied with `jq`; `gh repo view IronbellyOrg/IronClaude`; `git check-ignore` on two ledger paths.

1. **B prints an empty-list notice (A R1 weakness 1, C R1 weakness 5; X-001, C-020).** Concession, unchanged from Round 1. B section 6 prints "`No outstanding decisions.` once", and B's own 3.7 calls a fixed line "the empty-decision notice the owner wants gone". Adopt C: accept the empty fingerprint durably, print nothing.
2. **B's `[COORD-TYPED]` prefix "removes RC-8" (A R1 weakness 2, C R1 weakness 1; X-006, X-019).** Full concession, now measured. I reproduced A's Round 2 data in one file: in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/2471fb62-497b-40bb-8f15-efa296348b43.jsonl`, 58 user records whose text is an Orca "You have N orchestration message(s)" notice all carry `origin.kind: "human"`, `promptSource: "typed"`, `turnOrigin: "human"`, `isMeta: null`. Their text starts with a newline; `_is_human_reply` strips it (`sweep/asks.py:82`) and "You have" is not in `_INJECTED_PREFIXES` (`:35-42`), so each one passes and, by the settle rule at `:120`, settles every earlier marker ask in its session today. A prefix only helps when every typer obeys it; Orca itself does not. B's prefix stays as one more reject signal, never proof.
3. **One damaged interior line hides every decision (A R1 weakness 3; C R1 weakness 4 second half).** Concession. B section 11 makes `outstanding` exit 3 and show nothing. Take A's reader: keep reading, count problems, print a damage header above the list, never return empty. B's rule that a damaged read never stores a fingerprint stays (U-017).
4. **Roll-up truth needs the tick to write into the Coordinator checkout, and B left the cron `--root` UNVERIFIED (A R1 weakness 4, C R1 weakness 6, A R2 assessment).** Full concession, and the check now fails. The host cron line is `engine tick --root /home/coder/workspaces/IronClaude`; that checkout is on branch `master`, while the `Coordinator` branch is checked out at `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (new evidence 1). B's roll-up path `<ctx.root>/.dev/decisions/rollup.jsonl` would land in the master checkout, and B's own R1 mitigation ("writes nothing and reports `rollup_root_mismatch`") would stop all recording on this host. B's 3.1, 3.3 and FR-001 ordering ("roll-up first, then worktree file") cannot stand. The merged truth is the worktree-local file (A, C), and the copy target is found by looking up the one worktree on branch `Coordinator` (C-036), never by `ctx.root`.
5. **B contradicts itself on global state (A R1 weakness 4; X-018).** Concession. The view state must live per root, under the engine's per-root folder (`sweep-engine.md:33`: "Engine state lives under `$XDG_STATE_HOME/superclaude/engine/<root-key>/`"), or keyed by the Coordinator checkout path.
6. **`asked_at` falls back to `first_seen` (A R1 weakness 5).** Concession. Null plus a reason (C).
7. **Sub-bullet count (A R1 weakness 6; X-014).** Concession. `pragmatic.md:41` says "the four sub-bullets below", so the new one is the fifth; B 3.7's "sixth" is a typo.
8. **A sole open ask plus free text closes on "Why?" (C R1 weakness 2; X-007).** Concession for worker sessions. Given item 2, a worker-session free-text record cannot be shown to come from a person, so it can never close by itself; it becomes a flagged candidate holding the words, which the owner confirms in chat (A's U-008). B's `q-<6 hex>` code is then the main way to name a question quickly, but a code inside a worker-session record does not prove origin either (an injected text could quote a code). So in v1 a code in a worker-session record gives a flagged candidate with the pointer pre-filled, and one owner confirm closes it. The code's real value is in the chat closer and the relay body, where the owner names the question in a few characters.
9. **Newline-first turns a torn record into a committed line (C R1 weakness 4; X-003, C-031).** Rejected, with A's Round 2 mechanism added. Each line is validated in full before the single write, and the write carries its own `\n`; a torn tail is a prefix of a validated line, so it is either unparseable (one counted problem line) or byte-identical to the validated object minus its newline. In the second case the writer did not report success, so it retries; with B's deterministic `event_id` the fold treats the retried copy and the repaired fragment as one event (first wins, identical body). Refusing every later append (C) stops recording owner answers for that worktree until a person repairs the file. Merged rule: newline first, plus A's `flagged torn_tail` annotation so the repair is visible.
10. **B lets appends continue behind unreadable history (C R1 weakness 4).** Partly conceded: with A's reader (item 3) the history stays readable around the bad line, and the `doctor` tool lists it. Appends continuing is still right; an answer not written is lost.
11. **B's relay closer does not validate the owner's original input (C R1 weakness 7).** Concession. B's relay evidence is `{record_uuid, transcript, coordinator}` for a record in the worker's transcript, and item 2 shows such a record proves nothing about origin. Merged rule: a relay closes only when the evidence also cites the owner's own record in the coordinator's transcript (A U-003); the closer re-reads that record and requires the relayed words to be a verbatim substring of it. That is C's "owner-source receipt" built from a file the sweep can already read.
12. **B's hash-mismatch path writes an `answered` line that is not applied (A R1 on C-011).** Concession (Round 1). Write `flagged hash_mismatch` with the words and both hashes, no `answered` line.
13. **B's chat path takes an ask id chosen by the coordinator (implied by C R1 on C-012).** Defended. B's command refuses when the owner's record names a different code (`pointer_mismatch`) and, when it names none, closes only if exactly one entry is open in the whole ledger; otherwise it writes nothing and the coordinator must ask. The answer text is read from the record, never from an argument. Caveat from item 2: the coordinator's own transcript also receives Orca notices marked `human`/`typed`, so the chat closer must also apply the host-field filter of A's new evidence item 2 and refuse records matching known notice shapes; the owner-chat record itself remains the only evidence any variant can read today.
14. **No storage section, no fsync, no recovery (C R1; S-005, C-033, C-035).** Concession (Round 1). Take C's write contract (short-write loop, fsync, directory sync, never two locks) and A's `doctor` running C's evidence-preserving repair steps.
15. **B's damaged-`asks.json` rename still allows a repeat relay (C R1 on C-034).** Defended. A relay that does not happen breaks the 10-minute delivery limit (`WORKER-CONTRACT.md:154`); a repeat relay labelled `duplicate_possible` costs the owner one extra line. With worktree-local truth, the `asked:<ask_id>` line survives an `asks.json` loss, so the relay can check the ledger before resending, which removes most repeats without stopping delivery.
16. **B's root-cause RC-8 and RC-10 claims.** Not criticised; RC-8 is now measured (item 2). One correction to my own trace: RC-8 is broader than "the coordinator types copies": Orca's own orchestration notices, typed into terminals (I checked one coordinator transcript; A's tally covers 150 files, which I did not recount), pass `_is_human_reply` today, which contradicts `WORKER-CONTRACT.md:157` ("a coordinator message ... settle[s] nothing").

### Updated assessment of Variant A and Variant C

**Variant A.** A's Round 2 is the most useful document in the debate so far: it measured the origin question instead of arguing it, and its concessions (carrier, new asks, truncation, `ledger` key, relay) are the right ones. On storage A now beats B outright. With the cron root shown to be the master checkout, A's model (worktree-local source, byte mirror per source in the Coordinator checkout, copy each tick, one more copy at closeout) is the one that works on this host, provided the Coordinator checkout is found by branch, not by `ctx.root`. A's fold-side authority check (U-001), event registry (U-002) and never-empty reader stay the best parts of any variant. I disagree with A on one point: A's Round 2 table lists C-008 as B because "free-text worker replies only flag"; I agree with the outcome but note a code in a worker-session record proves origin no better than free text (Responses item 8), so the code's closing power is in chat and relay, not in worker sessions.

**Variant C.** C's central claim (a user record cannot prove a person typed it) is now a measured fact, not a caution, and it decides X-006, X-007, X-019 and C-013 for C's outcome. C's storage contract (fsync, directory sync, short writes, never two locks, refuse never truncate, 75 percent warning) and completeness rule ("a previously imported source that disappears is missing evidence") should be adopted whole. C's insistence on finding the one checkout on branch `Coordinator` (C-036) was right for a reason none of us knew in Round 1: the engine runs on the master checkout. Where C still loses: refusing appends after a torn tail (availability loss for owner answers); stopping relays on a damaged `asks.json` (breaks the delivery limit); requiring "direct reply context" that no transcript field supplies; and a `presented` receipt with no producer. C's "never commit" is half right: the fork is public (I confirmed visibility `PUBLIC`, and `git check-ignore` matches neither `.dev/decisions/x.jsonl` nor `.dev/decisions/rollup.jsonl`), so a push of owner answers must be blocked; a local commit on the `Coordinator` branch, which the owner asked for, is not a publication.

**Variant B after this round.** B's root-cause trace, carrier (`asks outstanding --if-changed` at the net-status moments), exit codes, plain-word flat envelope, readable `event_id`, record-read answer text, `q-` code, 15-minute rule replacement and three-layer authority proof survive. B's storage topology (roll-up-first truth) does not.

### New evidence (only if new)

1. **The engine tick runs on the master checkout, not the Coordinator checkout.** `crontab -l` holds `* * * * * ORCA_CLI_COMMAND=... /home/coder/.aidev/engine-venv/bin/superclaude engine tick --root /home/coder/workspaces/IronClaude`. `git -C /home/coder/workspaces/IronClaude branch --show-current` prints `master`, and `git worktree list` shows the `Coordinator` branch at `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. Consequences: (a) any design that writes the roll-up to `<ctx.root>/.dev/...` writes into the master checkout (B 3.3, and any reading of A or C that uses `ctx.root`); (b) the tick must find the Coordinator checkout by branch name through `git worktree list` (C-036), and refuse with a reason token when there is not exactly one; (c) truth must be local to each worktree so recording never depends on that lookup (C-001, X-005). This was B's own R1 risk, marked UNVERIFIED; it is now verified as a failure.
2. **Independent reproduction of A's origin finding in one file.** 58 Orca orchestration-notice records in one Coordinator transcript carry `origin.kind: "human"`, `promptSource: "typed"`, `turnOrigin: "human"`; their text begins with `\n`, which `_is_human_reply` strips at `sweep/asks.py:82` before the prefix test at `:83`. One record in the same file starting "This session is being continued" carries `turnOrigin: "scheduled"`, so the host does mark some automated input, as A said. I did not recount A's 150-file tally.
3. **Detector already merges a Dispatch question with its marker copy.** `sweep/asks.py:344-369`: a marker whose first line equals a Bash `orchestration ask` question in the same exchange (no human reply between) is dropped by `is_copy`, leaving the `tu:` id. This settles X-020 for A and B and removes C's correlation step.
4. **Visibility.** `gh repo view IronbellyOrg/IronClaude --json visibility` prints `PUBLIC` (A reported this; re-run here), and `git check-ignore` exits 1 for `.dev/decisions/x.jsonl` and `.dev/decisions/rollup.jsonl`, so nothing blocks committing or pushing owner answers today.

### Recommendation on each UNRESOLVED point

The 23 ids listed UNRESOLVED in `convergence-round-1.md`, contradictions first. Where I agree with A's Round 2 row I say so and add only what changes.

| ID | Recommended merged behavior | Source variant(s) |
|---|---|---|
| X-002 | Exempt only a turn started by an automated message or timer whose `asks outstanding --if-changed` exited 0 or 1 (exit 1: no decision text, no table). A person's request runs `asks outstanding` without `--if-changed`, always prints the full list, and the reply keeps ordinary DONE / NEXT formatting. Agree with A's Round 2 row; this is B 3.7 and section 6 word for word. | B (trigger and request path), C (failures excluded) |
| X-003 | Next append writes `\n` first, then appends `flagged torn_tail` naming the repaired line; an unparseable repaired line is one counted problem line. Safe because every line is validated before one write that carries its own `\n`, and the deterministic `event_id` folds a retried copy with the repaired fragment as one event. | A, B; A's `torn_tail` flag |
| X-004 | Never truncate owner words or questions. An event over the per-event cap is refused (`event_too_large`), the ask gets a flag naming the refusal, and caps warn at 75 percent. Cap sizes are set by the plan's measurement, not fixed here. | B, C |
| X-007 | In a worker session, no free-text record closes anything in v1, even with one open ask and even when it names a `q-` code; it writes `flagged` (`unverified_source`) holding the words and the candidate set. A record ending in `?` or a nudge from `_NUDGES` is never a candidate. One owner chat message naming the question closes it with `match: confirmed`. Selection `tool_result` still closes. Revisit only when the host writes an origin field that separates typed keys from `orca terminal send`. | C (outcome), A (flag and confirm route), A R2 (`?` rule) |
| X-010 | The coordinator commits the Coordinator checkout's `.dev/decisions/` with its next local commit (owner asked for the roll-up "in the Coordinator branch"). No ledger code stages, commits or pushes. Files 0600, folders 0700. Because the fork is public, a pre-push hook refuses any push of a ref that contains `.dev/decisions/` unless the owner gives a go; worktree source files stay untracked by rule and A's pre-commit warning flags them if staged. | B (local commit), C (privacy, 0600), A (U-010), new evidence 4 |
| X-012 | A new ask changes the fingerprint and prints the list at the next automated check. The `[ASK-RELAY]` notice is delivery, not presentation. | B, C |
| X-013 | Flat envelope `v, event, event_id, ask_id, at, by`; plain-word fields (`question`, `answer`, `channel`, `options`). One nested `evidence` object only on closing and flag events. No hashed `event_id`, no UUID worktree id. | B (names, envelope), A (flatness) |
| X-014 | The style edit adds a fifth sub-bullet; fix B 3.7's "sixth". | A, C (B's section 7 already right) |
| X-020 | Reuse detector ids as built; the Dispatch question and its marker copy already share the `tu:` id through `is_copy` (`sweep/asks.py:344-369`). No new correlation. | A, B (C conceded) |
| A-004 | See shared assumptions below: change decision in code (`--if-changed`, fingerprint per root, exit 0/1/3), run at the net-status moments named in `WORKER-CONTRACT.md:165`, replace the 15-minute re-report sentence at `:157`, live falsifier before release. | B; A's transcript-checked view id as later upgrade |
| A-007 | State the bound in the spec: a worker-session reply is observed within one sweep cadence (300 s, `sweep-engine.md:51`) after a sweep that ends `success` or `degraded`; every view prints the scan time it rests on and labels incomplete coverage. Chat, relay and dashboard closers write immediately. Since worker-session replies only flag in v1 (X-007), the lag affects flag display, not closure. | C (bound, labels), A and B (immediate CLI closers) |
| C-005 | Source `<worktree>/.dev/decisions/<worktree-name>.jsonl` (unique names, B and A). Roll-up is the folder `.dev/decisions/` in the checkout on branch `Coordinator`, holding one byte mirror per source plus `Coordinator.jsonl` for events the coordinator writes itself (chat, relay, withdrawals). The fold reads every file in that folder. CHANGED from B's single `rollup.jsonl`: a byte mirror needs no merge or dedupe. | A (mirror folder), A and B (names) |
| C-006 | The asks module copies each grown source over its mirror each tick after a prefix check (`mirror_diverged` flag otherwise), locating the Coordinator checkout by branch through `git worktree list`, never `ctx.root`; with no such checkout or more than one, it copies nothing and reports a reason token. `/sc:closeout` copies once more and refuses to retire while source and mirror differ. A vanished source whose mirror exists is "missing evidence". | A (tick and closeout copy), C (Coordinator lookup, completeness), new evidence 1 |
| C-008 | Order: (1) selection `tool_result`; (2) chat or relay closer with the owner's own coordinator-transcript record, ask named by `q-` code or full id, record checked against the code when it names one; (3) worker-session text, coded or not, only flags (X-007), with the candidate set from A's window (asks after the previous human record and before the reply). | B (code, chat rule), A (window), C (outcome) |
| C-011 | `flagged hash_mismatch` holding the words and both hashes; no `answered` line. A changed question under one ask id is a conflict needing a new ask id. | A, C |
| C-014 | A Dispatch `tool_result` never closes. The coordinator records the owner's chat words with the chat closer before it replies to the Dispatch ask. | A, B |
| C-015 | Withdrawal needs the owner's own record naming the question (code or id), through chat or relay with the same evidence rule as an answer, plus `reason`; an answer arriving after a withdrawal is flagged as a terminal-state conflict and changes nothing. | C (naming, conflict), B (reason, channels) |
| C-019 | v1 stores the fingerprint when the command prints (exit 0). Mailbox acceptance never counts as presentation. Named upgrade: A's transcript-checked view id (store only when an assistant record in the coordinator's transcript holds that id). | B; A (upgrade); C (principle) |
| C-021 | Rewrite `pragmatic.md:41` to name two exceptions, rename the six `Except for the sweep chat-summary exception above` qualifiers, update the test's qualifier constant, and extend the existing sweep test to pin one bullet with five sub-bullets. | A (rename list), B (extend existing test) |
| C-031 | As X-003. | A, B |
| C-038 | B's three-layer proof (static grep of closing writers, property test over every injected prefix, nudge and Orca notice shape, fold test of non-closing events) plus a fixture copied from the real notice shape (leading `\n`, `origin.kind: human`, `promptSource: typed`) that must never close; C's crash injection at each write boundary; A's 4-process append load; a test that the tick never writes a mirror under `ctx.root` unless it is the checkout on branch `Coordinator`, and refuses with a reason token when zero or two checkouts are on that branch. | B, C, A, new evidence 1 |
| S-007 | Numbered risk rows, each probability labelled a design estimate. | A and B numbering, C label |
| S-010 | One full valid one-line example per event type, generated by the test fixture so hashes are real. | A, B examples; C's placeholder point |

### Shared assumptions revisited

- **A-004 (the coordinator model runs the view command and prints exactly its output). Round 1: QUALIFY, winner B. Now: QUALIFY, winner B, higher confidence.** No variant can make a model print text; what code can do is take every decision away from the model except "print what the command printed". Merged design: (1) `superclaude asks outstanding --if-changed` folds the mirror folder, compares a fingerprint over open entries (ask id, question hash, status, sorted flags; no age, no scan time) with the stored one, and exits 0 changed (prints the list, stores the fingerprint), 1 unchanged (prints nothing), 3 damaged (prints the damage line, stores nothing); (2) the stored fingerprint lives per root under `$XDG_STATE_HOME/superclaude/engine/<root-key>/` or keyed by the Coordinator checkout path, never in one global file (my concession on X-018); (3) `WORKER-CONTRACT.md:165` adds this command to the start, wake and wait-timeout moments where `asks net-status` already runs; (4) the sentence "A pending ask is re-reported every 15 minutes" (`WORKER-CONTRACT.md:157`) is replaced in the same change, with the owner's go, or the contract orders the repetition the owner wants gone; (5) B's live falsifier runs before release: two runs in a live coordinator print once. A's transcript-checked view id is the named upgrade that would give C's presentation receipt a producer. Source: B, with A's upgrade and C's principle that mailbox acceptance is not presentation.
- **A-007 (up to one tick of lag is acceptable). Round 1: QUALIFY, TIE. Now: REJECT as an unstated assumption, winner C.** "Acceptable" with no bound is not a requirement. The merged spec states the bound (one 300 s cadence after a `success` or `degraded` sweep), prints the scan time on every view, labels incomplete coverage, and makes every CLI closer write at once. The stakes are lower than in Round 1: with X-007 resolved, worker-session replies only flag, so the lag delays a flag, not a closure; the owner's chat answer, which closes, has no tick lag.
- **A-001 (sidecar flock plus one write is safe). No change: QUALIFY.** Add one point from new evidence 1: the tick writes into the Coordinator checkout and into each worktree from a worker whose working folder is `/` (`sweep-engine.md:31`), so every write path must be absolute and resolved, which C-036 already requires.
- **A-002 (ask id stable). No change: QUALIFY.** New evidence 3 narrows it: the Dispatch/marker pair already shares one id.
- **A-003 (no in-ledger correction). No change: REJECT.** Adopt A's Round 2 `corrected` event in the closed status set, written only from the owner's own record naming the question; the wrong closure stays as history; a changed question is a new ask (C).
- **A-005 (zero-text reply allowed). No change: QUALIFY**, B's live check with an owner-chosen fallback word.
- **A-006 (record times exist and compare). No change: REJECT**, null plus reason (C).
- **SA-4 (code can tell a person's record from injected text). Changed to false on this host** (Responses item 2, new evidence 2).
- **SA-6 (writer knows the Coordinator checkout path). Changed to false as stated by B** (new evidence 1); true only if the tick looks the checkout up by branch.

### Point stance table

| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 60 | Commit pin `checked_at` makes every citation re-checkable. |
| S-002 | A | 55 | Skeleton with both Storage section and Test plan; B lacks storage. |
| S-003 | B | 65 | "Falsified by" clause; B's own R1 falsifier caught its storage flaw. |
| S-004 | B | 80 | RC trace; RC-8 now measured on real transcripts. |
| S-005 | A | 55 | Labelled storage sub-rules; C fuller but flat; B has none. |
| S-006 | A | 55 | "Ties to" column maps requirements to REQ ids. |
| S-007 | C | 55 | CHANGED: "estimates" label is substance; numbering trivial to add. |
| S-008 | A | 60 | Invariants stated as test assertions plus edge table. |
| S-009 | A | 55 | Named files plus runnable acceptance checks per requirement. |
| S-010 | TIE | 60 | A=B full examples; merge generates real hashes from fixtures. |
| S-011 | A | 60 | Each open item names exactly what it blocks. |
| S-012 | B | 70 | file:line on nearly every claim, inline UNVERIFIED markers. |
| C-001 | C | 65 | CHANGED: cron root is master checkout; worktree-local truth never depends on Coordinator lookup. |
| C-002 | A | 65 | Closed status set plus open annotations; `corrected` fits version rule. |
| C-003 | B | 60 | Flat plain-word envelope; A conceded names. |
| C-004 | B | 55 | Readable deterministic event_id; add C's same-key-different-body conflict. |
| C-005 | A | 60 | CHANGED: worktree truth makes byte mirrors simplest; no merge or dedupe. |
| C-006 | A | 60 | CHANGED: B's roll-up-first fails, cron root is master; tick plus closeout copy. |
| C-007 | B | 60 | Local commit on Coordinator; fork PUBLIC, so push blocked without owner go. |
| C-008 | B | 55 | Code plus record-read chat closer; worker text only flags. |
| C-009 | B | 65 | Short code quotable by owner; full ids are not. |
| C-010 | B | 55 | Each named code closes its own ask in chat. |
| C-011 | A | 60 | Flag holds words and hashes; no unapplied `answered` line. |
| C-012 | B | 55 | Text read from record; relay must also cite owner's coordinator record. |
| C-013 | A | 65 | O-1 answered "cannot tell apart"; A's flag-and-confirm route applies. |
| C-014 | A | 55 | Same rule as B plus chat-closer step before Dispatch reply. |
| C-015 | C | 55 | CHANGED: owner names question; answer after withdrawal is flagged conflict. |
| C-016 | A | 55 | First wins plus owner flag-resolution `match: confirmed`. |
| C-017 | B | 75 | `sweep-engine.md:9`: watcher's first scan "never complete on this host". |
| C-018 | C | 55 | CHANGED: C's hash includes question content and excludes age and scan time. |
| C-019 | B | 55 | Only store-on-print is producible in v1; mailbox never counts. |
| C-020 | C | 70 | Empty state accepted silently; B's notice conceded. |
| C-021 | A | 65 | Six sweep-only qualifiers would contradict a second exception. |
| C-022 | B | 65 | Automated turn only; person requests print list ordinarily. |
| C-023 | B | 55 | Extending `superclaude asks` avoids a second command group. |
| C-024 | A | 55 | One versioned view function; add C's completeness fields. |
| C-025 | C | 55 | Idempotent response_id and distinct refusal results. |
| C-026 | B | 55 | Provisional nullable fields fit unlanded 917; add failed status. |
| C-027 | A | 65 | Hiding Decide output protects human-time measurement. |
| C-028 | C | 60 | Issue 1298 is plain-language documents; later `classified` event. |
| C-029 | C | 65 | Null plus reason, never discovery time, no clamping. |
| C-030 | C | 60 | Refuse never truncate; 75 percent warning. |
| C-031 | A | 55 | CHANGED: newline first plus `torn_tail` flag; retry key makes it safe. |
| C-032 | A | 60 | Reader keeps reading, names damage, never empty; B conceded. |
| C-033 | C | 55 | CHANGED: C's evidence-preserving replace-and-replay; A's doctor runs it. |
| C-034 | B | 60 | Rename keeps evidence and keeps delivery within 10-minute limit. |
| C-035 | C | 60 | fsync, directory sync, short writes, never two locks. |
| C-036 | C | 70 | Find Coordinator checkout by branch; cron root is master checkout. |
| C-037 | B | 65 | `WORKER-CONTRACT.md:157` 15-minute re-report contradicts change-only view. |
| C-038 | B | 60 | Three-layer proof plus real Orca-notice fixture that must never close. |
| X-001 | C | 70 | No automatic empty notice; B conceded. |
| X-002 | B | 65 | CHANGED: B 3.7 automated trigger; request prints full list ordinarily. |
| X-003 | A | 55 | CHANGED: newline-first keeps recording; `torn_tail` flag makes repair visible. |
| X-004 | C | 65 | CHANGED: same refusal as B plus warning thresholds. |
| X-005 | C | 65 | CHANGED: cron root is master; roll-up-first truth cannot record here. |
| X-006 | C | 90 | 58 Orca notices in one file recorded `human`/`typed`; predicate accepts them. |
| X-007 | C | 60 | CHANGED: unprovable origin, so worker free text only flags; A's confirm route. |
| X-008 | B | 75 | Watcher unseeded as a standing condition (`sweep-engine.md:9`). |
| X-009 | C | 60 | Relay allowed but must cite owner's own coordinator-transcript record. |
| X-010 | B | 60 | CHANGED: local Coordinator commit per owner; public fork means push guard. |
| X-011 | C | 70 | Issue 1298 title is plain-language documents. |
| X-012 | B | 65 | CHANGED: new ask changes fingerprint; B's command is the adopted carrier. |
| X-013 | B | 65 | CHANGED: flat plain-word keys meet minimal syntax; A conceded names. |
| X-014 | TIE | 80 | A=C; B's "sixth" is a typo, "fifth" correct per `pragmatic.md:41`. |
| X-015 | C | 55 | C names a mechanism; merge adds owner-only `corrected` event. |
| X-016 | B | 55 | Stages nothing; A contradicts itself on tracked files. |
| X-017 | B | 65 | B's fingerprint drives `--if-changed`; A's had no consumer. |
| X-018 | C | 60 | View state must be per root; B's global file conceded. |
| X-019 | C | 65 | CHANGED: prefix cannot prove origin; Orca notices pass unprefixed. |
| X-020 | A | 60 | CHANGED: `is_copy` keeps `tu:` id (`sweep/asks.py:344-369`); B identical. |
| X-021 | C | 60 | CHANGED: discover sources from registered worktrees, not asks.json keys. |
| A-001 | C | 60 | Local disk, fsync, short writes, bounded lock, absolute paths. |
| A-002 | C | 55 | Changed body under one id is a conflict needing new id. |
| A-003 | C | 55 | C names a mechanism; merge adds owner-only `corrected` event. |
| A-004 | B | 65 | Change decision in code via exit codes at net-status moments. |
| A-005 | B | 70 | Only B flags zero-text reply UNVERIFIED with live check. |
| A-006 | C | 65 | Null plus reason when time missing or negative. |
| A-007 | C | 60 | CHANGED: bound 300 s stated, scan time shown, CLI closers immediate. |

### Variant C Advocate

## Round 2: Advocate for Variant C

### Responses to criticisms

All named commands, event fields and recovery steps below are proposed merged behavior, not shipped capabilities. A fold means the reader that rebuilds question status from saved events. The supplied comparison defines the point identifiers used in the tables.

1. **Automatic worker answers remain open, so Variant C misses the main success criterion. -> Concession on readiness, not on accepting false consent.** Both rebuttals now agree that terminal input cannot prove human origin. I independently checked one orchestration notice in the exact Coordinator transcript they named: its origin says human and its prompt source says typed. I did not repeat their transcript tallies. Keeping that record open is correct; calling the entire answer-closure requirement complete would be false. Ship independent question capture and history reading only as partial delivery until the answer route passes its origin test. An explicit confirmation route is useful, but needs the same origin check.

2. **Variant C's direct-reply context has no demonstrated transcript field. -> Concession.** Remove that undefined fallback from the first version. Require a question pointer plus verified answer origin for closure; otherwise preserve a candidate and ask for explicit confirmation. Adopt Variant B's short question code for usability, but refuse a code matching several questions and allow the full identity instead. A code identifies a question, not its author.

3. **Deciding whether text answers or asks for context requires judgment. -> Concession on automatic classification.** Do not introduce a model call or pretend a punctuation rule proves intent. The proposed rule from both rebuttals, rejecting anything ending in a question mark, rejects an answer such as “Yes, use it. When will it ship?” and misses a context request such as “Explain the tradeoff.” These are counterexamples to the proposed rule, not observed incidents. Unstructured text without an explicit binding stays a candidate. Structured responses can provide separate answer and follow-up fields.

4. **Dispatch identity is backwards in Variant C. -> Concession, already made in Round 1.** The detector suppresses the marker copy and keeps the tool-use identity, including when the Dispatch ask was answered. That is explicit in /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:344-370. Reuse it without a new correlation feature. The three identity constructors alone did not establish missing deduplication.

5. **Refusing every append after a torn tail loses later answers. -> Partial concession, with a narrower recovery rule.** A complete, schema-valid final object whose only missing byte is its newline can be recovered under the lock after preserving the original, checking its key, authority and preceding history, then synchronizing it before success. This relaxes Variant C's absolute refusal. However, a deterministic key prevents duplicates; it does not prove that arbitrary damaged bytes were validated by the old writer, that synchronization succeeded, or that the caller will retry. Do not blindly add a newline and accept the result. A genuinely incomplete object requires preserved-evidence repair and replay from source. Recovery should be executable by the repair tool, not necessarily require the owner to edit files.

6. **Variant C hides every decision after one damaged line. -> Concession on presentation; reject trusting the unknown history.** Adopt Variant A's diagnostic reader: retain verified earlier rows, show readable later evidence separately, name the damage and never return empty success. But an unreadable earlier line could contain a withdrawal, answer or correction. Skipping it and applying a later closure cannot establish first-valid-answer order. Mark the damaged source's affected status uncertain, block its authoritative closures and replication completion, and leave healthy sources usable. Preserve new source inputs for repair rather than acknowledge them as accepted answers.

7. **Variant C stops all relays when the delivery index breaks. -> Concession, with an honest duplicate warning.** The contract requires an owner-visible relay within ten minutes, fifteen when degraded, and suppresses polling only while a durable receipt exists (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md:154-156). Adopt Variant B's preserved damaged copy and explicit recovery before resuming delivery, keeping uncertain sends uncertain. An `asked` event proves observation, not successful delivery. Variant B's rebuttal cannot use that event alone to suppress “most repeats.” Only a separately verified delivery receipt justifies suppression. No answer status changes during this recovery.

8. **Variant C's import depends on a coordinator remembering to run it. -> Concession.** Adopt Variant A's scheduled byte mirrors within the existing asks module, plus a final checked copy before ordinary retirement. Preserve Variant C's local-first acceptance, missing-source warning and exact Coordinator-branch lookup. I checked the installed cron root and registered branches: the engine checkout and Coordinator checkout differ, as Variant B reported. Recording must not depend on either replication or a coordinator turn.

9. **Variant C's same filename creates branch conflicts. -> Conditional concession.** The conflict argument assumes source files are committed, which Variant C forbids automatically. Nevertheless, Variant A's distinct source names and folder of byte mirrors are simpler than merging numbered imports. Adopt that layout, preserve source identity in the records, and detect filename collisions rather than assuming names are permanent identities.

10. **Variant C forbids a roll-up saved on the Coordinator branch. -> Concession on the local commit distinction.** Its wording forbids automatic commits, not an explicitly authorized local commit. The seed asks for a roll-up “in the `Coordinator` branch.” Adopt a local Coordinator-branch commit under the existing commit authority; no ledger operation stages, commits or pushes. Keep source files out of feature commits. Publication is a separate boundary: private file permissions do not protect words once committed and pushed. Both rebuttals report public visibility; I did not independently query visibility, so the recommendation does not depend on that claim. Require outbound-history inspection regardless of repository visibility.

11. **Variant C has no named command surface. -> Concession.** Extend the existing asks command group as Variant B proposes. Name and test the outstanding-view, answer, withdrawal, replication and repair operations in the plan. Do not build Variant A's second command package just to obtain those names.

12. **Variant C's record format is too large. -> Concession on encoding, not necessary checks.** Use Variant B's plain-word flat envelope and readable retry keys; add Variant C's same-key/different-body conflict check. Keep one evidence object for answers and candidate flags. Remove the mandatory nested data object, opaque hashed event identity and separate UUID when registered source identity suffices. Include the flag reason and question identity in flag keys. Move external pipeline-specific fields into optional, versioned adapter data.

13. **The change-only carrier never seeds and excludes terminal asks. -> Concession.** Use Variant B's command at existing coordinator check moments, not the watcher. This also removes Variant C's ownership conflict: the current watcher file has the engine tick as its single writer (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/coord_watch/state.py:3-5). The command gets separate, per-project/Run presentation state; it never writes the watcher file. No second timer or wake is added.

14. **Variant C requires a visible-presentation receipt with no producer. -> Concession on the claimed receipt, not on store-on-print.** Define the achievable boundary as owner-facing assistant output recorded in the coordinator conversation, not proof that a person viewed pixels. Use the transcript-checked view identity suggested by Variant A's rebuttal, binding it to the actual rendered list as well as the conversation. It is a proposed producer that must be implemented and tested. Command stdout and mailbox acceptance do not prove that output. Until confirmation, retain a pending presentation; do not permanently suppress an unseen list. I reject postponing this distinction while naming the state “last shown.”

15. **Variant C leaves the repeat-every-fifteen-minutes rule intact. -> Full concession.** Replace both the prose and the state-table repeat instruction in the same scoped contract change. They remain explicit at /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md:157 and :183. Preserve unrelated permission-prompt and escalation rules. Adopt Variant B's fix, not a general coordinator exemption.

16. **Variant C cannot compute human latency from one answer record. -> Full concession.** Copy the trusted question creation time onto the accepted answer, alongside the original answer time and a nullable checked duration. Variant A supplies the self-contained record; Variant C supplies null plus a reason for missing times or clock skew. Never substitute discovery time.

17. **Variant C cannot correct a false closure. -> Full concession.** A new question does not repair the old historical claim. Adopt Variant A's rebuttal: an owner-authorized correction event names the erroneous event and intended resulting state, preserves the original evidence, and is validated by the reader as well as writer. A changed question still gets a new identity. Explicit confirmation of an ambiguous candidate is a different operation, not a correction.

18. **Variant C's relay rule is too broad in its Run-ownership restriction. -> Concession on scope.** Apply the narrower Run and reply-route requirements only where the worker contract requires them, particularly Rulings and plan approval. General ledger answers do not invent a new approval route. Variant B now accepts the important part of Variant C: re-read the original owner input, not just the worker's relayed copy. A coordinator name is not human-origin proof.

19. **Variant C over-specifies future Decide data and cannot append late results to a retired source. -> Concession.** Use Variant B's optional adapter fields, with Variant C's stable attempt identity, failure status and missing-not-zero measurements. After retirement, a recommendation may be a non-closing annotation in the Coordinator's own source file, linked to the retained question identity and hash. Never edit a source mirror or resurrect a retired source. This keeps late comparison data without creating another answer authority.

20. **Variant C's examples, conflict preservation, scale target and process note are unfinished. -> Concession.** Generate full valid example records from fixtures. Make the repair operation own a private, bounded evidence copy and stable retry identity; it reports its location and never treats it as accepted history. Number estimated risks, remove the edit-refusal process note, and measure the actual workload before choosing caps or promising five-second performance. None of these design documents is a performance result.

21. **Variant C lacks read-time authority checks and an extension policy. -> Concession.** Adopt Variant A's closed set of status-changing events and open, non-closing annotations. Both writer and reader validate origin, question hash, authority and scope. Unknown status-changing semantics prevent a complete authoritative fold; unknown harmless annotations remain preserved. The strict rule applies to closing meaning, not every new optional field.

22. **The rebuttals now offer chat confirmation as a complete origin fix. -> Counter-evidence.** My sampled injected notice is in the Coordinator transcript itself, not just a worker transcript. The checked rejection predicate at /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:76-85 does not authenticate an author. Moving an unproved record to a coordinator, adding a question code, or reading it twice does not change that. Retain the explicit confirmation route, but require trusted input-origin evidence there too. Without it, automatic text closure remains a declared release blocker across chat, worker and relay routes; a deny-list is mitigation only.

### Updated assessment of Variant A and Variant B

**Variant A is now the best source for the event reader and replication layout, not the whole feature.** Its rebuttal correctly accepts local-first recording, new questions as changes, exact text without truncation, safe source discovery, relay support and Variant B's existing-command integration. Its read-time authority table and distinction between status-changing events and annotations remain important. I now prefer its folder of byte mirrors over Variant C's merged import stream. Its recovery defense is valid for a fully revalidated complete tail object, but does not justify accepting arbitrary corrupt history. Its proposed punctuation test is not a reliable answer test.

**Variant B is now the best source for command integration and the contract repair, not central answer storage.** Its rebuttal gives up central-first writes after checking the actual cron root, and I independently confirmed the different engine and Coordinator checkouts. Its plain-word fields, short question codes, source-record text reads, explicit damaged-read result and replacement of the repeated-report rule are stronger than Variant C's original integration details. Keep its root-cause trace and tests that can disprove each choice. A short code still needs a collision refusal, and a saved question event is not a delivery receipt.

**Both defenses improve the merged design, but two safety gaps remain.** First, neither proves human origin for the Coordinator's own text records, so a confirmation in that same untrusted channel is not a machine-checked solution. Second, saving a fingerprint when a tool prints can suppress output the person never received. Variant A's suggested transcript confirmation is a concrete path toward solving the second gap; it should be tested before claiming reliable suppression, not left as an optional future improvement. I narrow Variant C's original claim from visible rendering to recorded owner-facing output, which can actually have a producer.

**The recommended base is a hybrid.** Use Variant B's asks commands and existing check moments, Variant A's event registry, read-time checks and scheduled byte mirrors, and Variant C's origin boundary, durable local writes, completeness reporting, dashboard retry contract and honest time handling. Do not declare all-channel automatic closure complete while its input proof is missing. This is a release gap, not permission to lower the no-automated-consent requirement.

### New evidence (only if new)

1. **The weak human test also controls how far backward evidence is read.** The backward transcript reader stops when that test finds a reply (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/probes.py:1008-1014). The same test marks a cut transcript's ask coverage known (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/probes.py:949-965). This is an additional dependency beyond the closing predicate discussed in Round 1. If an injected notice passes, earlier unanswered evidence can be outside the returned tail while coverage appears known. Conversely, even a real human reply is not a safe stop boundary for the new ledger if an earlier question remained ambiguous. The merge must not infer complete ledger coverage from the old settle-all boundary. Add an integration test with an earlier unresolved question before a later unrelated reply. This is a code-derived failure mode, not a replayed live incident; changing file-only detection remains out of scope.

2. **A degraded sweep is explicitly allowed to have incomplete ask coverage.** The sweep emits an incomplete-coverage reason while still returning an otherwise usable result (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/module.py:330-347). The engine passes degraded results to dependent modules (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/engine/worker.py:164-173); it skips a dependent when its needed output is absent (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/engine/worker.py:223-237). Therefore the rebuttals' “success or degraded” condition cannot prove that a particular worker answer will be observed within one tick. State coverage and elapsed-time guarantees separately. Healthy cadence is not a guarantee over a missing source.

3. **Selection-result correlation alone does not prove an answer in the current code.** The selection detector puts every user-record tool-result identity into its answered set, without checking an error flag or answer content (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:155-172). The rebuttals preserve “selection tool result still closes” too broadly. The new answer writer must validate a successful result from the expected human-selection path and its actual selected answer, not copy the detector's existence test. An error-result fixture should remain open. I did not execute that fixture or prove the live host's selection-origin guarantees.

4. **Coordinator discovery needs an explicit integration change, not only a path substitution.** The asks module's current Git policy templates contain origin lookup but not worktree enumeration (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/policy.py:19-30). The comments identify the Git check as static, not runtime enforcement. A merged implementation using registered Git worktrees must add the exact read to the call-site inventory and its policy tests, or reuse an already approved supplied registry without introducing that call. This is a missing integration step, not a claim that the current runtime policy already rejects it.

Corroboration, not additional discoveries: I rechecked the installed cron root, the registered Coordinator branch location, and one injected Coordinator-transcript notice reported by the other rebuttals. The first metadata-only query did not associate origin with a notice and was insufficient; the second selected a notice explicitly and confirmed human/typed metadata. I did not repeat the large transcript tallies, inspect the current watcher state, query repository visibility, or exercise origin or presentation adapters. The source reads show no such producer in the checked paths; they do not prove that no host extension could ever provide one.

### Recommendation on each UNRESOLVED point

These are the 23 unresolved points in the supplied convergence file. A source entry credits a proposed design, not working code. All publication guards, repair commands and output-confirmation mechanisms mentioned here would need implementation and tests.

| ID | Recommended merged behavior | Source variant(s) |
|---|---|---|
| X-002 | Exempt only a successful automatic decision-check turn with an independently established coordination assignment. An unchanged or empty check emits nothing. A person-requested view always returns the list, even unchanged, using ordinary reply formatting. Errors and incomplete evidence remain ordinary error reports. | B and C |
| X-003 | Do not blindly append a newline. Preserve the original; under the lock, revalidate the complete prefix and final object, its retry key, authority and hash. If only the newline is missing, recover and synchronize the object, then record the recovery. Otherwise use validated replacement and source replay. Never infer authority from a duplicate key alone. | C preservation and validation, A and B complete-tail availability |
| X-004 | Keep exact question and answer text. Refuse over-limit input with a retryable source reference and explicit size; never truncate accepted evidence. Warn before file caps. Measure caps in the plan instead of treating any variant's chosen number as proven. | B and C, with C's early warning |
| X-007 | Worker text, including a short code, is only candidate evidence until human origin is proved. Remove the undefined direct-reply fallback and punctuation-based answer test. An explicit owner confirmation names the question and must pass the same origin check, including in coordinator chat. Otherwise the question stays open and flagged. | C trust boundary, A confirmation route, B usable codes |
| X-010 | Retain a private roll-up in the Coordinator checkout and commit it locally under existing scoped commit authority, as requested. No ledger code stages, commits or pushes. Keep worktree source logs out of feature commits. Before any publication, inspect outgoing history and require the applicable explicit approval for answer-bearing records. A proposed push guard is defense in depth, not existing enforcement. | B local-commit distinction, C privacy, A proposed warning |
| X-012 | Include newly outstanding questions in the content fingerprint. Delivery to a coordinator mailbox is not confirmation that the person received the current list. If the exact same list was already emitted in owner-facing output, its checked presentation can satisfy the pending view. | B and C change rule, C confirmation rule |
| X-013 | Use B's flat plain-word envelope and readable stable event keys, plus a bounded evidence object where necessary. Preserve C's same-key/different-body refusal. Keep source identity, expected question hash, exact answer source and timestamps; drop redundant nesting and mandatory hashed event identities. | B encoding, A extension discipline, C validation |
| X-014 | Add the fifth sub-bullet and update the primary sentence and all sweep-only qualifiers. Do not preserve B's conflicting “sixth” wording. | A and C, corrected B |
| X-020 | Keep the detector's canonical tool-use identity after its existing marker-copy suppression. Do not introduce a second correlation step or require the marker identity to win. A Dispatch reply itself is still not owner consent. | A and B, C's explicit concession |
| A-004 | Put list comparison, durable pending state and suppression in the proposed asks view command, run at existing coordinator check moments. Advance nonempty last-shown state only after a subsequent check verifies the actual owner-facing assistant output for that view and rendered-list hash in the bound conversation. Command printing only marks pending. Empty lists are accepted silently. Prove this in live start, wake, retry and restart cases; prompts alone are not enforcement. | B carrier and check moments, C pending confirmation, A transcript-confirmation proposal |
| A-007 | Separate source observation, local answer commit, replication and presentation times. For a healthy continuously running host with readable complete source coverage, propose a measured 600-second maximum from worker input to durable candidate observation; include scheduling and module work, not just the 300-second cadence. Direct authenticated closers commit during their call. On degraded or missing coverage give the last observed time and a stale warning, not the healthy guarantee. Refresh readable local sources before rendering. Treat 600 seconds as a proposed acceptance target, not measured performance or permission to call an old view current. | C explicit freshness requirement, A and B immediate closer paths; new timing evidence |
| C-005 | Adopt A's distinct source filenames and Coordinator folder of byte mirrors, with one separate Coordinator source file for its own events. Bind each mirror to source identity and refuse filename reuse for a different source. A single shared reader folds the folder; consumers do not invent separate history stores. | A layout, C identity checks |
| C-006 | The existing asks module copies validated grown source prefixes each tick, after releasing the source lock and taking the destination lock. Find exactly one same-project Coordinator checkout by registered branch, never assume the tick root is it. Preserve a divergent mirror and report failure. Final closeout requires a durable equal copy before authorized retirement. A recorded equal-copy retirement is complete retained history; unexplained disappearance is incomplete evidence. Local recording never waits for replication. | A scheduled mirrors, C lookup, locking and completeness, B verified root correction |
| C-008 | First require valid answer origin and successful channel evidence. Match by tool correlation for a validated human selection, or an explicit question code/full identity with the expected hash. Short-code collisions refuse. Worker free text forms candidates only; a sole open ask does not prove intent. For several questions require explicit per-question bindings and exact answer spans or separate response records, not inferred agreement with every mentioned code. | B pointer usability and source reads, C authority and mapping, A confirmation path |
| C-011 | Write a non-closing mismatch flag preserving exact source evidence and both question hashes. Do not write an answer event known to be inapplicable. Changed question content under the same identity is a conflict requiring a new question identity. | A flag-only rule, C conflict handling |
| C-014 | A Dispatch tool result is never a human answer. Record verified original owner evidence through the authorized closer before sending the existing Dispatch reply. Keep the detector's canonical identity. | A explicit path, B same boundary, C origin requirement |
| C-015 | Withdrawal requires verified owner evidence explicitly naming the question and current hash, with exact reason and source time. Support eligible chat, relay and released dashboard routes without widening narrower approval rules. A later answer is a non-closing terminal-state conflict unless an independently authorized correction changes the state. | C scope and conflict rules, B reason and channel coverage, A correction proposal |
| C-019 | Use a durable pending view with conversation identity and rendered-list hash. A checker verifies matching owner-facing assistant output before advancing nonempty last-shown state. It does not prove screen visibility or that the person read it. If the host cannot provide that record, report output confirmation unavailable and keep the view pending; do not rename tool stdout as presentation. | C boundary, A concrete producer proposal, B command carrier |
| C-021 | Keep the existing sweep exception unchanged in eligibility. Add only the successful automatic decision-check exception, update all six sweep-only qualifiers, and extend the existing style tests to pin both exceptions and five sub-bullets. Requests, workers, ordinary conversation and failures remain ordinary. | A exact cross-reference inventory, C narrow conditions, B existing tests |
| C-031 | Use the controlled recovery described for the torn-tail contradiction above. Invalid bytes remain evidence; a validated complete object can be recovered and synchronized rather than block all future recording. Damage earlier in the history still prevents authoritative first-answer decisions until repair. | C evidence preservation, A and B availability, hybrid validation |
| C-038 | Combine B's non-consent proof at writer and reader boundaries, C's crash/short-write/retry tests and A's concurrent append tests. Add unprefixed notices in both worker and coordinator chat, failed selection results, an unresolved ask before a later reply beyond the initial tail, damaged-history ordering, short-code collisions, wrong tick-root replication, and output-confirmation loss. Benchmark before claiming latency or capacity. | B proof structure, C failure tests, A load tests, new evidence |
| S-007 | Number risk rows and label probabilities as design estimates, not measured rates. Include readiness gaps for origin, recorded output and per-source coverage. | A and B numbering, C honest estimates |
| S-010 | Generate a complete valid single-line fixture for every event type, including correction and relevant failure annotations. Validate real hashes and retry keys; remove placeholder hashes and missing envelopes. | A and B full examples, C validation requirement |

The nonempty presentation recommendations deliberately reject both rebuttals' store-on-print shortcut. The text-answer recommendations deliberately reject treating a second coordinator-transcript reference as independent proof of human origin. Both gaps must stay visible in the merged plan.

### Shared assumptions revisited
A-001 QUALIFY - Every writer must share the local-filesystem lock, handle short writes and synchronize before success; crash tests must establish durability.
A-002 QUALIFY - Reuse detector-canonical identity and existing copy suppression; changed question content requires a new identity, and short-code collisions must refuse.
A-003 REJECT - Owner-authorized corrections must name the erroneous event and intended state, preserve evidence, and pass reader validation; new questions cannot repair history.
A-004 QUALIFY - Use the asks command at existing checks; nonempty suppression requires transcript-verified owner-facing output matching the pending view and rendered-list hash.
A-005 QUALIFY - Successful automatic checks must support silence; verify live unchanged and empty turns before release, while requests and failures retain ordinary replies.
A-006 REJECT - Preserve question and answer times together; missing or inconsistent times produce null duration with a reason, never discovery-time substitution.
A-007 REJECT - Propose a measured 600-second healthy observation limit; separate observation, commit, replication and presentation, refresh local sources, and label degraded coverage stale.

### Point stance table
| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 90 | Metadata pins the checked commit without changing ledger syntax. |
| S-002 | TIE | 95 | All cover the requested design sections; heading numbers do not change correctness. |
| S-003 | B | 95 | Decisions include evidence and a concrete condition that would overturn them. |
| S-004 | B | 95 | Root-cause table separates detection, delivery, evidence loss and false closure. |
| S-005 | C | 95 | Storage section collects locking, retries, replication and evidence-preserving repair. |
| S-006 | A | 90 | Requirement table directly links each obligation to the seed criteria. |
| S-007 | C | 85 | Risk estimates are explicitly estimates, not measured rates. |
| S-008 | A | 85 | Separate numbered invariants are easier to turn into test assertions. |
| S-009 | C | 85 | Acceptance checks cover origin proof, corruption, import and presentation boundaries. |
| S-010 | TIE | 90 | CHANGED: A/B supply full examples; generate validated fixtures including corrections, real hashes and retry keys. |
| S-011 | B | 85 | Focused owner questions avoid C's unrelated edit-process note. |
| S-012 | B | 90 | Dense source citations and explicit unchecked claims make independent verification easier. |
| C-001 | C | 90 | Local answer truth stays independent of the corruptible delivery index. |
| C-002 | A | 90 | Closed status-changing vocabulary and open annotations avoid blocking on harmless extensions. |
| C-003 | B | 90 | CHANGED: Flat plain-word fields remove redundant nesting while retaining bounded evidence and necessary validation. |
| C-004 | B | 90 | CHANGED: Readable stable retry keys replace mandatory hashes; retain C's same-key/different-body refusal. |
| C-005 | A | 90 | CHANGED: Distinct source filenames and byte-mirror folders simplify replication; bind filenames to source identity and refuse collisions. |
| C-006 | A | 90 | CHANGED: Scheduled prefix copies and checked closeout mirrors replace remembered imports; preserve local-first recording and completeness warnings. |
| C-007 | B | 85 | CHANGED: Authorized local Coordinator commits satisfy branch retention; ledger operations never commit, and publication remains separately guarded. |
| C-008 | C | 95 | CHANGED: Remove undefined direct context; require verified origin, explicit binding and expected hash, with collision refusal. |
| C-009 | B | 90 | CHANGED: Adopt usable short question codes, refuse collisions and permit full identities; codes never prove authorship. |
| C-010 | C | 95 | Each explicit question-to-answer mapping saves its own exact answer span. |
| C-011 | A | 90 | CHANGED: Preserve mismatched evidence and both hashes in a non-closing flag, never an inapplicable answer event. |
| C-012 | C | 95 | Trusted origin proof is stronger than prefixes or a caller-supplied coordinator name. |
| C-013 | C | 95 | Unproved origin blocks closure instead of silently treating filtered text as human. |
| C-014 | A | 90 | CHANGED: Record verified original owner evidence through the authorized closer before Dispatch reply; preserve detector-canonical identity. |
| C-015 | C | 90 | Withdrawal requires scoped owner evidence and the expected question hash. |
| C-016 | A | 90 | CHANGED: Owner-authorized corrections repair false closures while preserving original events; changed questions still receive new identities. |
| C-017 | B | 95 | CHANGED: Use asks commands at existing coordinator checks, not the watcher or another timer. |
| C-018 | C | 95 | Hash includes newly outstanding questions and displayed changes, excluding scan noise. |
| C-019 | C | 95 | CHANGED: Verify recorded owner-facing output, not screen visibility; retain pending state until matching conversation and rendered-list hash confirm presentation. |
| C-020 | C | 100 | Empty state is saved without an automatic empty-decision notice. |
| C-021 | A | 90 | CHANGED: Adopt A's exact cross-reference inventory; preserve sweep eligibility and limit the added exception to successful automatic checks. |
| C-022 | C | 90 | Only successful automatic checks qualify; stale sources, failures and ordinary conversation remain ordinary. |
| C-023 | B | 85 | Extending existing ask commands is smaller than a new package or unnamed operator operations. |
| C-024 | A | 90 | CHANGED: Diagnostic reader retains verified rows and separates later evidence; damaged-source authority remains uncertain while healthy sources stay usable. |
| C-025 | C | 95 | Stable response identity, expected hash and distinct failures define a safe retry contract. |
| C-026 | B | 80 | Optional provisional recommendation fields fit the seed better than C's required external configuration detail. |
| C-027 | A | 90 | Explicit default hiding protects the human comparison from recommendation exposure. |
| C-028 | C | 85 | Later versioned classification does not rewrite original question evidence. |
| C-029 | TIE | 95 | CHANGED: Adopt A's self-contained question and answer times with C's nullable duration and explicit missing-time or clock-skew reason. |
| C-030 | C | 95 | Refusal preserves exact words; bounded files and warning thresholds make resource exhaustion explicit. |
| C-031 | TIE | 90 | CHANGED: Recover only a fully revalidated complete tail under lock; preserve original bytes and synchronize before acceptance. |
| C-032 | A | 90 | CHANGED: Adopt diagnostic continuation without trusting damaged ordering; affected closures and replication completion remain blocked pending repair. |
| C-033 | C | 90 | Preserved original, validated replacement and same-key replay define an explicit repair boundary. |
| C-034 | B | 90 | CHANGED: Preserve damaged delivery state and explicitly recover before resuming; uncertain sends remain uncertain, and only verified receipts suppress repeats. |
| C-035 | C | 95 | Short-write handling, synchronization and no nested locks provide the strongest durability contract. |
| C-036 | TIE | 85 | B/C restrict paths and permissions; C's exact Coordinator lookup still needs integration proof. |
| C-037 | B | 95 | Explicitly removes the contradictory fifteen-minute repeat rule; C only addresses shared writes. |
| C-038 | TIE | 95 | CHANGED: Combine authority, crash and concurrency tests; add failed selections, coverage gaps, collisions, wrong-root replication and lost output confirmation. |
| X-001 | C | 100 | C durably accepts empty lists without printing the forbidden empty notice. |
| X-002 | TIE | 85 | B/C keep ordinary direct-reply formatting; the exemption is for automated checks. |
| X-003 | TIE | 95 | CHANGED: Combine preserved evidence with validated complete-tail recovery; retry identity alone cannot establish authority or durability. |
| X-004 | TIE | 100 | B/C refuse oversized input rather than shorten the owner's verbatim answer. |
| X-005 | C | 90 | CHANGED: Durable equal-copy retirement preserves local authority and retained Coordinator history; unexplained disappearance remains incomplete evidence. |
| X-006 | C | 95 | Existing filter checks text and metadata, not independent human-origin proof. |
| X-007 | C | 95 | A sole open question still does not make a context request an answer. |
| X-008 | B | 95 | CHANGED: Adopt existing-check command carrier; watcher seeding and single-writer ownership rule out C's original carrier. |
| X-009 | C | 90 | Owner-source evidence and preserved narrower routes are stronger than relay refusal or a name argument. |
| X-010 | B | 90 | CHANGED: Permit scoped local Coordinator commits, never automatic ledger commits; inspect outbound history and require applicable publication approval. |
| X-011 | TIE | 50 | C disputes taxonomy attribution; issue body was not independently checked in this round. |
| X-012 | TIE | 100 | B/C include new questions in the changed outstanding list. |
| X-013 | B | 90 | Smaller envelope and existing ask surface better fit minimal syntax. |
| X-014 | TIE | 95 | A/C avoid B's inconsistent fifth-versus-sixth sub-bullet wording. |
| X-015 | A | 95 | CHANGED: Adopt owner-authorized correction events naming erroneous closures and intended state, validated by both writer and reader. |
| X-016 | C | 90 | No automatic commit avoids A's tracked-but-never-staged source-file ambiguity. |
| X-017 | C | 95 | CHANGED: Durable pending state binds conversation and rendered-list hash; only checked owner-facing output advances nonempty last-shown state. |
| X-018 | C | 95 | CHANGED: Keep project/Run scope in separate presentation state; commands never write the engine-owned watcher file. |
| X-019 | C | 95 | A mandatory prefix cannot prove an unprefixed record came from a person. |
| X-020 | A | 95 | CHANGED: Reuse existing marker-copy suppression and canonical tool-use identity; no second correlation feature or Dispatch-consent inference. |
| X-021 | C | 90 | Registered worktrees locate sources without depending on corruptible delivery-index pointers. |
| A-001 | C | 85 | Local-disk boundary, short-write handling and sync qualify the shared append assumption. |
| A-002 | TIE | 85 | No variant proves identity stability through compaction; existing Dispatch suppression narrows the alleged gap. |
| A-003 | A | 95 | CHANGED: A's correction event repairs false historical claims without deleting evidence; creating another question cannot do that. |
| A-004 | C | 90 | CHANGED: Keep pending confirmation, adopt B's check command and A's transcript producer; verify rendered output before suppression. |
| A-005 | B | 90 | B explicitly requires a live silent-turn check before release. |
| A-006 | C | 95 | Missing or negative source times yield null and a reason rather than invented latency. |
| A-007 | C | 90 | CHANGED: Require a measured healthy observation bound, separate timing stages and stale warnings; a successful degraded tick cannot prove coverage. |

## Round 2.5: Invariant Probe

See `invariant-probe.md` (24 findings: 5 ADDRESSED, 19 UNADDRESSED of which 7 HIGH; post-Round-3 gate table appended there).

## Round 3: Final Arguments

### Variant A Final Position

## Round 3: Advocate for Variant A (architect persona), final arguments

Code read for this round: `src/superclaude/cli/sweep/asks.py:30-179` and `:283-291`; `src/superclaude/cli/asks/commands.py:90-149`; `src/superclaude/cli/main.py:10-30`; `src/superclaude/cli/asks/relay.py:322-341`; `src/superclaude/cli/asks/store.py:104-173`; `src/superclaude/cli/sweep/probes.py:945-1016`; `src/superclaude/output-styles/pragmatic.md:40-45`; `src/superclaude/commands/worktrees.md` (grep for closeout and worktree_cleanup).

### Final position per HIGH invariant

#### INV-001 (the "one truth file" never holds a chat answer)

(a) Correct as a wording conflict. C-001 calls the worktree file the truth for owner answers, while C-005 sends the coordinator's chat, relay and withdrawal events to `Coordinator.jsonl`, so a chat answer is never in any worktree file.
(b) Rule: every event has exactly one authoritative copy, the source file its writer appended to; the sources are each worktree's `.dev/decisions/<worktree-name>.jsonl` plus the Coordinator checkout's `.dev/decisions/Coordinator.jsonl`, and a mirror is never authoritative. `Coordinator.jsonl` is a registered source like any other, so its absence is reported as missing evidence, never as an empty list. Test: a chat closer answers an ask from worktree W; the `answered` line exists only in `Coordinator.jsonl`; delete W's source and mirror and the fold still shows the answer with a `missing_evidence` flag for the `asked` line; delete `Coordinator.jsonl` and the command exits 3 naming it, not 0 with fewer entries.
(c) CLOSES: YES.
(d) A (mirror folder with `Coordinator.jsonl`), C (truth per source, completeness rule).

#### INV-004 (exit 1 means both "unchanged, stay silent" and "crashed")

(a) Correct. `asks relay` exits 1 on a failed scan or send in the same group (`asks/commands.py:112`, `:132`); the top group is a plain `@click.group()` (`main.py:18`), so an uncaught exception also ends with exit 1.
(b) Rule: exit 1 never means unchanged. Unchanged exits 0 and prints exactly one sentinel line `outstanding: unchanged <first 8 hex of fingerprint>`; changed exits 0 and prints the list; every other outcome (exception caught at the command's top, lock timeout, damage, missing Coordinator checkout) exits 3 with one `outstanding: failed <reason>` line and is an ordinary reply. The style sub-bullet allows a silent reply only when exit is 0 and stdout equals the sentinel line exactly. Tests: fold patched to raise `RuntimeError` gives exit 3 and no sentinel; a held lock past its timeout gives exit 3; two runs on one fixture give exit 0 with the list, then exit 0 with only the sentinel; the existing style test pins the sentinel text in the sub-bullet.
(c) CLOSES: YES.
(d) B (command and fingerprint), C (failures stay ordinary), new positive sentinel.

#### INV-005 (a selection ask's own `tool_result` closes it even when it is an error)

(a) Correct. `_selection_asks` puts every `tool_result` id in the answered set (`sweep/asks.py:155-161`), while the Dispatch detector excludes `is_error` and pending results (`:283-291`). I carried "selection `tool_result` closes" through Round 2 too broadly; C's advocate was right.
(b) Rule: a selection ask is answered only by a `tool_result` for its own tool use id that has no true `is_error` and from which the selected option text for that question can be read; the stored answer is that text, not the whole result. An error, rejection or interrupt result, or a successful result with no readable selection, writes `flagged` (`selection_not_answered`, with the result text) and the ask stays open. Tests: fixture with `is_error: true` stays open and flagged; fixture with a readable selection gives `answered` holding only the option text; fixture with a successful but unreadable result stays open and flagged.
(c) CLOSES: YES for error, rejection and interrupt results. Residual (keystrokes sent into a terminal could pick an option) is the same origin gap as SA-4, accepted as documented risk; detection: the `answered` line keeps `channel: selection` so the owner can audit them.
(d) Existing Dispatch rule (`sweep/asks.py:283-291`), C (validate the answer, not its existence).

#### INV-008 ("first closing event wins" has no order once `seq` is gone)

(a) Correct, and it includes my own Round 2 error: A's `torn_tail` flag named a `seq` field that the agreed envelope (`v, event, event_id, ask_id, at, by`) no longer has. A write-time "is it still open" check cannot span two files under the one-lock rule.
(b) Rule: writers never refuse a closing event because another file might hold one; the fold decides, ordering closing events by `evidence_at` (the timestamp of the owner record cited), then a fixed channel rank (selection, chat, relay, dashboard), then source file name, then line number, with a null `evidence_at` sorting last and flagged. When an ask has two closing events with different answers, the first in that order wins and the entry carries a `double_close` flag listing both, which the owner settles with a `corrected` event. Tests: selection answer at T1 in W's file and a different chat answer at T2 in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; the same files read in any order give a byte-identical fold; equal timestamps resolve by channel rank; `torn_tail` names the repaired line by byte offset.
(c) CLOSES: YES. Same-host clocks are assumed; skew between transcripts on one host is accepted as documented risk, detected by the `double_close` flag.
(d) A (first wins, owner flag resolution, `corrected`), B (envelope without `seq`), C (one lock per operation).

#### INV-012 (an ask asked and answered between two ticks never gets an `asked` line)

(a) Correct. The marker detector skips any ask with a later human reply (`sweep/asks.py:120-121`), the selection detector skips any tool use with a result (`:172`), `observe` sees only what the detector returns (`asks/store.py:136`), and the backward reader stops at the first chunk with a person's reply (`sweep/probes.py:1013-1014`). With a 300 s tick, most selection asks (answered within minutes) would never reach the ledger, which is its main worker-session answer path.
(b) Rule: the ledger writer reads each transcript forward from a stored per-file cursor (path, inode, byte offset) and reports every ask whose record lies after the cursor, open or already settled, with its settling record; it appends `asked` with the record time and, for a successful selection, the `answered` event (INV-005) in the same lock hold. A shrunk file or changed inode rereads from byte 0, and deterministic `event_id`s make the reread add nothing. Tests: a selection ask and its successful result appended between two ticks give `asked` plus `answered` with record times; a marker ask plus a reply between ticks gives `asked` plus a flagged candidate; truncating and rewriting the file adds no duplicate line; a read cut by the byte cap labels the view `cursor_behind`.
(c) CLOSES: YES. The relay detector stays unchanged; this reader is ledger-only. (Smaller option rejected: accepting the miss would drop most selection answers, which REQ-989001 forbids.)
(d) New forward cursor; B (deterministic `event_id`), C (coverage label).

#### INV-021 (citing the coordinator's own `[ASK-RELAY]` record closes the ask with the question as answer)

(a) Correct. The relay body's first line is `[ASK-RELAY] <ask id>` (`asks/relay.py:333`) followed by the question (`:336`); `_INJECTED_PREFIXES` (`sweep/asks.py:35-42`) has no `[ASK-RELAY]`; Round 2 evidence shows such records carry `origin.kind: human`, `promptSource: typed`.
(b) Rule: one shared constant of machine prefixes, used by both the detector and every closer, holds the existing prefixes plus `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]` and the Orca notice shape ("You have N (new) orchestration message(s)"); a cited record starting with any of them is refused with `machine_record`. A closer also refuses a cited record that contains the ask's stored question text or full ask id outside the bound code span (INV-022), because a person answers with a code, not by pasting the relay. Tests: a fixture copied from the real `[ASK-RELAY]` record shape (origin human, typed) is refused and writes no `answered` line; a record `q-ab12cd: use main` answers with `use main`.
(c) CLOSES: YES for the relay and notice shapes the probe names. Unknown future injection shapes remain the SA-4 risk, detected by B's property test over every machine prefix.
(d) B (prefix list, C-012), C (text read from the cited record), A (flag instead of close).

#### INV-022 (a record that mentions or questions a code closes every named entry with the same words)

(a) Correct. B's matcher closes any ask whose code a record names, with no span or intent test.
(b) Rule: a code closes its ask only when bound: it starts a line or is followed by `:`, `=` or ` -`, and its answer is the text from there to the next bound code or the end of the record. A span that is empty, a nudge from `_NUDGES`, or ends with `?` never closes and writes `flagged` (`context_request`); codes listed together before one shared span (`q-a and q-b: approved`) each close with that span and carry a `shared_span` annotation shown in the view; a code with no binding is a mention and changes nothing. Tests: `q-ab12cd: which branch?` gives no `answered`; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` gives nothing.
(c) CLOSES: YES. The `?` test is used only to keep an entry open, never to close one, so its errors fail safe.
(d) C (per-question binding, "asking for context is never an answer"), B (codes), A (Round 2 `?` and nudge rule).

### MEDIUM invariants (only where I add something)

- **INV-002 (store-on-print):** accept as documented risk for v1; the mitigation is already agreed: a person's request always prints the full list (X-002), and the transcript-checked view id stays the named upgrade.
- **INV-007 (empty fold vs roll-up not found):** short fix, same exit rule as INV-004: zero or two Coordinator checkouts, or a registered source unreadable, exits 3; the sentinel and an empty list are printed only when the lookup succeeded and every registered source was read.
- **INV-009 (6-hex code collision):** short fix: when the relay assigns a code already held by another open ask in the fold, it lengthens that code to 8 hex; a closer given a code that matches two open asks refuses with `ambiguous_code`.
- **INV-010 (folder cap vs per-source cap):** short fix: drop the 256 MiB folder-wide refusal; each mirror carries the same cap as its source, and the folder total only warns at 75 percent, so a mirror copy is never refused while its source still accepts appends.
- **INV-013 (open set only grows):** short fix: when a source is retired with an equal mirror, each still-open ask gets a non-closing `source_retired` annotation and the view shows those as one counted line, not rows; only the owner's words close them.
- **INV-014 (worktree name reused):** short fix: a mirror is bound to its source's first line hash; a new source with the same name but a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`, never `mirror_diverged`.
- **INV-017 (relay wake vs word-for-word exempt reply):** I disagree that this is a conflict once INV-004 holds: on a relay wake the coordinator shows the relay word for word (ordinary reply), then the check prints the list once because the new ask changed it; the exempt rule applies only to a turn started by the automated check itself.
- **INV-018 (coord_watch `new_decision` as a second display):** short fix: the same change mutes the decision kinds in the watcher's wake output, so the `asks outstanding` command is the only change-only decision display.
- **INV-019 (closeout does not touch worktrees):** concede; this was A's hook placement. The probe's citation is right (`worktrees.md:93`: "`/sc:closeout` ... does not touch worktrees"). Move the final copy and the source-equals-mirror refusal into `/sc:worktrees retire`, which runs `scripts/worktree_cleanup.py`.
- **INV-020 (repair freezes the mirror):** short fix: a repair appends a `repaired` event to the source; a mirror that is not a prefix of a source holding a newer `repaired` event is kept as `<name>.diverged-<time>.jsonl` and replaced by a fresh full copy.
- **INV-023 (fingerprint churn):** short fix: the fingerprint covers ask id, question hash, status and the set of flag kinds only (not flag counts, candidate words or coverage labels); coverage is printed but not fingerprinted, and a second candidate of an existing flag kind does not reprint (the owner sees its words on request).

### Unresolved points S-010 and X-014

- **S-010 (example records):** the three advocates now say the same thing in Round 2: one full valid single-line example per event type, generated by the test fixture so hashes and `event_id`s are real, including `corrected`, `flagged` and `torn_tail`. Final recommendation: winner B, because B's plain-word names won X-013, so B's examples are closest to the final envelope; add C's rule that a test parses every example in the spec and fails on any placeholder.
- **X-014 (sub-bullet count):** `pragmatic.md:41` says "the four sub-bullets below", and sub-bullets sit at `:42-45`, so the new exception is the fifth. B's "sixth" was an internal typo that B's own section 7 already corrects. Final recommendation: "fifth", with line 41 rewritten to name two exceptions (C-021); winner A (A and C agree, B concurs).

### Final concessions

1. My Round 2 `torn_tail` flag cited a `seq` field that the merged envelope does not have; it now names the repaired line by byte offset (INV-008).
2. "Selection `tool_result` closes" was too broad; C was right that existence is not an answer (INV-005).
3. The closeout hook was the wrong place for the final copy; it belongs in retire (INV-019).
4. B's exit codes (0 changed, 1 unchanged, 3 damaged) must change: exit 1 cannot mean "stay silent" in a group where exit 1 already means failure (INV-004). I keep B's command and fingerprint.
5. A's per-file `seq` ordering is gone; first-closer-wins survives only as a deterministic fold order plus a visible `double_close` flag, not a write-time guarantee.
6. Residual risks I accept, each with its detector: terminal keystrokes picking a selection option (`channel: selection` audit); transcript clock skew (`double_close`); unknown future injected-text shapes (property test over the shared prefix constant); store-on-print in v1 (request always prints the full list).

If my INV-012 rule (forward cursor) is rejected for scope, the only alternative is ACCEPT-RISK, and it has no real detector (a missed ask leaves no ledger trace to count); I would oppose shipping that because it loses most selection answers.

### Variant B Final Position

## Round 3: Advocate for Variant B (analyzer persona), final arguments

Code read for this round: `src/superclaude/cli/sweep/asks.py:30-294`; `src/superclaude/cli/asks/commands.py:95-139`; `src/superclaude/cli/asks/relay.py:322-341`; `src/superclaude/cli/asks/store.py:128-175`; `src/superclaude/cli/main.py:10-29`; `src/superclaude/cli/sweep/probes.py:1000-1016`; grep of `src/superclaude/cli/coord_watch/changes.py` for `new_decision`.

### Final position per HIGH invariant

#### INV-001 (the "one truth file" never holds a chat answer)

(a) Correct, as a wording conflict between C-001 and C-005; no code is involved yet. Agree with A's rule.
(b) Rule: each event's only authoritative copy is the source file its writer appended to: every worktree's `.dev/decisions/<worktree-name>.jsonl` and the Coordinator checkout's `.dev/decisions/Coordinator.jsonl`; mirrors are never authoritative, and C-001's text is reworded from "the worktree file" to "the writer's source file". `Coordinator.jsonl` is a registered source, so its absence or unreadability is missing evidence, never an empty list. Test: a chat answer for an ask from worktree W exists only in `Coordinator.jsonl`; deleting W's source and mirror still folds to `answered` plus `missing_evidence` for the `asked` line; deleting `Coordinator.jsonl` makes `asks outstanding` exit 3 naming that file.
(c) CLOSES: YES.
(d) A (mirror folder plus `Coordinator.jsonl`), C (truth per source, completeness). Adopt A's rule as written.

#### INV-004 (exit 1 means both "unchanged, stay silent" and "crashed")

(a) Correct, and it is my variant's defect. `relay_command` exits 1 on a failed scan (`asks/commands.py:112`) and on a failed send (`:132`); the top group is a plain `@click.group()` with no exception wrapper (`main.py:18`), so a traceback also exits 1. Exit 3 is already used for a lock timeout in the same group (`:128-130`): exit codes there name failure kinds, not display decisions.
(b) Rule (A's, which I adopt over my Round 2 exit 0/1/3): silence is allowed only on positive evidence, exit 0 and stdout exactly one line `outstanding: unchanged <8 hex of fingerprint>`; a changed list exits 0 and prints the list; every other outcome (caught exception, lock timeout, damaged read, missing Coordinator checkout) exits 3 with one `outstanding: failed <reason>` line, and any exit other than 0 is an ordinary reply. The sentinel is the command's last output, printed only after every registered source was read. Tests: fold patched to raise `RuntimeError` gives exit 3 and no sentinel; a lock held past its timeout gives exit 3; a process killed by a signal prints no sentinel; two runs on one fixture give the list, then only the sentinel; the style test pins the sentinel text in the new sub-bullet.
(c) CLOSES: YES. A signal kill or an uncaught `BaseException` prints no sentinel, so every unplanned failure is loud, not silent.
(d) B (command, fingerprint), C (failures stay ordinary), A (positive sentinel). Adopt A's: a sentinel is checkable text, while an exit code does not say which code path produced it.

#### INV-005 (a selection ask's own `tool_result` closes it even when it is an error)

(a) Correct. `_selection_asks` builds its answered set from every `tool_result` id with no `is_error` or content check (`sweep/asks.py:155-161`) and skips those asks (`:172`); `_dispatch_asks` excludes `is_error` and pending-text results (`:283-291`). Agree with A.
(b) Rule: a selection ask is answered only by the result for its own `tool_use_id` that has no true `is_error` and from whose text the chosen option label for each question can be read, where each label must be one of the ask's listed options; the stored `answer` is those labels, read by the CLI from the record (B's record-read rule), never the whole result. Any other result (error, rejection, interrupt, successful result naming no listed label) writes `flagged selection_not_answered` holding the result text, and the ask stays open. Tests: an `is_error: true` fixture stays open and flagged; a fixture whose text names a listed label gives `answered` with only that label; a successful result naming no listed label stays open and flagged.
(c) CLOSES: YES for error, rejection and interrupt results. UNVERIFIED: I did not read a real successful `AskUserQuestion` result, so the label-reading test must use a fixture copied from a live transcript, not an invented shape. Residual risk (terminal keystrokes picking an option) is SA-4, accepted; detection: `channel: selection` on every such answer, listed on request.
(d) Existing Dispatch rule, C (validate the answer, not its existence), B (answer text read from the record). Same as A plus the "must be a listed option" check.

#### INV-008 ("first closing event wins" has no order once `seq` is gone)

(a) Correct. The agreed envelope `v, event, event_id, ask_id, at, by` (my Round 2 X-013 row) has no `seq`, and with one lock per operation (C-035) no writer sees a closer in another file.
(b) Rule (A's): writers never refuse a closer because of another file; the fold orders closing events by `evidence_at` (time of the cited owner record), then channel rank (selection, chat, relay, dashboard), then source file name, then byte offset, with null `evidence_at` last and flagged. Two closers with different answer text give the first answer plus a `double_close` flag listing both, settled only by an owner `corrected` event; two closers with identical answer text fold to one answer with no flag. Tests: a T1 selection answer in W's file and a different T2 chat answer in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; the folder read in any file order gives byte-identical output; equal times resolve by channel rank; same text twice gives no flag; `torn_tail` names the repaired line by byte offset.
(c) CLOSES: YES. Same-host clocks assumed; skew is accepted risk, detected by `double_close`, whose flag kind is a fingerprint input (INV-023), so it is shown once.
(d) A (first wins, `corrected`), B (envelope), C (one lock). Adopt A's plus my identical-text rule, which stops a harmless re-record (chat closer run twice) from raising a flag.

#### INV-012 (an ask asked and answered between two ticks never gets an `asked` line)

(a) Correct. `_marker_asks` skips any ask followed by a human reply (`sweep/asks.py:120-121`); `_selection_asks` skips any tool use with a result (`:172`); `observe` sees only what it is given (`asks/store.py:136`); the backward reader stops at the first chunk holding a human reply (`sweep/probes.py:1013-1014`), so even a settled ask may lie outside the tail.
(b) Rule (A's forward cursor, with two bounds): the ledger writer reads each transcript forward from a stored cursor (path, inode, byte offset of the last complete newline) and reports every ask after the cursor, open or settled, with its settling record; it appends `asked` with the record time and, for a valid selection result (INV-005), `answered` in the same lock hold. A transcript's first cursor is the start of the tail the sweep already reads, so history from before the ledger existed is not backfilled; a changed inode, shrunk file or lost cursor state rereads from byte 0 under the per-read byte cap, and deterministic `event_id`s make the reread add nothing. Tests: selection ask plus valid result between two ticks gives `asked` and `answered` with record times; marker ask plus reply gives `asked` plus a flagged candidate; truncate and rewrite adds no duplicate; a half-written last line is not read until its newline arrives; a read cut by the cap labels the view `cursor_behind`.
(c) CLOSES: YES. The relay detector is unchanged; the cursor is ledger-only.
(d) A (forward cursor), B (deterministic `event_id`, C-004), C (coverage label). Adopt A's plus my first-cursor and half-line bounds; without the first, the first tick reads every old transcript in full.

#### INV-021 (citing the coordinator's own `[ASK-RELAY]` record closes the ask with the question as answer)

(a) Correct. `format_body` puts `[ASK-RELAY] <ask id>` on line 1 and the question on line 4 (`asks/relay.py:333-336`); `_INJECTED_PREFIXES` lacks it (`sweep/asks.py:35-42`); Round 2 evidence shows the delivered record carries `origin.kind: human`, `promptSource: typed`, so origin fields cannot refuse it.
(b) Rule: one shared constant of machine markers, used by the detector and every closer, holds the existing prefixes plus `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]` and the Orca notice header; a cited record is refused with `machine_record` when its stripped text starts with any of them OR contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere, because the relay can arrive wrapped inside an Orca notice. A closer also refuses a cited record that contains the ask's stored question text or full ask id outside a bound code span (INV-022). Tests: a fixture copied from the real delivered relay record (leading `\n`, notice header, origin human, typed) writes no `answered` and one `flagged machine_record`; `q-ab12cd: use main` answers `use main`.
(c) CLOSES: YES for the named shapes. Unknown future injection shapes remain SA-4, detected by B's property test over every constant member, run on worker and coordinator fixtures.
(d) B (prefix list, three-layer proof), C (text read from the cited record), A (flag instead of close). Adopt A's rule plus my "contains" test: a prefix-only test misses a wrapped relay.

#### INV-022 (a record that mentions or questions a code closes every named entry with the same words)

(a) Correct, and it is B's matcher (the probe cites variant-B.md:78): any named code closes, with no binding or intent test. Conceded.
(b) Rule (A's binding rule): a code closes only when bound, meaning it starts a line or is followed by `:`, `=` or ` -`, and its answer is the text up to the next bound code or the record end; an empty span, a `_NUDGES` word, or a span ending in `?` writes `flagged context_request` and closes nothing; codes listed before one shared span each close with it and carry `shared_span`; an unbound code, or any code inside a quoted (`>`) line or code fence, is a mention and changes nothing. Tests: `q-ab12cd: which branch?` gives no `answered`; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two `shared_span` answers; `see q-ab12cd` and `> q-ab12cd: main` give nothing.
(c) CLOSES: YES. Every uncertain test keeps the entry open, so its errors fail safe.
(d) C (per-question binding, U-023), B (codes), A (`?` and nudge rule). Adopt A's plus my quoted-line rule: an owner quoting the coordinator's own `q-ab12cd: ...` line must not answer it.

### MEDIUM invariants (only where I add something)

I accept A's Round 3 short fixes for INV-002 (documented risk), INV-007, INV-009, INV-010, INV-013, INV-014, INV-019, INV-020 and INV-023 without change. Additions:

- **INV-015 (re-asked after continuation gets a second id):** A did not address it. Accept as documented risk (whether continuation changes the session id is UNVERIFIED); detection: the fold flags two open asks with the same question hash in the same source file as `possible_duplicate`, shown as one line naming both codes, so one owner answer plus a withdrawal of the other settles it.
- **INV-017 (relay wake vs word-for-word exempt reply):** agree with A, and I withdraw my Round 2 wording "the command's stdout word for word and nothing else" as a general rule: the exemption covers only a turn whose sole trigger is the automated check; a relay wake is an ordinary reply that shows the relay word for word and then the list once.
- **INV-018 (coord_watch `new_decision` as a second display):** finding verified (`coord_watch/changes.py` emits `new_decision` at lines 259 and 299, and its rules at line 17 report outstanding decisions on first seed). Agree with A's mute, plus a test that a seeded watcher fixture with a new decision row emits no decision-kind change.
- **INV-023 (fingerprint churn):** this is B's fingerprint, and A's narrowing (ask id, question hash, status, set of flag kinds) is right; it also makes INV-008's `double_close` reprint exactly once.

### Unresolved points S-010 and X-014

- **S-010 (example records):** one full valid single-line example per event type (including `corrected`, `flagged`, `torn_tail`, `selection_not_answered`, `machine_record`, `context_request`), generated by the test fixture so `event_id`s and hashes are real, plus C's test that parses every example in the spec and fails on any placeholder. Winner B (its plain-word names won X-013), with C's test. Same as A.
- **X-014 (sub-bullet count):** "fifth". `pragmatic.md:41` says "the four sub-bullets below" (per A's Round 3 read at `pragmatic.md:40-45` and the probe's INV-011 row; I did not reread it this round). My "sixth" in B 3.7 was a typo that B's section 7 already corrects. Winner A, with line 41 rewritten to name two exceptions (C-021).

### Final concessions

1. B's exit codes (1 = unchanged, silent) are withdrawn; silence now needs exit 0 plus the exact sentinel line (INV-004).
2. B's "each named code closes its own ask" is withdrawn; a code closes only when bound to its own span (INV-022).
3. "Selection `tool_result` still closes" in my Round 2 X-007 and C-008 rows was too broad; C was right (INV-005).
4. My Round 2 X-003 row also named "the repaired line" without saying how; it is a byte offset, since the envelope has no `seq` (INV-008).
5. B's single `rollup.jsonl` was already withdrawn in Round 2; INV-001 now states the truth rule per writer's source file.
6. Residual risks I accept, each with its detector: selection keystrokes (`channel: selection`); clock skew (`double_close`); unknown injection shapes (property test over the shared marker constant); store-on-print in v1 (a person's request always prints the full list); continuation re-asks (`possible_duplicate`).
7. I support A's INV-012 forward cursor over ACCEPT-RISK: a missed ask leaves no trace, so no detector exists, and most selection answers would be lost.

### Variant C Final Position

## Round 3: Variant C, backend final position

These are requirements for the merged design, not claims that the safeguards already exist. Variant names remain blind.

### Final position per HIGH invariant

#### INV-001: Answers stored outside the declared source of truth
(a) Correct. Agree with Variant A and Variant B on authority per writer, but losing a registered source must make the whole view incomplete, not merely decorate an otherwise successful authoritative view.
(b) Rule: each event has one authoritative writer-owned source, including the Coordinator's own source, while copied files are retained evidence bound to that source's identity. Missing registered evidence produces exit 3 and an incomplete-evidence report; an authorized retirement with a validated equal retained copy is not unexplained loss. Test: a Coordinator chat answer for a worker question is written only to the Coordinator source; removing either registered source without a checked retirement preserves available evidence but returns failure, never a successful shorter list.
(c) CLOSES: YES.
(d) Uses Variant A's separate sources and mirror folder, Variant B's shared reader, and Variant C's completeness and identity checks.

#### INV-004: Failure confused with an unchanged list
(a) Correct. Agree with Variant A's positive unchanged marker and Variant B's requirement that every source be read before emitting it.
(b) Rule: silence is allowed only for an eligible automatic check that exits 0 with exactly `outstanding: unchanged <8 hex of fingerprint>` and no error output, after complete source validation and the required output-confirmation check. A changed view exits 0 with the list; caught failures exit 3 with a reason, and any other nonzero exit or interrupted process remains an ordinary error report. Test: unchanged complete evidence yields only the marker; a thrown exception, held lock, missing source, or killed process never qualifies for silence; a person-requested unchanged view still prints the list.
(c) CLOSES: YES.
(d) Uses Variant B's command and content fingerprint, Variant A's positive marker, and Variant C's ordinary-error and confirmed-output boundaries; this does not concede store-on-print.

#### INV-005: Failed selection results mistaken for answers
(a) Correct. Agree with Variant A and Variant B's successful-result checks, but require a separate binding for every question within a selection call: the current detector combines question text and options across questions (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:180-201).
(b) Rule: accept a selection answer only from a successful result tied to the exact tool call and question, with verified eligible origin and an unambiguous selection from that question's options; save the exact selected text and original evidence without truncation. Error, rejection, interruption, missing selection, ambiguous repeated labels, or unproved origin leave the affected question open with a non-closing evidence flag. Test: an error result closes nothing; two questions both offering `Yes` cannot be closed by an unbound `Yes`; a validated result mapping each question to its own selection closes only those mapped questions, using a fixture captured from a real successful result.
(c) CLOSES: YES. The successful-result format remains unverified in these permitted reads, so the live fixture is an acceptance dependency, not an invented format.
(d) Uses Variant B's source-record reading and option validation with Variant C's origin, exact-evidence, and per-question binding rules. Adopt the per-question requirement at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/rounds/round-2-advocate-C.md:92 and never-truncate rule at :81.

#### INV-008: No shared order for competing closing events
(a) Correct. Agree with Variant A and Variant B on deterministic reader ordering, not on treating that order as proof of real-world chronology or letting damaged history supply an authoritative winner; conflicts include answer versus withdrawal, not just different answer text.
(b) Rule: combine validated closing events in the fixed order of cited evidence time, channel rank (selection, chat, relay, dashboard), stable source identity, and byte offset; equivalent closers collapse, while different terminal states or answer text retain every event and show a closing-conflict flag until an owner-authorized correction names the event being corrected. Missing ordering evidence or damaged history blocks an authoritative winner; a torn final record blocks ordinary appends until locked validation and evidence-preserving recovery finish, never blind newline insertion or truncation. Test: reversing file enumeration or equal timestamps gives identical output; competing answer and withdrawal produce a visible conflict; missing timestamps or a torn tail give a failure without changing original bytes, and a retry after validated recovery adds no duplicate event.
(c) CLOSES: YES for deterministic conflict handling. Timestamp order is explicitly a policy order, not a claim that clocks establish which human action happened first.
(d) Uses Variant A's first-by-policy selection and corrections, Variant B's flat event format and retry keys, and Variant C's one-lock rule and damaged-history refusal. Adopt the recovery requirement at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/rounds/round-2-advocate-C.md:80 and damaged-history restriction at :98 over append-after-damage shortcuts.

#### INV-012: Questions settled between checks disappear entirely
(a) Correct. Agree with Variant A's forward reader; disagree with Variant B's initial-tail cursor because it can omit an older unresolved question and cannot establish complete initial coverage. The existing marker detector skips a question once a later reply exists (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:118-121).
(b) Rule: the ledger-only reader begins at byte 0 for each registered transcript, advances through complete records under a per-read cap, and retains the question-to-tool mapping across reads so answers on later reads can resolve earlier questions. Commit observed questions and validated answers durably before advancing the saved cursor; changed file identity, shrinkage, or lost cursor triggers replay with stable retry keys, while unread backlog or unavailable history prevents a complete-current claim. Test: a question and answer between checks produce both events with source times; splitting them across reads still binds them; an unresolved question before the old tail is found; crashes before cursor save add no duplicate, and an unfinished last line waits for completion.
(c) CLOSES: YES. No silent initial-history exclusion and no discovery-time substitution for the owner's answer time.
(d) Uses Variant A's forward cursor, Variant B's repeat-safe event keys, and Variant C's complete-coverage requirement and original timestamps; the existing relay detector need not change.

#### INV-021: A relayed question passes as its own human answer
(a) Correct. Agree with Variant B's wrapped-marker rejection, but disagree that prefix filtering or rejecting copied question text proves human origin: the present human-reply test checks user type, metadata, content and a prefix list, not independent authorship (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:76-85).
(b) Rule: every closer reads the cited record itself, rejects known machine markers including wrapped relay and sweep markers, and requires human-origin evidence independent of caller assertions and user/typed metadata; when that proof is unavailable it records a candidate or machine-record flag and leaves the question open. Full identities and question hashes match a question but never authenticate the speaker; genuine owner quotations are not answers without a separate explicit binding. Test: direct and wrapped relay records, and an unprefixed injected record with only user/typed metadata, close nothing; independently verified owner evidence with a valid question binding closes exactly that question.
(c) CLOSES: YES through refusal when proof is absent, not through a claim that the current host supplies that proof. An implementation without the independent proof must keep those closures disabled.
(d) Uses Variant B's shared machine-marker checks and record reads with Variant C's stronger trust boundary. Adopt "Otherwise the question stays open and flagged" at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/rounds/round-2-advocate-C.md:82 rather than accepting a second transcript reference as authentication.

#### INV-022: Mentioning several question codes closes every question
(a) Correct. Agree with Variant A and Variant B on ignoring mentions and quotations; reject their grouped-code shared-answer shortcut and the claim that punctuation alone establishes answer intent.
(b) Rule: closure requires verified owner evidence, an unambiguous question identity with its expected content hash, and an explicit per-question answer binding with its own exact source span; use separate unquoted `answer q-code: <answer>` lines for text closures, and refuse ambiguous codes or a grouped-code line. Requests for context, empty spans, nudges, quoted examples and ordinary mentions never close anything; one closing line cannot lend its answer to another question. Test: `q-ab12cd: which branch?`, `see q-ab12cd`, a quoted answer line, and `answer q-ab12cd and q-cd34ef: approved` close nothing; two verified lines `answer q-ab12cd: main` and `answer q-cd34ef: skip it` save two distinct exact spans, while a changed question hash produces a non-closing mismatch flag.
(c) CLOSES: YES. This deliberately trades grouped-answer convenience for an explicit, testable question-to-answer mapping.
(d) Uses Variant B's usable codes and record reads with Variant C's stronger per-question binding and expected-hash check. Adopt "For several questions require explicit per-question bindings and exact answer spans or separate response records, not inferred agreement with every mentioned code" at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/rounds/round-2-advocate-C.md:92.

### Unresolved points S-010 and X-014

- Complete example records (S-010): choose Variant B's readable envelope with Variant A's complete examples and Variant C's validation requirement. Generate one complete single-line fixture per event type, plus fixtures for the relevant failure annotations; correction examples must name their target event, and a test must parse every example, validate actual hashes and retry keys, and reject placeholders. Selection examples must use a verified live-result shape rather than fabricate it; failure annotations remain annotations, not newly invented closing event types.
- Output-style sub-bullet count (X-014): choose "fifth", as Variant A and Variant B now agree and Variant C already required. Update the primary exception sentence and all six sweep-only qualifiers, retain the existing sweep exception's eligibility, and test both exceptions with five sub-bullets; requests, workers and errors retain ordinary formatting. This recommendation follows the permitted debate evidence; I did not read the output-style source, which was outside the allowed files.

### Final concessions

- Keep Variant A's source-and-mirror folder, Variant B's flat readable events and stable retry keys, usable codes, shared command and existing check moments; drop Variant C's redundant nesting and mandatory hashed event identities. Retain same-key/different-body refusal and source identity checks.
- Accept deterministic cross-source policy ordering instead of a global sequence counter or holding two locks; do not call it a real-time guarantee. Checked recovery of a complete final object is allowed, but no ordinary append to a torn tail and no truncation of accepted evidence.
- Keep the detector's existing question identity and copy suppression, with no second correlation layer. A Dispatch reply still cannot substitute for the owner's original evidence.
- Do not concede grouped-code closure, unproved human origin, initial-tail history loss, or store-on-print. Nonempty suppression still requires checked owner-facing output for the bound conversation and list hash; unavailable confirmation leaves the view pending, and command stdout is not presentation.
- The seven HIGH findings have concrete design closures above, not permission to skip implementation or acceptance checks. The remaining MEDIUM findings still need explicit disposition before anyone calls the complete design converged.
- No implementation or tests were run; only the permitted debate files and focused code excerpts were checked. Independent origin proof and a real successful-selection fixture remain acceptance dependencies, with affected closures disabled until they pass.

## Scoring Matrix

Winner = the variant named by at least 2 of 3 advocates in Round 2; confidence = mean of those advocates' confidence; evidence = the first agreeing advocate's evidence.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| A-001 | L3 | C | 68% | Local disk only, short writes, fsync, bounded lock wait. |
| A-002 | L3 | C | 55% | Changed body under one id is a conflict needing new id. |
| A-003 | L3 | C | 55% | Only C names any mechanism; merge adds owner-only `corrected` event. |
| A-004 | L3 | B | 62% | CHANGED: change decision in code via exit codes at existing net-status moments. |
| A-005 | L2 | B | 76% | Only B flags zero-text reply UNVERIFIED with live check. |
| A-006 | L3 | C | 75% | Null plus reason when time missing or negative. |
| A-007 | L3 | C | 68% | CHANGED: lag must be bounded (300 s cadence), scan time shown, chat closer immediate. |
| C-001 | L3 | C | 70% | Worktree file truth; recording never depends on Coordinator checkout reachability. |
| C-002 | L2 | A | 73% | Closed status set plus open annotations; `corrected` fits its version rule. |
| C-003 | L2 | B | 70% | Flat plain-word envelope with readable event_id. |
| C-004 | L3 | B | 68% | Readable deterministic event_id; add C's same-key-different-body conflict. |
| C-005 | L2 | A | 68% | Folder of byte mirrors: replication is copy plus prefix check, no merge. |
| C-006 | L3 | A | 68% | Tick copy bounds loss, closeout copy before retire; add C's completeness rule. |
| C-007 | L2 | B | 68% | Commit locally on Coordinator; fork is PUBLIC, so never push without owner go. |
| C-008 | L3 | B | 55% | CHANGED: typable `q-` pointer becomes main path once free-text worker replies only flag. |
| C-009 | L2 | B | 71% | Short code is quotable by a person; full ids are not. |
| C-010 | L3 | B | 57% | Each named code closes its own ask. |
| C-011 | L3 | A | 70% | CHANGED: flag with words kept; B's advocate conceded unapplied `answered` traps readers. |
| C-012 | L3 | B | 60% | Text read from cited record; add host-field filter rejecting notices. |
| C-013 | L3 | A | 62% | O-1 answered "cannot tell apart"; A's unverified_source flag plus owner-confirm route applies. |
| C-014 | L3 | A | 68% | CHANGED: same rule as B plus explicit chat-closer path before Dispatch reply. |
| C-015 | L3 | C | 66% | CHANGED: owner must name question; answer after withdrawal is a flagged conflict. |
| C-016 | L3 | A | 66% | First wins plus owner flag-resolution `match: confirmed`. |
| C-017 | L2 | B | 81% | `sweep-engine.md:9`: watcher first scan "never complete on this host". |
| C-018 | L3 | C | 70% | New asks change the list; fingerprint excludes age and scan time. |
| C-019 | L3 | B | 55% | CHANGED: only store-on-print is producible in v1; transcript-checked view id later. |
| C-020 | L2 | C | 78% | CHANGED: A and C both silent; C also durably accepts empty state. |
| C-021 | L2 | A | 71% | CHANGED: six sweep-only qualifiers (pragmatic.md 123-167) would contradict a second exception. |
| C-022 | L3 | B | 65% | Automated turn only; person requests print list with ordinary formatting. |
| C-023 | L2 | B | 65% | Extending `superclaude asks` avoids a second command group. |
| C-024 | L2 | A | 66% | One versioned view function; add C's completeness fields. |
| C-025 | L3 | C | 70% | Idempotent response_id and distinct refusal results. |
| C-026 | L2 | B | 63% | Provisional nullable fields fit unlanded issue 917. |
| C-027 | L2 | A | 71% | Hiding recommendations protects the human-time measurement. |
| C-028 | L2 | C | 68% | Separate `classified` event with taxonomy_version; 1298 is not taxonomy. |
| C-029 | L3 | C | 65% | Null plus reason, never scan time, no clamping. |
| C-030 | L3 | C | 71% | Refuse, never truncate owner words; warn at 75 percent. |
| C-031 | L3 | A | 55% | CHANGED: newline-first safe because retry finds same key and body; add `torn_tail` flag. |
| C-032 | L3 | A | 70% | Reader keeps reading, names damage, never returns empty. |
| C-033 | L3 | C | 66% | Evidence-preserving repair procedure; A's doctor close second. |
| C-034 | L3 | B | 70% | Rename damaged file, label possible duplicates, keep relaying. |
| C-035 | L3 | C | 71% | fsync, directory sync, short writes, never two locks held. |
| C-036 | L3 | C | 65% | Registered identity, symlinks rejected, 0600/0700. |
| C-037 | L2 | B | 73% | CHANGED: `WORKER-CONTRACT.md:157` "re-reported every 15 minutes" contradicts change-only; must be replaced. |
| C-038 | L2 | B | 60% | CHANGED: authority proof matters most; predicate fails on real orchestration-notice records. |
| S-001 | L1 | B | 70% | Commit pin `checked_at` makes every citation reproducible. |
| S-002 | L2 | A | 55% | Skeleton with both Storage section and Test plan; B lacks storage. |
| S-003 | L2 | B | 76% | "Falsified by" gives each decision a concrete overturning test. |
| S-004 | L2 | B | 85% | RC trace; RC-8 now confirmed by transcript data showing injected text recorded as typed. |
| S-005 | L2 | A | 55% | Labelled storage sub-rules; C fuller but flat; B has none. |
| S-006 | L1 | A | 68% | "Ties to" column maps every requirement to a REQ id. |
| S-007 | L1 | C | 65% | CHANGED: honest "estimates" label is substance; numbering is trivial to add. |
| S-008 | L2 | A | 68% | Invariants I1-I6 stated as test assertions plus edge table. |
| S-009 | L2 | A | 55% | Named files plus runnable acceptance checks per requirement. |
| S-010 | L1 | UNRESOLVED | 0% |  |
| S-011 | L1 | A | 60% | Each open item names exactly what it blocks. |
| S-012 | L1 | B | 76% | file:line on nearly every claim, inline UNVERIFIED markers. |
| X-001 | L3 | C | 80% | CHANGED: A and C silent; C adds durable empty-state acceptance. |
| X-002 | L3 | B | 62% | Automated turns exempt; requests print list ordinarily per REQ-989005 "or request". |
| X-003 | L3 | A | 55% | Retry with deterministic key makes repaired fragment harmless; refusal stops all recording. |
| X-004 | L3 | C | 67% | Verbatim owner words are the point; refuse never cut. |
| X-005 | L3 | C | 70% | Worktree truth plus replayable roll-up and missing-evidence rule. |
| X-006 | L3 | C | 91% | 214 Orca notices recorded `origin.kind: human`, `promptSource: typed`; predicate accepts them. |
| X-007 | L3 | C | 70% | CHANGED: unprovable origin means sole-open free text stays open; A's flag route added. |
| X-008 | L2 | B | 81% | Watcher unseeded as standing condition (`sweep-engine.md:9`). |
| X-009 | L3 | C | 70% | Clause (c) has no release gate; relays already typed into worker terminals. |
| X-010 | L2 | B | 70% | Owner asked Coordinator-branch roll-up; public fork means local commit, no automatic push. |
| X-011 | L1 | C | 70% | Issue 1298 title is plain-language documents (confirmed by B's advocate). |
| X-012 | L3 | B | 65% | REQ-989005: show on change; a new ask changes the list. |
| X-013 | L2 | B | 71% | CHANGED: plain-word flat keys meet minimal syntax and read better than A's abbreviations. |
| X-014 | L1 | UNRESOLVED | 0% |  |
| X-015 | L3 | C | 55% | C names a mechanism; merge adds a `corrected` event. |
| X-016 | L2 | B | 57% | Stages nothing; A contradicts itself on tracked files. |
| X-017 | L3 | B | 65% | B's fingerprint drives `--if-changed`; A's has no consumer. |
| X-018 | L3 | C | 71% | CHANGED: view state must be per root, as engine and watcher state already are. |
| X-019 | L3 | C | 75% | Prefix cannot prove origin; typed injection recorded identical to keystrokes. |
| X-020 | L3 | A | 71% | Detector suppresses marker copy, keeps `tu:` id (`sweep/asks.py:344-370`); C conceded. |
| X-021 | L3 | C | 70% | Discover sources from registered worktrees, not damageable asks.json keys. |

## Convergence Assessment

- Points resolved: 76 of 78
- Alignment: 97.4%
- Threshold: 75%
- Status: CONVERGED (diff points) and invariant gate released after Round 3
- Unresolved by vote: S-010 (example records), X-014 (sub-bullet count); Round 3 positions: S-010 goes to B's envelope with A's complete example records and C's test that parses every example and rejects placeholders (all three advocates agree); X-014 'fifth' (A) wins (all three agree)
- Round 1 convergence 0.705 (55/78), Round 2 convergence 0.974 (76/78)

