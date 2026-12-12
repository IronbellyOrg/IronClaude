Status: complete

# Round 2 advocate A (variant 1)

### Response to criticisms
1. **Status before comment** (B weakness 9; C on C-015 and X-005). ACCEPT. V1 section 5's action table sets `status_closed` and then comments; a stop between them leaves an item closed with no reason, against the owner's definition of closing (seed brief item 3). The merged rule is V3 section 4: comment, verify it, then set the status.
2. **A second create after an empty listing** (B weakness 9; C weakness 7, C-010, X-001). ACCEPT. V1 section 4 step 4 creates once after a 60-second relist, but V1 itself marks the listing delay UNVERIFIED, so no file shows that an empty listing proves the first send failed.
3. **Name, parent and link recovery can adopt a lookalike** (C steelman and C-009). PARTLY. V3 section 4's recovery line is the more exact identity, and V1 section 12 already names a marker as the fix. But its round trip is UNVERIFIED (V3 section 4 says so) and it adds a line to the owner's fixed text (seed brief, "Fixed inputs"). Merged: the marker is the adoption proof once the probe shows it survives a round trip and the owner accepts the extra line; V1's rule is kept only to list candidates for an owner `adopt` line, never to adopt by itself.
4. **Importing the planning skill's `worker.py` while refusing to import `clickup_claim.py`** (B weakness 9; C on C-032 and X-012). ACCEPT. V1 section 3 and section 9 contradict each other, and the install premise is unproven.
5. **Never reassigning across iterations** (B weakness 9; B on C-023 and X-003). PARTLY. All three now agree the default is close and link (V3 advocate round 1 concession 2; V2 section 5). I accept adding V2's per-item reassign as the owner's choice, only after `assignees.rem` is verified; `move` stays off (V1 section 11 `writes.move: false`).
6. **Written against an older planning design** (B weakness 9; C on X-008, X-010, C-001, C-002, C-005). ACCEPT. PLAN-DESIGN line 93 lists `Skill`, line 157 makes the call, and lines 749 to 758 hold the subsection (read in round 1).
7. **No WC-4 worker fields in the contract** (B and C on C-004). ACCEPT. PLAN-DESIGN line 753 reads back "its own worker contract", and the fields are defined at `~/.claude/WORKER-CONTRACT.md` line 34 (read).
8. **"Never makes the planning run partial"** (B on C-005). ACCEPT. PLAN-DESIGN line 754 says a ClickUp wait makes the outcome `partial`.
9. **New-plan-only stories get no outcome** (B and C on C-017, X-004). ACCEPT. The variant brief section 5 asks for both plans; V3's `newly-planned` covers it.
10. **`conflict` leaves the old item open** (B on C-020, X-002). ACCEPT. C's counter-concern, that the new task would publish a closed issue as current work (C advocate on X-002), is answered without blocking the rollover: the push part of the preview flags the closed issue on its new task, so the owner can refresh the plan before giving the push line.
11. **No state reason presumed done** (B and C on C-021; B on A-005). ACCEPT. The brief wants exactly one of six outcomes; guessing `done` can write a false line on the old item. V2's `unclear` plus a `decided` line is rare in practice: all 7 closed Iteration 3 stories in V2 section 5's live table carry a reason.
12. **`h-<nn>` lines are opaque** (B on C-029). REJECT. V1 section 6 prints each `h-<nn>` in the same `handmade.md` row as the task's name, link, parent, status, assignees, linked stories and the suggested action, so the owner reads exactly what the id means. V3 section 7's line, which quotes the full title and the before and after values, must be retyped exactly, which is where approval lines fail. The V3 advocate also chose A on C-029.
13. **A read-only first build gives the owner no create path** (B on C-036). PARTLY. The 17 Iteration 4 items already exist (Iteration 4 receipt), and the open owner need today is settling the three Iteration 3 items (seed brief item 3), which C-1 delivers as a report with no risk; the create path is the very next increment (V1 section 12, C-2). I accept B's point that the API facts should be gated first, so V2's I-0 test gate joins C-1.
14. **Fewer steps drop V2's duplicate scan** (B on S-005). PARTLY. V2 section 3 step 11's check that no live name appears twice is cheap (one listing) and catches what a lock cannot; it belongs in V1's `finish`. The number of steps itself is not the point.
15. **Nine library modules are more than a first build needs** (B and C on S-003). REJECT. The planning design has eight library modules, each "the only code that" handles one concern (PLAN-DESIGN lines 437 to 444, read); V1 section 1 copies that pattern, which keeps the two sibling skills alike. The amount of code is the same either way; the split only fixes where each fake and contract test lives.
16. **A per-iteration mapping is weaker than one team ledger and depends on publishing** (C on S-004 and C-008). PARTLY. V1 does not depend on publishing: the mapping lives under `state_root` and outlives every run (V1 section 2); a published receipt is only a recovery path (V1 Q3). I accept two additions from V3: a team-level writer lock (C-041), and reading every iteration's mapping under the team's `state_root` when deciding what is hand-made. I reject one team file for all iterations: V3 section 4 says "A corrupt, missing or conflicting ledger stops the writer" and section 2 that "an inaccessible ledger means no writes", so one bad file stops every iteration at once.
17. **Joined string keys** (C on C-007). ACCEPT, as in round 1.
18. **Status in the drift check flags every started task** (B on C-011, aimed at status-sensitive checks). REJECT for V1. V1 compares with the value seen at preview (`changes.json` holds "the status, assignees and name seen at preview", V1 section 7; drift row, V1 section 8), so a task started before the preview is not flagged; only a change between preview and apply is, which is exactly a change the owner did not see. B's concern is real for B's own baseline taken at creation (V2 section 4), which is why B has to leave status out.
19. **A row-level skip on drift instead of a full stop** (C on C-012 and X-006). REJECT. V1 skips the changed row and every row that requires it (V1 section 8, `requires <action id>`), and every other row still reads live, compares and writes only the approved value (V1 section 10). C's full stop adds no protection to those rows and makes the owner re-approve everything for one edit.
20. **An unknown comment is not resent** (B on C-014). REJECT that a repost is better: a repost from an uncertain state can duplicate, and V2 section 4 admits it. But the merged close order needs the close to wait for the verified comment, which V3 section 4 states and V1 does not, so I move C-014 to C.
21. **Assuming a repository for a bare number** (C on C-025). REJECT. V1 never assumes: without `--default-repo` the story is `unreadable` (V1 section 5 rule 2; `test_import_receipt.py`, V1 section 13), and with it only when the previous handoff holds an unprefixed story file. V3's "stop" is V1's default; V1 adds one explicit, recorded owner resolution.
22. **Bind the rendered preview bytes too** (C on C-031). PARTLY. Folding the hash of `preview.md` into the 12-hex code costs nothing and catches an edited owner file; I reject the full 64-character hash in the line the owner types (V3 section 7).
23. **Wrong count of carried stories** (B and C on X-011). ACCEPT. The V3 advocate's read-only comparison and V2 section 5 both find 14 shared numbers; V1's "other 14" holds for 6.
24. **An offline preview when the token is missing** (C on C-039). REJECT. V3 section 8's labelled offline preview is scope nobody asked for; `skipped` with `no_token` is the honest result and matches `clickup_claim.py` lines 164 to 166 (read in round 1).
25. **A-001 ACCEPT is too strong** (B and C answer QUALIFY). ACCEPT. No file shows a repeat-safe create, but no variant read the ClickUp documentation either, so absence is itself unverified.
26. **A-006 should be REJECT** (B and C). ACCEPT. A complete listing proves only what the token's user can see; the assumption as stated is not established.

