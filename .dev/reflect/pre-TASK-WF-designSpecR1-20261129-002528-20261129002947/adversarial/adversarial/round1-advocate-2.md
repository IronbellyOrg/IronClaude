# Round 1: advocate for variant 2 (reviewer 2 card, qa, opus class)

Citation keys: P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`; V1 and V2 = `variant-1-original.md` and `variant-2-original.md` in this folder. Every P, S and R line below was read for this statement.

## Position summary

V2 found four real Blocking defects that V1 missed (C-003, C-004, C-005, C-006), and each holds against the plan text. V2 is wrong on three points. X-001 deserves Blocking (Decision), as V1 says. Its C-006 claim that "most" worktree folders have words after the number is false (18 of 53 do). Its card has no binary verdict line. Net: the plan FAILs with six Blocking findings: C-002, C-003, C-004, C-005, C-006 and X-001.

## Steelman of variant 1

V1 is lean, and every row is grounded: its calibrator found no unverified citation (V1:48). Its X-001 grade is correct and better than V2's. P:155 lists every unmatched path as `unmapped:<top folder>`, so the P:159 line "a planted unmapped path makes it fail" cannot be met. That line is the negative test of the M-09 repair (S:260, Blocking in section 12.1), and correcting it changes an acceptance check. V1 gives reasons for rejecting G2 (a slug at P:6, and the check runs before the archive move) and G3 (no size rule). V2 confirmed G2 with no reason. V1 states the binary FAIL verdict the review rule requires. Its C-001 framing as a false-failure risk only is accurate. At its strongest, V1 kept to the grading rule and did not turn Mediums into Blockings.

## Strengths of variant 2

- **C-003 (rebuild input).** P:48: `finalize` "renames the `pending` folder to the snapshot identifier". P:71: raw pages go "under `raw/` of the pending folder". `survey.json` also sits in pending (P:60), and Task 8 calls `finalize` (P:120). P:155 then "rebuilds the dataset" but names no input, and the builder reads "the acquisition output" (P:95), which is no longer in pending. Followed literally, the rebuild either fails or acquires the data again. Acquiring again changes the population behind every figure of Tasks 12 to 14 (P:168 "the snapshot built in Task 11").
- **C-004 (policy hash).** S:268 lists "A manifest hash is no proof of order (INV-005)" as a finding the plan must not repeat. The first review's INV-005 says "no task saves the Task 1 hash" (`.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/invariant-probe-raw.md:37`). P:37 still saves only the commit and the two file lists, and P:99 checks only the hash at build time, so the finding is repeated word for word. V1 graded C-002 Blocking (Missing) on that same S:268 sentence. By V1's own standard, C-004 blocks too.
- **C-005 (forced illustration).** P:26 names "acceptance margin, confusion cap, minimum evaluable coverage" as owner values. P:40 requires each one to hold "an `illustration` value" and says "no owner value is null". R:637 gives O-9 the recommendation "none", and R:625 says "No value is proposed where the sources proposed none". P:181 itself says these fields have "no illustration chosen". So the Task 1 check forces the executor to invent a number and contradicts Task 13.
- **C-006 (worktree folders).** P:109 attributes a session when "a path component of `cwd` is `issue-<N>`". It takes the repository from "the component before `issue-<N>`" and uses the transcript project folder only "when `cwd` is absent". Transcript folders exist for 18 worktrees whose names add words after the number: 11 for issue 655 (for example `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-655-pr-b-b1/`), plus `issue-834-clean`, which exists on disk. The branch rule still links these sessions to the issue, but no repository comes out, so the sessions are dropped. The largest multi-worktree issues lose active hours, and the P:112 tests (which have no such folder) still pass.
- **The Mediums are real and correctly non-blocking.** C-007 to C-012 are real defects. On C-010, V2 is more accurate than V1's Note: P:196 forbids taking numbers from any file except three, while P:192 requires source-coverage figures that none of those three files holds.

## Weaknesses of variant 1

- It misses C-003 to C-006 and calls INF-065 "delivered" (V1:26), even though the rebuild has no input.
- It uses S:268 inconsistently: it cites the sentence for INV-008 but not for INV-005, which sits in the same sentence.
- "The other eight section 12.1 repairs are present" (V1:30) overstates. The M-03 hash list leaves out the registry hash that feeds the snapshot identifier (P:95, P:192; S:254), so that repair is only partial.
- Its G4 Note misses the conflict between P:192 and P:196.
- Its risk-surface score is 0.75 (V1:47), the lowest score on either card.

## Per-point positions

| Point | Right card | Final grade | Confidence | Evidence (path:line) |
|---|---|---|---|---|
| S-001 | V2 (broader, with errors) | not a defect | 70 | V2:12-25 |
| S-002 | V1 | Note (V2 card has no verdict) | 85 | V2:27-31 |
| C-001 | both | Medium | 80 | P:37; P:192 "`git diff --name-only <saved commit>`" |
| C-002 | both | Blocking (Missing) | 85 | S:268 "every module that calls `gh`"; P:65 has no grep test; P:75 has no repository check |
| C-003 | V2 | Blocking (Decision) | 65 | P:48 "renames the `pending` folder"; P:71; P:155 has no input |
| C-004 | V2 | Blocking (Missing) | 70 | S:268 "(INV-005)"; P:37; P:99 |
| C-005 | V2 | Blocking (Decision) | 70 | P:40 "no owner value is null"; P:181 "no illustration chosen"; R:625; R:637 |
| C-006 | V2 (defect real, "most" wrong) | Blocking (Decision) | 65 | P:109 "a path component of `cwd` is `issue-<N>`" |
| C-007 | V2 | Medium | 65 | P:71 "each claimed issue"; P:84 |
| C-008 | V2 | Medium | 65 | S:65 has no label field; P:155; P:158 "a record with the label `security`" |
| C-009 | V2 | Medium | 60 | P:71 "query text goes into the manifest"; P:76; P:95 |
| C-010 | V2 | Medium | 60 | P:192 "source coverage"; P:196; P:131 |
| C-011 | V2 | Medium | 60 | `.dev/iterations/iteration-3/stories/721.md:22` "and the board"; R:107; P:131 |
| C-012 | V2 | Medium | 60 | P:95; P:192; S:254 "content hashes of the files that the identifier names" |
| C-013 | V2 | Note | 55 | S:252 requires the throwaway file; P:198 |
| C-014 | V2 | Note | 55 | review artifact, not the plan |
| C-015 | both (V2 more precise on INF-065) | not a defect | 65 | S:281 "a fuller coverage walk of the matrix" not required |
| X-001 | V1 | Blocking (Decision) | 80 | P:155 "lists unmatched paths as `unmapped:`"; P:159 |
| X-002 | V1 | Note | 65 | P:6 slug; P:192 "this package" |
| X-003 | V1 | not a defect | 70 | P:155; no size rule in S |
| A-001 | both | QUALIFY | 75 | S:248; P:15 |
| A-002 | both | ACCEPT | 75 | P:46-190 Depends on |
| A-003 | V2 | QUALIFY | 70 | S:6; S:14; R:107 |

## Shared assumptions

- **A-001: QUALIFY.** Section 12 binds the plan. P:15 adopts it ("repairs the nine blocking findings ... and does not repeat the findings listed there"), and S:248 says "must". So a repeated section 12.2 finding is a required behaviour that is missing. That supports Blocking (Missing) for C-002 and C-004, but each still names its consequence. S:281 binds the other way: the items it lists must not be added.
- **A-002: ACCEPT.** The routing guide in `~/.claude/CLAUDE.md` (the level 3 row) says `/sc:implement` "implements each step and checks compliance with its criteria", then runs a final review and moves the folder. The Depends-on lines fix an order consistent with document order. Because each task is checked on its own, an acceptance line that no task can meet (X-001, C-009) and a missing input (C-003) both matter.
- **A-003: QUALIFY.** The merged requirements are a source: S:6 names them as input, S:14 builds on them, and the plan quotes them (P:168, P:192). The story file binds only where the requirements carry its text. R:107 lists "the project board" as unchecked, which supports C-011 as Medium, not Blocking.

## Concessions

1. X-001: V1 is right, and V2 row 7 should be Blocking (Decision). V2 is inconsistent here: it blocks C-005 for a defect in an acceptance line but not this one.
2. C-006: "Most folders" is false. 35 of the 53 transcript folders named with an issue number are plain `issue-<N>`. The defect still stands for about a third of them, concentrated in issues 655, 668, 834, 651 and 572. Whether those issues are in the claimed-and-closed population is UNVERIFIED, because no `gh` call was run.
3. S-002: V2 has no binary verdict line, a Note against its card.
4. X-002: V2 confirmed G2 without a reason, and V1's argument from the slug and the timing holds.
5. C-013: S:252 itself requires the throwaway file under `src/`. Only the robustness of its removal is a Note.
6. The calibrator's two drifts (V2:50) are real wording slips: row 3 paraphrases P:26, and row 5 leaves out the branch rule. Neither changes a finding.
7. C-003 reads as Medium if the executor works out that it should read `<id>/raw/`. I hold Blocking at 65 percent.
