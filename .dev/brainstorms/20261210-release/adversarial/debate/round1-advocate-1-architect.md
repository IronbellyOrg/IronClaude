# Round 1, Advocate 1 (V1, opus:architect): /sc:release

Read-only debate file. Evidence tags: V1/V2/V3 = variant files, ENR-H = enrichment/history-and-coder-facts.md, ENR-C = enrichment/codebase-context.md, "checked" = I opened the file in this session, UNVERIFIED = I did not.

## Position summary

V1's core idea is right and V2's lean shape is right, and the smallest safe design is the two combined and then cut: one script is the only place a write command is typed (V1 R-3.1, V3 M1), the record is read as six fields (V2 R-1.3), the page keeps its nine headings (V2 R-9.1), the command has one mode and one read-only `--check`, and the merge pin always comes from the record (V3 R-1.3). V1 as written is about a third too big (11 files, 3 scripts, a `prep` mode, `type` scaffolding, `ghr` plus a banned-options file) and I would cut it; V2 as written is one write short of safe (the model types the merge and the tag); V3 is closest in size but gets the go count, the record gate and the rollback default partly wrong.

## Steelman of V2 and of V3

**V2, strongest form.** STAGING means the exact commit is tested before it reaches RELEASE, so most of G1 to G9 is redundant and the right move is to cut, not port. The page and its test (220 and 210 lines) already hold every write command, pinned and fork-flagged; a second copy in a script is duplication and adds `WRITE_VERB_CLASSIFICATION` entries. So: 4 files, one read-only `verify.sh` of about 200 lines, nine H2 headings and eight anchors untouched (V2 R-9.1), `--check` as the only extra flag, three small PRs each green alone (R-9.8), a one-sentence Coder rule. It also got facts right that V1 missed or botched: `superclaude --version` prints `__version__` (`src/superclaude/cli/main.py:19`, checked), so the third version place is the same value; a PR into RELEASE already gets `Tests` because `test.yml` lists `master` for `pull_request` (checked, lines 3-8); promote the prep PR's merge commit, not a later tip (R-2.3); and six untagged promotions make "untagged" a real state (ENR-H section 2, line 75).

**V3, strongest form.** A release skill is judged by what it refuses and how that is proved. V3 names every refusal and stop (`TIP_MOVED`, `FIX_MISSING`, `PRE_*`), seeds one failure per code in the rehearsal, re-reads the remote STAGING tip before each outward step, pins the merge to the record's sha and never to the PR (R-1.3), and keeps command lines in exactly two places tied by a test (R-9.4). Its edge-case table finds real holes in today's page: tag created and pushed in one line (`release-procedure.md:148`, checked), a pin read back from the PR, a `no checks reported` read as pass, substring tag match against post-release. One script with subcommands is the smallest way to give the owner a single door for writes.

## Strengths of V1 with evidence

1. **One closed write door built from values the script reads** (V1 R-3.1, R-10.2). This is the brief's own option "a guard script that builds the only allowed commands" (seed-brief open question 4) and the closeout model (settle.sh does every write; `sc-closeout-protocol` is 127 lines, 13 files, checked). It is the only layer that acts before the merge, not after it.
2. **The pin is the record's sha, re-checked when the PR opens** (V1 R-1.4 predicate 1, R-1.5): `open-pr` repeats the tip check and `merge` pins `--match-head-commit <record.commit>`. V2 lacks this (weakness 2 below).
3. **Approval is read before the owner is asked** (V1 R-4.5), so a go never goes stale while a reviewer is away. Evidence: v6.0.0 "about 10 hours were waiting for one approval" (ENR-H line 65). V2 R-4.5 agrees; V3 does not (weakness 7).
4. **Merge-only ruleset key, and its existence is now checked.** V1 R-3.4 proposes `allowed_merge_methods: ["merge"]` on RELEASE and STAGING only, not repo-wide. `scripts/apply_org_rulesets.py:125` (checked) already writes that key as `["merge","rebase","squash"]`, and `.github/rulesets/protect-master.json` (checked) has no such key, so V2's "UNVERIFIED that the field exists" is resolved in V1's favour. This is the one server-side lever against a repeat of PR 658 (ENR-H line 70).
5. **Correct revert reasoning** (V1 R-6.3 item 3): reverting a merge commit on RELEASE and then merging RELEASE into DAILY applies the revert to DAILY. V2's `git revert -m 1` recipe (R-6.2) omits this.
6. **Evidence rendered from one facts file** (V1 R-5.1): the model types no sha or result into the evidence or the result block, so a transcription slip cannot reach the record. V2 R-5.1 has the model fill the block by hand.
7. **Every stop has a code, a "who" (`refuse`, `owner`, `wait`) and a human next step** (V1 R-4.2 table), which answers brief item 4 in one table, with a test that page and script code sets are equal (R-9.4 item 9).
8. **Gate verdicts are explicit and evidenced** (V1 section 2.4): G2 moves before the merge plus tree equality; G5 covered by release-testing and by the CI lint and test jobs (`test.yml:47,100-135`, checked); G6 dropped; each tied to ENR-H section 2's catch history.
9. **Within the size ceilings**: 11 files against closeout's 13; scripts about 620 lines (V1 R-9.8, my estimate, UNVERIFIED) against closeout's 1338 plus 237 (checked).

