# Round 1: Variant 2 Advocate (sonnet:analyzer, run without a model override)

## 1. Position

**Position**: Variant 2 is the only draft that says how little data stands behind its weights, ties every catalogue row to a real defect or an issue 429 harm, keeps every GitHub write in the orchestrator, and scans its own published evidence for secrets. Its real cost is the fourth script (14 files, one over the ceiling), which it justifies in writing; the merged design should start from Variant 1's size and take Variant 2's evidence rules, rerun rule and secret scan, plus Variant 3's fail-closed precondition and refusal tokens.

## 2. Steelmen

**Steelman of Variant 1**: V1 is the leanest draft that still does the job. It has 12 files and 3 scripts (D1.3), SKILL.md at most 127 lines, and only two flags (`--commit`, `--supersede`, D1.2). It has no state file: GitHub is the state, so a rerun resumes. Its decision rule is the clearest of the three: `hard` rows are never waived, `yes` rows can be waived once per commit with `WAIVE <id> <40-hex> <reason>`, and `no` rows only cost score (D5.3, D5.4). The blocking rules run before the score is read, so an average cannot hide a failure. A waived row still counts 0 in the denominator (D5.2), so waiving cannot lift the score. It puts a Boundaries section in every sub-issue (D3.3, U-004), so whoever claims a row sees the safety limits. It gives no time estimate it cannot back (D4.3) and says plainly that `record.sh` checks form, not truth (D5.5). Its one-line `RECORD ok ...` contract for `release` (D8.4) is easy to implement and easy to test.

**Steelman of Variant 3**: V3 takes the backend question seriously: what happens when a write half-fails or a rerun happens. Each promotion step lists what it reads first, what it writes once, and the refusal token for each failure (s2 table). Its precondition is the correct one: staging must be an ancestor of the chosen sha, not of the daily tip (s2 Decision 4, X-008). It is the only variant that says what happens before the staging branch exists: `no_staging`, fail loudly (X-012). It checks `allow_merge_commit` before it tries to merge (A-002). Its idempotency plan reads in four places because search lag is real (U-012). Its verdict has three words, PASS, FAIL and INCOMPLETE, so "missing evidence" is not mixed with "failed" (s5, C-026). It rejects a result whose `criteria: n/N` does not equal the body's checkbox count, so a half-done row cannot pass (C-029). Its file count is honest: 13 files, 3 scripts, and scripts have no line cap (closeout's `settle.sh` is 1338 lines, X-010). Its `check` reads the live staging head itself, so the caller cannot pass a wrong one (s8).

## 3. Key strengths claimed

**Key strengths claimed**:

