Status: complete

# Round 2 advocate B (variant 2)

### Response to criticisms
1. **A second create after an empty listing** (A weakness 9; C weakness 7; C-010, X-001). ACCEPT. B section 4 writes a new `:r2` intent after "no match after a complete read"; no file shows that an empty listing proves the first send failed, and this skill cannot delete a twin. An uncertain create stays `unknown`. A's idea (round 2 A, C-010) of releasing it only by one named owner line in the next preview removes C's "stuck forever" cost, and I take it.
2. **Retrying a POST on 429** (A weakness 10; C on X-007). ACCEPT. I read `clickup_claim.py` lines 107 to 123 in round 1: the loop retries any method once on 429. B section 3 copies that and B section 8 says the opposite. The merged rule is C section 8: write retry only when a verified contract proves no effect; keep B's `min_interval_seconds` pacing.
3. **Review scope is tracked stories only** (A weakness 7; C weakness; C-017, X-004). ACCEPT. variant-brief.md section 5 asks for both plans. The union with `newly-planned` is right; B's `untracked` line stays as a report line inside it.
4. **Journal and mapping live in one run folder** (A weakness 8; C on S-004 and C-008). ACCEPT. B section 2 names the folder with a timestamp, so a fresh `--plan-run` of the same iteration starts with an empty journal and relies on name collisions (B section 4, last paragraph of "How a re-run finds items"). A per-iteration ledger under `state_root` is better. I do not accept one team file for everything: C section 4 says a corrupt ledger "stops the writer", so one bad file would stop every iteration; take A's per-iteration mapping plus C's team writer lock.
5. **The session reads untrusted issue titles** (A weakness 11; C on C-032). ACCEPT. B section 10 says "the session never sees" the token because "the environment is not passed in", but B section 1 gives the skill `Bash`, and B names no mechanism that strips the environment. Text built from other people's titles must go through the shell-less guarded worker (C section 3, used only after its preflight accepts the job), with no import across skill folders.
6. **Approval staleness is unclear** (A weakness 12). ACCEPT. B section 7 says a changed live fingerprint "changes the code of the part it feeds" and also that a hand edit "stales only that item's" approval. The first is wrong. Codes must be computed only from the preview files and preview-time observations; a live difference becomes per-item drift at apply (A section 7 and 8).
7. **Comment repost when comments cannot be read** (A on C-014; C on C-014). ACCEPT. A duplicate comment is harmless, but the only reason to repost is an unreadable comment endpoint, and every variant marks that endpoint UNVERIFIED. With the I-0 gate (B section 12) the close handler stays off until comment reading is recorded, so C section 4's rule (marker, read first, close waits for the verified comment) has no deadlock. Repost-tagged-`repeat` remains only as a fallback if I-0 shows comments cannot be read, and then only on the owner's line.
8. **Status in the drift check** (A round 2 criticism 18; C on C-011). ACCEPT. I argued status must be left out because people move it. A's reply is right: V1 compares with the value seen at preview (A section 7, `changes.json`; section 8), so work started before the preview is not flagged. An old item that went to "in progress" after the preview is also exactly what a person closing it would want to know. Keep my read-back baseline only for detecting hand edits of text between creation and a later update.
9. **Wrong list is only a finding** (A and C on C-037). ACCEPT. Stop when the list read fails or its folder differs (A section 8); do not check the list name (B RC6 stands as the reason).
10. **Assumes IronbellyOrg/IronClaude for bare numbers** (A and C on C-025). ACCEPT. B R4 admits it. A's `--default-repo` rule with the 552 guard is better.
11. **Five approval lines, live-recomputed codes** (A on C-030 and C-031). ACCEPT. Three lines (A section 7) with a bound file that is never edited after the preview.
12. **Thirteen flags, `--sync`, ten modules** (A and C on S-003, S-007). PARTLY. S-007: ACCEPT, `--sync` was unrequested, and B's `--nested --report-dir` is not what the planning design passes (design-spec.md line 752 passes only the run directory and the iteration id). S-003: the criticism of my four-module vote (A) is right: the planning design itself has eight library modules, each "the only code" for one concern (design-spec.md lines 437 to 444), so A's nine are the sibling pattern, and I withdraw my C vote.
13. **Hand-made group (b) is only counted** (A on C-028 as NONE). ACCEPT. The owner's brief says hand-made tasks are listed (seed-brief.md line 22). Related tasks get full detail; every other unmapped task gets one name-and-link line.
14. **B's `--adopt-receipt` never says how a receipt item gets a local id** (my own re-read for C-026). ACCEPT. B section 5 checks id, name and assignee against the receipt, not against a desired item. A section 4 matches each receipt item to a desired item key by the name templates and stops on a miss, which closes the gap; add C's once-by-content-hash import.
15. **First increment** (A on C-036: read-only first with the I-0 gate). ACCEPT. B section 12 I-1's own acceptance says "the same run with the 17 receipt items adopted creates nothing", so for Iteration 4 it creates no item; the owner's open need is the review and close of Iteration 3 (seed-brief.md item 3), which a read-only first build delivers. Take I-0 first, then A's read-only C-1, then the create path.
16. **Reviewing B's step count and verify step** (A on S-005). PARTLY. A agrees the duplicate scan belongs in `finish`; I take A's ten steps plus that scan and no extra preview-accepted step.
17. **C's whole stop on any hand edit** (C on C-012, X-006). REJECT. Run the global drift preflight before the first write, but drop only the drifted row and rows that need it (A section 8, `requires <action id>`); stopping everything adds no safety to rows that still read live before writing (A section 10) and costs a full re-approval.
18. **Refresh the plan before publishing when a planned story is closed** (C on C-020, X-002). PARTLY. Issue 825 is closed as completed (read 2026-12-11) and the Iteration 4 plan lists it. Blocking all creates for one closed issue stops everything. The merged rule is A's: the old item closes `done` with a finding, and the push part of the preview marks the closed issue on its new task so the owner can refresh the plan before giving the push line.
19. **Offline preview when there is no token** (C on C-039). REJECT, and this is not B's position; B section 8 stops. `skipped` with `no_token` matches `clickup_claim.py` lines 164 to 166.
20. **Approver authority is not established by an optional note** (C on C-043). PARTLY. B section 11 has `approver` and `writer` in the team file, and B section 7 refuses a line from any other person. `confirmed-with` is only extra context, not authority.
21. **B's already-resolved planning-tool question** (C on S-009). ACCEPT. Q1 and R2 are moot since design-spec.md line 93 lists `Skill`, line 157 makes the call and lines 749 to 758 hold the subsection.
22. **Call order and complete record** (A new evidence 6, X-009). ACCEPT as a correction of B and of my round 1 vote. B section 3 step 1 would stop every nested call under design-spec.md line 751. A's fix needs no planning change: intake accepts a run whose waves 1 to 12 ended in `state.json` (line 160, `ends_<wave>()`), and line 751's "first line still flips last" stays true.