## Weaknesses found in V2 and V3 with evidence

**V2**
1. **The model types the irreversible writes** (V2 R-3.2, section 2.4). Its own table says the post-merge check "cannot stop the merge, only the tag" for squash and rebase (R-3.2 rows 1-2), so for the one incident on record (PR 658 squash, ENR-H line 70) the only preventive layer is an owner-applied ruleset key.
2. **Pin gap.** R-1.4 compares record, STAGING tip and PR head at "three moments", but (c) PR head versus record is only compared in `verify.sh merged`, which runs after the merge; the merge line pins `<reviewed-head-sha>` that the model reads from `gh pr view` (section 2.4, line 112 and 117). If STAGING moves between preflight and PR creation, the moved head gets pinned. As written; V2 may intend a check it did not write.
3. **Merge-back rule R-2.6 ("exactly the files named in `fixes`")** gives a false stop when fixes already reached DAILY (the PR then changes 0 files while `fixes` is not `none`). V1 R-2.9 and V3 R-2.5 (subset) handle it.
4. **Revert recipe R-6.2** for a true merge commit (`git revert -m 1`) has no warning that the next merge-back carries the revert into DAILY. PR 662, its cited precedent, reverted a squash, a different shape (ENR-H line 70).
5. **Result block filled by hand** (R-5.1), and `gh pr comment` typed by the model (R-5.2): the transcription class that V1 R-5.1 removes.

**V3**
6. **Two goes (R-4.2).** Go B comes after the merge, but the retro line is "once the release PR is merged ... a scope decision after the merge can no longer change the code" (ENR-H line 138), so Go B can delay the tag and change nothing. The owner is asked twice per release.
7. **Go A is asked before the review state is read** (steps 3 then 4: "re-read ... review state" is inside `merge`), so `REVIEW_REQUIRED` can void a go just given.
8. **Record gate is stricter than the owner's decision** (R-1.1 `REC_NOT_GO` also on `scorecard != PASS` and `open_blockers > 0`). At v6.0.0 the owner accepted a failing G5 (ENR-H line 59). H2 then asks brief 2 to make G5 to G7 "non-waivable": that is policy for brief 2, not for this skill.
9. **Tag peel check before push (R-6.3) is tautological**: the tag is created at `<merge-sha>`, so `<tag>^{commit}` equals it by construction; the real guard is that `<merge-sha>` passed merge-proof. The reorder is free in a script but protects little.
10. **Preflight on a detached checkout** (R-2.4: `uv run superclaude --version`, the retire generator for every tag in `SOURCE_TAGS`) moves the user's working tree and may write caches, while R-8 claims preflight "writes nothing". UNVERIFIED that `uv run` writes here. Notes read from the working tree (X-008).
11. **No merge-only ruleset key** (M4 says squash and rebase "cannot" be caught): leaves PR 658's route open.
12. **Heaviest verification surface**: about 40 named tests and about 20 seeded rehearsal failures plus a 350-450 line script: against rule 1 of the shared context ("do NOT over-engineer").

## Concessions about V1

1. **Too big for rule 1.** 11 files, 3 scripts, 4 templates, 2 refs against V2's 4 files and V3's one script (V1 R-10.2). Three scripts exist because I split read from write; one file with two function groups does the same job.
2. **Speculative scaffolding.** The `type` field and the "future release type" extension points (V1 R-1.3, section 0.3) trace to nothing in the brief. Cut them (shared rule 1, project rule "no speculative additions").
3. **Overlapping never-do layers.** `ghr` argument refusal plus `banned-options.txt` plus a closed verb list (R-3.1, R-3.3, R-3.5): when the script takes no pass-through arguments, the banned-option refusal is redundant. Keep the `--repo` appender, drop the shared file.
4. **`prep` mode is not needed** (R-2.5). The brief lists release-prep as a step, but the page plus `/sc:pr-submit` already do it; V2 and V3 keep the skill to check-only. `check-prep` stays as the contract with brief 2.
5. **Wrong or weak facts.** The third version place (`uv run superclaude --version`, R-2.4) is redundant because `main.py:19` (checked) prints `__version__`. "Promoted commit is the prep merge commit or a descendant" (R-2.1) fails G4 if a descendant added an `[Unreleased]` entry (V2 R-2.3 is right).
6. **Internal inconsistency (X-003).** R-3.2 says `act.sh` checks the peel "BEFORE the push" (line 158) but the C7 step is the one-line `tag && push` (line 109). Fix: create, check, push inside `act.sh`.
7. **Record gate too strict.** `scorecard == PASS` and `blocking_open == 0` (R-1.3) can refuse a go the owner chose (v6.0.0 G5 precedent). Trust `decision: go` plus the commit; show the rest in evidence.
8. **No revert path for a squash that really got through** (R-6.3 item 3 bans the recipe flatly). For a one-parent squash the history shape is wrong and PR 658 was repaired by revert plus redo (ENR-H line 70). V3's "owner's separate decision, with the warning" is better.
9. **Two flags and a mode beyond need.** `--scratch <owner/repo>` on the command (R-10.1) exposes a repo switch on the production command; an environment variable with a name allowlist (V3 R-8) is smaller. `--dry-run` `WOULD` lines are mostly placeholders for unknown shas; `--check` gives the real value.
10. **Delivery coupling.** Skill and page in one PR after brief 1 (V1 Q-10) is riskier than V2's three PRs.
11. **Size numbers are my estimates** (R-9.8, UNVERIFIED), and the 11-case rehearsal is heavy.