1. **It states the data limit and labels every weight as judgment.** Three tags, one defect list (35 defects after 5.0.0), so weights and the 90 mark are "judgment, not fitted" (V2 s0, s5 "Why 90"; S-001, U-006). V1 and V3 also call 90 a judgment but do not say what the weights rest on. The owner learns how much a GO is worth.
2. **Every catalogue row says why it earns its place.** The "Why it earns its place" column ties each row to a past defect (R03 to PR 646, R06 to the 6.0.0 retire step) or to a named issue 429 harm (R12, R13, R16, R17, R24) (V2 s4; S-005). That is the brief's rule "every test must trace to a need" made checkable, and it marks rows with no history (R21, R22) as low weight.
3. **It scans the skill's own output for secrets (R13, never waivable).** The repo is public and the skill posts `env -i` transcripts and `gh` output. V1 A4 and V3 T24 test only the product (U-007, High). A leak through the skill's own evidence is outward and hard to undo.
4. **Only the orchestrator writes to GitHub; workers never post.** V2 s1 and s3 give one writer and make agent rows run in the skill's own session. V1 makes `agent-worker` the runner for 11 of 27 rows (S1 to S3, S5 to S9, M1, M2, A6) and V3 has a worker run `candidate.sh result`, both resting on a path V2 marks UNVERIFIED (`WORKER-CONTRACT.md:431` says a claim runs stage commands, not a free-form runbook; X-001, C-017). Evidence-posting by many hands under one shared login is also the hardest thing to audit (A-005).
5. **The rerun rule keeps head-bound checks.** R01 to R04 and R13 always rerun on a new head (V2 s6), so a fix cannot merge into staging without a green CI run, a tree check and a secret scan on the exact new head. V3 says "a docs-only fix reruns nothing" (X-003); V1 reruns all 15 `every` rows after any fix, which is slow for a docs fix. V2 sits between, and caps the loop at 3 rounds (V3 has no cap).
6. **One table serves two jobs.** Table 2 (path signals) picks the tier and decides staleness (V2 s4, s6; C-022, C-031). No second list to keep in step.
7. **The scripted install runner carries known hazards.** `install-run.sh` carries the auto-updater, `REAL_HOME_CHANGED` false alarm and codegraph download failure, adapted from a script that went green only after review fixed an always-exit-0 bug (V2 s1, FTC 7.1; U-008, C-002). V1 and V3 leave this to the model, so each run rebuilds the hazards by hand. This is the one place the brief's "script only where a step must be deterministic" clearly applies.
8. **Integrity checks on the record go furthest on identity and freshness.** `record.sh read` requires the author to equal the parent's author, rejects an edited comment (edit detection through `gh --json` is UNVERIFIED), checks the live head and tree, and recomputes the score; a read failure is `UNKNOWN`, never `GO` (V2 s8; C-038, X-004). V1 trusts authorAssociation and does no recompute; V3's digest is unkeyed and catches accidental edits only.
9. **Issue 429 is not closed on the strength of a merge.** 429 stays open until the negative-case tests exist and one scratch rehearsal ran a candidate (V2 s8, X-005). V3 closes the parent at go, which lifts its own one-candidate guard and lets a second promotion start before `release` runs (X-005).
10. **The smallest command surface.** No flags, no state names, no dry-run: `promote.sh check` and `record.sh score` are read-only and are the dry run (V2 s2, s11; C-003, U-013). V3 carries five flags and seven named states.
11. **Worked arithmetic with a failing case.** Five cases, including R06 failing with a 94.4 average that is still NO_GO by rule 2 (V2 s5; S-007). This shows the issue 429 requirement "a high average cannot hide a failure" holding.
12. **Waivers are capped and visible.** At most 2 per candidate, a third is NO_GO, each listed in the record (V2 s5 rule 3; U-010). Neither V1 nor V3 stops waivers piling up.

## 4. Weaknesses identified in Variants 1 and 3

**Weaknesses identified in Variants 1 and 3** (grade: BRIEF-RULE names the rule it breaks; SAFETY means a safety property; QUALITY means a real defect that breaks no brief rule):

