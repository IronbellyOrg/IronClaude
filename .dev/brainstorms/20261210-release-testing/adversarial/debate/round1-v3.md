# Round 1: Variant 3 Advocate (haiku:backend, run without a model override)

**Position**

Variant 3 is the only draft whose record a script can trust: it has a content digest, an explicit idempotency read order, a staging precondition checked before any write, and named resume states, all inside the 13-file, 3-script closeout ceiling. It pays for that with long scripts and a few extras (five flags, a dry run, a separate scorecard file) that a merge should trim, but the safety properties it adds are ones the other two variants lack or contradict themselves on.

**Steelman of Variant 1**

Variant 1 is the smallest honest design. It stays at 12 files and 3 scripts of 250, 250 and 300 lines (D1.3), so it is the only variant clearly inside the closeout ceiling with room to spare. Its arithmetic is the safest: FAIL, SKIP, WAIVED, MISSING and STALE all count 0 and stay in the denominator (D5.2), so waiving cannot raise a score. It writes the safety limits into every sub-issue body (the Boundaries section, D3.3, U-004), so whoever claims a row, person or worker, sees "never use the real HOME, push, merge and tag nothing" on the row itself. It has the only row that follows the diff to the exact commands users will meet (S5, U-001), the only concurrent-install test (A5, U-002), a fix-round cap of three (D6.3), and the only immediate flow-back for a failed `hard` row (D6.4, U-005), which is a real answer to "daily users carry the same defect for the whole candidate". It also says plainly that `record.sh` checks form, not truth (D5.5). On parent-issue life it is the clearest: the parent stays open until the tag (D8.6).

**Steelman of Variant 2**

Variant 2 is the only one that tells the owner how much to trust its own numbers. Section 0 says only 3 tags and 1 defect list exist, so every weight, threshold and tier is judgment, and it orders the weights by what actually found defects: real commands in a throwaway HOME, real measurements, the full suite (U-006, High). Its R13 row greps the skill's own drafts and evidence for token shapes and environment dumps before anything is posted to a public repo (U-007, High), which is a leak path neither of the other two variants covers. Its "orchestrator makes every GitHub write, workers never post" rule (s1, X-001) is a clean single-writer design, and the 429 review is cited for it. Its fourth script `install-run.sh` is justified by a real incident (the v6 run went green only after review fixed a script that always exited 0, R6:127) and by three named hazards (U-008). It works five arithmetic cases by hand (S-007) and caps waivers (U-010). It also fails closed when a read fails: the record reader prints UNKNOWN, never GO.

**Key strengths claimed**