### Updated assessment
The merged design should keep V1's skeleton: one module per outside system (as the planning skill does), pure rollover rules with approver rulings, three short approval lines bound to file hashes, a write allow-list per step, the delta re-run, the bare-number guard and a read-only first increment. From V3 it should take the duplicate-safety rules (never resend an uncertain create, the recovery line once its round trip is proven, tuple keys, a team writer lock, comment verified before close, `inaccessible` apart from deleted), the union scope with `newly-planned`, and the nested call as PLAN-DESIGN line 752 describes it. From V2 it should take the WC-4 contract and `partial` escalation (line 754), the outcome words and the `unclear` route, closing a planned-but-closed story's old item with a finding, per-item reassign as the owner's choice, the API-facts gate, the duplicate scan after each run, and showing who each change affects. Two answers are combinations none states: the nested call (C-003) and the call order (X-009); both are in the table.

### New evidence
1. V3 section 7 says "A resume with unchanged hashes can use still-valid exact-scope approvals", and V3 section 9 says "A repeated planning close step resolves that same run and resumes it". Together, a planning close step re-run after the owner approved a push could carry the ClickUp run into `apply` inside the planning session, breaking AG-11 (the nested call writes nothing). This is the mechanism behind the B and C advocates' C-003 objections.
2. PLAN-DESIGN line 752 passes only "the run directory and the iteration's id from `facts.json`". Neither V1's `--caller --output-dir` nor V2's `--nested --report-dir` is passed, so a nested-mode flag needs a planning change. A rule that a `--plan-run` start always ends at the preview, and that writes happen only under `--resume <run id>` with an approval line, needs none; the contract path can be fixed by the skill itself, which line 753 allows ("where that skill writes it is its own design").
3. V2 section 5's live table gives a state reason for every one of the 7 closed Iteration 3 stories (446, 702, 333, 825, 540, 555 completed; 699 not planned), so the `unclear` route that V2 adds for a missing reason is rare in this team's real data and costs the owner little.
4. V1 section 7 (`changes.json` holds the values "seen at preview") and section 8 (drift is a difference from those values) show V1's drift check is anchored at preview time, not at creation, so it does not flag work started before the preview.
5. PLAN-DESIGN lines 437 to 444 list eight library modules, each the only code for one concern (`lib/gh.py` "every GitHub call", `lib/keys.py` "the only code that builds or parses keys"), the pattern V1 section 1 follows.
6. PLAN-DESIGN line 751 ("the record's first line still flips last, [REQ 8.2]") and line 160 (every wave records its hashes in `state.json` and one `ends_<wave>()` decides whether it ended) give an intake check that works with the current call order: accept a planning run whose waves 1 to 12 ended, without reordering the planning record as V3 section 9 proposes.
7. V3 section 4 ("A corrupt, missing or conflicting ledger stops the writer") and section 2 ("an inaccessible ledger means no writes") show the cost of one team file: one bad file stops every iteration.