1. **V3: the parent closes at `decision: go`, which lifts the one-candidate guard (X-005, SAFETY).** V3 s3 closes the parent on go, and V3 s2 Decision 4 refuses a promotion only while a parent is open. A second promotion can start before `release` runs and `release` then refuses with `head_differs`. V3 s8 also has `score.sh` close the parent after `RECORD ok` although `check` is called read only (BRIEF-RULE: read-only).
2. **V3: no round cap on the fix loop (X-003, SAFETY).** Searched for round and cap in V3: none. A candidate can loop forever; V1 and V2 cap at 3.
3. **V3: over-engineering signals (BRIEF-RULE: over-engineering).** Five flags (`--commit --full --extra --abandon --dry-run`), seven named states, a local journal `created.tsv`, `catalogue_digest`, `digest`, `reopen-stale`, `--carry`, and three scripts of 450, 600 and 450 lines (V3 s1; C-001, C-003, U-011, U-013). V1 s11 and V2 s11 both reject the dry-run flag because the read-only steps serve. Each item needs a traced need; the journal does not survive a second machine.
4. **V3: the record digest overstates its protection (X-004, SAFETY).** It is an unkeyed sha256 "of every line above this one", so anyone who edits a comment recomputes it. It catches accidents only. Calling it `digest_bad` protection invites false comfort (V3 s8; A-007).
5. **V3: the full suite is never waivable (C-027, QUALITY).** T01 is B3, so one load-sensitive failure (9 to 13 in 6.0.0, R6:152) blocks the release with no way out except a fix. 11 of 27 rows are never waivable; V1 and V2 keep the full suite waivable and give a rerun-alone rule.
6. **V3: workers post results through an installed script (C-017, SAFETY).** V3 s1 says "a worker posts its result by running installed `candidate.sh result`" while the command itself is never-as-worker. The skill's own never-as-worker reasoning (outward writes) then leaks through its script.
7. **V3: row T11 has a limit that fails by design (C-021, QUALITY).** T11 is B2 with a limit of 2,000 tokens in the full tier, but 5.0.0 was accepted at 3,606 (V3 s4). The row would fail every full-tier release until waived. V1 M2 handles it ("FAIL only if worse than the accepted number").
8. **V3: `check` reads `Tests` on the chosen daily sha, not the promotion PR run (A-008, QUALITY).** It requires a `success` run on the sha and fails closed on no run, but does not say that a run on the promotion branch can differ from the run on daily.
9. **V1: `agent-worker` rows rest on an unverified path (X-001, C-017, SAFETY).** 11 of 27 rows run through `/sc:issue --claim`, but a claim runs stage commands, not a free-form runbook (`WORKER-CONTRACT.md:431`, as V2 s3 reads it). V1's UNVERIFIED list does not name this. If it fails, 11 rows including the eval suite and the codegraph limits have no runner.
10. **V1: the record check trusts `authorAssociation` and never recomputes (X-004, SAFETY).** OWNER, MEMBER or COLLABORATOR may post; the score is compared only to the recorded minimum (D8.4). Any collaborator can forge a GO or edit a valid one, and nothing detects it. V1 states the shared-login limit (D8.5) but not this wider hole.
11. **V1: agent rows may get `issue-watch:trigger` (C-015, SAFETY).** D3.6 allows it. The watcher can then start a worker at the default pipeline level on a test issue, whose job is to run a test, not to build. V2 and V3 apply no label.
12. **V1: `precondition` checks daily tip, then demands tree equality with the chosen commit (X-008, QUALITY).** D2.2 passes when staging is in the daily tip, but D2.5 step 10 demands `tree(M) == tree(X)`. If a fix flowed into daily after X, the check passes and the post-merge check fails on a merge already done. V2 has the same gap; V3 does not.
13. **V1: parent title carries `X.Y.Z` (X-009, QUALITY).** `[RELEASE] Candidate X.Y.Z <sha7>` assumes a version, yet six of seven promotions are untagged with no bump (V2 s2.2).
14. **V1: rows A5 and A8 are narrow (U-002, U-003, minor, BRIEF-RULE: over-engineering).** Two concurrent installs and hooks without `jq` have no earlier test behind them (V1 D4.4 says so) and the diff analysis rates both Low. A5 is `yes`, so an unwaived miss blocks, on any change to `cli/install*`. V2's R12 and R16 also have no history, but each ties to a named issue 429 harm.

## 5. Concessions

**Concessions** (honest weaknesses of Variant 2):

1. **It breaks the size ceiling: 14 files, 4 scripts (C-001, X-010).** The brief allows this only with a written reason, and V2 writes one, but V1 (12 files, 3 scripts) and V3 (13, 3) meet the ceiling with no reason needed. If the owner refuses the fourth script, V2's whole install story falls back to the model.
2. **It contradicts itself on a missing advisory row (X-002).** Rule 1 makes any missing row NO_GO; rule 4 says `S` rows "never block alone". Both cannot hold. V3 resolves this better (failed may pass, missing blocks).
3. **A waived row leaves the denominator (X-011).** Waiving R11 lifts the worked score from 77.8 to 100.0. The cap of 2 limits the damage, but V1's rule (waived counts 0) cannot be gamed this way.
4. **Smaller internal slips.** Section 6 says a docs-only fix reruns "four cheap rows" and names five (X-003). Table 2 keeps the 50-PR size trigger while Q9 offers to drop it, and it selects only R15 and R26, a thinner response than V1 or V3 give a 175-PR release (X-007). The precondition checks the daily tip, not the chosen commit (X-008).
5. **It says nothing about a missing staging branch (X-012).** Step 1 runs `git log <staging> --not <daily>` on a branch that may not exist and step 4 never ends on "no checks reported". V3's `no_staging` fail-closed token is right.
6. **Weak locking and idempotency (A-009, U-012).** The open-parent marker exists only after the merge, and V2 reads only the parent's sub-issue list. V3's four-place read order plans for search lag and for a parent that exists before any list does.
7. **The record's integrity rests on unverified edit detection (A-007).** `lastEditedAt` through `gh --json` is UNVERIFIED, and the author test assumes the shared login (A-005). The transcript hash points at local disk, so another machine cannot check it (U-009).
8. **It has no `Boundaries` section, no immediate flow-back for hard fixes, no `criteria n/N` check (U-004, U-005, C-029).** V1 and V3 each carry one of these and each is cheap.
9. **Largest catalogue (28 rows, 9 columns) and a `Tested at:` sha in every body (C-018, C-013).** The sha in the body is stale as soon as a fix lands; V3's body carries no sha for that reason.
10. **No rehearsal of the unverified `--parent` create beyond one real run (A-004, C-041).** V3's `--dry-run` then one issue then the rest is the more careful first use, though V2 prefers the read-only steps as its dry run.

