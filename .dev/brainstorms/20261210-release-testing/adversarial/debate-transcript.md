# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe; Round 3 runs only at deep depth, so it was not run)
- Rounds completed: 2 (plus the Round 2.5 invariant probe and the votes after it)
- Convergence achieved: 91.0% (strict: 71 of 78 points, a MERGE point counts only when the advocates named the same parts). On the vote token alone (a majority named the same winner or MERGE) it is 100.0%.
- Convergence threshold: 75% (the brainstorm default)
- Convergence status: BLOCKED_BY_INVARIANTS, see Round 2.5. The score is above the threshold, but the fault-finder found 4 HIGH-severity UNADDRESSED invariants (INV-001, INV-002, INV-007, INV-016). They are resolved in `refactor-plan.md` and re-checked after the merge (see `merge-log.md`).
- Focus areas: All
- Advocate count: 3 (run without a model override, so the model names in the spec are labels of the lens: V1 opus:architect, V2 sonnet:analyzer, V3 haiku:backend)
- Generated: 2026-12-10T15:19:39Z (rounds 1 and 2 ran in the first part of the work; this file was assembled on resume from `debate/round*.md`)
- Per-round files: `debate/round1-v{1,2,3}.md`, `debate/round2-v{1,2,3}.md`, `debate/invariant-probe.md`; tallies `debate/votes-final.tsv`, `debate/votes-final-raw.md`, `debate/assumptions-final.tsv`.

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:architect)


**Position**

Variant 1 is the smallest design that does the whole job: 12 files and 3 scripts, SKILL.md at most 127 lines (D1.3), no state file, only `--commit` and `--supersede` (D1.2), and the tier rule written as data in the catalogue (`when` and `paths` columns, D4.1 and D4.3). Its three-part decision rule (D5.3) stops a high score hiding a blocking failure, and its one-line `record.sh check` contract (D8.4) keeps `release` out of the record format. Where V2 or V3 is better (waiver cap, record digest, idempotency read order, a staging check against the chosen commit), the fix is a small addition inside V1's frame, not a larger shape.

**Steelman of Variant 2**

The strongest case for V2 is honesty about evidence. Its Section 0 (U-006) says only 3 tags and 1 defect list exist, so every weight, threshold and tier is judgment, and it orders the scorecard by what actually found defects (real commands in a throwaway HOME, real measurements, the full suite). That tells the owner how far to trust a GO. V2 also sees a leak risk nobody else does: R13 (U-007, never waivable) scans the skill's own evidence and drafts for token shapes and environment dumps before anything is posted to a public repo, and that harm is outward and hard to undo. Its fourth script `install-run.sh` (U-008) is a reasoned choice: the v6 run only went green after review fixed a script that always exited 0, and the three known hazards (auto-updater, `REAL_HOME_CHANGED` false alarms, codegraph download failure) get rebuilt by hand each run otherwise. It adds a waiver cap of 2 (U-010) and a transcript hash kept off git (U-009). It is also the only variant that checked live that closeout's `scripts/` holds 2 scripts, so "3 scripts" is a count of files (X-010), and it states the weight and 90 limits plainly in its decision rule.

**Steelman of Variant 3**

The strongest case for V3 is that it designs for failure paths. It is the only variant that says what happens before the prerequisites exist (X-012: `no_staging`, fail closed), the only one with a duplicate-proof read order for issue creation (U-012: journal, PR marker comment, search, REST list), and the only one whose record can show it was edited (U-011: `digest`, `catalogue_digest`, `digest_bad`, `recompute_differs`). Its staging precondition is tested against the chosen commit, so the post-merge `tree_differs` failure cannot happen after a merge is already done (X-008). Named resume states (U-013) and `--dry-run` give a safe first use of the unproven `gh issue create --parent`. Setting a failed row blocked-by its bug (U-014) reuses an existing claim rule so nobody reruns a row before its fix lands. Its 450, 600 and 450 line scripts are not a breach, because no line ceiling exists for scripts (X-010). If a release gate must resist a forged or edited record, V3 takes that more seriously than V1 does.

**Key strengths claimed**

1. **Smallest footprint that still has a full record check.** 12 files, 3 scripts totalling about 800 lines (250, 250, 300), SKILL.md at most 127, command at most 100 (V1 D1.3, C-001). V3 needs 13 files and about 1,500 script lines (450, 600, 450) and V2 needs 14 files and 4 scripts. Brief rule: smallest design.
2. **No state machine, no extra flags.** Two flags (`--commit`, `--supersede`), re-entrant from GitHub (D1.2, C-003). V3 adds `--full --extra --abandon --dry-run` and 7 named states (U-013); V1 s11 explains why `select`, `check` and a printed plan already serve as a dry run. Every V1 flag traces to a need.
3. **The tier rule is data, not a second table.** `when` (`every` or `paths:`) sits on each catalogue row and `file-tests.sh select` reads it (D4.1, D4.3, C-022). Add a test by adding a row. V2 keeps a separate path-signal table and then contradicts it in Q9 (X-007, intra). V3 puts a version-change signal in code-like prose.
4. **One rerun rule with no list, plus a round cap.** An old PASS is reusable only if `when` is not `every` and no changed file matches the row's paths (D6.2); cap of 3 rounds (D6.3). V3 has no cap at all, so its loop has no stop (X-003); V2's text names five rows while saying four (X-003, intra).
5. **A three-part decision where the score is last.** Hard and yes rows PASS on the current head, hard rows unwaived, score at least 90 (D5.3, C-025). A high mean cannot hide a blocking failure, and the owner decision is separate from the computed verdict (D8.3).
6. **Waivers are bound and cannot touch the dangerous rows.** Only `yes` rows, text `WAIVE <id> <40-hex> <reason>` bound to one commit (D5.4, C-028). Hard rows (security, data loss, upgrade; 10 rows, C-027) are never waived. Full suite stays waivable, which fits a load-sensitive suite (R6:152 cited in Q1). V3 makes the full suite never-waivable (C-027) and does not state how a waived row counts (X-011).
7. **The record contract is one line for `release`.** `record.sh check <40-hex head>` prints `RECORD ok ...` exit 0 or `RECORD none|stale|nogo|incomplete|forged why=...` exit 1 (D8.4, C-037). `release` never parses YAML, so the record can change without changing `release`. This is the closeout `branch-landed.sh` pattern (D1.4).
8. **Boundaries are written where the claimer sees them.** The sub-issue body has a Boundaries section (U-004): test only the named commit, never the real HOME, push, merge and tag nothing, no write to the upstream repository. Neither V2 nor V3 has it. It costs a few lines and protects the fork-only rule at the point of use.
9. **Immediate flow-back for hard fixes.** When a failed row was `hard`, the flow-back PR opens as soon as the fix merges (D6.4, U-005), because daily users carry the same defect now. V2 and V3 flow back only at the end.
10. **Honest UNVERIFIED roll-up.** The closing list (end of V1) names what was not run: `gh issue create --parent`, `--base <staging>` acceptance, the 50-commit and 3-round numbers, the 90 minimum, every A row. V1 gives no time estimates (s11), because none was ever run (FTC 5).
11. **Never types a branch name and models the right skill.** Scripts take `--daily --staging --release --remote` (D1.7); closeout is the model (D1.4). Both rules hold in all three variants, but V1 reaches them with the fewest files.

