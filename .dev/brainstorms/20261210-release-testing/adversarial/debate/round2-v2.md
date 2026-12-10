# Round 2: Variant 2 Advocate (rebuttal)

## 1. Response to criticisms

**Response to criticisms** (V1 w = weakness in round1-v1.md, V3 w = weakness in round1-v3.md):

1. Staging check tests the daily tip, not the chosen commit (V3 w1; X-008). Conceded. V2 step 1 and R01 share V1's gap; take V3's `git merge-base --is-ancestor <staging> <sha>` before any write.
2. A missing advisory row both blocks and does not (V1 w4, V3 w5 and w10; X-002, X-003, X-007). Conceded, all three. Take V3's rule: a failed advisory row may pass, a missing one blocks; "five rows" not "four"; V1's tier rule replaces Table 2's size trigger.
3. `lastEditedAt` is UNVERIFIED (V1 w7, V3 w3; X-004). Conceded. Drop edit detection until proven; the real guard is author equal to the parent's author, live head, tree equality and a recompute from the row comments, with UNKNOWN on any read failure.
4. A waived row leaves the denominator, so waiving lifts 77.8 to 100.0 (V3 w4; X-011). Conceded. Waived rows count 0 and stay in the division (V1 D5.2); the cap of 2 stays, as V1 now also accepts.
5. Transcript store with `transcript_sha256` (V3 w7; U-009). Conceded. A local run folder is a run-log store the brief rules out and only one machine can check it. Cut it; keep the 60 line comment and R13.
6. The lock is narrower than claimed (V3 w8; A-009). Conceded. `check` must refuse on an open parent marker and on any existing bookmark branch before it pushes.
7. Reruns read only the parent's sub-issue list (V3 w9; C-012). Conceded in part: add V3's `parent-link` comment on the promotion PR. Rejected: the local journal `created.tsv`, a second source of truth beside GitHub.
8. The skill's own session runs agent rows one at a time (V3 w14; X-001). Partly conceded: it costs wall time. Not changed: the claim path is UNVERIFIED (`WORKER-CONTRACT.md:431`, as V2 s3 reads it) and V1 conceded the same in its round 2 item 2, so one poster stays.
9. Fourth script breaks the ceiling; hazards fit as notes in the row (V1 w1, V3 w6; C-001, X-010). Not conceded on the merits. The hazards are code (a private pinned `claude` copy, a real-HOME before and after check, a codegraph retry), and the v6 run went green only after review fixed a script that always exited 0 (V2 s1). One reviewed script beats the model rebuilding them each run; it is still an owner decision (V2 Q2).
10. Full suite is waivable (V3 w12; C-027). Not conceded. 9 to 13 load-sensitive failures in 6.0.0 (R6:152) mean a never-waived R03 blocks with no exit; a waiver is bound to one commit and listed, and the 10 `NW` rows stay unwaivable.
11. Live run of each changed command is dropped (V1 w10; U-001). Conceded: take V1 row S5 (list from the diff, one real run each) in place of V2's single `/sc:graph status` check.
12. Separate path-signal Table 2 beside the catalogue (V1 strength 3). Conceded: V1's `when` and `paths` columns on the row do the same job with one table, and the staleness rule reads the same column.
13. Waiver cap of 2 has no data behind it (V1 w12; U-010). Not conceded: V2 Q6 calls it a recommendation to revise after three candidates, and V1 adopts it in round 2.
14. My round 1 point that V3's `--add-blocked-by` "is not shown to exist" was wrong. `gh issue edit --help` in gh 2.103.0 lists it (run today). I withdraw that reason.

## 2. Updated assessment of Variants 1 and 3

**Updated assessment of Variants 1 and 3**:

1. V1 is the right frame for the merge: fewest files, one three-part decision rule, one record contract. Its round 2 already took my R13, single poster, waiver cap, head-bound rows and data-limit paragraph, so the two drafts now differ mostly on the fourth script and on blocked-by.
2. V3 is right on four points I got wrong or left open: the staging check against the chosen sha (X-008), `no_staging` (X-012), the lock (A-009) and INCOMPLETE as its own verdict word (C-026).
3. V3 is too heavy: 1,500 script lines, five flags, seven states, a local journal and an unkeyed digest (V3 steelmen concede cap and parent-close). I still vote against `--dry-run`, `--full`, `--extra`, the journal and the digest.
4. V3's failed-row `blocked-by` is cheap and the flag exists, so I switch on C-014 and X-006.
5. The only point where I still think V1 and V3 are both wrong is install scenarios run by the model (C-002, X-010); it is the one item I leave as an owner decision.

