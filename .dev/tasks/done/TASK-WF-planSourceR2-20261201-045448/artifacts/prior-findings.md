# Merged Verdict (second review of the regenerated plan, issue 923)

- base_variant: variant-1-original.md (Variant 1, analyzer card)
- merge_date: 2026-12-01
- blocking: 2
- medium: 8
- note: 3
- total: 13
unaddressed_invariants: INV-001, INV-010

Line keys: `plan:N` is a line of /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-043321/TASK-WF-planSourceR2-20261201-043321.md; `source:N` is a line of source.md in that folder.

## Findings

### M-01
- grade: Blocking (Decision)
- claim: Task 10's change-set check fails as written: `git add .dev/tasks` stages plans that plan:139 does not allow, and `.dev/issues/923/` is never staged.
- evidence: plan:133 "Run `git add .dev/tasks` and the delivery files"; plan:139 allows only "the delivery files, the files of this plan's own package folder under `.dev/tasks/` and `.dev/issues/923/`"; `.dev/tasks/archive/TASK-WF-planSource-20261201-040723/` exists and is untracked, and `.gitignore` has no `.dev/tasks` entry (V1 N1); the archived package file line 6 is the first plan (`.dev/tasks/archive/TASK-WF-planSource-20261201-040723/...md:6`, V2 N2); repairing this review's Blocking findings creates a new package and moves the current plan to `.dev/tasks/archive/TASK-WF-planSourceR2-20261201-043321/` (remediation.md:41, 44, 48, 96; INV-001); `.dev/issues/923/plan-source.md` and `plan-source-r2.md` are untracked and not ignored, plan:138 "git status --porcelain lists no untracked file other than `.dev/reflect/` review folders", source:34 expects `.dev/issues/923/` in the change set (V1 N2); AC5 still fails under the INV-001 condition (INV-010). Debate Round 2: both advocates agree Blocking (Decision) and agree on adding `git add .dev/issues/923` to plan:133.
- repair: Task 10's change-set check fails as written. Repair: allow the files of every package of this issue under `.dev/tasks/` whose id starts with `TASK-WF-planSource` (the current package, its eventual `done/` folder, and each earlier plan in `archive/`, whose contract names its replacement), nothing else under `.dev/tasks/`, and add `git add .dev/issues/923` to plan:133.
- source tags: V1 N1, V1 N2, V2 N2, INV-001, INV-010 (AC5 part)
<!-- Source: Variant 1 N1 and N2 (base), Variant 2 N2, invariant-probe INV-001 and INV-010 (AC5 part); debate Round 2 (C-001, C-004); refactor-plan.md change 1 -->

### M-02
- grade: Blocking (Decision)
- claim: Scoring is not outcome-blind: the agent that reads the outcome evidence in Task 4 also scores in Task 6, and the filtered input is not enforced or fully clean.
- evidence: source:45 says the `pr` block and closing text "are not read before the scores file is written"; plan:63 (Task 4) uses "the pull request size and areas from the `pr` block of `facts.json`" and "what the closing text says"; plan:84 makes scoring depend on Task 4; plan:86 weakens the restriction to "not read for scoring" (V2 M-04); the agent that writes reference-bands.md in Task 4 is the agent that scores in Task 6, and plan:63 and plan:86 do not say so (V1 N10); hashes (plan:67, 89) show file order, not what the scorer saw (debate, Variant 2 advocate); source:13 and source:55 require the reference-band hash before scoring, and source:38 gives the Revision's more specific restriction precedence (debate); the body is today's edited body: 8 of the 36 were edited after filing (517, 780, 607, 523, 323, 571, 574, 575), item 571's body records "**Decided: `integration`" at its line 47, items 574 and 575 have an "## Owner decisions (2026-11-16)" section, and plan:20 allows only GET calls (INV-002); for an item without a pull request the band uses "the referenced issues" (plan:63) and issue-inputs.json gives the scorer the same field, and 21 of the 36 items have no closing pull request (INV-005); plan:86 says comment count is "used only as a disclosed present-day value" while the filtered file leaves it out, and comment count is also band evidence (plan:63) (INV-006); facts.json and reference-bands.md sit in the same `./artifacts/` folder (plan:53, 63; evidence-validator correction: closing.md is a proposed file, not in the plan), so nothing enforces blindness (INV-007). Debate Round 2 outcome: the orchestrator resolves M-04 as Blocking (Decision) with the fresh-subagent repair (grade disputed by Variant 1 advocate, who held Medium).
- repair: Scoring is not outcome-blind. Repair: reference bands are frozen first (Task 4); then Task 6 hands scoring to a fresh subagent that receives only a filtered `issue-inputs.json` (number, title, type, labels, body, body size, referenced issues, areas_named) written from facts.json; `scores.md` lists the files that scorer read; blindness is stated as instructed, not enforced; remove the comment-count clause of plan:86; disclose that bodies may have been edited after filing (8 of 36 were) and report agreement for those items separately; disclose that referenced issues feed both the bands of items without a pull request and the scores.
- source tags: V2 M-04, V1 N10, INV-002, INV-005, INV-006, INV-007
<!-- Source: Variant 2 M-04 (filtered-artifact repair, U-007), Variant 1 N10, invariant-probe INV-002, INV-005, INV-006, INV-007; debate Round 2 outcome (C-003, X-001); refactor-plan.md change 2 -->