### Updated assessment
What B got right and the merged design should keep: the RC table method (every rule answers an observed defect), the live GitHub worked example (6 done, 1 cancelled, 7 rolled over; 825 and 699 re-read), the I-0 API-facts gate with a test that fails on a used UNVERIFIED fact, outcome words close to the brief's six, `unclear` going to the owner, close and link by default with reassign as the owner's per-item choice after `assignees.rem` is verified, the creator and assignee shown in the preview, the time-after-closing probe, and `keep <id>` for a dropped story.

What to take from A: per-iteration journal, one module per outside system, three short approval lines, per-step write allow-list, delta re-run, bare-number guard with the 552 test, folder-id list check, preview-time drift anchor, `skipped` for no token. From C: never resend an uncertain create, the recovery line once the probe shows it survives a round trip, tuple keys, team writer lock, comment verified before status, `item_inaccessible` apart from deleted, union scope with `newly-planned`, and the nested call as design-spec.md line 752 describes it. Two answers are combinations: the nested call (a `--plan-run` start always ends at the preview, writes only under `--resume <run id>` with the approval line, contract path fixed by this skill) and the call order (intake accepts a run whose waves 1 to 12 ended).

### New evidence
1. design-spec.md lines 437 to 444 list eight library modules, each "the only code" for one concern (`lib/gh.py` "every GitHub call", `lib/keys.py` "the only code that builds or parses keys"). A one-module-per-system split (A section 1) copies the sibling skill; my round 1 vote for four modules was wrong.
2. design-spec.md line 752 passes "the run directory and the iteration's id from `facts.json`" and line 753 leaves the contract path to the called skill ("where that skill writes it is its own design"). Neither `--caller --output-dir` (A) nor `--nested --report-dir` (B) is passed, so a nested flag needs a planning change; a rule that `--plan-run` always ends at the preview does not.
3. design-spec.md line 160: every wave records hashes in `state.json` and one `ends_<wave>()` per row decides whether it ended; line 751: "the record's first line still flips last". Together they give an intake check that works with the current call order.
4. seed-brief.md line 22: hand-made tasks are "listed" and never changed without a named approval. A count-only group (B section 6 group b) does not list them.
5. B section 12 I-1 acceptance: "the same run with the 17 receipt items adopted creates nothing", so I-1 adds no item for Iteration 4.
6. B section 1 gives the skill `allowed-tools: Read, Write, Edit, Bash`, and B section 10 states no mechanism that keeps `CLICKUP_API_TOKEN` out of that session's shell; the "session never sees it" claim is unsupported.
7. The two live reads from round 1 stand (issue 825 closed as completed 2026-12-09, issue 699 closed as not planned 2026-11-27); each of the 7 closed Iteration 3 stories in B section 5 carries a state reason, so the `unclear` route is rare and cheap in this team's data.

