# Round 2 Rebuttal Brief (sequential: Variant 1, then Variant 2, then Variant 3)

A = /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial

## Inputs

- All Round 1 transcripts: A/transcripts/round1-advocate-1.md, round1-advocate-2.md, round1-advocate-3.md
- Every Round 2 rebuttal already written before yours (Variant 2 reads round2-advocate-1.md; Variant 3 reads round2-advocate-1.md and round2-advocate-2.md)
- A/debate-rules.md, A/diff-analysis.md, the variants, the calibrations and the ground-truth files (all as in Round 1)
- Orchestrator's mechanical Round 1 tally: A/scoring/convergence-round1.md (37/38 winner agreement; A-011 split; Advocate 3 dissents on the grades of C-002, C-003, X-002, X-003)

Same rules as Round 1 (A/transcripts/round1-brief.md, RULES 1-7): steelman before critique, cite full path:line you have read yourself, concede honestly, apply debate-rules.md grading and lead rules exactly, no new findings outside the three cards, label SPECULATIVE claims.

## Criticisms raised in Round 1 (extracted by the orchestrator; neutral list, not a ruling)

### Against Variant 1 (raised by Advocates 2 and 3)

1. C-006 (F3) and C-007 (F2) are Not-a-defect (round1-advocate-2.md:22, round1-advocate-3.md:16). Advocate 1 already conceded both (round1-advocate-1.md:73-79).
2. X-008: Adherence summary corrects a header count the persisted header lacks (round1-advocate-2.md:23). Conceded (round1-advocate-1.md:82).
3. C-004 omitted (round1-advocate-2.md:24). Conceded (round1-advocate-1.md:71).
4. C-002 understated (round1-advocate-3.md:17-20, :75-77): `src/superclaude/skills/ccsession-tag/ccsession-models.json:70-127` holds tier slot names only, the runtime picker depends on environment tier lists (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:340-346`), so any static source is a choice the plan's acceptance fixtures (plan :45) rest on; and a wide union admits non-gateway IDs. Claimed grade: Blocking-Decision.
5. C-003 "harmless" understated (round1-advocate-3.md:21, :78): plan :46 makes the reserve an acceptance check and plan :55 publishes it to #487/#489 who follow "one rule" (source.md:17); the plan's stated reason ("the reserved shipped location for eval slot-map data", plan :42) is unsupported by the spec story :41 names. Claimed grade: Blocking-Decision under debate-rules "the stated reason for such an item is false or unsupported".

### Against Variant 2 (raised by Advocates 1 and 3)

1. C-001 missed; C-005 implicitly passed as covered; silent on C-002, C-003, C-008 (round1-advocate-1.md:11-16, round1-advocate-3.md:31-35). Conceded (round1-advocate-2.md:68-70).
2. C-004's Blocking weight depends on A-011: source.md:24 is a list of items "Unverified by the accuracy check and left to the probe"; the story's Decided block (story :23) does not list the no-tier question; story :33 records forward-as-sent as decided (round1-advocate-3.md:35, :83; round1-advocate-1.md:16, :96). Advocate 2 holds Blocking-Missing at 65% (round1-advocate-2.md:71).
3. Consumer consequence of C-004 is shallow (calibration reviewer-2-calibration.md:15). Partly conceded (round1-advocate-2.md:71).

### Against Variant 3 (raised by Advocates 1 and 2)

1. C-003 (F1) basis overstated: SPEC :621 is about code, campaign slot data sits at SPEC :361-363 outside the scan (tests/skills/test_model_alias_policy.py:50, :107-111) (round1-advocate-1.md:51-54, round1-advocate-2.md:31). Advocate 3 conceded the basis but holds Blocking-Decision on the corrected "stated reason unsupported" basis (round1-advocate-3.md:87-90, :126).
2. C-002 (F4) Blocking without a named consumer: pilot scratch agents lie outside the scan (tests/skills/test_model_alias_policy.py:85-89), the reuse audit already gives the order (reuse-audit.yaml:37) (round1-advocate-1.md:55-59, round1-advocate-2.md:32). Advocate 3 conceded the pilot-run harm is indirect but holds Blocking-Decision on the acceptance fixtures (round1-advocate-3.md:93, :125).
3. C-001 (F2) criterion Missing is wrong; Decision fits (round1-advocate-1.md:60, round1-advocate-2.md:33). Conceded (round1-advocate-3.md:86).
4. C-005 (F3) D7 `sc-bare-review` extension unsupported (round1-advocate-1.md:61). Conceded (round1-advocate-3.md:91).
5. No Required correction section; C-004 omitted; shorthand citations (round1-advocate-2.md:34). Conceded (round1-advocate-3.md:92, :95-98).

## Points still contested after Round 1 (address each explicitly)

- P1. C-002 / X-002 grade: Medium (Advocates 1, 2) versus Blocking-Decision (Advocate 3). Question to settle: does any named decision, acceptance check or quoted number in the plan rest on the choice of maintained-ID source and order, so that correcting the text changes it? Or is it an unspecified-input defect that nothing named rests on?
- P2. C-003 / X-003 grade: Medium (Advocates 1, 2) versus Blocking-Decision (Advocate 3). Question to settle: is the plan's stated reason for the reserve ("the reserved shipped location for eval slot-map data", plan :42) false or unsupported such that the debate-rules Decision clause applies, and if so what named item rests on it (plan :46 acceptance check, plan :55 docs, #487/#489 via source.md:17)? Keep lead rules 2 and 3 in view: no replacement location, no framework build.
- P3. A-011: does source.md:24 carry requirement weight sufficient for C-004 Blocking-Missing given story :23 and :33? (Winner tokens split in Round 1.)
- P4. A-010: Advocate 1 proposed C-003 as an unrecorded Necessary deviation and C-008 as arguably an Authorized expansion (round1-advocate-1.md:95); Advocates 2 and 3 hold Drift (round1-advocate-2.md:79, round1-advocate-3.md:104).
- P5. C-011: the blocking set. Advocates 1 and 2: C-001, C-004, C-005. Advocate 3: those plus C-002 and C-003.

## Output: exactly one file, your assigned path

STUB FIRST (all headings with `<!-- TODO -->`), then fill section by section.

```markdown
# Round 2: Rebuttal from Advocate for Variant <N> (<persona>)

## Response to Criticisms
<one numbered entry per criticism listed against your variant above: CONCEDE or COUNTER, with full path:line evidence>

## Contested Points P1-P5
<one entry per P1..P5: your position after reading every Round 1 statement and earlier rebuttals; say explicitly if you changed position and why>

## Updated Assessment of Other Variants
<revised view after seeing their defenses>

## New Evidence
<evidence not presented in Round 1, with full path:line; or "none">

## Shared Assumption Responses
<same table as Round 1, A-009 to A-015, updated>

## Per-Point Positions
<same table and vocabulary as Round 1, all 38 points, updated>
```

Write only your assigned file. No product edits, no git, no mutating Bash, no network, no headless claude. Return only the path and a one-line status.