1. **The record can be checked from its own text.** The record carries a `digest` over every line above it, a `catalogue_digest` and a `scorecard` version, and `score.sh check` refuses with `digest_bad`, `scorecard_unknown` or `recompute_differs` (V3 s8, U-011, C-038). V1 trusts author association only (D8.4) and V2 relies on `lastEditedAt`, which V2 itself marks UNVERIFIED (X-004, A-007). The limit is stated: an unkeyed sha256 catches accidental edits, not a forger.
2. **A rerun cannot make a second copy of 25 issues.** The read order is journal `created.tsv`, then the `parent-link` comment on the promotion PR, then exact-marker search, then the REST sub-issue list, and `status` prints `DUPLICATE ids=` (V3 s3, U-012, C-012). It plans for search-index lag and for a parent created before any list exists (A-010). V1 D3.4 and V2 s3 read only the parent's sub-issue list.
3. **The staging precondition holds before any write.** `check` requires staging to be an ancestor of the chosen sha, and it runs before the push (V3 s2 Decision 4, C-005, X-008). V1 D2.2 and V2 step 1 test against the daily tip, so a fix that flowed into daily after the chosen commit passes the check and then fails at the tree-equality step after the merge is already done.
4. **It is the only variant that says what happens before the prerequisites land.** `check` fails with `no_staging`, and `Tests` on the chosen sha must be `success` or the run fails closed (V3 s2 table, X-012). V1 and V2 would wait forever for a check that cannot exist.
5. **The verdict is a conjunction and has a third word.** PASS needs every B3 row passing and current, every B2 row passing or waived, every A1 row with a current result, score at least 0.90, and no duplicate or orphan; INCOMPLETE is separate from FAIL (V3 s5, C-025, C-026). A high average cannot hide a B3 failure, which is the issue 429 ask. V2 contradicts itself on a missing advisory row (X-002); V3 does not.
6. **Never-waived is enforced by the script, not by the owner's memory.** `score.sh record --waive` refuses a B3 id with `never_waived` (V3 s5, C-028). Full suite T01 is B3; V1 Q1 and V2 R03 are waivable (C-027).
7. **What reruns after a fix is a rule.** A result stays valid unless a changed file matches the row's globs, carried results are recorded as carried with the old sha, and `status` says why each row is stale (V3 s6, C-031). V1 reruns all 15 `every` rows after any fix, including a docs-only one (D6.2).
8. **It stays inside the closeout ceiling with no fourth script.** 13 files, 3 scripts, SKILL.md at most 120 (V3 s1, C-001, X-010). Closeout's `settle.sh` is 1338 lines, so 450 to 600 line scripts are not a breach (X-010 note); the model computes no score and writes no status word.
9. **Run it again is the whole resume model.** Seven named states read from GitHub and a `--dry-run` for first use, which is the only safe way to try `gh issue create --parent` that all three variants admit is unrun (V3 s1 and s3, U-013, A-004).
10. **The failed-row block reuses an existing rule.** The failed row is set blocked-by its bug so `/sc:issue --claim` refuses it until the fix merges (V3 s3, U-014), with no new field.
11. **`release` cannot be given a stale head by its caller.** `score.sh check` reads the live staging head itself and `release` merges with `--match-head-commit` from the `RECORD` line (V3 s8, C-037). V1's `record.sh check <40-hex head>` takes the head as an argument.
12. **Evidence is checked for form.** `criteria: n/N` must equal the count of `- [ ]` lines in the body, and `exit` is required for script rows (V3 s5, C-029), so a half-done row cannot pass.

**Weaknesses identified in Variants 1 and 2**

Grade key: SAFETY = a property that can lose, forge or mis-time something; RULE = breaks a brief rule (size ceiling, over-engineering, branch names typed, read-only); COST = works but wastes effort.

1. **V1 and V2, SAFETY: the staging check tests the wrong reference.** V1 D2.2 checks staging against the daily tip, yet D1.2 allows `--commit <sha>` and D2.5 step 10 demands `tree(M) == tree(X)`; V2 step 1 and R01 have the same gap (X-008, A-012). The failure appears after the merge is done, and staging cannot be un-merged.
2. **V1, SAFETY: the record is trusted on author association alone.** D8.4 accepts OWNER, MEMBER or COLLABORATOR and does no recompute and no digest, and D8.5 admits the agent login equals the owner login (X-004, A-005, A-007). An edited record goes unseen.
3. **V2, SAFETY: the edit check may do nothing.** Its record reader rejects an edited comment through `lastEditedAt`, which V2 s8 marks UNVERIFIED for `gh --json` (C-038, X-004). Its author-equals-parent-author test would also refuse a worker under another login (A-005). It does fail closed on read failure, which I credit.
4. **V2, SAFETY: a waived row leaves the denominator.** Rule 3 and its own worked case lift 77.8 to 100.0 by waiving one row (C-024, X-011, A-014). The cap of two waivers is a number V2 itself calls a recommendation to revise.
5. **V2, SAFETY: it contradicts itself on a missing advisory row.** Rule 1 says a row with no result is missing and any hit gives NO_GO; rule 4 says `S` rows that are missing "never block alone" (X-002). An implementer cannot build both.
6. **V2, RULE: size ceiling.** 14 files and 4 scripts, one over the closeout ceiling of 13 and 3 (s1, C-001, X-010). A reason is written, so it is not forbidden, but V3 shows the same coverage fits in 3 scripts and V1 in 12 files, so the reason is not forced.
7. **V2, RULE (borderline over-engineering): a transcript store.** It keeps full transcripts under `.dev/release-testing/<sha7>/<id>/` and a per-row `transcript_sha256` (U-009). That is a run-log store the brief rules out, and only the local machine can check it.
8. **V1 and V2, SAFETY: the lock is narrower than they claim.** The open-parent marker exists only after the merge, so nothing is locked from `check` through the wait for checks (A-009). V1 D2.7 and V2 s2 rely on it. V3 `open` at least refuses when the branch exists at another sha or another PR into staging is open.
9. **V1 and V2, SAFETY: reruns read only the parent's sub-issue list.** V1 D3.4 and V2 s3 have no journal, no PR marker and no duplicate detector, and no word on read delay (C-012, A-010).
10. **V2, RULE: three internal contradictions.** Four cheap rows versus a list of five (X-003), Q9 "drop the size trigger" versus Table 2 keeping it (X-007), and X-002 above. Each is a spec that cannot be implemented as written.
11. **V1, COST: every rerun repeats the 15 `every` rows.** After a docs-only fix D6.2 reruns installs and the full suite (C-031). V1's cap of three rounds (D6.3) is the right answer, and V3 should take it.
12. **V1 and V2, SAFETY: the full suite is waivable.** V1 Q1 and V2 R03 can be waived by the owner (C-027), against issue 429's ask for non-waivable checks that a high average cannot hide.
13. **V1, SAFETY (minor): it names no script command for the worker who posts evidence.** D4.2 defines the `RESULT` line but D1.6 and D4.1 let a claiming worker post by hand (X-001), so the form is checked only later.
14. **V2, COST: the skill's own session runs every agent row serially.** "Workers never post" (s1, X-001) means the owner waits for about 3.5 hours of rows one at a time, on a claim that the coordinator may brief a worker, which V2 marks UNVERIFIED.