### Shared-assumption responses
| Point | Response | Reason |
|---|---|---|
| A-001 | QUALIFY | HOLD: no file shows a repeat-safe create, but no variant read the ClickUp documentation, so absence is UNVERIFIED; the I-0 gate checks it and an uncertain create stays unknown (C section 4). |
| A-002 | QUALIFY | HOLD: use planning files only through a versioned read contract with a test (B section 9 item d), and an intake that accepts a run whose waves 1 to 12 ended (design-spec.md line 160). |
| A-003 | QUALIFY | HOLD: the approver's line is the authority (Leandro has left); the preview names creator and assignee and allows `confirmed-with`, never required (B section 6, Q8). |
| A-004 | QUALIFY | CHANGED from REJECT: existing time survives because nothing is deleted (A section 10), so the assumption is half true; only future logging on a closed task is UNVERIFIED and is probed in I-0 (B R7). |
| A-005 | QUALIFY | CHANGED from REJECT: a known reason is evidence, and the 2 I re-read and the 7 in B section 5 all carry one; a missing reason goes to the owner as `unclear`, never guessed. |
| A-006 | REJECT | HOLD: a complete listing proves only what the token's user sees; add the writer check (B section 3 step 0), a preview line stating the premise and `item_inaccessible` (C section 8). |