### M-03
- grade: Medium
- claim: Raw issue body is not in facts.json although plan:86 scores from "body text", and the closing text Task 4 uses is not in facts.json either.
- evidence: plan:30 records "body characters, comment count ..." (no body text, no closing comment) (V1 N3); plan:30 enumerates "body characters", referenced issue numbers and `areas_named`, not the body; plan:53 saves that JSON as facts.json; plan:86 "Scores use only the filing-time fields of `facts.json`: number, title, type, labels, body text, body size ..." (V1 N3, V2 N1); plan:63 "what the closing text says" (V1 N3); source:18 lists "body size" (debate). Debate Round 2: both advocates accept Medium, since plan:20 permits the read-only `gh issue view` (a local completion of the facts contract); V2's card graded it Blocking (Missing), which the debate did not keep.
- repair: Raw issue body is not in facts.json although plan:86 scores from "body text". Repair: add raw `body` to Task 1's facts and a Task 2 assertion; Task 4 writes closing comments to `./artifacts/closing.md`.
- source tags: V1 N3, V2 N1
<!-- Source: Variant 1 N3 (base), Variant 2 N1 (grade Blocking (Missing) in the card, Medium after debate); debate Round 2 (C-002, X-002); refactor-plan.md change 3 -->

### M-04
- grade: Medium
- claim: `facts_from(issue, pr)` takes one pull request but an issue can list several.
- evidence: plan:30 (the issue can list several pull requests; V1 N4). Debate Round 2: V1 held Medium and V2 accepted it.
- repair: `facts_from(issue, prs)` takes a list; Task 4 sums sizes and combines areas; Task 2 two-pull-request case.
- source tags: V1 N4
<!-- Source: Variant 1 N4 (U-002); debate Round 2; refactor-plan.md change 4 -->