**Weaknesses identified in Variants 2 and 3**

Grades: **B** breaks a brief rule (size ceiling, over-engineering, branch names typed, read-only); **S** breaks a safety property; **D** is a design weakness that breaks neither.

1. **V2 and V3 together carry the biggest size cost. Grade B (size ceiling).** V2 is 14 files and 4 scripts (V2 s1), one over the closeout ceiling; the reason is written, so the rule is met, but the reason (the install hazards) can be met by a pattern in a row's Test plan, as V1 does (D1.5, D4.1: "throwaway HOME means `env -i HOME=<tmp>` ... the pattern of `c-e2e-run.sh`"). V3 holds the ceiling on counts but its three scripts are 450, 600 and 450 lines (V3 s1), about 1,500 lines to maintain against V1's 800 (C-001, X-010).
2. **V3 has five flags and seven named states. Grade B (over-engineering).** `--commit --full --extra --abandon --dry-run` plus NONE, PROMOTED, PLANNED, TESTING, READY, RECORDED, STALE (V3 s1, C-003). Each state needs a `state` subcommand branch and a test. `--full` and `--extra` duplicate what `select` and owner extras `X1` already do (D4.3). `--dry-run` duplicates the read-only `select`, `check` and `score` steps (V1 s11, V2 s11).
3. **V3 has no fix-round cap. Grade S (loop with no stop).** A search of V3 for round and cap finds none (X-003). A candidate that never converges keeps rerunning. V1 and V2 both stop after 3 rounds and ask the owner (D6.3).
4. **V3 treats a missing advisory row as blocking (INCOMPLETE) but a failed one as non-blocking. Grade D.** Every applicable A1 row needs a current result; no result gives INCOMPLETE which blocks (X-002, C-026). That is odd: a failing check passes the gate but an unrun one stops it. V2 has the same conflict inside itself (rule 1 says a missing row is NO_GO, rule 4 says missing `S` rows never block alone). V1's rule is one sentence: `no` rows may fail or be missing and are listed as known issues (D5.3); Q5 asks the owner if that should change.
5. **V2 and V3 disagree with each other and V3 contradicts itself on closing the parent. Grade S (safety boundary).** V3 s3 closes the parent when the record says go, but its own `check` refuses while any `promo=` parent is open (X-005). After go, a second promotion can start before `release` runs and `release` then refuses with `head_differs`. Also `score.sh` closes the parent after `RECORD ok` though `check` is called "read only" (X-005). That is a write inside a read-only gate. V1 keeps the parent open until the tag and lets `release` close it (D8.6).
6. **V3's digest is not a defence. Grade D.** The digest is an unkeyed sha256 of every line above it (X-004), so anyone who can edit the comment can recompute it. It catches accidents only. The same login is owner, agent and worker (A-005), so no variant has a real tamper control. V1 says so (D8.5). The cost of V3's digest, `catalogue_digest` and `scorecard_unknown` is real code in a 450 line script.
7. **V2's `lastEditedAt` check rests on a field it marks UNVERIFIED. Grade D.** V2 s8 step 2 rejects an edited comment through `lastEditedAt`, which V2 itself marks UNVERIFIED for `gh --json` (U-011). If the field is missing, UNKNOWN blocks every release, or the check silently passes.
8. **V2's tier rule keeps a size trigger it also asks to drop. Grade D.** Table 2 selects only R15 and R26 above about 50 PRs, and Q9 says "Drop the size trigger" (X-007, intra). The same 175 PR release gets three different test sets across the variants. V1's rule gives all rows above 50 first-parent commits and leaves the model free to add rows, never remove them (D4.3).
9. **V3's version-change signal makes the tier depend on a field the tier rule cannot read cheaply. Grade D.** "Full if ANY of: over 50 merges, major or minor version change, hooks, installer, retired data, update.sh, user-setup or agents path, `--full`" (X-007, C-022). Eight triggers instead of a path column; a person must keep that list in step with the catalogue.
10. **V2 and V3 drop the live run of changed commands. Grade D.** V2 R11 is one `/sc:graph status` smoke check and V3 drops RB11 (U-001, C-020). Only V1 S5 follows the diff to each added or changed command. Without it a new command can ship never run.
11. **V3's idempotency read order is four sources deep. Grade B (over-engineering).** Journal `created.tsv`, PR `parent-link` comment, issue search, REST list (U-012, C-012). The journal is a local file, which is a second source of truth beside GitHub, and V3 admits the two-session race is detected, not prevented. A local journal is exactly the state file V1 refuses (D1.2).
12. **V2 mixes decisions that the owner has not asked for. Grade D.** At most 2 waivers per candidate is "a recommendation to revise after three candidates" (U-010), with no data behind the 2. V2's `S` rows that "never block alone" next to a rule that a missing row always gives NO_GO makes the cap hard to apply (X-002).
13. **Neither V2 nor V3 breaks the read-only or branch-name rules.** I checked: V2 `candidate-<sha7>` and V3's sha-derived name are bookmark names, not role branches, and all three pass roles as arguments (V2 s1 "Branch names", V3 s1). I do not claim a branch-name breach.

**Concessions**

1. **D2.2 tests the wrong thing (X-008).** V1 checks that staging is an ancestor of the daily tip, but D1.2 allows `--commit <sha>` and step 10 demands `tree(M) == tree(X)`. If a fix landed on daily after X, D2.2 passes and step 10 fails after the merge is done. V3's test against the chosen commit is correct and should replace D2.2.
2. **No plan for a missing staging branch (X-012).** D2.5 step 8 waits for the `Tests` check "until it lists", which never ends, and `git merge-base --is-ancestor` exits 128 on a missing ref, which D2.2 does not define. V3's `no_staging` token and fail-closed rule is better.
3. **The record check is the weakest of the three (X-004, A-007).** D8.4 trusts `authorAssociation` and does no recompute and no edit detection, so any collaborator edit goes unseen. V1 states the limit (D8.5) but a cheap recompute of the verdict from the row comments would close part of it.
4. **No lock from `check` to merge (A-009).** The parent marker appears only after the merge, so two sessions with different shas push different bookmark branches. D2.7 serialises on the open parent, which does not yet exist at that point.
5. **Poster of evidence is unnamed (X-001).** D4.2 says "one comment per run" and D1.6 says workers run the rows, but nobody is named to post. V2's "orchestrator posts" rule or V3's `result` subcommand is more precise.
6. **No scan of what the skill itself publishes (U-007).** A4 checks the product leaks no secret; nothing checks the transcripts the skill posts to a public repo. V2 R13 is a real gap in V1.
7. **No waiver cap (U-010)** and a waived row counts 0 in the denominator, which is stricter than V2 and unstated in V3 (X-011). Fine, but the 90 is untested (A-014).
8. **Issue 429 closes on the skill PR (D8.6, X-005)**, before one real candidate has run. V2 asks for a scratch rehearsal first; V1 has the rehearsal as P6 but does not make it a condition of `Closes #429`.
9. **S9 and the Coder rows depend on a template that does not exist (D7.2).** S9 blocks as `yes` until P5 lands or the owner waives it, so the first real run is probably waived.
10. **Idempotency reads only the parent's `subIssues` (C-012, U-012).** A search-index lag or a failed parent link could make a duplicate on rerun. V3's wider read order is safer, though too heavy; a PR-comment marker alone would be the cheap middle.
11. **No time per tier and no first-use dry run (C-041, U-013).** P6 scratch rehearsal is the only first-use safety, and it is outside the skill.

