# Diff Analysis: reviewer-card comparison (reflect pre run of issue 1270)

## Metadata

- Generated: 2026-12-12T16:10:00Z
- Variants compared: 2 (variant 1 = reviewer 1 card, analyzer persona; variant 2 = reviewer 2 card, qa persona)
- Total differences found: 18 debate points (S 2, C 13, X 0, A 3) plus 11 unique contributions
- Categories: structural (2), content (13), contradictions (0), unique (11), shared assumptions (3)
- Focus areas: correctness, coverage, deviation-classification
- Variant files: variant-1-original.md (7 findings), variant-2-original.md (13 findings)
- Subject of both cards: the 18-task plan in `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md` against `source.md` and `.dev/designs/20261210-post-release-update/design.md`

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding granularity | Bundles facts: F4 holds two SKILL.md slips, F7 holds the mirror point plus two confirmations of Tier 1 notes | One fact per finding (13 findings) | Low |
| S-002 | Evidence listing | 15 numbered checks, each with line numbers and counts | 8 bullet checks, fewer line numbers, more "Confirmed" statements | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Constraint "do not edit .claude/" against Task 18 (plan lines 24 and 256) | F3 MAJOR not blocking; says name Task 18 as the exception | F1 MAJOR not blocking; same fix | Low |
| C-002 | Incomplete `Depends on` lines of Tasks 12 and 13 (plan lines 174 and 187) | F1 and F2, two MINOR findings; adds that Task 13 also needs Task 12's tests | F8, one MINOR finding; "harmless if run in numeric order" | Low |
| C-003 | Pinned Output and Exit lines are Wave 1 (SKILL.md 103 and 105), not Wave 0; "Required bullet ends with" slip (plan lines 22 and 49) | F4 MINOR | F7 MINOR | Low |
| C-004 | Task 4 frontmatter fragment starts at "install/deploy scripts" but E7's before-string starts at "technical docs, " (plan line 76) | F5 MINOR | F4 MINOR | Low |
| C-005 | Task 18 final `rg` check has no pass condition among its acceptance criteria (plan lines 256 to 261) | No finding | F2 MAJOR not blocking: the design's only guard for E20 to E23 | Medium |
| C-006 | Task 14 criteria cannot detect a skipped E20 edit (plan lines 206 to 211) | No finding; check 8 says the row edit and the fixture edit cannot break each other's checks | F3 MAJOR not blocking | Medium |
| C-007 | Task 18 `git diff --name-only origin/integration` criterion (plan line 261) | Check 14: runnable now because the branch ref equals origin/integration (5d639ea68) | F10 MINOR: works only while HEAD sits at that ref's tip; suggests a merge-base form; notes `make lint` is not in the design | Medium |
| C-008 | Mirror cleanup step of Task 18 (plan line 256) | F7 MINOR: `.claude/` holds only settings.json here, so nothing to remove; no "if present" wording | F1 treats the step as deleting stale files that exist | Low |
| C-009 | How Task 13 proves its sweep can fail (plan lines 191 to 196) | F6 MINOR: a pattern with a bad escape never matches; test each pattern against a planted hit | F12 MINOR: the "git show HEAD: copies" and "scratch copy" methods do not work for tests that read fixed paths | Low |
| C-010 | Task 5 details (plan lines 90 to 95) | No finding | F5 MINOR (stray comma when deleting the example text) and F11 MINOR (list omits the `-test-guide` pattern) | Low |
| C-011 | Task 9 criterion "no sysop example line" (plan lines 141 to 144) | No finding | F9 MINOR: ambiguous because golden-rule line 17 keeps "no sysop surface" | Low |
| C-012 | Task 17 first changelog bullet wording against E24 (plan line 242) | No finding | F6 MINOR | Low |
| C-013 | Design sections 9, 12 and 6 are named by the source but cited by no task; INF-001 "covered" overstated (source.md:1) | F7 notes T1-F5 (section 9 partly echoed) as harmless | F13 MINOR missing-requirement | Low |

## Contradictions

No contradictions found (a valid outcome). The two cards never assert opposite facts about the same subject. The pair in C-007 differs in conclusion (no fix needed now versus fragile later), not in fact; the debate resolves it as a scoped judgement.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 2 | F2: Task 18's last `rg` check has no pass rule (C-005) | High |
| U-002 | 2 | F3: Task 14 cannot detect a skipped E20 edit (C-006) | High |
| U-003 | 2 | F5: stray comma when deleting the `"D":{...},"E":{...}` text | Low |
| U-004 | 2 | F6: changelog bullet is not the design's string | Low |
| U-005 | 2 | F9: ambiguous Task 9 check | Medium |
| U-006 | 2 | F10: `git diff --name-only origin/integration` fragility and extra `make lint` | Medium |
| U-007 | 2 | F11: Task 5 pattern list omits one of ten tier-one patterns | Low |
| U-008 | 2 | F13: sections 9, 12 and 6 are cited by no task | Low |
| U-009 | 1 | F7: `.claude/` holds only settings.json here, so the mirror step has nothing to remove | Medium |
| U-010 | 1 | Checks 1 to 5: strings that must disappear exist only where the plan expects; D and E leftovers all fall inside E8 rows; pinned lines and the write-verb regex shape checked | Medium |
| U-011 | 1 | Check 11: transitive reading of the dependency lines (Task 13 reaches Tasks 1 to 5 and 11 only) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|-------|------------|------------------|----------------|--------|--------|
| A-001 | The executor walks the tasks in numeric order, so an incomplete `Depends on` line is harmless | Both cards grade the dependency findings MINOR or "harmless if run in numeric order" (C-002) | UNSTATED (neither card checks how `/sc:implement` orders tasks) | Medium | Promoted |
| A-002 | The design's replacement strings are right, so the plan only has to copy them faithfully | Both cards audit the plan against the design and never test a design row against the real file text beyond the anchors | STATED (the source names the design as source of truth) | Low | Documented |
| A-003 | Two agreeing cards count as two independent checks | Both cards list the same top findings (C-001 to C-004) | CONTRADICTED: both reviewers report `claude-gw-tier1b` and the agent files pin one model, so the cards share one model class (manifest `model_observed`) | High | Promoted |

## Summary

- Total structural differences: 2
- Total content differences: 13
- Total contradictions: 0
- Total unique contributions: 11
- Total shared assumptions surfaced: 3 (UNSTATED: 1, STATED: 1, CONTRADICTED: 1)
- Highest-severity items: A-003 (High), C-005, C-006, C-007 (Medium)
