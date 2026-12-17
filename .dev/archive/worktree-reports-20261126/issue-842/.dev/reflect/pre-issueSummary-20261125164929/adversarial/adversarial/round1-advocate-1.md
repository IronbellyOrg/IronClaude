# Round 1 Advocate Statement: Variant 1 (analyzer card, PASS)

Evidence read: variant-1-original.md, variant-2-original.md, diff-analysis.md, the plan (TASK-WF-issueSummary-20261125-164817.md, cited as plan:N) and source.md (cited as source:N). I did not read the coverage matrix or reviewer-briefs/reviewer-2.md that QA-2 cites; claims that depend on them are marked UNVERIFIED.

## Position summary

Variant 1 is a clean, accurate card: every one of its four findings checks out against the plan and source, and its PASS states what was checked. Its one real weakness is that it overstates scope enforcement (it never tested whether the acceptance checks at plan:33 and plan:44 are tight enough), which is the gap Variant 2 found. I defend V1 on accuracy, calibration and form, and concede V2 on C-005.

## Steelman of Variant 2

V2's strongest argument is QA-1, and it is a real observation. The source says "Create only `.dev/ll-obs/C.txt`" (source:11), and the plan restates it as a constraint (plan:19). But the two places an executor or QA would mechanically check scope are narrower than the requirement:
- Task 1's check (plan:33) says `git status --short` shows C.txt as the only change under `.dev/ll-obs/` and no change to "any source, test or hook file". A changed doc or config file passes.
- Task 2's check (plan:44) says the commit contains C.txt and no path under `.claude/` or `.dev/issues/`. It does not say the commit contains nothing else. A stray `docs/` or `pyproject.toml` edit passes.

V2's proposed fix is also well formed: it allows the mandatory `.dev/tasks` bookkeeping (variant-2:10), so it does not fall into the trap of contradicting plan:22. V2 is also precise about what it checked: "all five acceptance bullets" (variant-2:17) matches the plan, which has two bullets in Task 1 (plan:32-33) and three in Task 2 (plan:44-46). V2 is shorter and found the one defect V1 missed.

## Strengths claimed (Variant 1)

1. All four findings are accurate and correctly cited. F-1: plan:32 requires "plus one trailing newline" while source:11 says only "single line". F-2: plan:41 stages `.dev/tasks` while source:11 says "Create only"; plan:22 states the staging as a constraint. F-3: plan:41 lists `git push` before the sentence "Before committing, check with `gh pr list`". F-4: plan:20 and plan:41 ban merging and plan:46 requires "it is open". I found no mis-citation.
2. Every finding is graded Note with a stated reason ("wording and form only", "the Constraints section explains it"). That matches the grading rule: none of them changes a decision, acceptance check or number that something rests on (variant-1:10-13).
3. It does not invent a defect to avoid a zero. The verdict names exactly what was checked: file and content (plan:15, plan:29), branch commit and push (plan:41, plan:45), one PR through `/sc:pr-submit --monitor 3` (plan:21, plan:41, plan:46), no merge or default-branch push (plan:20, plan:45), no enforcement-code change (plan:19, plan:33), coordinator-owned closing (plan:23) (variant-1:19). The review rules require a zero-blocking result to state what it checked; V1 does this item by item.
4. The plan names exactly what to stage: "stage `.dev/ll-obs/C.txt` and `.dev/tasks`" (plan:41) and "Stage `.dev/tasks` and the changed file" (plan:22). The commit is therefore bounded by the instruction itself, and plan:44 is a backstop for the two known risky path families. V1's reading that scope is covered by plan:19, plan:29 ("Touch no other file") and plan:41 is textually supported.
5. F-3 (push ordering) is a real executability point: plan:41 lists `git push` and then says "Before committing, check...", so a literal executor would push before the no-PR check. V2 did not raise it.

## Weaknesses identified in Variant 2