**Shared assumptions (mandatory)**

A-001 QUALIFY: Bookmark branch is right, but nobody checks push and delete permission or name rules; add one read-only check in `promote.sh` step 1.
A-002 QUALIFY: Merge commits must be allowed in repo settings and the staging ruleset; V3's `allow_merge_commit` read is a cheap addition all three need.
A-003 ACCEPT: Staging, ruleset, `Tests` trigger and zero approvals must pre-exist; the skill must fail loudly with a token rather than wait forever.
A-004 ACCEPT: Plain `--parent` is unverified in all three; read-back plus repair is right, and a scratch rehearsal must prove it before first real use.
A-005 ACCEPT: One login is owner, agent and worker; no skill-level control can tell them apart, so the record must say so plainly and the owner reads it.
A-006 QUALIFY: Release can call the installed script, but a missing script, no network or version skew must give a not-ok line and nonzero exit, never ok.
A-007 REJECT: Any collaborator can edit comments, so the newest record is not automatically trustworthy; V1 author check is weak, add recompute or edit detection.
A-008 QUALIFY: A PR run equals the commit run only if staging is contained in the chosen commit; require green on that commit's head sha, not on a merge ref.
A-009 REJECT: Sha-named bookmarks and a parent that exists only after merge do not lock; check for an open parent and any `promote-*` branch before pushing.
A-010 QUALIFY: Reads can lag after a write; repair and rerun must key on the body marker and retry the read once, never create blind.
A-011 ACCEPT: Bump and changelog on daily first is right for all three; brief 3 must accept the order, and V1 keeps a stated weaker fallback.
A-012 QUALIFY: Containment must be tested against the chosen commit, not the daily tip (X-008); then the tree equality after merge holds by construction.
A-013 QUALIFY: Moving D and E is sound, but nobody is named to run human rows before go; ask the owner and list open human rows in the result block.
A-014 REJECT: The 90 is not one bar because waived rows count differently across the three; choose one rule (V1 counts waived as 0, stays in the divisor).

**Vote table**

