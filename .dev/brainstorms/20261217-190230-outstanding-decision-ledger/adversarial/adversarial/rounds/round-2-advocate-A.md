# Round 2: Advocate for Variant A (architect persona), rebuttals

## Responses to criticisms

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

## Updated assessment of Variant B and Variant C

**Variant B.** B's advocate conceded the empty-list notice, the prefix overclaim, the missing fsync and recovery, the global view-state file, the `first_seen` time fallback and the 1298 premise. After those concessions B's remaining skeleton is the best carrier and integration surface: one command on the existing `superclaude asks` group, run at the net-status moments, with exit codes 0 changed, 1 unchanged, 3 damaged. Two B points rise in my view this round. First, B's root-cause RC-8 (a relay typed into a terminal looks human) is confirmed by live data below, not just by reading the predicate. Second, B's removal of the 15-minute re-report rule is a real conflict I underrated: `WORKER-CONTRACT.md:157` still says "A pending ask is re-reported every 15 minutes", which no change-only view can satisfy while that sentence stands. I move C-037 to B. B's roll-up-as-truth (C-001, X-005) still has the weakness its own advocate names: recording a local answer would depend on the Coordinator checkout being reachable.

**Variant C.** C's central claim, that a user-role record cannot prove a person typed it, is now proven on this host (new evidence item 1), so X-006 moves from a code reading to a measured fact. C's advocate made honest concessions (no shipped origin receipt, no visible-presentation producer, the Dispatch identity written backwards, the 15-minute rule left in place, no correction path). Two C defenses did not hold: the torn-tail refusal (item 11 above: the retry key makes newline-first safe) and the claim that C's `presented` receipt is needed now (no producer exists; see C-019 below for a way to give it one later). C's defense of "never commit" partly holds, for a reason none of the Round 1 transcripts stated: the fork is public (new evidence item 3).

**Net change.** Variant A should no longer be the skeleton for carrier, naming or matching. It remains the best source for the event registry, fold-side authority checks, the reader that never returns empty, the owner flag-resolution route and the Decide hiding rule. The merge is B's carrier and naming, C's trust boundary and storage contract, A's fold and registry.

## New evidence (only if new)

1. **Claude Code records Orca-injected terminal text as human-typed (answers A's O-1, settles X-006).** I read the 300 most recently changed transcripts under `/home/coder/.claude/projects/`; 150 of them carry the host's `origin` field. User records there carry `origin.kind`, `promptSource` and `turnOrigin`. Tally of plain-text user records in those 150 files:
   - 214 records that start "You have N (new) orchestration message(s)" (Orca's orchestration notice typed into the terminal) have `origin.kind: "human"`, `promptSource: "typed"`, `turnOrigin: "human"`, `isMeta: null` (one example checked field by field in `-home-coder-workspaces-worktrees-IronClaude-Coordinator/2471fb62-497b-40bb-8f15-efa296348b43.jsonl`).
   - One `[ASK-RELAY]` record, one `[SWEEP-CHANGE]` record and three records starting "The owner said on 2026-12-14" (a coordinator relay) also carry `human` / `typed`.
   - The host does mark other automated input: 5,153 task notifications (`origin.kind: "task-notification"`), 139 peer messages (`peer`), and scheduled prompts (`promptSource: "system"`, `turnOrigin: "scheduled"`, for example 714 records starting "Coordin").

   Consequence: no field the host writes today separates a person's keystrokes from `orca terminal send` or an orchestration notice. `_is_human_reply` (`sweep/asks.py:76-85`) rejects none of these shapes: "You have" is not in `_INJECTED_PREFIXES` (`:35-42`), so by the settle rule at `:120` an Orca orchestration notice settles every earlier marker ask in that session today. This contradicts `WORKER-CONTRACT.md:157` ("a coordinator message ... settle[s] nothing"). Limits: one host, a sample of recent files, field meanings inferred from values (no host documentation read), and the `isMeta` value of scheduled prompts not checked.
2. **A cheap, real filter exists even though origin proof does not.** Rejecting user records whose `origin.kind` is present and not `human`, or whose `promptSource` is present and not `typed` or `suggestion_accepted`, removes task notifications, peer messages and scheduled prompts. It does not remove typed injection (item 1), so it is a mitigation like B's prefix, never proof.
3. **The fork is public.** `gh repo view IronbellyOrg/IronClaude` returns visibility `PUBLIC`. The remote has no `Coordinator` branch, but it holds a pushed `ironbelly/coordinator-records-20261214` branch, so coordinator records have been pushed before. `git check-ignore` matches neither `.dev/decisions/x.jsonl` nor `.dev/decisions.jsonl`, so nothing stops a commit or push of owner answers today. This changes X-010 and C-007.
4. **REQ-989005 includes "on request".** `issue-summary.md:48`: "show only outstanding decisions, on change or request, without repetitive DONE/NEXT tables or empty-decision notices." This bears on X-002 (response item 3).
5. **The watcher's unseeded state is a standing condition.** `sweep-engine.md:9`: "its first scan is never complete on this host". Round 1 quoted only "has not seeded yet".

## Recommendation on each UNRESOLVED point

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

## Shared assumptions revisited

- **A-004 (the coordinator model runs the view command and prints its output). Round 1: TIE. Now: QUALIFY, winner B.** Nothing in code can force a model to show text, and no variant changes that. What code can do is make the change decision itself deterministic (B's `--if-changed` exit codes and fingerprint) and tie the command to moments the contract already names (`WORKER-CONTRACT.md:165`), so the model's only job is to print what the command printed. C's visible-presentation receipt has no producer today; the transcript-checked view id (recommendation table, A-004) is a concrete producer the plan can add later, reusing the coordinator's own transcript, which the sweep already reads. The 15-minute re-report sentence (`WORKER-CONTRACT.md:157`) must be replaced in the same change, or the model is told to repeat by one rule and to stay quiet by another.
- **A-007 (one tick of lag is acceptable). Round 1: QUALIFY, TIE. Now: REJECT as an unstated assumption, winner C.** C's advocate is right that "acceptable" without a bound is not a requirement. The merged spec must state: worker-session observation within one sweep cadence of 300 s after a sweep that ends `success` or `degraded`; every view carries its scan time and labels incomplete coverage; chat and dashboard closers write immediately. The new evidence lowers the stakes: because worker-session replies become flagged candidates needing one owner confirmation (X-007), the main closing path is the chat closer, which has no tick lag.
- **A-003 (no in-ledger correction is needed). Unchanged REJECT, but the recommendation is now concrete.** Add a status-changing `corrected` event in the closed set (a `v` bump under A's registry rule), written only from the owner's own words naming the question, keeping the wrong closure in history. C's "new ask referencing the old one" stays for a changed question, not for a wrong match.
- **SA-4 (code can recognise a person's typed record). Changed from "unverified" to "false on this host".** New evidence item 1. Automatic worker-session closure is off in v1; the host-field filter and B's prefix are mitigations only; C's unprefixed-injection fixture becomes a test built from a real record shape.
- A-001, A-002, A-005, A-006: no change from Round 1 (QUALIFY, QUALIFY, QUALIFY, REJECT).

## Point stance table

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