**Concessions**

1. **Script size.** 450, 600 and 450 lines is about 1,500 lines against V1's 800 (C-001). `candidate.sh` has six subcommands and is close to a state machine. The closeout script is longer, but this is the place a merge should trim.
2. **No fix-round cap.** The loop has no stop (X-003); V1 D6.3's cap of three is better and should be taken.
3. **The parent closes at go, which lifts its own one-candidate guard.** After go a second promotion can start before `release` runs, and `check` is called read only yet `score.sh` closes the parent (X-005). V1 and V2 close it at the tag. V1 is right here.
4. **Waived treatment in the arithmetic is not stated** (C-024, X-011). V1 D5.2 is explicit and safer.
5. **More surface than the brief asks.** Five flags (`--commit --full --extra --abandon --dry-run`), a separate `templates/scorecard.md` (V1 folds it into the catalogue, S-004), 27 rows including seven abuse rows, and a record with a field no reader uses (`release_tip_at_test`, U-011).
6. **Missing items others have.** No Boundaries section in sub-issue bodies (U-004), no data-limit statement (U-006), no scan of the skill's own output for secrets (U-007), no worked arithmetic (S-007), no immediate flow-back for a hard fix (U-005).
7. **Unverified commands.** `gh issue create --parent`, `--add-sub-issue` and `--add-blocked-by` are all unrun (A-004, U-014), and the promotion branch name pattern is open.
8. **The digest is unkeyed.** It catches accidental edits only (X-004 note), and the result comments behind the record are not re-read (A-007).

**Shared assumptions**

A-001 QUALIFY: Bookmark branch is right, but nobody checked push and delete permission or name rules; add one permission probe to `check`.
A-002 QUALIFY: V3 `check` reads the repo merge-commit setting; the staging ruleset's allowed merge methods must also be added to prerequisite P2.
A-003 ACCEPT: The skill cannot create staging, its ruleset or the `Tests` trigger; V3 fails loudly with `no_staging`; the plan must name who does it.
A-004 QUALIFY: Plain `--parent` is unrun; accept it only with `--dry-run`, one sub-issue, read-back and one repair, never as proven.
A-005 ACCEPT: One login means go and waivers are recorded statements, not enforced identity; building identity enforcement would give false comfort.
A-006 QUALIFY: `release` may call the installed script, but a missing script, version skew, no `gh` or no network must refuse, never allow.
A-007 REJECT: Others can edit or delete comments; the digest helps only against accidents, and the row result comments behind a record are not re-read.
A-008 QUALIFY: A PR run differs from a run on daily; V3 reads `Tests` on the sha, and the staging trigger must exist for the PR run.
A-009 REJECT: Branch plus parent marker is no lock, since the marker appears after the merge; accept detect-not-prevent and keep the `open` refusals.
A-010 REJECT: Reads after a write may lag; read journal, then PR comment, then REST list, search last; never repair on one stale read.
A-011 ACCEPT: Bump on daily first makes the tested commit the released commit; brief 3 must accept the order, and V3 rejects the fallback.
A-012 QUALIFY: Staging inside daily is the real condition, but test it against the chosen sha (V3), not the daily tip (V1, V2).
A-013 QUALIFY: Moving D and E is fine, but no one is named to run human rows; an unrun row keeps the record INCOMPLETE, so name a runner.
A-014 REJECT: One number, three meanings; take V1's waived-stays-in-denominator rule with V3's conjunction first, and state waiver treatment.