| Point | Best approach | Why (max 20 words) |
|---|---|---|
| S-001 | MERGE(V2 data-limit paragraph only) | One short paragraph saying weights and 90 are judgment tells the owner how far to trust a GO. |
| S-002 | V1 | D-numbers inside each section let every later reference and debate point cite a decision exactly. |
| S-003 | V1 | 12 files is the fewest; three refs split by wave, no separate scorecard file. |
| S-004 | MERGE(V1 location, V2 version on line 1) | Scorecard as second table in the catalogue adds no file; a version on line 1 is cheap. |
| S-005 | V1 | Eight columns with `blocks` and `when` carry the tier rule as data; V2's extra columns add upkeep. |
| S-006 | V1 | A six row table is the shortest list the Coder repo owners can act on. |
| S-007 | V2 | Several worked cases double as test fixtures for the arithmetic; V1 has only one hand calculation. |
| S-008 | MERGE(V1 steps, V3 refusal tokens) | V1's numbered `KEY status` steps with V3's named refusal tokens per step give clear stops. |
| S-009 | V1 | A prerequisite table with an evidence column, including the scratch rehearsal, shows what is missing and proves it. |
| S-010 | MERGE(V1 list, V3 when 429 closes, V2 rehearsal) | Keep V1's questions, add the 429 closing and rehearsal asks that V1 lacks. |
| C-001 | V1 | 12 files, 3 scripts, about 800 script lines, SKILL.md 127: smallest and inside the ceiling. |
| C-002 | V1 | A pattern in each row's Test plan avoids a fourth script; V2's hazards can be listed in the row. |
| C-003 | V1 | Two flags and a re-entrant run from GitHub; V3's five flags and seven states need more code and tests. |
| C-004 | V1 | Names carry the sha and a row id; V1 titles are simplest and unique. |
| C-005 | V3 | Testing staging against the chosen commit prevents the post-merge `tree_differs` failure; V1 concedes this (X-008). |
| C-006 | MERGE(V1 post-merge checks, V3 pre-checks) | V1's `M^1`, `M^2`, no `M^3`, tree checks plus V3's merge-commit setting and `Tests` green on the sha. |
| C-007 | MERGE(V1 zero approvals, V2 script reads checks) | Zero approvals is right; a required `Tests` rule is unverified on the free plan, so the script reads results. |
| C-008 | V3 | Rejecting the prep PR fallback is smaller: no `post_test_paths` field and no extra diff rule in `release`. |
| C-009 | V1 | The merge commit sha is the thing tested and shipped; a PR number can name a different head. |
| C-010 | V1 | Flow-back first, then close old parent and open rows as not planned; one rule, no extra flag name. |
| C-011 | V2 | V2's repair has a REST fallback and prints `orphan`; V1's `gh issue edit --parent` is unverified. |
| C-012 | MERGE(V1 parent list, V3 PR marker comment) | Read the parent's list and one marker comment on the PR; skip V3's local journal and search. |
| C-013 | MERGE(V1 body with Boundaries, V2 `Tested at:` line) | Boundaries put the safety limits in front of the claimer; a staging head line shows what was tested. |
| C-014 | V1 | No blocked-by links keeps rows independent; V3's `--add-blocked-by` flag is not shown to exist. |
| C-015 | V2 | Applying no label is the smallest rule; V1's "if the label exists" is speculative. |
| C-016 | V1 | Title marker, `Runner: human`, unassigned, and open human rows listed in the result block. |
| C-017 | MERGE(V2 one poster, V1 optional claim) | The skill session posts every result; `/sc:issue --claim` stays an option for rows others run. |
| C-018 | V1 | 27 rows in five families keeps the catalogue as one table; V2's 28 adds a rationale column to upkeep. |
| C-019 | MERGE(V1 S5, V2 R13) | S5 follows the diff to each changed command; R13 scans what the skill posts. Skip the narrow rows. |
| C-020 | V1 | V1 carries RB16 and RB2 and states why each dropped row dropped, with a path to restore it. |
| C-021 | V1 | Fail M2 only if worse than the accepted number; a fixed limit would fail on a known baseline. |
| C-022 | V1 | Tier is `when` plus path match plus the 50 commit rule; no estimate, no eight way trigger list. |
| C-023 | V3 | Row weight from the gate (3, 2, 1) needs no criteria layer; V1's six criteria and total mapping test add upkeep. |
| C-024 | V1 | Waived and missing rows count 0 in the divisor; V2's waiver can lift 77.8 to 100.0. |
| C-025 | V1 | Three required parts with the score last; verdict and owner decision stay separate words. |
| C-026 | V1 | Advisory rows that fail or are missing are listed as known issues; the rule is one sentence and consistent. |
| C-027 | V1 | Ten hard rows for security, data loss and upgrade; the full suite stays waivable because it is load sensitive. |
| C-028 | MERGE(V1 per-row comment bound to a commit, V2 cap of 2) | A waiver on the row issue tied to one commit, plus a cap so waivers cannot pile up. |
| C-029 | V1 | A first line `RESULT <id> <sha> <status>` is trivially machine checked; fewer fields than V3. |
| C-030 | V1 | A bug issue through the existing `/sc:issue --create --mode bug` keeps a record the claim pipeline already reads. |
| C-031 | V1 | One rerun rule plus a cap of 3 rounds; V3 has no cap and V2's list contradicts itself (X-003). |
| C-032 | V1 | Flow-back at the end, at once for `hard` fixes, since daily users carry that defect now. |
| C-033 | V3 | The skill only reads the pin and prints the command; V1 running `gh workflow run` is an extra outward step. |
| C-034 | V1 | S9 MISSING blocks until waived, and a person may run the other Coder rows in their own session. |
| C-035 | V1 | One comment per candidate with `owner_decision`; V3's second pending comment adds a state to read. |
| C-036 | V1 | Few, clear field names under one key; V3's digest fields add weight (see C-038). |
| C-037 | V1 | One line contract and a closed set of refusal tokens; `release` never parses YAML. |
| C-038 | MERGE(V1 author check, V2 recompute) | Author association plus a recompute of the verdict from row comments; skip the digest, which only catches accidents. |
| C-039 | MERGE(V1 parent open until tag, V2 429 after rehearsal) | `release` closes the parent with the tag link; issue 429 closes only after one scratch rehearsal ran. |
| C-040 | V1 | V1 lists the exact post-release files brief 4 must edit and shrinks C to one new-user scenario. |
| C-041 | V1 | A scratch repository rehearsal proves the unverified `--parent` call without adding a flag. |
| C-042 | MERGE(V1 catalogue parse test, V2 negative record tests) | Parse test for ids and criteria plus negative record cases; skip V3's unverified model alias test. |
| X-001 | V2 | One poster, the skill session, removes the question of which login writes; V1 and V3 leave it open. |
| X-002 | V1 | A missing or failed advisory row is listed, not blocking; V2 contradicts itself and V3 blocks on missing only. |
| X-003 | V1 | Rerun rule is explicit and the cap of 3 stops a loop; V3 has no cap, V2 miscounts its list. |
| X-004 | MERGE(V1 one line contract, V2 recompute) | Keep V1's `check` output and add a recompute; V3's unkeyed digest adds code for accidents only. |
| X-005 | MERGE(V1 parent rule, V2 429 rehearsal) | Parent stays open until the tag so the one candidate guard holds; 429 waits for a rehearsal. |
| X-006 | V1 | No blocked-by links at all; V3's use depends on an unproven `--add-blocked-by` flag. |
| X-007 | V1 | Same 175 PR release gets all rows above 50 first-parent commits; V2 keeps and drops its own trigger. |
| X-008 | V3 | Checking staging against the chosen commit before any write is correct; V1 and V2 can fail after merging. |
| X-009 | V3 | Rejecting the fallback prep PR is smaller; all three need brief 3 to move release prep first. |
| X-010 | V1 | 3 scripts and 12 files meet the ceiling; V2's 4th script is a reasoned breach, V3's scripts are long. |
| X-011 | V1 | Waived rows count 0 and stay in the divisor; hard rows are never waived; V2 inflates, V3 is silent. |
| X-012 | V3 | `no_staging` with fail closed says what happens before prerequisites land; V1 and V2 would hang or error. |

### Variant 2 Advocate (sonnet:analyzer)


##### 1. Position

**Position**: Variant 2 is the only draft that says how little data stands behind its weights, ties every catalogue row to a real defect or an issue 429 harm, keeps every GitHub write in the orchestrator, and scans its own published evidence for secrets. Its real cost is the fourth script (14 files, one over the ceiling), which it justifies in writing; the merged design should start from Variant 1's size and take Variant 2's evidence rules, rerun rule and secret scan, plus Variant 3's fail-closed precondition and refusal tokens.

##### 2. Steelmen

**Steelman of Variant 1**: V1 is the leanest draft that still does the job. It has 12 files and 3 scripts (D1.3), SKILL.md at most 127 lines, and only two flags (`--commit`, `--supersede`, D1.2). It has no state file: GitHub is the state, so a rerun resumes. Its decision rule is the clearest of the three: `hard` rows are never waived, `yes` rows can be waived once per commit with `WAIVE <id> <40-hex> <reason>`, and `no` rows only cost score (D5.3, D5.4). The blocking rules run before the score is read, so an average cannot hide a failure. A waived row still counts 0 in the denominator (D5.2), so waiving cannot lift the score. It puts a Boundaries section in every sub-issue (D3.3, U-004), so whoever claims a row sees the safety limits. It gives no time estimate it cannot back (D4.3) and says plainly that `record.sh` checks form, not truth (D5.5). Its one-line `RECORD ok ...` contract for `release` (D8.4) is easy to implement and easy to test.

**Steelman of Variant 3**: V3 takes the backend question seriously: what happens when a write half-fails or a rerun happens. Each promotion step lists what it reads first, what it writes once, and the refusal token for each failure (s2 table). Its precondition is the correct one: staging must be an ancestor of the chosen sha, not of the daily tip (s2 Decision 4, X-008). It is the only variant that says what happens before the staging branch exists: `no_staging`, fail loudly (X-012). It checks `allow_merge_commit` before it tries to merge (A-002). Its idempotency plan reads in four places because search lag is real (U-012). Its verdict has three words, PASS, FAIL and INCOMPLETE, so "missing evidence" is not mixed with "failed" (s5, C-026). It rejects a result whose `criteria: n/N` does not equal the body's checkbox count, so a half-done row cannot pass (C-029). Its file count is honest: 13 files, 3 scripts, and scripts have no line cap (closeout's `settle.sh` is 1338 lines, X-010). Its `check` reads the live staging head itself, so the caller cannot pass a wrong one (s8).