### M-05
- grade: Medium
- claim: No guard against a truncated pull request file list, and pull request size counts files the area rule ignores.
- evidence: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:954-958` compares `changedFiles` with the listed files, while plan:30 computes areas from the file list without the check (V1 N5; the card notes that whether gh itself cuts the list at 100 is not proven); size counts include `.dev` and other files the area rule ignores (#378 +56673 for 305, #428 +40422 for 375, #947 +36395 for 926); four file lists are cut off at 100 (545: 1146, 305: 308, 375: 166, 438: 102); the script may only call `issue view` and `pr view` (plan:34) (INV-004); the probe confirms settle.sh lines 954 to 963 handle the 100-file cut-off the way V1 N5 proposes and that gh 2.103.0 accepts `changedFiles`. Debate Round 2: Medium, accepted by V2 as a completeness check.
- repair: Pull request size evidence: fetch `changedFiles`, record `files_truncated`, count size only over files in counting areas, note the four known truncated items (545, 305, 375, 438).
- source tags: V1 N5, INV-004
<!-- Source: Variant 1 N5 (U-003), invariant-probe INV-004; debate Round 2; refactor-plan.md change 5 -->

### M-06
- grade: Medium
- claim: A closing pull request that is a release pull request (head branch `integration` or `master`) is taken as the work of the issue.
- evidence: for bug 545 the closing pull request is #640 "release: 6.0.0" (integration into master, 1146 files, +13671 lines); plan:63 would band it Complex from release size (INV-003).
- repair: A closing pull request whose head branch is `integration` or `master` (a release pull request, as for bug 545) is treated as no pull request; swap or note the item.
- source tags: INV-003
<!-- Source: invariant-probe INV-003; refactor-plan.md change 6 -->

### M-07
- grade: Medium
- claim: Nothing ties the published Labelled set table to the hashed scores.md and reference-bands.md, and a pytest check of that tie would break when the package folder moves to `done/`.
- evidence: plan:86, plan:89 to 91 and plan:100 to 101 check the table against itself and `band` only (V1 N6); as a pytest reading `.dev/tasks/to-do/<id>/artifacts/` the check breaks when the package moves to `done/`, so AC2's pytest would fail (INV-009). Debate Round 2: Medium, accepted by both advocates.
- repair: Tie the Labelled set table to scores.md and reference-bands.md with a one-time check in Task 6 (not a pytest that reads the package folder, which moves to `done/`).
- source tags: V1 N6, INV-009
<!-- Source: Variant 1 N6 (U-004), invariant-probe INV-009; debate Round 2; refactor-plan.md change 7 -->

### M-08
- grade: Medium
- claim: If the kind rule leaves a kind below 5 items there is no recovery, and the swap rule does not say whether a replacement keeps its position.
- evidence: plan:53, plan:57; questions have 6 items; 574 and 826 are typed Feature on GitHub (V1 N7); holdout (every third item): 387, 607, 926, 438, 375, 610, 324, 290, 551, 571, 320, 573; both holdout questions (320, 573) were answered no, so no completed question is held out; the new swap rule (N7) does not say whether a replacement keeps its position (INV-008). Debate Round 2: Medium, accepted by both advocates.
- repair: Kind counts below 5 after the kind rule: swap a surplus item of an over-full kind for a closed COMPLETED item of the short kind, keep the position of the replaced item so the holdout stays 12 by position; note that no completed question is held out.
- source tags: V1 N7, INV-008
<!-- Source: Variant 1 N7 (U-005), invariant-probe INV-008; debate Round 2; refactor-plan.md change 8 -->

### M-09
- grade: Medium
- claim: The `paths_named` rule is too loose, so Breadth is 0 for items that write paths in backticks or with `:line`.
- evidence: plan:30 "tokens that contain a `/` and start with a known first segment"; plan:41 tests only two paths and one non-path; backticked or `src/x.py:37` forms fail the starts-with test (V1 N8). Debate Round 2: Medium, accepted by V2.
- repair: `paths_named` strips backticks, quotes, brackets, trailing punctuation and `:line` before matching; backticked `src/...py:37` test case.
- source tags: V1 N8
<!-- Source: Variant 1 N8 (U-006); debate Round 2; refactor-plan.md change 9 -->

### M-10
- grade: Medium
- claim: The tier rule's "None" (Task 5) and the Trivial floor of Task 6 are not tied together.
- evidence: plan:75 (tier rule, "None"); plan:86 and source:10 (Trivial floor of Task 6) (V1 N12). Debate Round 2: Medium, accepted by V2.
- repair: Tier None holds exactly when the computed band is Trivial; Task 6 checks it.
- source tags: V1 N12
<!-- Source: Variant 1 N12 (U-006); debate Round 2; refactor-plan.md change 10 -->

### M-11
- grade: Note
- claim: Files directly under `src/superclaude/` have no defined area under the area rule.
- evidence: `__init__.py`, `__version__.py` and `pytest_plugin.py` have no defined area under plan:24 ("<first folder under src/superclaude>") (V1 N9; V1's card graded it Medium, and it was dropped to Note in Variant 1's Round 2 rebuttal; V2's advocate accepted Note). The debate called it an ambiguity from source:44 rather than plan drift (Variant 2 advocate).
- repair: Files directly under `src/superclaude/` need a named area (card: name their area, `superclaude` or `meta`, and add a Task 2 case).
- source tags: V1 N9
<!-- Source: Variant 1 N9 (U-006), grade Note per debate Round 2; refactor-plan.md change 11 (N9) -->

### M-12
- grade: Note
- claim: Task 5's acceptance does not check that the area rule is stated as the definition of "subsystem" or the cost-of-waiting statement flagged for Clay.
- evidence: plan:78 to 80 (Task 5 acceptance) against source:44 (area rule as the definition of "subsystem") and source:9 (cost-of-waiting statement flagged for Clay) (V1 N11; V1's card graded it Medium, dropped to Note in Round 2). Variant 2's advocate noted it is weaker where Task 5 already requires the content (plan:75).
- repair: Task 5 acceptance should check the area rule and the cost-of-waiting statement (card: one acceptance line for both).
- source tags: V1 N11
<!-- Source: Variant 1 N11 (U-006), grade Note per debate Round 2; refactor-plan.md change 11 (N11) -->

### M-13
- grade: Note
- claim: plan:24 says the area rule is "defined in Task 1" while plan:30 says `area_of` "implements the area rule of the Constraints".
- evidence: plan:24 versus plan:30 (V1 N13; the card graded it Note and V1's advocate called it trivia in the debate).
- repair: Wording of plan:24 versus plan:30 (card: "defined here, implemented in Task 1, stated in Task 5").
- source tags: V1 N13
<!-- Source: Variant 1 N13 (U-006); debate Round 2; refactor-plan.md change 11 (N13) -->
