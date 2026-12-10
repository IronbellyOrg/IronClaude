# Round 2: Variant 3 Advocate rebuttal

**Response to criticisms** (V1 w and V2 w are the numbered weaknesses of Variant 3 in round1-v1.md and round1-v2.md)

1. Size ceiling (V1 w1, V2 w3; C-001, X-010). Partly conceded. My scripts are 450, 600 and 450 lines, about 1,500, against V1's 800. Every subcommand of `promote.sh` and `score.sh` is a step with one right answer (a refusal token, a tree check, a score), so those pass the "only where deterministic" test. `candidate.sh state`, `reopen-stale`, the `--carry` option and the journal do not earn their lines. I cut them. Closeout really has 2 scripts (`settle.sh` 1338 lines, `branch-landed.sh` 237) plus a 12-line data file, so the merge should budget to V1's 3 scripts and about 800 lines, not to mine.
2. Five flags and seven states (V1 w2, V2 w3; C-003, U-013). Conceded. Drop `--full` and `--extra` (the owner says so in chat, as V1 D4.3 does) and the `state` subcommand: the state names become words `status` prints, not code branches. Keep `--commit` and `--abandon`.
3. `--dry-run` (V1 w2; V1 s11, V2 s11). Conceded, and the reason is stronger than theirs: a read-only run cannot prove that `gh issue create --parent` works, so it never retired the unrun-create risk I claimed it did. Use V1's one real sub-issue first, on a scratch repo (P6).
4. No fix-round cap (V1 w3, V2 w2; X-003). Conceded. Take V1 D6.3: three rounds, then ask the owner.
5. Missing advisory row blocks, failed one does not (V1 w4). Not conceded. A failed row has evidence and is a known issue; a missing row means nobody knows. Issue 429 asks for "failed, missing or unverified evidence" to block, and V2's round 2 item 2 takes my rule.
6. Parent closes at go (V1 w5, V2 w1; X-005). Conceded. The parent stays open until `release` tags (V1 D8.6), and `score.sh check` never writes.
7. The digest overstates protection (V1 w6, V2 w4; X-004). Conceded. An unkeyed sha256 can be recomputed by anyone who edits the comment. Cut `digest` and `catalogue_digest`; keep the scorecard version, author association, the live head, and `recompute_differs`.
8. Eight tier triggers (V1 w9; C-022). Partly conceded. Path triggers duplicate the `P:` globs of the rows, so keep V1 D4.3's rule (every rows, matched rows, all rows over 50 merges) and add one signal: a major or minor version change.
9. Live run of each changed command dropped (V1 w10; U-001). Conceded: take V1 row S5.
10. The journal is a second source of truth (V1 w11, V2 w3). Conceded. It is local and cannot be read from another machine. Keep the `parent-link` comment, the REST list read after one re-read, and the `DUPLICATE ids=` check in `status`.
11. Full suite never waivable (V1 R2 item 10, V2 w5; C-027). Conceded. R6:152 shows 9 to 13 load-sensitive failures in 6.0.0. T01 becomes B2: waivable with a reason, bound to one commit, after the rerun-alone rule I already have in T01. The other ten B3 rows match V1's 10 `hard` rows.
12. Workers post through an installed script (V2 w6; C-017, X-001). Conceded. `WORKER-CONTRACT.md:431` shows a level `none` claim starts a worker only for Research, Spec, Plan and Debug stage commands, and Implement starts none, so a claim does not run a test runbook. The skill's own session runs or delegates each agent row and is the one poster; the `result` subcommand stays and checks form.
13. T11 fails by design (V2 w7; C-021). Conceded. 5.0.0 was accepted at 3,606 against a limit of 2,000. Make T11 `A1` judged against the last accepted number (V1 M2 style).
14. `check` reads `Tests` on the sha, not the PR run (V2 w8; A-008). Answered: the `merge` row of V3 s2 also reads the PR's checks before merging, so both runs are read. This needs prerequisite P3 (the `test.yml` branch list) to exist.