##### 3. Key strengths claimed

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

##### 4. Weaknesses identified in Variants 1 and 3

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

##### 5. Concessions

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

##### 6. Shared assumptions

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

##### 7. Vote table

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

### Variant 3 Advocate (haiku:backend)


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


## Round 2: Rebuttals (sequential: V1, then V2, then V3)

### Variant 1 Rebuttal (opus:architect)


**Response to criticisms**

1. Staging check tests the wrong reference (V2 w12, V3 w1; X-008). Conceded. D2.2 must test staging against the chosen commit, as V3 Decision 4 does, so step 10 cannot fail after a merge.
2. `agent-worker` rows rest on an unverified path (V2 w9; X-001). Conceded. My UNVERIFIED list missed it, and V2 s3 cites that a claim runs stage commands only. The skill session runs and posts every agent row; claim stays optional for others.
3. Record trusts `authorAssociation` and never recomputes (V2 w10, V3 w2; X-004). Conceded. I keep D8.5's same-login limit, but add a live head read, a tree check and a recompute, and UNKNOWN on any read failure.
4. `issue-watch:trigger` on agent rows (V2 w11; C-015). Conceded. D3.6 was speculative ("if the label exists"); drop the label entirely.
5. Parent title carries `X.Y.Z` (V2 w13; X-009). Conceded in part: title uses `<sha7>`, and the version is a body field only when a bump exists.
6. A5 and A8 are narrow (V2 w14; U-002, U-003). Conceded in part: drop the concurrent-install half of A5; keep interrupted install as `yes`, and keep A8 as `no`. D4.4 already says both are first drafts.
7. The lock is narrower than claimed (V3 w8; A-009). Conceded. `promote.sh check` must also refuse on an open parent marker and on any existing `promote-*` branch before pushing.
8. Reruns read only the parent's list (V3 w9; C-012). Conceded in part: add the `parent-link` comment on the promotion PR. I still reject V3's local journal `created.tsv`; it is a second source of truth (D1.2).
9. Every rerun repeats 15 `every` rows after a docs-only fix (V3 w11; C-031). Conceded. Give the `every` rows a code-set glob (V3 s6) and keep my cap of 3 (D6.3) and V2's head-bound rows (CI green and tree check on the new head) always rerunning.
10. Full suite waivable (V3 w12; C-027). Not conceded: R6:152 shows 9 to 13 load-sensitive failures in 6.0.0 (cited in V1 Q1), and D5.4 binds a waiver to one commit with a reason. A never-waived load-sensitive row blocks releases with no exit (V2 w5 makes the same point against V3).
11. No script command for the poster (V3 w13; X-001). Conceded: moot after item 2; `file-tests.sh` gets a `result` subcommand that checks the `RESULT` line before posting.
12. Waivers pile up (V2 strength 12; U-010). Conceded: add V2's cap of 2 per candidate.

**Updated assessment of Variants 2 and 3**

1. V2's Section 0 and R13 are real wins and cheap; I take both. Its single-writer rule fixes a hole I left open.
2. V2 cannot be implemented as written: three internal contradictions (X-002, X-003, X-007) and a waiver rule that lifts 77.8 to 100.0 (X-011). Its 14 files and 4 scripts are over the ceiling and the hazards fit as notes in each install row.
3. V3 is right on X-008, X-012, the lock (A-009), and on closing the parent only at the tag (X-005); its own verdict word INCOMPLETE is a clear idea.
4. V3 is too heavy: 1,500 script lines, five flags, seven states, a local journal, an unkeyed digest that stops accidents only. I still vote against `--dry-run`, `--full`, `--extra` and the digest.
5. I now think V3's blocked-by on a failed row is feasible (see New evidence), and cheaper than my "never write any" rule.

**New evidence**

- Closeout's real size: `find` shows 13 files in `sc-closeout-protocol`: SKILL.md (127 lines), 3 refs, 3 files in `scripts/` (`settle.sh` 1338 lines, `branch-landed.sh` 237, `deny-names.txt` 12 data lines), 4 templates, LICENSE, PROVENANCE. So "3 scripts" counts a data file; V2's fourth script is a genuine breach with a written reason, V1 and V3 are inside.
- `gh issue edit --help` lists `--parent`, `--remove-parent`, `--add-sub-issue`, `--add-blocked-by`; `gh issue create --help` lists `--parent` and `--type`. So V1's repair line (`gh issue edit <S> --parent <P>`) and V3's `--add-blocked-by` use flags that exist in the installed `gh`. Help text proves the flag, not the server behaviour, so the scratch rehearsal (P6) is still needed.

**Revised votes**

