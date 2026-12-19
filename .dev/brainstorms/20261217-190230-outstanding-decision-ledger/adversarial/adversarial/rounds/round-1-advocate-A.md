# Round 1: Advocate for Variant A (architect persona)

## Position summary (1-3 sentences)
Variant A gives the best skeleton for the merge: a minimal flat record (6-key envelope), a closed set of status-changing events plus an open set of annotations, closing rules enforced in the fold and not only at write time, one shared view function, and engine-driven replication with no new store. A is wrong or weak on four concrete points (the change-only carrier, new asks not counting as a change, truncating owner words, and the `ledger` key in `asks.json`), and the merge should take B's or C's answer there.

## Steelman of Variant B
B is the only variant that traces today's flow from detection to close with `file:line` evidence (RC-1 to RC-10) and builds each decision on a verified fact. Its strongest point is X-008: `coord_watch` is not a proven carrier. I checked it. `docs/developer-guide/sweep-engine.md:9` says "the watcher has not seeded yet ... so it has sent no wake", and `coord_watch/observation.py:80-83` keeps terminal asks out of the decision set on purpose ("not through a terminal ask"). A change-only view that needs that watcher therefore needs an unproven send and a change to the watcher's decision set. B instead runs one command at the moments the coordinator already runs `asks net-status`, which adds no wake and no module, and fits the 45 s asks budget (`asks/module.py:225`, verified: "100 (sweep) + 45 + 60 (coord_watch) + 30 overhead = 235 s of the 240 s tick"). B is also right that the chat closer should read the owner's words from the transcript record itself, never from a CLI argument, so the stored answer cannot be the agent's paraphrase. B's deterministic, readable `event_id` (`asked:<ask_id>`) makes idempotency a string compare, and B is the only variant to flag that a zero-text reply may not be allowed by Claude Code (R6) and to plan a live check for it. Its "Falsified by" clause per decision is the best review aid in any variant.

## Steelman of Variant C
C takes the threat model most seriously, and on the key question it is right. `_is_human_reply` (`sweep/asks.py:76-85`, verified) rejects only `isMeta`, tool results, six injected prefixes and five nudges; text an agent types into a worker terminal would pass unless the host marks it. So "an ordinary user-role JSON record is insufficient" (C) is a true statement about the current code, and A and B both rely on an unproven deny-list. C also refuses to truncate verbatim owner words, which the issue's whole point (keep the owner's exact answer) requires. Its time-to-answer rule (null plus a reason, never from scan time, never clamped on clock skew) is the only correct one for a scoring table. Its completeness rule ("a previously imported source that disappears is missing evidence, not empty success") and its dashboard answer contract (idempotent `response_id`, distinct refusal results, client keeps input when the source is unavailable) are the most production-ready parts of any variant. C's privacy stance (0600 files, symlinks rejected) is also correct for a file that holds an owner's private answers.

## Strengths claimed (numbered, evidence)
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

## Weaknesses identified in B and C (numbered, evidence)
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

## Concessions (A's real weaknesses)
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

## Shared assumptions
- A-001 QUALIFY - flock plus one `write` is safe on a local disk for lines of any length only because the lock serialises writers; the merge must state local-disk-only (C), handle short writes and fsync (A, C), and bound lock wait with a retryable error.
- A-002 QUALIFY - the id is stable for one record and marker index, but transcript compaction is UNVERIFIED; the merge must treat a changed payload under one id as a flagged conflict (A `payload_conflict`, C conflict) and test the id across a re-read of a compacted tail.
- A-003 REJECT - a wrongly matched closure needs a path: an owner-confirmed correction event or C's "new ask that references the prior one"; first-wins with no correction leaves a wrong record with no fix but a file edit, which A's own I4 forbids.
- A-004 QUALIFY - the coordinator is a model session; keep display prompt-driven only for v1, but put the change test in code (`--if-changed` exit codes, B U-017) so a session that runs the command cannot print an unchanged list.
- A-005 QUALIFY - unverified for Claude Code; adopt B's live check before release and B's fallback (owner picks one fixed word) if a zero-text reply is refused.
- A-006 REJECT - the record times are not guaranteed (Dispatch asks, missing times, skew); the merge must return null plus a reason (C), never fall back to discovery time.
- A-007 QUALIFY - one tick (300 s) of lag is acceptable only if stated and bounded; the coordinator's chat closer and an on-request view should not wait on the tick, and the spec must say an answered item can be listed for at most one tick.

## Point stance table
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

## Unique contributions worth keeping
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
