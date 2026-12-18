# Round 1: Advocate for Variant B (analyzer persona)

## Position summary
Variant B is the only variant that starts from a traced root cause (RC-1 to RC-10), and that trace is what should set the merged design's skeleton: one roll-up in the Coordinator checkout as the truth that survives worktree retirement, the writer inside the existing `asks` tick (no budget for a new module), a change-only view that does not depend on `coord_watch` (which has never sent a wake), a short quotable code `q-<6 hex>`, and removal of the written 15-minute re-report rule. B is wrong or weak on the empty-list notice, on the claim that a prefix alone makes typed text detectable, on durability (no fsync, no recovery procedure) and on one global view-state file. The merge should take B's skeleton and import A's and C's safety mechanics.

Code re-checked for this round (read in this worktree): `src/superclaude/cli/sweep/asks.py:35-44,76-85,115-121`; `src/superclaude/cli/asks/store.py:48-60`; `src/superclaude/cli/asks/module.py:224-225`; `src/superclaude/cli/coord_watch/observation.py:80-83`; `docs/developer-guide/sweep-engine.md:7,9,52-55`; `src/superclaude/core/WORKER-CONTRACT.md:60-63,155-157,165`; `src/superclaude/output-styles/pragmatic.md:41-45`; a grep for the sweep qualifier in `pragmatic.md` (hits at lines 123,128,130,139,150,167); issue 1298 title read with `gh issue view 1298 --repo IronbellyOrg/IronClaude`.

## Steelman of Variant A
Strongest form: Variant A is the best-engineered extension surface. It separates a closed set of status-changing events (`asked`, `answered`, `withdrawn`) from an open set of annotations (`flagged`, `decided`) in one registry with a `closes` flag, so a new consumer (dashboard, Decide) can add events without touching status logic, and the fold itself, not only the writer, enforces the closing-authority table: an `answered` line whose channel/recorder pair is not a table row is ignored and shown as `invalid_close` (A sections 3.4, 5.2). That is defence in depth against a future writer that forgets a check, which is exactly REQ-989004. A is also honest about the injection question: it does not claim it solved, it names a concrete research step (capture one typed and one `orca terminal send` prompt and diff the record keys, open item O-1) and a fallback (`unverified_source` flag, owner decides). Its candidate window C(H) ("every ask after the previous human record and before H", section 6) is defined as exactly the set today's settle rule drops at `sweep/asks.py:118-121`, so the change is provably no broader than current behaviour. It is the only variant that noticed the six `Except for the sweep chat-summary exception above,` qualifiers in `pragmatic.md` (I confirmed six hits at lines 123, 128, 130, 139, 150, 167) that would make a second exception contradict the rest of the style file. It hides Decide recommendations from the owner while the ask is open so the deployment-week human-time measurement is not biased (section 9), and it refuses to store scores in the ledger because eval scorers must be frozen. Unique per-worktree names prevent merge conflicts if files are ever committed on feature branches.

What it gets right that B lacks: fold-enforced authority, a closed/open event registry, a recovery tool (`decisions doctor`), fsync on append, the style cross-reference rename, the Decide-hiding bias argument, and a disciplined treatment of the origin question as open research.

## Steelman of Variant C
Strongest form: Variant C is the only variant that treats the trust boundary as the central risk and refuses to paper over it. Its claim that "an ordinary user-role JSON record is insufficient: an automated terminal injection can look identical" is the correct default on the code evidence: `_is_human_reply` (`sweep/asks.py:76-85`) rejects only `isMeta`, tool results, six fixed prefixes (`:35-42`) and five nudges (`:44`); nothing in it can tell a person's keystrokes from `orca terminal send --text`. C makes origin proof a release gate (acceptance F) with an adversarial unprefixed-injection fixture rather than an assumption. C also has the most rigorous storage contract: fsync plus directory sync, short-write handling, never two locks at once, byte caps with refusal not truncation, a 75 percent warning, and completeness semantics in which a previously imported source that disappears is "missing evidence, not empty success". Its presentation model separates a visible-presentation receipt from a mailbox receipt, so a lost send cannot advance the "last shown" state. It handles time honestly (null plus reason, never clamped, never derived from scan time) and records failed and timed-out Decide attempts with missing numbers as null, which a scoring table needs. C actually read issue 1298 and found it is about plain-language documents, not category or complexity; I confirmed the title ("Every document or summary written for a human user gets a plain-language section that assumes no prior context"), so A and B both repeated a false premise from the seed. C's privacy point (owner answers are private; never auto-commit) is the right caution if the fork is public.

What it gets right that B lacks: trust-boundary realism, durability rules, completeness semantics, time and Decide-attempt rigour, the 1298 correction, the dashboard answer contract (idempotent `response_id`, distinct refusal results), and "a reply that asks for context is never an answer".

## Strengths claimed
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

## Weaknesses identified in A and C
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

## Concessions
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

## Shared assumptions
- A-001 QUALIFY - safe only with flock plus one write per line plus fsync and short-write retry on a local filesystem; `write_atomic` is not an append, so the merge must specify C's append contract and state "local disk only".
- A-002 QUALIFY - the id is built from session, record uuid and marker index, stable for re-reads of the same record; compaction or a rewritten transcript is UNVERIFIED, so the merge needs A's `payload_conflict` / C's conflict rule instead of assuming stability.
- A-003 REJECT - a wrong closure must be correctable inside the ledger; adopt A's owner-named `confirmed` resolution plus C's "new ask referencing the old one", with the wrong closure kept as history.
- A-004 QUALIFY - enforcement is by prompt in every variant; B ties it to the existing net-status moments (`WORKER-CONTRACT.md:165`), and the merge should add a live check that a changed list is printed (B 3.6 falsifier).
- A-005 QUALIFY - UNVERIFIED in Claude Code; B's R6 live test must run before release, with an owner-chosen one-word fallback if a zero-text reply fails.
- A-006 REJECT - Dispatch asks and missing record times break it; time to answer must be null plus a reason when either time is missing or negative (C), never a discovery-time fallback (my concession 5).
- A-007 QUALIFY - up to one 300 s tick of lag is acceptable only if stated and bounded in the spec, and the chat CLI path closes immediately; the view should not claim freshness beyond the last complete scan.

## Point stance table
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

## Unique contributions worth keeping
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