| Point | Round 1 vote | Round 2 vote | Why (max 20 words) |
|---|---|---|---|
| C-002 | V1 | MERGE(V1 model-run rows, V2 hazard notes in each install row) | No fourth script; the three known hazards go into the row's Test plan so each run avoids them. |
| C-004 | V1 | MERGE(V1 `promote-<sha7>` bookmark name, V3 titles keyed by parent issue number) | A title tied to the parent issue stays stable; the bookmark name only needs the sha. |
| C-006 | MERGE(V1 post-merge checks, V3 pre-checks) | MERGE(V3 pre-checks: fork remote, merge-commit setting, sha on daily, `Tests` green on sha; V1 post-merge `M^1`, `M^2`, no `M^3`, tree checks) | Pre-checks stop a bad merge; post-merge checks prove the one that happened. |
| C-007 | MERGE(V1 zero approvals, V2 script reads checks) | V2 | Zero approvals with `Tests` advisory and the script reading results; a required check is unverified on the free plan. |
| C-010 | V1 | MERGE(V1 close old open sub-issues as not planned, V3 close parent only after flow-back merged) | Closing the parent early drops the one candidate guard; the flow-back must land first. |
| C-011 | V2 | MERGE(V1 read-back and `gh issue edit --parent` repair, V2 `orphan` print) | `gh issue edit --help` lists `--parent`, so V1's repair line is real; V2's printed token makes failures visible. |
| C-012 | MERGE(V1 parent list, V3 PR marker comment) | MERGE(V1 parent list read, V2 row marker, V3 `parent-link` comment on promotion PR) | Three reads cover search lag without a local journal. |
| C-014 | V1 | MERGE(V1 no links between rows, V3 failed row blocked-by its bug) | `--add-blocked-by` exists in `gh issue edit --help`; a failed row stays unclaimable until its fix merges. |
| C-016 | V1 | MERGE(V1 title marker, unassigned, open human rows in result block; V3 states same-login limit) | V3 is honest that nothing stops the shared login claiming; V2's pasted evidence is a small addition. |
| C-017 | MERGE(V2 one poster, V1 optional claim) | V2 | The claim path is unverified (`WORKER-CONTRACT.md:431`); one poster, the skill session, is auditable. |
| C-018 | V1 | MERGE(V1 family layout at 27 rows, V2 R13 added) | R13 scans what the skill posts; A5 loses its concurrent half so the count stays near 27. |
| C-025 | V1 | MERGE(V1 three-part rule with blocking parts first, V3 INCOMPLETE as its own verdict word) | A missing required row is not a failed row; a third word says which, and both still block. |
| C-029 | V1 | MERGE(V1 first-line RESULT line, V3 `criteria n/N` equals checkbox count and `exit` for script rows) | The form check stops a half-done row passing; cheap in the `result` subcommand. |
| C-031 | V1 | MERGE(V3 glob rule with a code set for `every` rows, V1 cap of 3 rounds, V2 head-bound rows always rerun) | A docs-only fix should not rerun the full suite; the loop still needs a stop and CI on the new head. |
| C-037 | V1 | MERGE(V3 `check` reads live head itself, V2 UNKNOWN on read failure, V1 one-line exit code contract) | `release` cannot pass a wrong head and a failed read never counts as ok. |
| C-038 | MERGE(V1 author check, V2 recompute) | MERGE(V2 author equals parent author, live head, tree and recompute) | Recompute from the row comments closes the gap V1 left; a digest only catches accidents. |
| C-039 | MERGE(V1 parent open until tag, V2 429 after rehearsal) | MERGE(V1 parent open until tag, V2 429 closes after one scratch rehearsal) | The one candidate guard holds until `release`; 429 should not close on an untried skill. |
| C-040 | V1 | MERGE(V1 list of files brief 4 must edit, V2 C tests the tag URL and may read the record) | Brief 4 needs the exact file list; reading the record lets C skip scenarios already run. |
| S-001 | MERGE(V2 data-limit paragraph only) | MERGE(V2 data-limit paragraph only) | Unchanged; one paragraph saying weights and 90 are judgment. |
| S-005 | V1 | MERGE(V1 ids and `blocks` values, V2 why column in the spec only) | Traceability for each row is the brief's rule; keep it out of the parsed catalogue. |
| X-003 | V1 | MERGE(V3 glob rule with code set, V1 cap of 3, V2 head-bound rows always rerun) | Same as C-031: V3 has no cap, V2 miscounts its list, my rule reran too much. |
| X-004 | MERGE(V1 one-line contract, V2 recompute) | MERGE(V3 reads live head, V2 author, tree and recompute with UNKNOWN on failure, V1 one-line exit contract) | One command, no head argument, fails closed. |
| X-005 | MERGE(V1 parent rule, V2 429 rehearsal) | MERGE(V1 parent closed at tag by `release`, V2 429 closes after a scratch rehearsal) | V3 closing at go lifts its own guard (X-005); V3's own concession 3 agrees. |
| X-006 | V1 | MERGE(V1 no links between rows, V3 failed row blocked-by its bug) | Same as C-014; the flag exists and E-BLOCKED already stops a claim (`refs/claim.md:46` as cited in D3.5). |
| X-010 | V1 | MERGE(V1 12 files and 3 scripts, V2 hazard list as notes, V3 model-run install rows) | Closeout has 13 files with a data file under `scripts/`; V2's fourth script is a real breach. |
| C-015 | V2 | V2 | Changed vote earlier in Round 1; now also concede V1's D3.6 label rule is dropped. |

### Variant 2 Rebuttal (sonnet:analyzer)


##### 1. Response to criticisms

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

##### 2. Updated assessment of Variants 1 and 3

**Updated assessment of Variants 1 and 3**:

1. V1 is the right frame for the merge: fewest files, one three-part decision rule, one record contract. Its round 2 already took my R13, single poster, waiver cap, head-bound rows and data-limit paragraph, so the two drafts now differ mostly on the fourth script and on blocked-by.
2. V3 is right on four points I got wrong or left open: the staging check against the chosen sha (X-008), `no_staging` (X-012), the lock (A-009) and INCOMPLETE as its own verdict word (C-026).
3. V3 is too heavy: 1,500 script lines, five flags, seven states, a local journal and an unkeyed digest (V3 steelmen concede cap and parent-close). I still vote against `--dry-run`, `--full`, `--extra`, the journal and the digest.
4. V3's failed-row `blocked-by` is cheap and the flag exists, so I switch on C-014 and X-006.
5. The only point where I still think V1 and V3 are both wrong is install scenarios run by the model (C-002, X-010); it is the one item I leave as an owner decision.

##### 3. New evidence

**New evidence**:

- `sc-closeout-protocol` really holds 13 files: `LICENSE`, `PROVENANCE.md`, `SKILL.md` (127 lines), 3 refs, 4 templates and `scripts/` with `settle.sh` (1338 lines), `branch-landed.sh` (237) and `deny-names.txt` (12 data lines). So closeout has 2 scripts, not 3. V2's 14 files list no LICENSE or PROVENANCE (its script is adapted from this repo's own `c-e2e-run.sh`), so V2 is one file and two scripts over closeout's real shape; V1 and V3 are one script over it. The "3 scripts" ceiling is already counted loosely, which weakens the size objection but does not remove it.
- `gh issue edit --help` (gh 2.103.0, run in this checkout) lists `--add-blocked-by`, `--parent` and `--add-sub-issue`. V1's repair line and V3's blocked-by line both use real flags; the help text proves the flag, not how GitHub behaves, so a scratch rehearsal is still needed (A-004).

##### 4. Revised votes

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

### Variant 3 Rebuttal (haiku:backend)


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


## Round 2.5: Invariant Probe (independent fault-finder)

The fault-finder is not an advocate. It probed the consensus in six categories and found 20 points: 2 ADDRESSED, 18 UNADDRESSED (4 HIGH, 14 MEDIUM, 0 LOW). The full table is in `invariant-probe.md` (copied beside this file). The HIGH items:

- **INV-001** (state_variables): The bookmark branch `promote-<sha7>` can serve as the lock (refuse on any existing `promote-*` branch) AND the run is "re-entrant, state read from GitHub" after a crash.
- **INV-002** (state_variables): `check` reading the live staging head itself (C-037) is enough to bind the record to the commit `release` merges.
- **INV-007** (count_divergence): "More than 50 merges" (C-022, V1 D4.3 rule) is measured by `git log --first-parent <release-tip>..<M>`.
- **INV-016** (interaction_effects): The waiver cap (2 per candidate) and never-waivable rows fit the real first releases while the Coder test template does not exist.

Gate result: CONVERGENCE BLOCKED by 4 HIGH-severity UNADDRESSED invariants: INV-001, INV-002, INV-007, INV-016. 14 MEDIUM items are warnings and do not block.

## Scoring Matrix