1. QA-1's severity rests on the claim that the one-file scope is "not enforced". But the scope is stated four times in the plan as an instruction: plan:19 ("Create only"), plan:29 ("Touch no other file"), plan:22 and plan:41 (the exact staging set). The defect is that the verification bullets are weaker than the requirement, not that the requirement is missing. That is a real defect, but "Missing" in the blocking rule means a required step is absent in substance; here it is present as an instruction and only under-checked.
2. QA-1 is not applied to its own premise cleanly. A check of the form "changed paths contain only C.txt plus `.dev/tasks`" would have to tolerate untracked `.dev/issues/` and `.dev/reflect/` content that plan:22 and plan:44 deliberately exclude from staging rather than from existence. The plan's chosen mechanism is "stage only two things", which V2 does not discuss.
3. QA-2 depends on a "coverage matrix" and a brief (reviewer-briefs/reviewer-2.md:7-14) that are not part of the plan or source evidence. UNVERIFIED by me. The source line it cites is source:17, which is a cheatsheet row ("Create the equivalent repo-relative path in the assigned implementation worktree, not in this review pass"). That sentence tells the accuracy-check worker where not to write; the plan's Task 1 already writes a repo-relative path (plan:29) in the executor's own checkout. V2 grades QA-2 Medium itself (variant-2:11), so nothing named rests on it.
4. V2's verdict paragraph is one sentence of scope (variant-2:17). It does not say whether it checked the constraints (plan:19-23), ordering or the PR-targeting rule, so a reader cannot tell what a FAIL review left clean.

## Concessions

1. V1 missed QA-1. Its verdict says the scope limits are covered at plan:19 and plan:33 (variant-1:19), but plan:33 only excludes source, test and hook changes. That sentence overstates plan:33 and V1 never asked whether the acceptance checks are tight enough.
2. If QA-1 is read as changing the acceptance checks at plan:33 and plan:44, it meets the "Decision" wording of the blocking rule (correcting the text changes a named acceptance check). I cannot show it does not. V2's FAIL is defensible on that reading, and V1's PASS depends on A-001.
3. The diff-analysis attributes to V1, under C-006, a note that "the card's coverage rows tag INF-004 to INF-006 with ids that do not line up with D-1 to D-3". I cannot find that in variant-1-original.md (lines 1-23 contain only F-1 to F-4, a verdict and a confidence). The C-006 V1 cell should be checked against the card before the point is scored. The X-001 quotation of V1 is a paraphrase of variant-1:19 ("No invented requirement, contradiction or unfollowable step found"), not a verbatim quote.
4. V1's self-confidence of 0.85 (variant-1:23) is not matched by any check on acceptance-criterion strength; the confidence was higher than its coverage of verification checks justified.
5. F-1, F-2 and F-4 are low value: all three were found and dismissed. They pad the card without changing anything.

## Per-point positions

- S-001 (verdict depth): V1 superior. It lists what was checked with plan line citations (variant-1:19); V2 gives one sentence (variant-2:17). The "six-point list" in the diff analysis is one sentence with six items, not a list.
- C-001 (trailing newline): V1 superior. It is a true but minor observation (plan:32 against source:11); V2's silence costs nothing.
- C-002 (staging `.dev/tasks`): V1 superior. It explains the apparent conflict with source:11 via plan:22; V2 handles it only implicitly in the QA-1 fix text.
- C-003 (push before check): V1 superior. Real executability point at plan:41 that V2 missed.
- C-004 ("not merged" bullet): V1 marginally superior; it confirms coverage (plan:46 "it is open", plan:20, plan:41) and V2 was right not to raise it.
- C-005 (one-file scope in checks): V2 superior. This is V1's genuine miss (plan:33, plan:44).
- C-006 (matrix completeness): V2 superior on the substance, with caution: source:17 is a real omission candidate, but its matrix and brief are unverified by me, and the V1 side of this row does not match the card text I read.
- X-001 (is the plan's checking adequate): split. V2 is right that the checks at plan:33 and plan:44 are incomplete. V1 is right that the requirement is stated and executable (plan:19, :29, :41), so the defect is a tightening of two bullets, not a missing step. V2's FAIL is better supported than V1's PASS on the strict reading of the blocking rule.
- A-001: see below.

## A-001 response

QUALIFY. A prose Constraints section binds the executor as an instruction: plan:19-23 use imperatives ("Create only", "Never merge", "Stage", "Never stage"), and both cards rely on them (V1 in F-2 and F-4, variant-1:11, :13; V2 by allowing `.dev/tasks` in its fix, variant-2:10). It does not bind the reviewer as a check. Only the acceptance bullets (plan:32-33, plan:44-46) are testable, so a constraint with no matching bullet is stated but unverified. That is exactly the C-005 gap: V1 treated the Constraints as enforcement, V2 treated them as requirements that need a bullet. The assumption holds for what the executor must do and fails for what a checker can prove, so it should be accepted for the first and rejected for the second.
