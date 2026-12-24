# Task 4: the two reference files compared with SKILL.md

Compared on 2026-12-24. Paths are under `src/superclaude/skills/sc-adversarial-protocol/`.
Line numbers of `SKILL.md` are those after this task's edits. Where the two differ, `SKILL.md` wins.

Test used for each reference statement: does it say something `SKILL.md` denies, accept a result
`SKILL.md` rejects, or reject a result `SKILL.md` accepts? If yes, it is a contradiction. Where the
reference is only silent, it is listed as left out.

## Part 1. Statements in a reference that contradict SKILL.md

Direct conflicts:
1. `refs/debate-protocol.md:163-164` has two outcomes, and `CONVERGED` needs only agreement at the threshold. `SKILL.md:1418` and `SKILL.md:1497` also need every topic level covered and no unaddressed HIGH invariant. `SKILL.md:1499-1500` add two blocked outcomes.
2. `refs/debate-protocol.md:150-152` fixes the rounds at 1, 2 and up to 3. `SKILL.md:1419-1425` adds a forced round when a topic level has no coverage, including at `quick`. `SKILL.md:1104` does so after Round 2. (`SKILL.md:333` also says 1/2/3.)
3. `refs/debate-protocol.md:150` says `quick` has no convergence check. `SKILL.md:1482-1485` still applies the agreement and topic-level gates at `quick`, and `SKILL.md:1411` checks topic levels after each round.
4. `refs/debate-protocol.md:152` says `deep` stops after any round that meets the threshold. `SKILL.md:188` and `SKILL.md:1085` always run Round 2 at `deep`. `SKILL.md:1445` stops on a majority only after 2 consecutive rounds with all levels covered. (`SKILL.md:1367` does skip Round 3 on the threshold alone.)
5. `refs/debate-protocol.md:67` defines opposing claims as within one variant, and `refs/debate-protocol.md:75` categorizes cross-variant contradictions separately. `SKILL.md:772` puts both in one category, and `SKILL.md:790-791` gives them one ID sequence and one table. `SKILL.md:792` requires text from both variants.
6. `refs/debate-protocol.md:302-309` tells the executor to halt a planned change that drops an anchor, then re-plan it or return it to Step 4. `SKILL.md:1953` applies each planned change in order, and `SKILL.md:482` says the executor makes no strategic decisions and does not override the plan.
7. `refs/agent-specs.md:124-125` lets a weakness rest on "absence of evidence" and allows speculative claims if labeled. `SKILL.md:983` wants cited evidence for every claim, and `SKILL.md:1066` wants citations from the other variants.
8. `refs/agent-specs.md:40` gives the `frontend` persona a performance focus. `SKILL.md:1020` gives only user experience and accessibility. `refs/agent-specs.md:44` also defines `scribe`, which the list at `SKILL.md:1015-1023` lacks.
9. `refs/agent-specs.md:46` says an agent with no persona uses the model's default behavior. `SKILL.md:2191` tells it to act as "a general-purpose analyst" when generating a variant.
10. `refs/agent-specs.md:58` and `refs/agent-specs.md:134` put the instruction in the system prompt. `SKILL.md:972-977` and `SKILL.md:1028` put it in the Task prompt.

The reference rejects what SKILL.md accepts:
11. `refs/debate-protocol.md:293-301` and `refs/debate-protocol.md:347` call section-level source tags insufficient for content with requirements. `SKILL.md:321` and `SKILL.md:1989` ask for a tag per section or significant block. `SKILL.md:81` sends readers to the reference for this rule and also says SKILL.md wins. Follow-up: decide which holds.
12. `refs/debate-protocol.md:350-359` requires source ID, target ID, change number and disposition in each requirement tag, and `refs/debate-protocol.md:353` extends the base tag. `SKILL.md:1984-1986` and `SKILL.md:1990-1993` define shorter tags, with "Base (original, modified)" plus a reason for changed base text. Conversely, the incorporated-section example at `refs/debate-protocol.md:342` has no change number, which `SKILL.md:1986` and `SKILL.md:1993` include.
13. `refs/debate-protocol.md:224-236` requires each plan entry to list anchors and thresholds, and returns a plan without them to Step 4. The plan fields at `SKILL.md:284-289` and `SKILL.md:1851-1857` have neither, and `SKILL.md:1874` continues immediately.
14. `refs/debate-protocol.md:259-265` requires every omitted anchor of every non-base variant to be listed. `SKILL.md:299` and `SKILL.md:1866-1871` list only rejected differences.
15. `refs/debate-protocol.md:312-319` calls an unlogged dropped anchor a merge-execution failure, and `refs/debate-protocol.md:324-334` adds two checks that can fail the merge. `SKILL.md:322` and `SKILL.md:2001-2025` have three checks and neither of these, so `SKILL.md:2091` could report `success`.