## Shared assumptions

- **A-001 QUALIFY.** Shared context decision 1 says the tag goes on the merge commit, so for this skill every run tags; but "a version bump, changelog cut and notes every time" is unstated, and six promotions since v6.1.0 were untagged (ENR-H line 75). Only V2 asks the owner (Q7). Cost if wrong: one more flag later; ask now.
- **A-002 QUALIFY.** One approving review is live (`protect-master.json` checked: count 1, admin bypass actor) and the author cannot approve (`release-procedure.md:25`, checked). PRs 1229 and 1248 merged with no approving review (ENR-H line 118), so the bypass was the practice. All three stop instead of bypassing, which is right; whether a second approver account exists is UNVERIFIED, so the owner must be asked (V2 Q2).
- **A-003 QUALIFY.** RELEASE is an ancestor of DAILY today (ENR-H line 113), and the page's Step 2 precondition (checked) enforces it. It reaches STAGING only if the promoted DAILY commit descends from the last merge-back; failing at release time wastes a whole test cycle, so brief 2 should run the same one-line check at promotion (V2 R-1.5).
- **A-004 ACCEPT.** `test.yml` runs on `pull_request` to `master` (checked lines 3-8), so the release PR gets the full suite and lint on the exact tree; RELEASE is an ancestor of STAGING so the PR's test merge equals the head tree, and the merge-proof tree check ties the merge commit to it. Caveat: PRs into STAGING get no CI until brief 1 adds the branch to the triggers.
- **A-005 ACCEPT.** `--match-head-commit` refuses a moved head ("Head branch was modified", proved in the 826 rehearsal, ENR-H line 22) and `dismiss_stale_reviews_on_push` is true (checked). A short-lived copy of the tested commit would be a per-release branch, which shared decision 2 rules out. Add V3's fresh `git ls-remote` read before each outward step.
- **A-006 ACCEPT.** STATED in all three (V1 R-1.6, V2 R-1.7, V3 R-1.5): the record is evidence and the owner's own chat go is authority; the worker contract's "what never counts" list (`WORKER-CONTRACT.md`, checked) says a file never counts as a go.

## Per-point table

NEW below means "V1's door and V2's lean shape, as in the position summary": one script `release.sh` with read and write subcommands (V3 layout), stop and rollback text on the page, no `common.sh`, `ghr` kept as a function, no `banned-options.txt`.