## 3. New evidence

**New evidence**:

- `sc-closeout-protocol` really holds 13 files: `LICENSE`, `PROVENANCE.md`, `SKILL.md` (127 lines), 3 refs, 4 templates and `scripts/` with `settle.sh` (1338 lines), `branch-landed.sh` (237) and `deny-names.txt` (12 data lines). So closeout has 2 scripts, not 3. V2's 14 files list no LICENSE or PROVENANCE (its script is adapted from this repo's own `c-e2e-run.sh`), so V2 is one file and two scripts over closeout's real shape; V1 and V3 are one script over it. The "3 scripts" ceiling is already counted loosely, which weakens the size objection but does not remove it.
- `gh issue edit --help` (gh 2.103.0, run in this checkout) lists `--add-blocked-by`, `--parent` and `--add-sub-issue`. V1's repair line and V3's blocked-by line both use real flags; the help text proves the flag, not how GitHub behaves, so a scratch rehearsal is still needed (A-004).

## 4. Revised votes

**Revised votes**:

| Point | Round 1 vote | Round 2 vote | Why (max 20 words) |
|---|---|---|---|
| C-002 | V2 | MERGE(V1 12-file layout; V2 `install-run.sh` as the one written 4th-script exception, hazards in its header; V1 model-run rows as the fallback if the owner refuses) | Hazards are code, not notes; the owner decides, as V2 Q2 asks. |
| C-004 | V2 | MERGE(V1 `promote-<sha7>` bookmark name; V3 titles keyed by parent issue number; no version in the parent title) | A sha in a title goes stale after a fix; the parent number does not. |
| C-006 | MERGE(V3 pre-checks incl. merge-commit setting; V1 post-merge parent and tree checks) | MERGE(V3 `check`: fork remote, `allow_merge_commit`, sha on daily, staging ancestor of sha, `Tests` green; V1 post-merge `^1`, `^2`, no `^3`, tree equality) | Fail before any write, then prove the merge that happened. |
| C-007 | V2 | V2 | Zero approvals, `Tests` advisory, script reads checks; V3's text is the same in effect and V1's required check is unverified. |
| C-010 | MERGE(V3 close parent only after flow-back merged; V1 close old open sub-issues as not planned) | MERGE(V3 close parent only after flow-back merged; V1 close old open sub-issues as not planned) | Unchanged; the flow-back must land before the old parent closes. |
| C-011 | MERGE(V2 repair chain and `orphan` print; V3 REST list read-back) | MERGE(V3 REST `sub_issues` read-back; V1 repair `gh issue edit <S> --parent <P>`; V2 `orphan` print after one re-read) | The edit flag exists in gh 2.103.0; one re-read covers read lag. |
| C-012 | MERGE(V2 row marker and parent list; V3 parent-link comment) | MERGE(V2 row marker and parent list read; V3 `parent-link` comment on the promotion PR; no local journal) | PR comment covers search lag; a local journal is a second source of truth. |
| C-014 | V2 | MERGE(V1 no blocked-by between rows; V3 failed row blocked-by its bug through `gh issue edit --add-blocked-by`) | The flag exists (run today); one line stops a claim on a failed row until its fix lands. |
| C-015 | V2 | V2 | No `issue-watch:trigger` on any row; V1 dropped its label rule, so all three now agree. |
| C-016 | MERGE(V3 states same-login limit; V2 posts pasted evidence) | MERGE(V3 `runner=human` marker, `(human)` title, body line and stated limit; V2 skill posts the person's pasted evidence; V1 unassigned, open human rows listed in the result block) | Marking is cheap; be honest that nothing stops a shared login claiming. |
| C-017 | V2 | MERGE(V2 one poster, the skill's own session; V3 form-checking `result` subcommand run only by that session; V1 claim optional for others) | Claim path for a runbook is UNVERIFIED; one writer is auditable and the script checks form. |
| C-018 | MERGE(V1 family layout at 27 rows; V2 R13 added) | MERGE(V1 U/Q/S/M/A families at about 27 rows with A5 cut to interrupted install; V2 R13 added; V3 T17 dropped) | Each added row needs a traced need; only R13 earns one. |
| C-025 | MERGE(V1 three-part rule with blocking parts first; V3 INCOMPLETE as its own verdict word) | MERGE(V1 D5.3 three-part rule, blocking parts first; V3 verdict words PASS, FAIL, INCOMPLETE) | A missing row is not a failed row; both block, and the record says which. |
| C-029 | MERGE(V1 first-line RESULT line; V3 `criteria n/N` equals checkbox count) | MERGE(V1 first-line `RESULT <id> <40-hex> PASS\|FAIL\|SKIP`; V3 `criteria n/N` equal to the checkbox count and `exit` for script rows); V2 transcript hash cut | Easy to parse; a half-done row cannot pass; no local run store. |
| C-031 | V2 | MERGE(V3 glob rule with a code set for `every` rows; V1 cap of 3 rounds; V2 head-bound rows R01 to R04 and R13 always rerun) | Docs-only fix skips the suite but still gets CI and tree checks on the new head; loop has a stop. |
| C-037 | MERGE(V3 reads the live head; V2 UNKNOWN on a read failure; V1 one-line exit contract) | MERGE(V3 `check` reads the live staging head itself; V2 UNKNOWN on any read failure; V1 one-line `RECORD ok` or `RECORD <token>` with exit 0 or 1) | Caller cannot pass a wrong head; a failed read never counts as ok. |
| C-038 | MERGE(V2 author equals parent author, live head, tree and recompute; V3 digest only if cheap) | MERGE(V2 author equals parent author, live head, tree equality and recompute from row comments; no digest; no `lastEditedAt` unless verified) | Digest catches accidents only; edit detection is UNVERIFIED; recompute is the real guard. |
| C-039 | V2 | MERGE(V1 parent stays open until `release` tags and closes it; V2 issue 429 closes through `/sc:closeout` after negative-case tests and one scratch rehearsal) | V3's close at go lifts its own guard; 429 should not close on an untried skill. |
| C-040 | MERGE(V2 C tests the tag URL and may read the record; V1 file list) | MERGE(V2 workstream C tests the tag URL and may read the record; V1 list of files brief 4 must edit; D and E leave post-release) | All three agree D and E leave; V1 names the files, V2 keeps C useful. |
| S-001 | V2 | MERGE(V2 data-limit paragraph only: 3 tags, 1 defect list, weights and 90 are judgment) | V1 and V3 are right: one paragraph does the job; drop the live-recheck bullets. |
| S-005 | MERGE(V1 ids and blocks values; V2 why column in the spec only) | MERGE(V1 U/Q/S/M/A ids, `blocks` hard/yes/no and `when` columns; V2 why column kept in the spec, not in the parsed catalogue) | Traceability is the brief's rule; the parsed file stays lean. |
| X-003 | V2 | MERGE(V3 glob rule with a code set for `every` rows; V1 cap of 3 rounds; V2 head-bound rows always rerun, five named) | Same as C-031; V2's four versus five miscount is fixed. |
| X-004 | MERGE(V3 reads the live head; V2 author, tree and recompute, UNKNOWN on failure; V1 one-line exit contract) | MERGE(V3 `check` reads the live head; V2 author equals parent author, tree, recompute, UNKNOWN on failure; V1 one-line exit contract; no digest) | One call, fails closed, no unverified edit field. |
| X-005 | V2 | MERGE(V1 parent closed by `release` at the tag; V2 issue 429 closes after negative-case tests and one scratch rehearsal) | Parent open keeps the one-candidate guard; V3's close at go breaks it (V3 concedes). |
| X-006 | V2 | MERGE(V1 no blocked-by between rows or on the parent; V3 failed row blocked-by its bug through `--add-blocked-by`) | Same as C-014; the flag is real in gh 2.103.0. |
| X-010 | MERGE(V1 12 files and 3 scripts; V2 `install-run.sh` as a written exception) | MERGE(V1 12 files and 3 scripts; V2 `install-run.sh` as a written, owner-decided 4th-script exception; V1 and V3 model-run rows as fallback) | Closeout has 13 files and 2 scripts; the one script is justified by hazards, not by habit. |