Confidence rule used: 95 = all three advocates named the same single variant; 85 = all three named MERGE with the same parts; 72 = a majority; 60 = all named MERGE but the parts differ materially (the seven DIVERGENT points); 92 or 72 for shared assumptions (unanimous or majority). Never 100. For a MERGE point the text is the merge given by the first advocate in the order V2, V3, V1 whose vote carried the winning token; the others' words are in `debate/votes-final-raw.md`.

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| C-001 | V1 | 72% | 12 files and about 800 script lines beat V3's 13 and 1,500; V2 breaks the ceiling. |
| C-002 | MERGE(V1 12-file layout; V2 `install-run.sh` as the one written 4th-script exception, hazards in its header; V1 model-run rows as the fallback if the owner refuses) | 85% | Hazards are code, not notes; the owner decides, as V2 Q2 asks. |
| C-003 | V1 | 95% | Two flags, each traced to a need; V2 names no way to pick an older commit; V3 has five flags. |
| C-004 | MERGE(V1 `promote-<sha7>` bookmark name; V3 titles keyed by parent issue number; no version in the parent title) | 85% | A sha in a title goes stale after a fix; the parent number does not. |
| C-005 | V3 | 95% | Staging must be an ancestor of the chosen sha, or the post-merge tree check can fail after the merge. |
| C-006 | MERGE(V3 `check`: fork remote, `allow_merge_commit`, sha on daily, staging ancestor of sha, `Tests` green; V1 post-merge `^1`, `^2`, no `^3`, tree equality) | 85% | Fail before any write, then prove the merge that happened. |
| C-007 | V2 | 95% | Zero approvals, `Tests` advisory, script reads checks; V3's text is the same in effect and V1's required check is unverified. |
| C-008 | V3 | 72% | Prep after testing changes the tested tree; reject the fallback, leave brief 3 to answer. |
| C-009 | V3 | 72% | The promotion PR number stays fixed while fixes move the staging head, so the parent identity does not change. |
| C-010 | MERGE(V3 close parent only after flow-back merged; V1 close old open sub-issues as not planned) | 85% | Unchanged; the flow-back must land before the old parent closes. |
| C-011 | MERGE(V3 REST `sub_issues` read-back; V1 repair `gh issue edit <S> --parent <P>`; V2 `orphan` print after one re-read) | 85% | The edit flag exists in gh 2.103.0; one re-read covers read lag. |
| C-012 | MERGE(V2 row marker and parent list read; V3 `parent-link` comment on the promotion PR; no local journal) | 85% | PR comment covers search lag; a local journal is a second source of truth. |
| C-013 | MERGE(V2 headings and evidence section; V1 Boundaries section; V3 no sha in body) | 60% | Body is written once, so a changing head must not sit in it; Boundaries are cheap and useful. (parts differ between advocates; settled in the refactor plan) |
| C-014 | MERGE(V1 no blocked-by between rows; V3 failed row blocked-by its bug through `gh issue edit --add-blocked-by`) | 85% | The flag exists (run today); one line stops a claim on a failed row until its fix lands. |
| C-015 | V2 | 95% | No `issue-watch:trigger` on any row; V1 dropped its label rule, so all three now agree. |
| C-016 | MERGE(V3 `runner=human` marker, `(human)` title, body line and stated limit; V2 skill posts the person's pasted evidence; V1 unassigned, open human rows listed in the result block) | 85% | Marking is cheap; be honest that nothing stops a shared login claiming. |
| C-017 | MERGE(V2 one poster, the skill's own session; V3 form-checking `result` subcommand run only by that session; V1 claim optional for others) | 72% | Claim path for a runbook is UNVERIFIED; one writer is auditable and the script checks form. |
| C-018 | MERGE(V1 U/Q/S/M/A families at about 27 rows with A5 cut to interrupted install; V2 R13 added; V3 T17 dropped) | 60% | Each added row needs a traced need; only R13 earns one. (parts differ between advocates; settled in the refactor plan) |
| C-019 | MERGE(V2 R13 and R28; V1 S5 changed-command row; V2 and V3 hand pass); CUT narrow A5, A8, T17 | 60% | Keep rows tied to a harm or a changed command; drop narrow Low-value rows. (parts differ between advocates; settled in the refactor plan) |
| C-020 | V1 | 72% | Carries RB16 as S8, changes RB11 into S5 and drops RB10; V2 drops RB16 only because it could not tell. |
| C-021 | V1 | 95% | M2 fails only if worse than the accepted 3,606; V3's fixed 2,000 limit would fail by design. |
| C-022 | V1 | 72% | Deterministic path rule plus the 50 commit trigger, model may add but never remove; V2's size trigger picks only two rows. |
| C-023 | V3 | 95% | Row weight from the gate column needs no separate criteria table; V2 itself says its weights carry little power. |
| C-024 | V1 | 95% | Waived, missing and failed rows count 0 in the denominator, so a waiver cannot lift the score as in V2. |
| C-025 | MERGE(V1 D5.3 three-part rule, blocking parts first; V3 verdict words PASS, FAIL, INCOMPLETE) | 85% | A missing row is not a failed row; both block, and the record says which. |
| C-026 | V3 | 72% | A failed advisory row may pass but a missing one blocks; this matches issue 429 and V2 contradicts itself here. |
| C-027 | V1 | 60% | Hard set limited to security, data loss and upgrade; the full suite stays waivable with a rerun-alone rule. (parts differ between advocates; settled in the refactor plan) |
| C-028 | MERGE(V1 per-commit WAIVE comment; V2 cap of 2; V3 script refuses never-waive rows) | 85% | Bound each waiver to one sha, cap how many, and refuse the never-waive set in code. |
| C-029 | MERGE(V1 first-line `RESULT <id> <40-hex> PASS\ | 85% | FAIL\ |
| C-030 | V1 | 72% | A real defect gets a bug issue linked from the row, so history shows it; V2 files none. |
| C-031 | MERGE(V3 glob rule with a code set for `every` rows; V1 cap of 3 rounds; V2 head-bound rows R01 to R04 and R13 always rerun) | 85% | Docs-only fix skips the suite but still gets CI and tree checks on the new head; loop has a stop. |
| C-032 | V3 | 72% | Flow back at the end; backflow stops on conflict and the parent closes only after that PR merged. |
| C-033 | V3 | 95% | The skill only reads the pin and prints the command; V1 would run `gh workflow run` against the Coder repo. |
| C-034 | V3 | 72% | Coder rows are skipped and make the verdict INCOMPLETE until waived, so the gap is visible and not a pass. |
| C-035 | V1 | 95% | Build, ask the owner in chat, then post once with the decision; no pending comment to go stale. |
| C-036 | V1 | 95% | One key, commit, tree, source, and computed versus owner decision; V3 carries a field no reader uses. |
| C-037 | MERGE(V3 `check` reads the live staging head itself; V2 UNKNOWN on any read failure; V1 one-line `RECORD ok` or `RECORD <token>` with exit 0 or 1) | 85% | Caller cannot pass a wrong head; a failed read never counts as ok. |
| C-038 | MERGE(V2 author equals parent author, live head, tree equality and recompute from row comments; no digest; no `lastEditedAt` unless verified) | 85% | Digest catches accidents only; edit detection is UNVERIFIED; recompute is the real guard. |
| C-039 | MERGE(V1 parent stays open until `release` tags and closes it; V2 issue 429 closes through `/sc:closeout` after negative-case tests and one scratch rehearsal) | 85% | V3's close at go lifts its own guard; 429 should not close on an untried skill. |
| C-040 | MERGE(V2 workstream C tests the tag URL and may read the record; V1 list of files brief 4 must edit; D and E leave post-release) | 60% | All three agree D and E leave; V1 names the files, V2 keeps C useful. (parts differ between advocates; settled in the refactor plan) |
| C-041 | V1 | 72% | A scratch rehearsal of promote, file, claim and record proves the unverified `--parent` create without a new flag. |
| C-042 | MERGE(V2 negative record tests and no branch name in scripts; V3 fake gh and git; V1 catalogue parse test) | 60% | Negative cases are where a record reader fails; fake `gh` makes script tests possible. (parts differ between advocates; settled in the refactor plan) |
| S-001 | MERGE(V2 data-limit paragraph only: 3 tags, 1 defect list, weights and 90 are judgment) | 85% | V1 and V3 are right: one paragraph does the job; drop the live-recheck bullets. |
| S-002 | V1 | 72% | Stable D-numbers inside sections make cross-references and later debate rounds easy to cite. |
| S-003 | V1 | 95% | 12 files and three refs meet the ceiling; V2's extra files exist only for its fourth script. |
| S-004 | V1 | 72% | Scorecard as a second table in the catalogue adds no file, and rows and criteria stay together. |
| S-005 | MERGE(V1 U/Q/S/M/A ids, `blocks` hard/yes/no and `when` columns; V2 why column kept in the spec, not in the parsed catalogue) | 85% | Traceability is the brief's rule; the parsed file stays lean. |
| S-006 | V1 | 72% | A short table of Coder-repo changes fits a separate repo's issue better than prose paragraphs. |
| S-007 | V2 | 72% | Five worked cases, including a failing row under a 94.4 average, show the rule works; fix the waiver case. |
| S-008 | V3 | 72% | Read first, write once, what can go wrong per step is the best build contract for the script. |
| S-009 | V1 | 72% | P1 to P6 with an evidence column shows what is missing today and includes the scratch rehearsal. |
| S-010 | MERGE(V2 fourth script and who runs rows; V3 when 429 closes and how release reads; V1 must a no row block) | 60% | Each variant's unique asks are real owner decisions; keep the union, drop duplicates. (parts differ between advocates; settled in the refactor plan) |
| X-001 | V2 | 72% | One writer; the worker-runs-a-runbook path is UNVERIFIED and V1 and V3 both depend on it. |
| X-002 | V3 | 72% | Failed advisory may pass, missing blocks; V2 rules 1 and 4 cannot both hold for a missing score-only row. |
| X-003 | MERGE(V3 glob rule with a code set for `every` rows; V1 cap of 3 rounds; V2 head-bound rows always rerun, five named) | 85% | Same as C-031; V2's four versus five miscount is fixed. |
| X-004 | MERGE(V3 `check` reads the live head; V2 author equals parent author, tree, recompute, UNKNOWN on failure; V1 one-line exit contract; no digest) | 85% | One call, fails closed, no unverified edit field. |
| X-005 | MERGE(V1 parent closed by `release` at the tag; V2 issue 429 closes after negative-case tests and one scratch rehearsal) | 85% | Parent open keeps the one-candidate guard; V3's close at go breaks it (V3 concedes). |
| X-006 | MERGE(V1 no blocked-by between rows or on the parent; V3 failed row blocked-by its bug through `--add-blocked-by`) | 85% | Same as C-014; the flag is real in gh 2.103.0. |
| X-007 | V1 | 72% | One rule: every rows plus path matches plus over 50 first-parent commits; no model-optional exceptions that remove rows. |
| X-008 | V3 | 95% | Check staging against the chosen sha before any write, so the failure cannot occur after the merge. |
| X-009 | V3 | 72% | No fallback; a prep PR after testing changes the tree that was tested. |
| X-010 | MERGE(V1 12 files and 3 scripts; V2 `install-run.sh` as a written, owner-decided 4th-script exception; V1 and V3 model-run rows as fallback) | 85% | Closeout has 13 files and 2 scripts; the one script is justified by hazards, not by habit. |
| X-011 | V1 | 72% | Waived rows stay in the denominator and the hard set excludes the full suite, so a waiver cannot lift the score. |
| X-012 | V3 | 95% | Only draft that states what happens before staging and its `Tests` check exist: fail loud with `no_staging`. |
| A-001 | QUALIFY | 92% | advocates V1/V2/V3: QUALIFY/QUALIFY/QUALIFY |
| A-002 | QUALIFY | 92% | advocates V1/V2/V3: QUALIFY/QUALIFY/QUALIFY |
| A-003 | ACCEPT | 92% | advocates V1/V2/V3: ACCEPT/ACCEPT/ACCEPT |
| A-004 | QUALIFY | 72% | advocates V1/V2/V3: ACCEPT/QUALIFY/QUALIFY |
| A-005 | ACCEPT | 92% | advocates V1/V2/V3: ACCEPT/ACCEPT/ACCEPT |
| A-006 | QUALIFY | 92% | advocates V1/V2/V3: QUALIFY/QUALIFY/QUALIFY |
| A-007 | REJECT | 92% | advocates V1/V2/V3: REJECT/REJECT/REJECT |
| A-008 | QUALIFY | 92% | advocates V1/V2/V3: QUALIFY/QUALIFY/QUALIFY |
| A-009 | REJECT | 92% | advocates V1/V2/V3: REJECT/REJECT/REJECT |
| A-010 | REJECT | 72% | advocates V1/V2/V3: QUALIFY/REJECT/REJECT |
| A-011 | ACCEPT | 92% | advocates V1/V2/V3: ACCEPT/ACCEPT/ACCEPT |
| A-012 | QUALIFY | 92% | advocates V1/V2/V3: QUALIFY/QUALIFY/QUALIFY |
| A-013 | QUALIFY | 92% | advocates V1/V2/V3: QUALIFY/QUALIFY/QUALIFY |
| A-014 | REJECT | 92% | advocates V1/V2/V3: REJECT/REJECT/REJECT |

## Convergence Assessment
- Points resolved: 71 of 78 (strict). Token-only: 78 of 78.
- Alignment: 91.0%
- Threshold: 75%
- Status: BLOCKED_BY_INVARIANTS (score above threshold; 4 HIGH UNADDRESSED invariants open at the end of Round 2.5)
- Unresolved points (advocates named different merge parts): C-013, C-018, C-019, C-027, C-040, C-042, S-010
- Open HIGH invariants: INV-001, INV-002, INV-007, INV-016