**Updated assessment of Variants 1 and 2**

1. V1 is the right frame for the merge. Round 2 shows it took V2's R13, the single poster, the waiver cap, head-bound reruns and my staging check, so its gaps are closing.
2. V2's section 0 and R13 are real wins that cost one paragraph and one row. I vote to take both.
3. V2's fourth script `install-run.sh` is still a breach of the ceiling (14 files, 4 scripts against closeout's real 13 files and 2 scripts), but its reason is code, not habit: the pinned `claude` copy, the real-HOME check, the codegraph retry. I now think the owner should decide it (V2 Q2), with V1's model-run rows as the fallback. My earlier vote for model-run rows alone is too sure.
4. V2 cannot be built as written without its three contradictions fixed (X-002, X-003, X-007), and its round 2 fixes all three. After that it is as buildable as V1.
5. V1's record check was the weakest on forgery; its round 2 adds the live head, tree check, recompute and UNKNOWN on read failure, which is the same guard I have without the digest.
6. V1's cap of 3 and Boundaries section are better than anything I wrote on those points.
7. I still think V1's immediate flow-back for a failed `hard` row (D6.4) is an owner question, not a default; it adds a daily PR per hard fix.
8. After this round V1 and V3 differ little: V3 contributes the staging check, `no_staging`, the lock refusals, INCOMPLETE, the form checks, and the glob rerun rule; V1 contributes the size, the cap, S5, Boundaries and the parent rule.

**New evidence**

- `find` on `src/superclaude/skills/sc-closeout-protocol/` shows 13 files: LICENSE, PROVENANCE.md, SKILL.md (127 lines), 3 refs (57, 71, 114 lines), `scripts/` with `settle.sh` (1338), `branch-landed.sh` (237) and `deny-names.txt` (12), and 4 templates. So the "3 scripts" in the brief counts a data file; closeout has 2 real scripts and about 1,575 lines of script.
- `gh issue edit --help` (installed gh) lists `--parent`, `--add-sub-issue`, `--add-blocked-by` and `--remove-parent`; `gh issue create --help` lists `--parent` and `--type`. So V1's repair (`gh issue edit <S> --parent <P>`) and my `--add-sub-issue` repair and `--add-blocked-by` all use flags that exist. Help text proves the flag, not GitHub's behaviour, so the first real run is still needed. Since `--parent` on `edit` exists, V1's repair is the shorter line and should replace my `--add-sub-issue`.
- `WORKER-CONTRACT.md:431`: the level `none` claim brief maps Status to Research, Spec, Plan or Debug commands only, and "Implement at level none ends `implement_level_none` in the watcher and starts no worker". A claimed test row has no matching stage. This text covers watcher-claimed issues the coordinator adopts, not a person's manual claim, so it supports V2 on C-017 without proving it; the path stays UNVERIFIED and one poster is the safe choice.

**Revised votes**

The first 25 rows are the points in contested-1.md; the last 12 are points where I changed my mind or where a concession above changes my Round 1 vote.