## 6. Shared assumptions

**Shared assumptions (mandatory)**:

A-001 QUALIFY: A bookmark branch is right, but nobody checked permission to push or delete it or the name rule; add that to the `check` step.
A-002 QUALIFY: Merge commits must be allowed; V3's `allow_merge_commit` read belongs in `check`, and the ruleset merge-method limit must be checked when the ruleset is written.
A-003 ACCEPT: Prerequisites are outside this skill, but it must fail loudly with a token (V3 `no_staging`) and zero approvals must be named as required.
A-004 QUALIFY: Unverified in all three. Build on plain `--parent` with read-back and repair, and require one scratch-repository run before the first real candidate.
A-005 ACCEPT: One login means no check can separate owner from agent. State the limit and rely on the owner reading the printed record before go.
A-006 QUALIFY: Accept the call path, but a missing script, version skew or `gh` failure must give UNKNOWN or refuse, never GO (V2 s8 already does this).
A-007 REJECT: Public repo and editable comments. Check author, live head, tree and a recompute; never assume the record is as the owner wrote it.
A-008 QUALIFY: A green PR run is not green on daily. Read the check on the promotion PR head, then again on the staging head after merge.
A-009 REJECT: Different shas give different branch names, so no lock; the parent marker appears only after merge. Add an open-promotion check from start to merge.
A-010 REJECT: Reads can lag. Wait and re-read once before any repair call or second create; never print `orphan` on a single read.
A-011 ACCEPT: Bump and changelog on daily first, as `release-procedure.md` already does; brief 3 must agree, and the fallback is a prep PR treated as a fix.
A-012 QUALIFY: True only if staging is an ancestor of the chosen commit, so use V3's test against the chosen sha, not against the daily tip.
A-013 QUALIFY: Move D and E out, but an unrun human row blocks the record, so name who runs human rows, and when, before go.
A-014 REJECT: Same 90, three different strictness levels. Choose one rule (waived rows stay in the denominator) and call 90 a judgment to revise later.

## 7. Vote table