**Vote table**

| Point | Best approach | Why (max 20 words) |
|---|---|---|
| S-001 | MERGE(V2 data-limit paragraph only) | Owner should know weights are judgment; one paragraph does it, no separate section. |
| S-002 | V3 | Fewest labels; decision ids add nothing a section number does not. |
| S-003 | V1 | 12 files, no separate scorecard file; V3's tests.md content can fit in refs. |
| S-004 | V1 | Second table in the catalogue saves a file; V3's separate scorecard.md is extra surface. |
| S-005 | V3 | Gate column maps straight to weight, globs inline, one table to parse. |
| S-006 | V3 | Shortest section; skill only reads the pin, so there is no Coder write to specify. |
| S-007 | MERGE(V1 one worked calculation) | One hand calculation proves the rule; five cases are extra text. |
| S-008 | V3 | Read first, write once, refusal token per step is the checkable form. |
| S-009 | V3 | Four prerequisites suffice; `--dry-run` replaces V1's scratch-repo rehearsal. |
| S-010 | MERGE(V3 set, V1 failed-no-row question) | Ask only questions that change a build decision; drop the rest. |
| C-001 | V1 | 12 files and about 800 script lines beat V3's 13 and 1,500; V2 breaks the ceiling. |
| C-002 | MERGE(V3 model-run rows, V2 hazard notes) | No fourth script; put V2's three install hazards in the T04 row text. |
| C-003 | MERGE(V3 states and `--abandon`, V1 `--commit`) | Resume from GitHub state; keep `--dry-run` for first use only. |
| C-004 | MERGE(V1 branch name, V3 titles keyed by parent) | Concrete `promote-<sha7>`; titles keyed to the parent need no edit after a fix. |
| C-005 | V3 | Checked against the chosen sha before any write; V1 and V2 fail after the merge. |
| C-006 | V3 | Pre-checks plus the same post-merge parent and tree checks, token per refusal. |
| C-007 | V3 | Script reads check results; no dependence on an unverified free-plan ruleset feature. |
| C-008 | V3 | Prep after testing changes the tested tree; reject the fallback, leave brief 3 to answer. |
| C-009 | V3 | Promotion PR number exists before the parent and is a unique key. |
| C-010 | V3 | Parent closes only after the flow-back PR merged; fewer writes than closing sub-issues. |
| C-011 | V3 | REST list read-back with one repair, then `escalated why=orphan`; all three are unrun. |
| C-012 | V3 | Journal, PR comment, exact-marker search, REST list, plus a duplicate check in `status`. |
| C-013 | MERGE(V3 headings and no sha, V1 Boundaries section) | A fix needs no body edit; safety limits belong on the row. |
| C-014 | MERGE(V3 failed-row block, only if the flag is verified) | Reuses the claim rule; `--add-blocked-by` is unrun, so check it first. |
| C-015 | V3 | No row gets the trigger label; the simplest rule, and the watcher never starts a worker. |
| C-016 | V3 | Three markers plus a stated limit; the missing result still blocks the verdict. |
| C-017 | V3 | Worker posts through a script that checks form; same login makes poster identity moot anyway. |
| C-018 | MERGE(V3 27 rows minus T17) | T17 is advisory and folds into T18, as V2 folded its equivalent into R18. |
| C-019 | MERGE(V2 R13, V1 S5, V3 T23 and T27) | Scan the skill's own output for secrets; run each changed command once. |
| C-020 | MERGE(V1 drops RB10, V3 carries RB16) | Parked RB10 needs no stub; RB16 is a live guard worth carrying. |
| C-021 | MERGE(V3 T10 limits, V2 relative-to-last-release for T11) | RSS and file-size limits are absolute; token cost judged against the accepted 3,606. |
| C-022 | V3 | Script-chosen tier; "any signal" is one rule and the version change is a real signal. |
| C-023 | V3 | Weight comes from the gate column; no second criteria table to keep in step. |
| C-024 | V1 | Waived and missing rows stay in the denominator, so waiving cannot raise a score. |
| C-025 | V3 | Conjunction with INCOMPLETE separates "not done" from "bad"; average cannot hide a B3 failure. |
| C-026 | V3 | Missing advisory result blocks, a failed one does not; consistent, unlike V2's rules 1 and 4. |
| C-027 | V3 | Full suite and install rows never waived, matching issue 429's non-waivable ask. |
| C-028 | MERGE(V1 waiver bound to one commit, V3 refusal of B3) | Script refuses B3; waiver dies with the head. The cap of two is CUT: no data. |
| C-029 | MERGE(V1 first-line RESULT, V3 `criteria n/N` and `exit`) | Easy to parse first line; form checks stop half-done rows. V2 transcript hash cut. |
| C-030 | V3 | Bug issue keeps a durable record of the failure; V2's no-issue route loses it. |
| C-031 | MERGE(V3 glob rule, V1 cap of 3 rounds) | Rule-based staleness avoids pointless reruns; V3 has no stop, so add V1's cap. |
| C-032 | V3 | End-of-candidate flow-back with `--match-head-commit` and stop on conflict; per-fix is an open question. |
| C-033 | V3 | Skill only reads the pin and prints the command; no outward write to the Coder repo. |
| C-034 | V3 | All CODER rows skipped, B2 ones make INCOMPLETE, owner may waive in writing. |
| C-035 | MERGE(V1 one post after the owner answers, V3 digest) | One comment per decision, fewer writes; keep the digest and the refusal if not PASS. |
| C-036 | MERGE(V3 digest fields, drop unread ones) | Keep `digest` and `catalogue_digest`; drop `release_tip_at_test` and `limits` if no reader. |
| C-037 | V3 | One call reads the live head itself; no caller-supplied head to get wrong. |
| C-038 | V3 | Author association, digest, scorecard version and recompute; the only edit detection that needs no flag. |
| C-039 | V1 | Parent stays open until the tag; V3 closing at go lifts its own one-candidate guard. |
| C-040 | V3 | D and E move, A and B stay, C untouched; no cross-skill install design here. |
| C-041 | V3 | `--dry-run`, one sub-issue, then the rest proves the unrun create without a scratch repo. |
| C-042 | MERGE(V3 list, V2 `_EXPECTED_IDS`, V1 plugin guide copy) | Each is a test that fails if skipped; union them. |
| X-001 | V3 | Worker posts through a form-checking script; one shared login makes V2's single writer no safer. |
| X-002 | V3 | Missing advisory row blocks, failed one does not; V2 holds both rules at once. |
| X-003 | MERGE(V3 rule, V1 cap of 3) | Glob-based reruns waste nothing; a cap stops a loop that never converges. |
| X-004 | V3 | Live head, digest, scorecard check and recompute; unkeyed digest stops accidents only. |
| X-005 | MERGE(V1 parent closed at tag, V3 429 closes at skill PR merge) | Tag closes the parent; the skill PR delivers issue 429. |
| X-006 | MERGE(V3 failed-row block, only if the flag is verified) | One deliberate use of an existing rule; V1 and V2 give no stop. |
| X-007 | V3 | One rule, any signal gives full; V2 contradicts itself on the size trigger. |
| X-008 | V3 | Only V3 tests staging against the chosen sha before writing. |
| X-009 | V3 | No fallback; a prep PR after testing changes the tree that was tested. |
| X-010 | MERGE(V1 12 files, V3 model-run install rows) | Stay inside the ceiling; no fourth script, hazards go in the T04 row text. |
| X-011 | MERGE(V1 denominator rule, V3 B3 never waived) | Waived stays in the denominator; the script refuses to waive B3 rows. |
| X-012 | V3 | Only V3 says what happens before staging and `Tests` exist: fail closed with `no_staging`. |