| Point | Preferred | Confidence | Evidence |
|---|---|---|---|
| S-001 | V2 | 70 | One mode plus read-only `--check` is enough; V1's `prep` and `--scratch` add surface the brief does not need (V1 R-10.1). |
| S-002 | NEW: one script (V3), page holds stops (V1), about 6 files | 60 | V1 has 11 files and 3 scripts, V2 has no write door; one script gives the door without the extra files. |
| S-003 | V2 | 65 | Keeping 9 H2 headings leaves the structure test as is (`test_release_procedure.py:194-210`, checked); V1 needs a derived anchor count and two new headings. |
| S-004 | V1 | 55 | Evidence goes on the record issue, which exists for every run including pre-PR stops; V2's PR comment cannot hold a pre-PR stop. Low stakes. |
| S-005 | V2 | 70 | Page and test first is usable by hand and rehearsable before the skill (V2 R-9.8); V1 Q-10 couples them. |
| C-001 | V2 | 65 | Prep stays an ordinary PR and the prep merge commit is promoted; V1's "or a descendant" fails G4 when a later PR left an `[Unreleased]` entry. |
| C-002 | V2 | 65 | Six fields and trust `decision: go`; V1 and V3 refuse on `scorecard` and `blocking_open`, which can override an owner-accepted go (ENR-H line 59). |
| C-003 | V1 | 60 | G5 is covered by release-testing and by CI on the release PR (`test.yml:47,100-135`); V2 "dropped" and V3 "non-waivable" are weaker wording. |
| C-004 | V1 | 80 | All three give the same verdicts for G2, G3, G4, G6, G7, G9 (diff-analysis C-004); V1's table also names the evidence. |
| C-005 | V3 | 65 | Single door in one file with no pass-through arguments is the smallest form of V1's idea; V2 leaves the model typing the merge and the tag. |
| C-006 | V1 | 70 | One go, asked after approval is read; V3's second go changes nothing (ENR-H line 138) and its first go can go stale. |
| C-007 | V3 | 60 | Create, check, push order is free inside a script and removes the page's one-liner flaw, though the peel check is partly tautological. |
| C-008 | V3 | 70 | Subset of the staging delta, empty when no fixes; V2's "equal" false-stops when fixes already flowed back; V1 needs per-PR `gh` calls. |
| C-009 | NEW | 65 | Single door (V1, V3) plus merge-only ruleset key (V1, V2; key exists at `apply_org_rulesets.py:125`) plus capture checks and text scans; drop the second banned-option layer. |
| C-010 | V2 | 60 | No hook now, with named triggers to build one (V2 R-3.5); V1 and V3 leave the trigger unstated. |
| C-011 | V3 | 70 | Fix forward by default, revert only as the owner's separate decision with the merge-back warning; V1 closes the revert door, V2 omits the warning. |
| C-012 | V3 | 55 | Two advisory sentences in Step 6 including the tag condition; V2's one sentence is smaller but drops the tag test, V1 adds a whole page section. |
| C-013 | V3 | 60 | An env var with a name allowlist and a tag-prefix switch needs no flag on the production command; V1's `--scratch` flag does. |
| C-014 | V3 | 60 | Idempotent verbs that re-read the world resume without a state command; V1 has both `phase` and `already_final`. |
| C-015 | V1 | 55 | Same stop in all three; V1 reads approval before the go so the stop never voids a go (V1 R-4.5). |
| C-016 | V2 | 70 | Two version places because `main.py:19` prints `__version__`; checks by `git show`, notes from the merge commit, `SOURCE_TAGS` names the newest tag. |
| X-001 | V3 | 70 | A script types every write; V3 gets it in one file, V1 in two plus a common file; V2's "page lines only" leaves the squash route to detection. |
| X-002 | V1 | 70 | One go naming five acts is allowed by the worker contract's exact-scope rule (checked) and a hold after the merge cannot change RELEASE. |
| X-003 | V3 | 60 | Local create, compare, push is free in a script; the real guard is still merge-proof before the tag verb (V1 R-6.3 item 2). |
| X-004 | V3 | 70 | Merge revert then merge-back puts the revert into DAILY (V1 R-6.3 item 3), yet a one-parent squash needs a revert path (PR 662); V3 keeps both facts. |
| X-005 | V2 | 65 | `--check` runs the real read half; a `WOULD` print has mostly placeholder shas (V1 R-8.6) and a second path to test. |
| X-006 | V2 | 65 | Nine headings and eight anchors keep `test_contents_links_resolve` untouched (`test_release_procedure.py:194,208`, checked). |
| X-007 | V1 | 60 | Covered by release-testing and by CI on the release PR; do not push a non-waivable rule onto brief 2 (V3 H2). |
| X-008 | V1 | 80 | `git show <merge-sha>:docs/releases/vX.Y.Z.md`; V3 reads the working tree while its own prep-check uses a detached checkout. |
| X-009 | V2 | 65 | The skill checks and never edits (V2 R-1.6, V3 R-2.1); `prep` mode duplicates page Step 2 plus `/sc:pr-submit`. |
| X-010 | NEW | 55 | Make `fixes` optional and informational (`<PR>:<sha>`, V3 form); derive the allowed merge-back files from git. The derivation is my reasoning, UNVERIFIED by test. |
| A-001 | V2 | 70 | Only V2 surfaces whether every promotion is tagged (V2 Q7); six untagged promotions are on record (ENR-H line 75). |
| A-002 | V2 | 65 | No polling and no `--admin` (V2 R-4.5) and an explicit question about approver accounts (V2 Q2); PRs 1229 and 1248 had no approving review. |
| A-003 | V2 | 65 | V2 R-1.5 asks brief 2 to run the ancestry check at promotion so a test cycle is not wasted. |
| A-004 | V2 | 65 | V2 cites the `test.yml` triggers and notes the release PR base is already covered (checked lines 3-8); V1 does not state it. |
| A-005 | V1 | 60 | V1 R-1.5 and R-2.7 explain the pin, the voided approval, and why `/sc:pr-submit` is not used on a protected head. |