The reference gives a shorter list or wider rule than SKILL.md requires:
16. `refs/debate-protocol.md:92` organizes `diff-analysis.md` into four categories. `SKILL.md:121` and `SKILL.md:941` require five, with Shared Assumptions.
17. `refs/debate-protocol.md:122-126` lists four advocate outputs. `SKILL.md:1062-1067` also requires concessions. (`refs/agent-specs.md:180` has them.)
18. `refs/debate-protocol.md:83` counts anything present in exactly one variant as unique. `SKILL.md:806-810` works at section level and excludes boilerplate, style and restated requirements.

Wording conflicts:
19. `refs/agent-specs.md:213-214` words both count errors with "variants". `SKILL.md:593-594` says "agents" and `SKILL.md:568-569` says "files", each with the count given. `SKILL.md:1045-1046` matches the reference.
20. `refs/agent-specs.md:72` puts quotes around the persona name in the warning. `SKILL.md:591` does not. `refs/agent-specs.md:68` says the persona "must" match; `SKILL.md:586` says "should". Both only warn.
21. `refs/debate-protocol.md:377` logs "substantially identical" and selects either variant. `SKILL.md:409` and `SKILL.md:2144` log "variants substantially identical", and `SKILL.md:2146` selects the first in input order. (`SKILL.md:408` and `SKILL.md:950` also say either.)
22. `refs/agent-specs.md:165` heads a statement `## Advocate: [Variant Name] ([agent-spec])`. `SKILL.md:1561` uses `### Variant N Advocate (<agent-spec>)` in the transcript.

## Part 2. The reference matches one SKILL.md text but not another
- `refs/debate-protocol.md:151` and `refs/debate-protocol.md:159` apply the threshold at `standard`, as `SKILL.md:1100` does. `SKILL.md:334` calls it the threshold "for deep mode".
- `refs/debate-protocol.md:169` scores each diff point, as `SKILL.md:1589` does. `SKILL.md:1510` names only S, C and X points, not A points.
- `refs/debate-protocol.md:270` requires user approval in interactive mode, as `SKILL.md:304` does. `SKILL.md:365` and `SKILL.md:1931` give "Auto-approve and execute" as that checkpoint's default.
- `refs/agent-specs.md:191` allows `--agents` in compare mode, as `SKILL.md:1035` does. The error text at `SKILL.md:558` says `--compare` cannot be used with it.

## Part 3. Left out of a reference (not contradictions)
- Round 2.5 and `invariant-probe.md` (`SKILL.md:1109-1358`), and shared-assumption extraction (`SKILL.md:828-880`).
- Rule 6 of the advocate prompt (`SKILL.md:985`) and the shared-assumption replies (`SKILL.md:987-998`), missing from `refs/agent-specs.md:141-146`.
- Which points count in the convergence total (`SKILL.md:1391`), missing from `refs/debate-protocol.md:160`.
- The unresolved result for a split point (`SKILL.md:1519`), missing from `refs/debate-protocol.md:171`.
- New evidence as a Round 2 output (`SKILL.md:1097`), missing from `refs/debate-protocol.md:133-136`.
- `base-selection.md` as a Step 4 input (`SKILL.md:1846`), missing from `refs/debate-protocol.md:211-213`.
- The document header tags (`SKILL.md:1977-1981`), missing from `refs/debate-protocol.md:337-354`.
- The flag for user review on non-convergence (`SKILL.md:414`), missing from `refs/debate-protocol.md:378`.
- In the other direction, SKILL.md has no concrete-over-generic planning rule (`refs/debate-protocol.md:238-248`). `SKILL.md:81` points to it and nothing in SKILL.md denies it.

## Part 4. Coverage: every line range checked

| Reference lines | SKILL.md lines | Result |
|---|---|---|
| `refs/debate-protocol.md:8-61` | 81-97, 661-747 | agrees |
| `refs/debate-protocol.md:63-96` | 86, 99-121, 749-826, 882-945 | items 5, 16, 18 |
| `refs/debate-protocol.md:100-144` | 124-194, 1049-1107, 1360-1382 | item 17 |
| `refs/debate-protocol.md:146-181` | 127, 196-206, 1384-1538 | items 1-4, Part 2 |
| `refs/debate-protocol.md:185-199` | 209-272, 1595-1832 | agrees |
| `refs/debate-protocol.md:203-274` | 274-308, 1838-1878 | items 13, 14, Part 2 |
| `refs/debate-protocol.md:278-368` | 310-327, 1938-2056 | items 6, 11, 12, 15 |
| `refs/debate-protocol.md:372-380` | 392-423, 947-950, 2128-2173 | item 21 |
| `refs/agent-specs.md:7-90` | 70-76, 580-595, 960-969, 1015-1023, 2189-2193 | items 8, 9, 10, 20 |
| `refs/agent-specs.md:94-182` | 484-488, 971-1032, 1061-1067, 1561 | items 7, 10, 22 |
| `refs/agent-specs.md:186-215` | 561-594, 1034-1046 | item 19, Part 2 |
| `refs/agent-specs.md:219-233` | 1054-1090, 1368, 2132-2139 | agrees |
