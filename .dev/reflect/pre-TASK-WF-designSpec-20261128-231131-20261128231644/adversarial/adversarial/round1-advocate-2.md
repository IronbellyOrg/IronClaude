# Round 1 advocate statement: variant 2 (reviewer 2 card)

Keys: plan = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; spec = `.../source.md` (same folder); R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`; qa.md, SKILL.md, ledger.md = `~/.claude/skills/sc-implement-protocol/` files. Every line below was re-read for this statement.

## Position summary

Variant 2 is the stronger card. It finds three Blocking defects variant 1 misses (a Task 1 check only Task 6 can meet, the withdrawn floor of 10, the second classifier), its fixes can run inside P0, and it grades the test-location and resume points by the rule. Variant 1 is right on one substantive point variant 2 missed (clock-start inputs), on the scope-check sub-label, and on the missing overall verdict.

## Steelman of variant 1

V1 is lean and every Blocking it lists is a real gap. V1-8 is the best single finding in either card: Task 4 acquires issues, comments, pull requests, files, timeline and edits but no commits (plan:67), so the first-commit fallback of R:159 ("the start is the first commit on the linked pull request's branch") has no data; watcher and Orca events stay survey-only (plan:125 "Nothing is added to the dataset by this task"); and Task 5 fixes the start before Task 8 reads transcripts (plan:115 "between the record's start and end"). On live data the earliest-event rule collapses to the claim comment's `createdAt`, `pre-claim` cannot fire, and unclaimed closed issues in scope (plan:84 counts all of them) have no start. V1 also labels the scope check correctly (the check exists at plan:189, so correcting it changes an acceptance check: Decision), already says to "record pre-existing untracked inputs separately", gives the binary FAIL verdict the review rules require, and is right that resume is not required (R:169, R:541 ask only for bounded retries and an abort). Its caution on F2 is literally true: a guarded lazy import would not crash Task 10.

## Strengths of variant 2

1. Floor of 10 (C-006). plan:163 "a figure with n under 10 is labelled thin" and plan:177 "marks every class with n under 10 as thin" breach plan:25 "No value that Clay owns (... thin-evidence floor ...) is chosen" and contradict R:631 "an earlier fixed value of 10 was withdrawn as hard-coded". A per-task reviewer can quote plan:25 against Task 12's diff (qa.md:52, constraint breach), and Task 14 copies those labels to Clay (plan:188). V1 misses it.
2. Task 1 check (C-005). plan:38 "A later tool that reads the policy records its SHA-256 in the dataset manifest" is met only by Task 6 (plan:91). `/sc:implement` runs Task 1 first (SKILL.md:84, ledger.md:129) and qa.md:121 says "AC not observable from the diff and no check/log/test added → `cannot-verify`". V1 misses it.
3. Second classifier (X-001). The plan names cross-task edits when it means them (plan:115 "extend `.dev/estimation/tools/build_dataset.py` to call it"), but Task 11 does not list `table.py`, while plan:154 needs complex rows only the Task 11 classifier can produce (plan:137, plan:148). Nothing rebuilds records after Task 11, so `subsystems` stays null against spec:65 "(from the registry, or null with no registry)". FR-11's failing dataset-wide test (R:542) is absent: plan:151 tests units, plan:152 only reports shares. Table n values and `registry-per-claim.md` can then disagree inside the proposal.
4. Executable scope-check fix (C-001). Save `git ls-files --others --exclude-standard` in Task 1, subtract it in Task 14. I confirmed HEAD and `origin/integration` are both `44e87731900b`, and the worktree already holds untracked `.dev/brainstorms/...`, `.dev/issues/721/` and `.dev/reflect/...`, which a plain union would reject.
5. Executable approval fix (C-003). V1's "post-stop handoff" cannot run: plan:19 says "`/sc:implement` cannot wait for an approval". V2 gives `proposal.md` a version (R:615 "the approval names the snapshot and the proposal version") and tells Clay where to reply (spec:203).
6. Test location graded by the rule (X-002). The tests exist in substance (plan:21), so Missing does not apply, and V2 verified that pytest collects them.
7. Eight grounded Mediums V1 lacks, for example C-010 (plan:56 and plan:67 write into `<snapshot>/`, which only plan:91 computes) and C-013 (the repository's own `src/superclaude/cli/issue_watch/github.py:155-156` "gh defaults to POST once parameters are added", against plan:71's grep).
8. Fuller coverage walk (C-019): matched deferred rows and INF-032.

## Weaknesses of variant 1

1. Misses C-005 and C-006, both quotable breaches that stop per-task review.
2. Grades X-001 Medium although R:542's single normalizer and failing test are absent and spec:65's field is never filled; "import-order failure not established" answers a narrower claim than V2 makes.
3. V1-5 calls the test location Blocking (Missing), but the tests are present (plan:21). Nothing named rests on the folder: spec step 7 "the P0 tests move with the code" works from either place.
4. V1-9's fix cannot run (plan:19), overlooks plan:19 "with the approval recorded" (its own calibrator says so) and omits the proposal version.
5. The card was cut at about 4000 characters per reply (card line 8); its matrix walk stops before the matched deferred rows.

## Per-point positions

| Point | Right card | Final grade | Confidence | Evidence (path:line) |
|---|---|---|---|---|
| S-001 | both (descriptive) | not a defect | 90 | V1 has 9 rows, V2 15 |
| S-002 | V1 | Note (form, against V2) | 80 | V2 has no overall PASS/FAIL line |
| C-001 | both on Blocking; V1 on sub-label; V2 on fix detail | Blocking (Decision) | 90 | plan:189 "`git diff --name-only` against `origin/integration`"; HEAD = `origin/integration` |
| C-002 | both | Blocking (Missing) | 90 | plan:94 dataset files only; spec:202 "Rebuild twice, byte-identical (FR-9)"; R:540 "dataset and table files" |
| C-003 | V2 (framing, fix) | Blocking (Missing) | 65 | R:615; spec:203 "recorded in the pull request and the story file"; plan:190 |
| C-004 | V1 | Blocking (Missing) | 75 | R:159; plan:67 (no commits); plan:125; plan:115 |
| C-005 | V2 | Blocking (Decision) | 70 | plan:38; plan:91; qa.md:121 |
| C-006 | V2 | Blocking (Decision) | 85 | plan:25; plan:163; plan:177; R:631 |
| C-007 | both | Medium | 85 | plan:104 "`cwd` ends in `issue-<N>`"; plan:109 "per repository" |
| C-008 | both | Medium | 70 | plan:56 `--match comments`; plan:60 zero-claim repositories excluded |
| C-009 | both | Medium | 75 | plan:123 "Depends on: Task 3"; SKILL.md:92 ignores depends-on, so no run effect |
| C-010 | V2 | Medium | 80 | plan:56; plan:67; plan:91 |
| C-011 | V2 | Medium | 70 | plan:91 "source file hashes"; plan:104 live `~/.claude/projects` scan; R:173 |
| C-012 | V2 | Medium | 70 | plan:33 clock end fixed; spec:87 "(O-1, O-2, O-3, O-6)"; R:630 |
| C-013 | V2 | Medium | 70 | plan:71; `github.py:155-156` |
| C-014 | V2 on the unused fetch only | Medium | 55 | plan:67; plan:80; R:159 "hours text ... belongs to its last edit" |
| C-015 | V2 | Medium | 60 | `.pre-commit-config.yaml:17-25`, `:30-31` `--maxkb=1000`; plan:70 |
| C-016 | V2 | Medium | 65 | R:537 "dataset header holds the gap rule"; plan:91 hash only; plan:119 per-record thresholds |
| C-017 | V2 on the defect, under-graded | Blocking (Decision) | 60 | plan:22; plan:56 `gh repo list IronbellyOrg`; plan:67 `gh api graphql`; qa.md:52; qa.md:311 |
| C-018 | V1 | Medium | 55 | `~/.claude/skills/sc-reflect-protocol/SKILL.md:582` writes tracked `docs/memory/reflect/...`; plan:189 |
| C-019 | V2 | not a defect (V2 more complete) | 80 | V2 card lines 32-47 |
| X-001 | V2 | Blocking (Decision) | 70 | plan:115; plan:137; plan:148; plan:154; spec:65; R:542 |
| X-002 | V2 | Medium | 65 | spec:201; plan:20; plan:21 |
| X-003 | V1 | not a defect (unverified operating risk) | 60 | R:169; R:541; plan:67 |
| A-001 | shared | QUALIFY | 75 | spec:6; spec:14; plan:160; plan:184 |
| A-002 | shared | QUALIFY | 70 | plan:19; spec:201-203 |
| A-003 | shared | ACCEPT | 85 | SKILL.md:84, :92; ledger.md:129; qa.md:9, :121 |

## Shared assumptions

- **A-001: QUALIFY.** `merged-requirements.md` binds where the spec cites it, not as a separate source. The spec names it as its input (spec:6), says it "turns the merged requirements (71 requirements FR-1..FR-71 ...)" into the design (spec:14), and cites FR ids in the very build steps the plan adopts (spec:201 "FR-3..FR-12", spec:202 "FR-9"); the plan reads it directly in Tasks 12 and 14 (plan:160, plan:184). An FR the spec never cites is context only. The file is untracked, so the proposal must stand alone.
- **A-002: QUALIFY.** plan:19 takes on "build steps 1 to 3 of ./source.md", so those rows bind in substance. A location detail the plan departs from under its own scope rule (plan:20) is Medium, not Missing. The step-3 recording binds only as far as P0 can prepare it, because the decision comes after the run stops.
- **A-003: ACCEPT.** Tasks run in document order (SKILL.md:84 "Mix in document order → `T1..TN`"; ledger.md:129 "for each id in T1..TN (source order)"), dependency lines are ignored (SKILL.md:92 "Ignore MDTM fields (`depends-on` ...)"), and each task is reviewed against its own diff (qa.md:9, qa.md:27). This makes C-005 real and leaves C-009 with no run-time effect.

## Concessions

1. C-004: V1-8 is real and Blocking (Missing). V2 did not raise it.
2. C-001: Decision fits the rule better than Missing, because the check exists. V1's fix already covers pre-existing untracked inputs in short form, so U-004 overstates how unique V2's point is; only the level of detail differs.
3. S-002: V2 gives no overall PASS/FAIL. With six Blocking rows its verdict is FAIL; leaving it out is a form defect.
4. X-003: no requirement asks for resume (R:169, R:541). V2's Medium is at most an unverified operating risk.
5. C-014: R:159 says the hours text of a re-claimed comment "belongs to its last edit", so V2-11's claim that the latest estimate is the wrong one is contradicted. Only the unused `userContentEdits` fetch remains.
6. C-017: V2 under-graded its own finding. By the per-task review rule V2 used for V2-3, `gh repo list IronbellyOrg` (plan:56) and `gh api graphql` (plan:67) breach plan:22 as quoted (qa.md:52), and the final review returns `issues` when "a plan `## Constraints` item is violated" (qa.md:311). It should be Blocking (Decision). Confidence is moderate for both C-005 and C-017, because the retry adviser may dispute an acceptance line.
7. C-018: V1 caught a real interaction. The reflect protocol writes a tracked `docs/memory/reflect/deviation-patterns-{slug}.md` (sc-reflect-protocol SKILL.md:582), and 18 such files exist in this worktree. A change to one of them would make plan:189 fail falsely.
