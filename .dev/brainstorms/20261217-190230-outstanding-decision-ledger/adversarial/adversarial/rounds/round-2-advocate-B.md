# Round 2: Advocate for Variant B (analyzer persona), rebuttals

## Responses to criticisms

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

## Updated assessment of Variant A and Variant C

**Variant A.** A's Round 2 is the most useful document in the debate so far: it measured the origin question instead of arguing it, and its concessions (carrier, new asks, truncation, `ledger` key, relay) are the right ones. On storage A now beats B outright. With the cron root shown to be the master checkout, A's model (worktree-local source, byte mirror per source in the Coordinator checkout, copy each tick, one more copy at closeout) is the one that works on this host, provided the Coordinator checkout is found by branch, not by `ctx.root`. A's fold-side authority check (U-001), event registry (U-002) and never-empty reader stay the best parts of any variant. I disagree with A on one point: A's Round 2 table lists C-008 as B because "free-text worker replies only flag"; I agree with the outcome but note a code in a worker-session record proves origin no better than free text (Responses item 8), so the code's closing power is in chat and relay, not in worker sessions.

**Variant C.** C's central claim (a user record cannot prove a person typed it) is now a measured fact, not a caution, and it decides X-006, X-007, X-019 and C-013 for C's outcome. C's storage contract (fsync, directory sync, short writes, never two locks, refuse never truncate, 75 percent warning) and completeness rule ("a previously imported source that disappears is missing evidence") should be adopted whole. C's insistence on finding the one checkout on branch `Coordinator` (C-036) was right for a reason none of us knew in Round 1: the engine runs on the master checkout. Where C still loses: refusing appends after a torn tail (availability loss for owner answers); stopping relays on a damaged `asks.json` (breaks the delivery limit); requiring "direct reply context" that no transcript field supplies; and a `presented` receipt with no producer. C's "never commit" is half right: the fork is public (I confirmed visibility `PUBLIC`, and `git check-ignore` matches neither `.dev/decisions/x.jsonl` nor `.dev/decisions/rollup.jsonl`), so a push of owner answers must be blocked; a local commit on the `Coordinator` branch, which the owner asked for, is not a publication.

**Variant B after this round.** B's root-cause trace, carrier (`asks outstanding --if-changed` at the net-status moments), exit codes, plain-word flat envelope, readable `event_id`, record-read answer text, `q-` code, 15-minute rule replacement and three-layer authority proof survive. B's storage topology (roll-up-first truth) does not.

## New evidence (only if new)

1. **The engine tick runs on the master checkout, not the Coordinator checkout.** `crontab -l` holds `* * * * * ORCA_CLI_COMMAND=... /home/coder/.aidev/engine-venv/bin/superclaude engine tick --root /home/coder/workspaces/IronClaude`. `git -C /home/coder/workspaces/IronClaude branch --show-current` prints `master`, and `git worktree list` shows the `Coordinator` branch at `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. Consequences: (a) any design that writes the roll-up to `<ctx.root>/.dev/...` writes into the master checkout (B 3.3, and any reading of A or C that uses `ctx.root`); (b) the tick must find the Coordinator checkout by branch name through `git worktree list` (C-036), and refuse with a reason token when there is not exactly one; (c) truth must be local to each worktree so recording never depends on that lookup (C-001, X-005). This was B's own R1 risk, marked UNVERIFIED; it is now verified as a failure.
2. **Independent reproduction of A's origin finding in one file.** 58 Orca orchestration-notice records in one Coordinator transcript carry `origin.kind: "human"`, `promptSource: "typed"`, `turnOrigin: "human"`; their text begins with `\n`, which `_is_human_reply` strips at `sweep/asks.py:82` before the prefix test at `:83`. One record in the same file starting "This session is being continued" carries `turnOrigin: "scheduled"`, so the host does mark some automated input, as A said. I did not recount A's 150-file tally.
3. **Detector already merges a Dispatch question with its marker copy.** `sweep/asks.py:344-369`: a marker whose first line equals a Bash `orchestration ask` question in the same exchange (no human reply between) is dropped by `is_copy`, leaving the `tu:` id. This settles X-020 for A and B and removes C's correlation step.
4. **Visibility.** `gh repo view IronbellyOrg/IronClaude --json visibility` prints `PUBLIC` (A reported this; re-run here), and `git check-ignore` exits 1 for `.dev/decisions/x.jsonl` and `.dev/decisions/rollup.jsonl`, so nothing blocks committing or pushing owner answers today.

## Recommendation on each UNRESOLVED point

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

## Shared assumptions revisited

- **A-004 (the coordinator model runs the view command and prints exactly its output). Round 1: QUALIFY, winner B. Now: QUALIFY, winner B, higher confidence.** No variant can make a model print text; what code can do is take every decision away from the model except "print what the command printed". Merged design: (1) `superclaude asks outstanding --if-changed` folds the mirror folder, compares a fingerprint over open entries (ask id, question hash, status, sorted flags; no age, no scan time) with the stored one, and exits 0 changed (prints the list, stores the fingerprint), 1 unchanged (prints nothing), 3 damaged (prints the damage line, stores nothing); (2) the stored fingerprint lives per root under `$XDG_STATE_HOME/superclaude/engine/<root-key>/` or keyed by the Coordinator checkout path, never in one global file (my concession on X-018); (3) `WORKER-CONTRACT.md:165` adds this command to the start, wake and wait-timeout moments where `asks net-status` already runs; (4) the sentence "A pending ask is re-reported every 15 minutes" (`WORKER-CONTRACT.md:157`) is replaced in the same change, with the owner's go, or the contract orders the repetition the owner wants gone; (5) B's live falsifier runs before release: two runs in a live coordinator print once. A's transcript-checked view id is the named upgrade that would give C's presentation receipt a producer. Source: B, with A's upgrade and C's principle that mailbox acceptance is not presentation.
- **A-007 (up to one tick of lag is acceptable). Round 1: QUALIFY, TIE. Now: REJECT as an unstated assumption, winner C.** "Acceptable" with no bound is not a requirement. The merged spec states the bound (one 300 s cadence after a `success` or `degraded` sweep), prints the scan time on every view, labels incomplete coverage, and makes every CLI closer write at once. The stakes are lower than in Round 1: with X-007 resolved, worker-session replies only flag, so the lag delays a flag, not a closure; the owner's chat answer, which closes, has no tick lag.
- **A-001 (sidecar flock plus one write is safe). No change: QUALIFY.** Add one point from new evidence 1: the tick writes into the Coordinator checkout and into each worktree from a worker whose working folder is `/` (`sweep-engine.md:31`), so every write path must be absolute and resolved, which C-036 already requires.
- **A-002 (ask id stable). No change: QUALIFY.** New evidence 3 narrows it: the Dispatch/marker pair already shares one id.
- **A-003 (no in-ledger correction). No change: REJECT.** Adopt A's Round 2 `corrected` event in the closed status set, written only from the owner's own record naming the question; the wrong closure stays as history; a changed question is a new ask (C).
- **A-005 (zero-text reply allowed). No change: QUALIFY**, B's live check with an owner-chosen fallback word.
- **A-006 (record times exist and compare). No change: REJECT**, null plus reason (C).
- **SA-4 (code can tell a person's record from injected text). Changed to false on this host** (Responses item 2, new evidence 2).
- **SA-6 (writer knows the Coordinator checkout path). Changed to false as stated by B** (new evidence 1); true only if the tick looks the checkout up by branch.

## Point stance table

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