### Shared-assumption responses
| Point | Response | Reason |
|---|---|---|
| A-001 | QUALIFY | Changed from ACCEPT: no file read shows a repeat-safe create or conditional write, so the design must not rely on one, but no variant read the ClickUp documentation, so its absence is UNVERIFIED; the API-facts gate (V2 section 12 I-0) should check, and until then an uncertain create stays unknown (V3 section 4). |
| A-002 | QUALIFY | Use the planning files only through a versioned read contract with a test (V2 section 9 item (d)) and an intake that refuses unknown shapes (V1 `E-CLK-PLAN-SHAPE`), and accept a run whose waves 1 to 12 ended (PLAN-DESIGN line 160) because the record's first line flips after the call (line 751). |
| A-003 | QUALIFY | The approver's exact line is the authority (Leandro has left, so his word cannot be required), but the preview names the creator and assignee of each changed task (V2 section 6) so the owner knows whom it touches. |
| A-004 | QUALIFY | Existing time survives because nothing is deleted (V1 section 10), but whether a closed task still takes new time is UNVERIFIED (V2 R7); probe it before any comment promises more than "time logged here stays here". |
| A-005 | QUALIFY | Known reasons are evidence (`completed` gives done, `not_planned` gives cancelled), and in this team's data every closed story had one (V2 section 5); a missing reason goes to the owner as `unclear` (V2 section 5 rule 6), never guessed. |
| A-006 | REJECT | Changed from QUALIFY: a complete listing proves only what the token's user can see, so "no candidate" and "hand-made" cannot rest on it as stated; check the token's user is the configured writer (V2 section 3 step 0), say the premise in the preview, and treat an unreadable mapped id as `inaccessible` (V3 section 8). |