| Point | Best approach | Why (max 20 words) |
|---|---|---|
| S-001 | V2 | Only draft that states the data limit, so the owner knows the weights and 90 are judgment. |
| S-002 | V1 | Stable D-numbers inside sections make cross-references and later debate rounds easy to cite. |
| S-003 | V1 | 12 files and three refs meet the ceiling; V2's extra files exist only for its fourth script. |
| S-004 | V1 | Scorecard as a second table in the catalogue adds no file, and rows and criteria stay together. |
| S-005 | MERGE(V1 ids and blocks values; V2 why column kept in the spec only) | Family ids and hard/yes/no are clearest; the why column proves need but adds width to the data file. |
| S-006 | V1 | A short table of Coder-repo changes fits a separate repo's issue better than prose paragraphs. |
| S-007 | V2 | Five worked cases, including a failing row under a 94.4 average, show the rule works; fix the waiver case. |
| S-008 | V3 | Read first, write once, what can go wrong per step is the best build contract for the script. |
| S-009 | V1 | P1 to P6 with an evidence column shows what is missing today and includes the scratch rehearsal. |
| S-010 | MERGE(V2 fourth script and who runs rows; V3 when 429 closes and how release reads; V1 must a no row block) | Each variant's unique asks are real owner decisions; keep the union, drop duplicates. |
| C-001 | MERGE(V1 12 files and 3 scripts as default; V2 install-run.sh only if owner accepts a 4th) | Meets the ceiling by default; the fourth script is the one reasoned, owner-decided exception. |
| C-002 | V2 | Install and upgrade scenarios are deterministic and carry three known hazards; scripting them follows the "script where deterministic" rule. |
| C-003 | V1 | Two flags, each traced to a need; V2 names no way to pick an older commit; V3 has five flags. |
| C-004 | V2 | Title without a version suits untagged promotions that carry no bump; row id and sha keep titles unique. |
| C-005 | V3 | Staging must be an ancestor of the chosen sha, or the post-merge tree check can fail after the merge. |
| C-006 | MERGE(V3 pre-checks incl. merge-commit setting; V1 post-merge parent and tree checks) | Fail before writing where possible, and still verify `^1`, `^2`, no `^3` and tree equality after. |
| C-007 | V2 | PR only, zero approvals, script reads checks; V1 needs a required `Tests` rule whose free-plan support is unverified. |
| C-008 | V2 | The fallback prep PR reuses the existing fix rule; V1 adds a new `post_test_paths` rule and V3 has no fallback. |
| C-009 | V3 | The promotion PR number stays fixed while fixes move the staging head, so the parent identity does not change. |
| C-010 | MERGE(V3 close parent only after flow-back merged; V1 close old open sub-issues as not planned) | Never close a candidate whose fixes are not back on daily; tidy the open rows afterwards. |
| C-011 | MERGE(V2 repair chain and `orphan` print; V3 REST list read-back) | Paginated REST list is the clearer read-back; V2's fallback order covers the repair. |
| C-012 | MERGE(V2 row marker and parent list; V3 parent-link comment on the promotion PR) | Add the PR-comment pointer for search lag; a local journal is extra state and does not survive another machine. |
| C-013 | MERGE(V2 headings and evidence section; V1 Boundaries section; V3 no sha in body) | Body is written once, so a changing head must not sit in it; Boundaries are cheap and useful. |
| C-014 | V2 | No blocked-by links keeps rows independent; V3's flag `--add-blocked-by` is not shown to exist in installed gh. |
| C-015 | V2 | No label on any row, so the watcher never starts a worker on a test issue. |
| C-016 | MERGE(V3 states the same-login limit; V2 posts the person's pasted evidence) | Be honest that nothing stops an agent claiming a human row, and keep the single writer. |
| C-017 | V2 | One writer, no worker posting; the worker-runs-a-runbook path is UNVERIFIED and V1 and V3 lean on it. |
| C-018 | MERGE(V1 family layout at 27 rows; V2 R13 added) | Keep the smaller catalogue; each added row needs a traced need, so only R13 earns a place. |
| C-019 | MERGE(V2 R13 and R28; V1 S5 changed-command row; V2 and V3 hand pass); CUT narrow A5, A8, T17 | Keep rows tied to a harm or a changed command; drop narrow Low-value rows. |
| C-020 | V1 | Carries RB16 as S8, changes RB11 into S5 and drops RB10; V2 drops RB16 only because it could not tell. |
| C-021 | V1 | M2 fails only if worse than the accepted 3,606; V3's fixed 2,000 limit would fail by design. |
| C-022 | V1 | Deterministic path rule plus the 50 commit trigger, model may add but never remove; V2's size trigger picks only two rows. |
| C-023 | V3 | Row weight from the gate column needs no separate criteria table; V2 itself says its weights carry little power. |
| C-024 | V1 | Waived, missing and failed rows count 0 in the denominator, so a waiver cannot lift the score as in V2. |
| C-025 | MERGE(V1 three-part rule with blocking parts first; V3 INCOMPLETE as its own verdict word) | Fewest rules, and "no evidence" stays distinct from "failed" in the record. |
| C-026 | V3 | A failed advisory row may pass but a missing one blocks; this matches issue 429 and V2 contradicts itself here. |
| C-027 | V1 | Hard set limited to security, data loss and upgrade; the full suite stays waivable with a rerun-alone rule. |
| C-028 | MERGE(V1 per-commit WAIVE comment; V2 cap of 2; V3 script refuses never-waive rows) | Bound each waiver to one sha, cap how many, and refuse the never-waive set in code. |
| C-029 | MERGE(V1 first-line RESULT line; V3 `criteria n/N` equals the checkbox count) | Easy to parse and a half-done row cannot pass; the transcript hash is local only. |
| C-030 | V1 | A real defect gets a bug issue linked from the row, so history shows it; V2 files none. |
| C-031 | V2 | Head-bound rows always rerun and a 3 round cap; V1 reruns all 15 every rows, V3 has no cap. |
| C-032 | V3 | Flow back at the end; backflow stops on conflict and the parent closes only after that PR merged. |
| C-033 | V3 | The skill only reads the pin and prints the command; V1 would run `gh workflow run` against the Coder repo. |
| C-034 | V3 | Coder rows are skipped and make the verdict INCOMPLETE until waived, so the gap is visible and not a pass. |
| C-035 | V1 | Build, ask the owner in chat, then post once with the decision; no pending comment to go stale. |
| C-036 | V1 | One key, commit, tree, source, and computed versus owner decision; V3 carries a field no reader uses. |
| C-037 | MERGE(V3 reads the live head itself; V2 UNKNOWN on a read failure; V1 one-line exit code contract) | Caller cannot pass a wrong head, and a failed read never becomes GO. |
| C-038 | MERGE(V2 author equals parent author, live head, tree and recompute; V3 digest only if cheap) | Digest catches accident only; V2's edit detection is UNVERIFIED and must be proven before relied on. |
| C-039 | V2 | The parent stays open until the tag and 429 closes only after negative tests and one rehearsal; V3's close-at-go breaks its own guard. |
| C-040 | MERGE(V2 C tests the tag URL and may read the record; V1 list of files brief 4 must edit) | Both say D and E leave; V1 names the files and V2 keeps C useful. |
| C-041 | V1 | A scratch rehearsal of promote, file, claim and record proves the unverified `--parent` create without a new flag. |
| C-042 | MERGE(V2 negative record tests and no branch name in scripts; V3 fake gh and git; V1 catalogue parse test) | Negative cases are where a record reader fails; fake `gh` makes script tests possible. |
| X-001 | V2 | One writer; the worker-runs-a-runbook path is UNVERIFIED and V1 and V3 both depend on it. |
| X-002 | V3 | Failed advisory may pass, missing blocks; V2 rules 1 and 4 cannot both hold for a missing score-only row. |
| X-003 | V2 | Head-bound rows always rerun and a 3 round cap; V2 must fix "four" versus five rows, V3 has no cap. |
| X-004 | MERGE(V3 reads the live head; V2 author, tree and recompute, UNKNOWN on failure; V1 one-line exit contract) | Strongest checks without trusting the caller; keep the digest only as an accident check. |
| X-005 | V2 | Parent open until the tag keeps the one-candidate guard; V3's close at go lets a second promotion start. |
| X-006 | V2 | No blocked-by links between rows or on the parent; the V3 exception rests on an unverified gh flag. |
| X-007 | V1 | One rule: every rows plus path matches plus over 50 first-parent commits; no model-optional exceptions that remove rows. |
| X-008 | V3 | Check staging against the chosen sha before any write, so the failure cannot occur after the merge. |
| X-009 | V2 | Bump on daily; the fallback prep PR reuses the fix rerun rule and an untagged promotion carries no bump. |
| X-010 | MERGE(V1 12 files and 3 scripts; V2 install-run.sh as a written exception) | Ceiling met by default; the fourth script is one reasoned, owner-decided exception. |
| X-011 | V1 | Waived rows stay in the denominator and the hard set excludes the full suite, so a waiver cannot lift the score. |
| X-012 | V3 | Only draft that states what happens before staging and its `Tests` check exist: fail loud with `no_staging`. |
15. **V1: the `no` value lets a missing row pass (C-026, X-002, QUALITY).** D5.3 lets `no` rows "fail or be missing without blocking", while issue 429 asks that missing or unverified evidence blocks. V1 itself asks the owner (Q5) and says it would drop the `no` value if the answer is yes. V3 blocks on missing and allows failure.
16. **V1: model-run install and upgrade rows (C-002, BRIEF-RULE: script only where deterministic).** U1 to U4 and A1 to A3 are the most mechanical rows; V1 hands them to the model with "follow each row's commands" (D1.5), so the three known hazards are rebuilt each run.