| Point | Round 1 vote | Round 2 vote | Why (max 20 words) |
|---|---|---|---|
| C-002 | MERGE(V3 model-run rows, V2 hazard notes) | MERGE(V1 12 files and model-run rows; V2 hazard notes in the T04 row; V2 `install-run.sh` only as an owner-decided written exception) | Smallest design first; the hazards are real code, so the owner may still choose the script. |
| C-004 | MERGE(V1 branch name, V3 titles keyed by parent) | MERGE(V1 `promote-<sha7>` bookmark name; V3 titles keyed by parent issue number; no version in the parent title) | A sha in a title goes stale after a fix; the parent number does not. |
| C-006 | V3 | MERGE(V3 `check`: fork remote, merge-commit setting, sha on daily, staging ancestor of sha, `Tests` green; V1 post-merge `^1`, `^2`, no `^3`, tree equality) | Fail before any write, then prove the merge that happened. |
| C-007 | V3 | V2 | Zero approvals, `Tests` advisory, script reads results; same effect as mine, and the required check is unverified. |
| C-010 | V3 | MERGE(V3 close parent only after the flow-back PR merged; V1 close the old open sub-issues as not planned) | Open rows of a dead candidate stay claimable; closing them is one cheap write. |
| C-011 | V3 | MERGE(V3 REST `sub_issues` read-back; V1 repair `gh issue edit <S> --parent <P>`; V2 `orphan` print after one re-read) | `gh issue edit --help` lists `--parent`; the V1 repair is the shorter line. |
| C-012 | V3 | MERGE(V1 parent sub-issue list read; V2 row marker; V3 `parent-link` comment on the promotion PR; no local journal) | Journal is local only, a second source of truth; three GitHub reads cover lag. |
| C-014 | MERGE(V3 failed-row block, only if the flag is verified) | MERGE(V1 no blocked-by between rows; V3 failed row blocked-by its bug through `--add-blocked-by`) | Flag verified in `gh issue edit --help`; the claim rule already stops a blocked row. |
| C-016 | V3 | MERGE(V3 `runner=human` marker, `(human)` title, body line and stated limit; V1 unassigned and open human rows in the result block; V2 skill posts pasted evidence) | Marking is cheap; state honestly that a shared login cannot be stopped from claiming. |
| C-017 | V3 | MERGE(V2 one poster, the skill's own session; V3 form-checking `result` subcommand run only by that session; V1 claim optional for others) | Claim path for a test runbook is unverified (`WORKER-CONTRACT.md:431`); one writer is auditable. |
| C-018 | MERGE(V3 27 rows minus T17) | MERGE(V1 U/Q/S/M/A family layout at about 27 rows; V2 R13 added; V3 abuse rows T21 to T26 kept as rows; V3 T17 dropped) | Each added row needs a traced need; R13 and the abuse rows have one in issue 429. |
| C-025 | V3 | MERGE(V1 D5.3 three-part rule with blocking parts first; V3 verdict words PASS, FAIL, INCOMPLETE) | A missing row is not a failed row; both block, and the record says which. |
| C-029 | MERGE(V1 first-line RESULT, V3 `criteria n/N` and `exit`) | MERGE(V1 first-line `RESULT <id> <40-hex> PASS or FAIL or SKIP`; V3 `criteria n/N` equal to the checkbox count and `exit` for script rows) | Easy to parse; half-done rows cannot pass; V2 transcript hash cut. |
| C-031 | MERGE(V3 glob rule, V1 cap of 3 rounds) | MERGE(V3 glob rule with a code set for `every` rows; V1 cap of 3 rounds; V2 head-bound rows R01 to R04 and R13 always rerun) | A docs-only fix skips the suite but still gets CI and tree checks on the new head. |
| C-037 | V3 | MERGE(V3 `check` reads the live staging head itself; V2 UNKNOWN on any read failure; V1 one-line `RECORD ok` or `RECORD <token>` with exit 0 or 1) | Caller cannot pass a wrong head; a failed read never counts as ok. |
| C-038 | V3 | MERGE(V2 author equals the parent's author; V3 live head, scorecard version and recompute; digest and `lastEditedAt` cut) | Digest stops accidents only; one poster makes the stricter author test safe. |
| C-039 | V1 | MERGE(V1 parent open until `release` tags and closes it; V2 issue 429 closes through `/sc:closeout` after negative-case tests and one scratch rehearsal) | The `--parent` create is unrun; an untried skill should not close the issue that asked for it. |
| C-040 | V3 | MERGE(V3 D and E leave, A B C stay; V1 list of files brief 4 must edit) | Brief 4 needs the file list; V2's "C reads the record" is brief 4's own call. |
| S-001 | MERGE(V2 data-limit paragraph only) | MERGE(V2 data-limit paragraph only: 3 tags, 1 defect list, weights and 90 are judgment) | Unchanged; one paragraph, no live-recheck bullets. |
| S-005 | V3 | MERGE(V1 U/Q/S/M/A ids with `blocks` hard/yes/no and `when`; V3 globs inline in `when`; V2 why column in the spec only) | Same meaning as my B3/B2/A1; the family prefix helps; keep the parsed file lean. |
| X-003 | MERGE(V3 rule, V1 cap of 3) | MERGE(V3 glob rule with a code set; V1 cap of 3; V2 head-bound rows always rerun) | Same as C-031; mine had no stop, V1's reran too much. |
| X-004 | V3 | MERGE(V3 `check` reads the live head; V2 author, tree, recompute and UNKNOWN on failure; V1 one-line exit contract; no digest) | One command, no head argument, fails closed, no unverified edit field. |
| X-005 | MERGE(V1 parent closed at tag, V3 429 closes at skill PR merge) | MERGE(V1 parent closed by `release` at the tag; V2 issue 429 closes after negative-case tests and one scratch rehearsal) | My close at go lifted my own one-candidate guard; I concede it. |
| X-006 | MERGE(V3 failed-row block, only if the flag is verified) | MERGE(V1 no blocked-by between rows or on the parent; V3 failed row blocked-by its bug through `--add-blocked-by`) | Same as C-014; flag exists in the installed gh. |
| X-010 | MERGE(V1 12 files, V3 model-run install rows) | MERGE(V1 12 files and 3 scripts; V3 model-run install rows with V2 hazards in T04; V2 `install-run.sh` only as an owner-decided exception) | Closeout has 13 files and 2 real scripts; a fourth script needs the owner's yes. |
| C-015 | V3 | V2 | All three now agree no row gets `issue-watch:trigger`; V1 dropped its label rule. |
| C-003 | MERGE(V3 states and `--abandon`, V1 `--commit`) | V1 | `--commit` and a supersede flag only; state read from GitHub; drop `--full`, `--extra`, `--dry-run`. |
| C-021 | MERGE(V3 T10 limits, V2 relative-to-last-release for T11) | V1 | M1 hard limits; M2 fails only if worse than the accepted 3,606; my T11 fails every release. |
| C-022 | V3 | MERGE(V1 D4.3 rule: every rows, matched rows, all rows over 50 merges; V3 major or minor version change as one added signal) | Path triggers duplicate the rows' own globs; the version bump is the one new signal. |
| C-027 | V3 | MERGE(V1 10 `hard` rows never waived; V3 B3 set minus T01; full suite waivable with a commit-bound waiver) | 9 to 13 load-sensitive failures in 6.0.0 (R6:152); a never-waived suite blocks with no exit. |
| C-028 | MERGE(V1 waiver bound to one commit, V3 refusal of B3) | MERGE(V1 commit-bound waiver comment; V3 script refuses a B3 id; V2 cap of 2 waivers per candidate) | V1 and V2 both adopt the cap; it is cheap and stops waivers piling up. |
| C-035 | MERGE(V1 one post after the owner answers, V3 digest) | V1 | One post after the owner answers, fewer writes; digest cut, so nothing of mine is left to merge. |
| C-036 | MERGE(V3 digest fields, drop unread ones) | V1 | V1's field names without digest fields; drop `release_tip_at_test` and `limits`, which nothing reads. |
| C-041 | V3 | MERGE(V1 P6 scratch-repo rehearsal; V3 one sub-issue first, then the rest) | A read-only dry run cannot prove the unrun create; only a real first create can. |
| X-001 | V3 | MERGE(V2 one poster, the skill's own session; V3 form-checking `result` subcommand; V1 claim optional) | Same as C-017; the claim path for a test row is unverified. |
| X-007 | V3 | MERGE(V1 D4.3 rule; V3 major or minor version change as one added signal) | Same as C-022; V2's Q9 contradiction is fixed in its round 2. |
| X-011 | MERGE(V1 denominator rule, V3 B3 never waived) | MERGE(V1 waived rows stay in the denominator; V3 B3 never waived minus T01) | Same as C-027; waiving must never raise a score. |