### Per-point positions
| Point | Winner | Note |
|---|---|---|
| S-001 | B | HOLD: V2 section 1's RC1 to RC7 table ties each rule to a file-cited defect of the throwaway scripts (diff U-001). |
| S-002 | A | HOLD: V1's tables with section cross-references (sections 3 and 8) are easiest for an owner to scan; the V3 advocate agrees. |
| S-003 | A | HOLD: the planning design has eight library modules, each the only code for one concern (PLAN-DESIGN lines 437 to 444), and V1 section 1 follows the same pattern; the code volume is the same either way. |
| S-004 | A | HOLD: per-iteration state that outlives runs (V1 section 2), plus V3's team writer lock and reading every iteration mapping for the hand-made check; one team file stops every iteration when it is bad (V3 sections 2 and 4). |
| S-005 | NONE | CHANGED from A: V1's ten steps plus V2's duplicate scan (V2 section 3 step 11) folded into `finish`, and no step for V3's preview-accepted line, which the V3 advocate also drops (round 1 concession 4). |
| S-006 | A | HOLD: named codes in three places follow PLAN-DESIGN rule R20, and V1 section 8 lists all 27 with exit codes. |
| S-007 | C | HOLD: V3 section 1's seven flags with `--iteration <id>` match PLAN-DESIGN line 752 and need no nested mode. |
| S-008 | B | HOLD: V2 section 12's I-0 probe before any write is the one structural difference that lowers risk. |
| S-009 | A | HOLD: one question at a time with a line per answer (V1 section 14) fits how the owner answers; V3 section 14 says none is needed although `closed_status` has no default (V3 section 11). |
| S-010 | C | HOLD: V3's list matches the current files and records negative evidence (`stories/IC-733.md`). |
| C-001 | C | HOLD: V3 section 9 resolves the command file first, then `/sc:<value>` through Skill, as PLAN-DESIGN line 752 says. |
| C-002 | C | HOLD: the run path and the iteration id from `facts.json`, exactly what line 752 passes (V3 section 9). |
| C-003 | NONE | CHANGED from C: V3 sections 7 and 9 let a repeated planning close step resume an approved run into `apply` (new evidence 1), and a nested flag needs a planning change (line 752); best is V3's flag-free call with V1's rule that a `--plan-run` start always ends at the preview, writes only under `--resume <run id>` with the approval line. |
| C-004 | B | HOLD: WC-4 fields (`~/.claude/WORKER-CONTRACT.md` line 34) plus a closed `waits` list that maps onto PLAN-DESIGN line 754 (V2 section 9). |
| C-005 | B | HOLD: PLAN-DESIGN line 754 makes a ClickUp wait one `escalations` entry with outcome `partial`, as V2 section 9 says. |
| C-006 | NONE | HOLD: the still-needed planning changes are V2 section 9 item (d), a versioned read contract with the iteration dates, and an intake that accepts waves 1 to 12 ended (line 160); V3's reorder breaks REQ 8.2 (line 751). |
| C-007 | C | HOLD: tuple keys (V3 section 4) remove the cross-config collision that PLAN-DESIGN line 233 only refuses within one config. |
| C-008 | A | HOLD: one mapping per iteration under `state_root` that outlives runs (V1 section 2), with V3's team writer lock and an all-mappings hand-made check added; it does not depend on publishing (V1 Q3 is recovery only). |
| C-009 | C | HOLD: V3 section 4's recovery line is the adoption proof once its round trip passes the probe and the owner accepts the extra line; V1 section 4's rule only lists candidates for an owner `adopt` line. |
| C-010 | NONE | HOLD: keep an uncertain create `unknown` (V3 section 4) and release it only by one named owner line in the next preview, the combination the V2 advocate also states (round 1 concession 1, "until a person or a verified API fact settles it"). |
| C-011 | A | HOLD: V1 compares with values seen at preview (V1 sections 7 and 8), so work started before the preview is not flagged and a status change after it is; V2 section 4 must drop status only because its baseline is taken at creation. |
| C-012 | A | HOLD: V1 section 8 skips the changed row and rows that require it, and every other row still reads live before writing (V1 section 10); V2 section 8 is the same rule, and V3's full stop adds only a re-approval. |
| C-013 | C | HOLD: retry a write only when a verified contract proves the refusal had no effect, else reconcile (V3 section 8). |
| C-014 | C | CHANGED from A: V3 section 4 has V1's marker-and-read-first rule and adds that the close waits for the verified comment, which the merged close order needs (V3 sections 4 and 8). |
| C-015 | C | HOLD: comment verified before the status (V3 section 4), so an item is never left closed without its reason. |
| C-016 | A | HOLD: pure first-match rules with the rule that fired (V1 section 5); the V3 advocate dropped the model rollover worker (round 1 concession 1). |
| C-017 | C | HOLD: the union of both plans with `newly-planned` (V3 section 5), as the variant brief section 5 asks. |
| C-018 | A | HOLD: V1 section 5's table says what each source decides and never decides; add V2's identity by ClickUp user id (V2 section 5). |
| C-019 | B | HOLD: V2 section 5's words are closest to the brief's six outcomes. |
| C-020 | B | HOLD: close the old item with the story `done` and a finding (V2 section 5 rule 4), and flag the closed issue in the push part so the owner can refresh the plan before the push line, which answers the V3 advocate's concern. |
| C-021 | B | CHANGED from A: V2 section 5 rule 6 keeps every story to one of the brief's six outcomes without guessing, and its cost is small because all 7 closed Iteration 3 stories carry a reason (V2 section 5). |
| C-022 | A | HOLD: V1 section 5 rule 1 records the approver's quoted words and the destination issue in `rulings.tsv`, a concrete mechanism. |
| C-023 | B | HOLD: close and link by default, reassign per item as the owner's choice after `assignees.rem` is verified, never move (V2 section 5). |
| C-024 | B | CHANGED from A: V1 and V2 hold the same rule (close with a "still open, not planned" line, the owner may keep an item), and V2's `keep <clickup id>` names the id the owner sees in the preview, plainer than V1's `except a-<nn>` (V2 section 7). |
| C-025 | A | HOLD: without `--default-repo` a bare number is `unreadable` (V1 section 5 rule 2), so V1 already stops where V3 stops and adds one recorded owner resolution. |
| C-026 | A | HOLD: read each receipt id live and stop on any item that matches no desired key (V1 section 4), plus V3's import once by content hash (V3 section 2); the V2 advocate calls V1's stop "a safe alternative". |
| C-027 | B | CHANGED from A: all three agree on the order (AG-13), and V2 section 5 gives the parent's closing comment text, the one detail V1 leaves to a template. |
| C-028 | NONE | HOLD: V1 section 6's detail for related tasks plus one name-and-link line for every other unmapped task meets the seed brief item 4 ("lists them") without burying the owner, which V3 section 6's full detail would. |
| C-029 | A | HOLD: close or comment only, by a short line whose ids sit in the same row as each task's name and link (V1 section 6); the V3 advocate agrees. |
| C-030 | A | HOLD: three lines (V1 section 7); all three advocates chose A in round 1. |
| C-031 | A | HOLD: one 12-hex code per line, the journal outside it (V1 section 7), now also covering the hash of `preview.md` as the V3 advocate asks. |
| C-032 | C | CHANGED from NONE: the V3 advocate dropped the model rollover worker (round 1 concession 1), so what remains of V3 sections 2 and 3, the shell-less `iterplan-worker` only after its preflight accepts the job and no import across skill folders, is the combination I asked for. |
| C-033 | A | HOLD: form, jargon, links, counts and names checked, each a failing fixture (V1 sections 3 and 13). |
| C-034 | A | HOLD: per-step allow-list of exact task ids (V1 section 10); all three advocates chose A. |
| C-035 | B | HOLD: V2 section 12 I-0 with `test_api_facts.py` failing while a used fact is UNVERIFIED. |
| C-036 | A | HOLD: V1 section 12 C-1 writes nothing, settles the open Iteration 3 review, and must reproduce the real Iteration 4 preview JSON; add V2's I-0 test gate to it. |
| C-037 | A | HOLD: stop on a list whose folder id differs, never on its stale name (V1 section 8). |
| C-038 | C | HOLD: `item_inaccessible` apart from `item_missing` (V3 section 8). |
| C-039 | A | HOLD: `skipped` with `no_token`, as `clickup_claim.py` lines 164 to 166 return; V3's offline preview is unrequested scope. |
| C-040 | C | HOLD: the planning team file already holds a time zone (PLAN-DESIGN line 21), and V3 section 11 refuses the claim skill's environment scope. |
| C-041 | C | HOLD: a team `writer.lock` (V3 section 2); V1's per-run lock lets two runs of one iteration push at once. |
| C-042 | A | HOLD: only V1 section 4 plans create, close and update rows by key and refuses to overwrite a hand-edited description. |
| C-043 | B | HOLD: V2 section 6 shows creator and assignee and allows an optional `confirmed-with`. |
| C-044 | B | HOLD: only V2 (R7, I-0) checks whether a closed task still takes time. |
| C-045 | NONE | HOLD: no variant proves visibility; combine V2 section 3 step 0's writer check, a preview line stating the premise, and V3 section 8's `item_inaccessible`. |
| X-001 | C | HOLD: zero matches is not proof (V3 section 4). |
| X-002 | B | HOLD: as C-020, with the closed issue flagged in the push part. |
| X-003 | B | HOLD: as C-023. |
| X-004 | C | HOLD: only V3 section 5 matches the brief's scope. |
| X-005 | C | HOLD: comment verified before status (V3 sections 4 and 10). |
| X-006 | A | HOLD: as C-012; V1 section 8 states the dependent-row rule (`requires <action id>`) for every failure, V2 only for a missing link target. |
| X-007 | C | HOLD: V3 section 8's one consistent rule. |
| X-008 | C | HOLD: PLAN-DESIGN lines 93, 157 and 749 to 758 match V3. |
| X-009 | NONE | HOLD: keep PLAN-DESIGN line 751's order (the first line flips last, REQ 8.2) and make every intake accept a run whose waves 1 to 12 ended in `state.json` (line 160); V3 section 9's reorder writes to the record after it says complete. |
| X-010 | C | HOLD: V3 section 9 matches lines 752 and 754. |
| X-011 | B | HOLD: 14 shared numbers, as V2 section 5 and the V3 advocate's comparison find. |
| X-012 | C | HOLD: V3 section 3 states the rule without an unproven install premise. |
| A-001 | QUALIFY | CHANGED from ACCEPT: absence of a repeat-safe create is unverified, since no variant read the ClickUp documentation; the I-0 gate checks it (V2 section 12). |
| A-002 | QUALIFY | HOLD: a versioned read contract (V2 section 9 item (d)) and an intake that accepts waves 1 to 12 ended (PLAN-DESIGN line 160). |
| A-003 | QUALIFY | HOLD: the approver's line is the authority, and the preview names each affected creator and assignee (V2 section 6). |
| A-004 | QUALIFY | HOLD: existing time survives (V1 section 10); new time on a closed task is UNVERIFIED (V2 R7). |
| A-005 | QUALIFY | HOLD: known reasons are evidence; a missing reason goes to the owner (V2 section 5 rule 6). |
| A-006 | REJECT | CHANGED from QUALIFY: a complete listing proves only what the token's user sees, so the assumption as stated does not hold (V3 section 8; B and C advocates). |