### Per-point positions
| Point | Winner | Note |
|---|---|---|
| S-001 | B | HOLD: the RC1 to RC7 table ties each rule to a defect with file and line (B section 1; diff U-001); all three advocates agree. |
| S-002 | B | HOLD: A and B both use tables, and B's file and line cites make each rule checkable; low severity. |
| S-003 | A | CHANGED: the planning design has eight modules, each the only code for one concern (design-spec.md lines 437 to 444), so A section 1's one module per outside system copies the sibling skill. |
| S-004 | A | HOLD: a per-iteration journal that outlives runs (A section 2), with C's team writer lock added; B section 2's per-run journal is the weaker layout. |
| S-005 | NONE | CHANGED: A's ten steps plus B's duplicate scan folded into `finish` (B section 3 step 11), and no preview-accepted step (C section 7, which C dropped in round 1). |
| S-006 | A | CHANGED: A section 8 gives each of its 27 codes a row and an exit code in `data/error-codes.json`, following the planning design's registry rule; B's list is shorter and inline. |
| S-007 | C | CHANGED: seven flags with `--iteration <id>` match design-spec.md line 752; the nested flags of A and B are not passed by planning, and B's `--sync` was unrequested. |
| S-008 | B | HOLD: I-0 records every ClickUp fact before any write (B section 12); A and C agree it lowers risk. |
| S-009 | A | HOLD: one question at a time with a line per answer (A section 14); B's Q1 and R2 are moot (design-spec.md lines 93, 157, 749 to 758). |
| S-010 | C | HOLD: C records its negative evidence, the failed path `stories/IC-733.md` (C closing list). |
| C-001 | C | HOLD: command file first, then `/sc:<value>` through Skill, as design-spec.md line 752 says (C section 9). |
| C-002 | C | HOLD: run path and iteration id from `facts.json` only, as line 752 passes. |
| C-003 | NONE | CHANGED: a nested flag needs a planning change (line 752 passes only the run path and iteration id), and C section 9's resume could carry an approved run into apply; a `--plan-run` start always ends at the preview and writes only under `--resume <run id>` with the line. |
| C-004 | B | HOLD: WC-4 worker fields plus a closed `waits` list that maps onto design-spec.md line 754 (B section 9). |
| C-005 | B | HOLD: a wait is one `escalations` entry with outcome `partial` and a failure records "ClickUp: not called (reason)" (design-spec.md lines 754 and 755; B section 9). |
| C-006 | NONE | CHANGED: the planning design needs a versioned read contract with the iteration dates (B section 9 item d) and an intake that accepts waves 1 to 12 ended (line 160); C's reorder would break line 751's "first line flips last". |
| C-007 | C | CHANGED: tuple keys (C section 4) cost little and cover a planning config amended between runs, which the loader's within-one-config refusal does not (design-spec.md line 233 per diff C-007). |
| C-008 | A | HOLD: one mapping per iteration under `state_root` that outlives runs (A section 2), plus a published receipt and B's `--from-live` fallback (B R9) for recovery. |
| C-009 | C | CHANGED: C section 4's recovery line is the adoption proof once the probe shows it survives a round trip; A's name, parent and link rule only lists candidates for an owner `adopt` line. |
| C-010 | C | HOLD: zero matches stays unknown (C section 4), released only by one named owner line in the next preview (A round 2). |
| C-011 | A | CHANGED: compare with the value seen at preview, status included (A sections 7 and 8), because a task started after preview should not be closed by surprise; B's read-back baseline stays for text hand edits. |
| C-012 | A | CHANGED: run a drift preflight, drop only the drifted row and rows that need it (A section 8, `requires <action id>`); B section 8 states that rule only for a missing link target. |
| C-013 | C | HOLD: retry a write only when a verified contract proves no effect (C section 8); keep B's pacing (B section 3). |
| C-014 | C | CHANGED: marker, read first, close waits for the verified comment (C sections 4 and 8); with the I-0 gate the close handler stays off until comments are readable, so there is no deadlock. |
| C-015 | C | CHANGED: comment verified before status (C section 4); B's comment-then-status order is the same direction without the verification. |
| C-016 | A | CHANGED: A section 5's pure first-match rules plus an approver `handled` ruling cover more than B's rule table, and B's `unclear` route is added. |
| C-017 | C | HOLD: the union of both plans with `newly-planned` (C section 5); B's tracked-only scope was wrong (variant-brief.md section 5). |
| C-018 | A | HOLD: A section 5's table says what each source decides and never decides; add B's identity by ClickUp user id (B section 5, RC5). |
| C-019 | B | HOLD: B section 5's words map one to one onto the brief's six outcomes, plus `unclear`, `unknown` and `untracked`. |
| C-020 | B | HOLD: GitHub outranks the plan, so the old item closes `done` with a finding (B section 5 rule 4; issue 825 is closed), and the push part marks the closed issue for the owner (A round 2). |
| C-021 | B | HOLD: `unclear` goes to the owner (B section 5 rule 6); A moved to B in round 2. |
| C-022 | A | HOLD: an approver `handled` ruling with quoted words ranks first (A section 5 rule 1, section 7). |
| C-023 | B | HOLD: close and link by default, reassign only as the owner's per-item choice after `assignees.rem` is verified, never move (B section 5, Q2); A accepts this in round 2. |
| C-024 | B | HOLD: dropped stories go in the close comment and the owner may answer `keep <clickup id>` (B section 5, section 7); A moved to B. |
| C-025 | A | HOLD: `--default-repo` only with an unprefixed story file in the previous handoff, with the 552 guard (A section 5; diff U-007, U-008); without it the story is unreadable. |
| C-026 | A | CHANGED: A section 4 matches each receipt item to a desired item key and stops on a miss, which fills the gap in B section 5 (no local id for an adopted item); add B's live read of each id and C's import once by content hash. |
| C-027 | B | HOLD: children first, parent last with the fixed comment text (B section 5), a hand-made child keeps the parent open; all three agree on the order (AG-13). |
| C-028 | NONE | CHANGED: related tasks in full detail (A section 6) plus one name-and-link line for every other unmapped task, because the owner's brief says hand-made tasks are listed (seed-brief.md line 22) and B's count-only group does not list them. |
| C-029 | A | CHANGED: one line may approve several named `h-<nn>` ids printed in the same row as each task (A section 6, section 7); C's line retypes a full title and B's needs one line per task and action. |
| C-030 | A | CHANGED: three lines (A section 7); B's five lines are more than the owner needs. |
| C-031 | A | CHANGED: one 12-hex code over a bound file that is never edited after the preview (A section 7), with the hash of `preview.md` folded in as C asks. |
| C-032 | C | CHANGED: C section 3's guarded worker only after its preflight accepts the job and no import across skill folders; my session path exposes the session to untrusted titles with a shell in reach (B sections 1 and 10). |
| C-033 | A | CHANGED: A section 3 checks sentence and word counts, no URL or bare number in the sentences, one link per story, counts and the person's name; B section 3 has no names check. |
| C-034 | A | HOLD: per-step allow-list of exact task ids, unknown POST never resent, injected transport and a parity test (A sections 3 and 10); B's pacing is added. |
| C-035 | B | HOLD: I-0 with a test that fails while a used fact is UNVERIFIED (B section 12); all three advocates agree. |
| C-036 | A | CHANGED: B section 12 I-1 creates nothing for Iteration 4 (its own acceptance, 17 items adopted), while A's read-only C-1 delivers the Iteration 3 review the owner needs now; put B's I-0 gate first. |
| C-037 | A | CHANGED: stop when the list read fails or its folder differs (A section 8), never on the list name (B RC6). |
| C-038 | C | HOLD: `item_inaccessible` apart from `item_missing` (C section 8). |
| C-039 | A | HOLD: `skipped` with `no_token` as `clickup_claim.py` lines 164 to 166 return; B's `failed` is wrong for a nested call. |
| C-040 | C | HOLD: refuse another tool's environment scope and report a difference (C section 11). |
| C-041 | C | HOLD: a team `writer.lock` (C section 2); B accepts the two-machine case as a residual risk (B R3). |
| C-042 | A | HOLD: only A section 4 plans create, close and update rows by key and refuses to overwrite a hand-edited description. |
| C-043 | B | HOLD: only B shows creator and assignee and allows `confirmed-with` (B section 6, Q8). |
| C-044 | B | HOLD: only B probes whether a closed task still takes time (B R7, I-0). |
| C-045 | NONE | CHANGED: no variant proves visibility; combine the writer check (B section 3 step 0), a preview line stating the premise and `item_inaccessible` (C section 8). |
| X-001 | C | HOLD: zero matches is not proof (C section 4); my B section 4 was wrong. |
| X-002 | B | HOLD: as C-020, with the closed issue flagged in the push part. |
| X-003 | B | HOLD: owner's per-item choice, never a move (B section 5); A accepts it in round 2. |
| X-004 | C | HOLD: only C section 5 matches variant-brief.md section 5. |
| X-005 | C | CHANGED: comment verified before status (C sections 4 and 10); A's status-first order is the failure. |
| X-006 | A | CHANGED: A section 8's dependent-row rule for every failure, with a preflight, beats C's whole stop and B's partial statement. |
| X-007 | C | HOLD: one consistent retry rule (C section 8); B section 3 against section 8 contradicts itself. |
| X-008 | C | HOLD: design-spec.md lines 93, 157 and 749 to 758 match C. |
| X-009 | NONE | CHANGED: keep line 751's order and have every intake accept waves 1 to 12 ended (line 160); C section 9's reorder conflicts with "first line flips last". |
| X-010 | C | HOLD: C matches lines 752 and 754 of the current design. |
| X-011 | B | HOLD: 14 shared issue numbers, as B section 5, A and C all found on recount. |
| X-012 | C | CHANGED: C section 3 states the rule without an unproven install premise; my B section 3 asserts that another skill's folder is not installed, which is UNVERIFIED. |
| A-001 | QUALIFY | HOLD: absence of a repeat-safe create is UNVERIFIED; the I-0 gate checks the documentation (B section 12). |
| A-002 | QUALIFY | HOLD: a versioned read contract and an intake that accepts waves 1 to 12 ended (design-spec.md line 160). |
| A-003 | QUALIFY | HOLD: the approver's line is the authority, and the preview names creator and assignee (B section 6). |
| A-004 | QUALIFY | CHANGED from REJECT: existing time survives (A section 10); future logging on a closed task is UNVERIFIED (B R7). |
| A-005 | QUALIFY | CHANGED from REJECT: a known reason is evidence; a missing one goes to the owner (B section 5 rule 6). |
| A-006 | REJECT | HOLD: a complete listing proves only what the token's user sees (C section 8). |
