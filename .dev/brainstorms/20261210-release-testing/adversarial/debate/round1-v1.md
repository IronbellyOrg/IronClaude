# Round 1: Variant 1 Advocate (opus:architect, run without a model override)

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
