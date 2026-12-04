# Diff Analysis: reviewer-card comparison (pre-execution review of the issue 916 docs follow-up plan)

## Metadata
- Generated: 2026-12-01T10:20:00Z
- Variants compared: 3 (V1 = reviewer 1, analyzer, sonnet; V2 = reviewer 2, qa, haiku; V3 = reviewer 3, refactorer, opus)
- Total differences found: 17
- Categories: structural (2), content (7), contradictions (3), unique (4), shared assumptions (3)

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Finding grading vocabulary | "Blocking (Decision)/Medium/Note" by consequence; no deviation-class labels | Same grades, but every finding also labelled "Drift" and a table gives MEDIUM severities that contradict the Blocking headings | Grades by consequence plus a "Checked and found sound" section | Low |
| S-002 | Number of findings and scope notes | 5 findings + 1 note, with a "what I checked and found sound" section | 4 findings, short notes | 8 findings + 1 note, longest | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Task 4 writes `claude-gw-tier1b` into the developer guide though the plan Constraints and `source.md:20` forbid a picker id there | F2 Blocking: drop the example, add a no-`claude-gw-` check; also notes the guide paragraph already holds `claude-gw-tier3` | F1 Blocking: describe the case without a literal id | F1 Blocking: same, plus the existing `claude-gw-tier3` example is false (the workers pin tier2b/tier2/tier1b) and must be removed | High |
| C-002 | Task 1 acceptance count ("12 lines with `claude-gw-tier1b` plus the three worker and three judge pins") | F1 Blocking: live count is 14 tier1b (12 + `issue-worker-t1` + `issue-judge-t1`), 2 tier2, 2 tier2b, 2 opus, 32 inherit | F2 Blocking: the grouped command cannot show the 12 separately | F2 Blocking: same live counts; exact expected output needed | Medium |
| C-003 | The spec's "Commit locally" requirement has no plan task; the coverage matrix excludes it | F4 Medium: add a commit step or mark the row unmapped | F3 Blocking (Missing): plan needs a commit step | F7 Medium: add a closing step or run the executor with a commit flag (cites `--commit-tasks`) | Medium |
| C-004 | What the policy test enforces for ordinary agents (Task 1 "state only what it enforces"; Task 4 wording) | F3 Medium: test also allows any gateway model's picker id; plan wording too narrow | (not raised) | F3 Blocking (Missing): Task 1 drops the spec's "state only what it enforces"; F6 Medium: same narrowness for Task 4 | Medium |
| C-005 | Tests Task 1 / 3 / 4 run (search patterns) | (not raised; says no test pins the paragraph text) | (not raised) | F4 Blocking: `tests/skills/test_issue_protocol.py` reads `tiers.md` via a glob and is missed; F5 Blocking: `grep -rln` also returns `.json` and `.pyc` paths that pytest cannot take | Medium |
| C-006 | Coverage-matrix gaps | (not raised) | F4 Note: four requirement spans not in the matrix | F8 Note: `source.md:19` (grep for plugin mirrors), `:12` (read each line), `:20` missing | Low |
| C-007 | Task 5 note: per-call model claim | F5 Medium: the note states as fact what the inventory marks UNVERIFIED; the `/sc:workflow` path is unaffected | (not raised) | (not raised) | Medium |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | V3 Position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Severity of the missing commit step | Medium | Blocking (Missing) | Medium | Medium |
| X-002 | Severity of the "state only what it enforces" gap | Medium (F3) | not raised | Blocking (F3) and Medium (F6) | Medium |
| X-003 | Basis for the commit finding: V3 says the executor commits only with `--commit-tasks` or `commits.md` (citing `sc-implement-protocol/SKILL.md:18`); a grep of the installed `sc-implement-protocol` finds neither string | no claim | no claim | claims it | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V3 | `test_issue_protocol.py` reads every ref by glob and runs a source-path check over the skill folder (F4) | High |
| U-002 | V3 | The Task 1/3/4 test searches return non-test files (`.json`, `.pyc`) that would break pytest (F5) | Medium |
| U-003 | V1 | Task 5's note claims a per-call model beats the agent line while the inventory says the literal Agent-call argument is UNVERIFIED; the `/sc:workflow` re-review path starts `reflect-reviewer` with no model (F5) | Medium |
| U-004 | V3 | Task 4 widens "make the sentence true" to "rewrite the first two sentences" (F9) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The live counts the reviewers checked (14 tier1b, 32 inherit) stay true after this branch is rebased onto origin/integration once pull request 1020 merges | All three agree the counts are 14/2/2/2/32 | A Task 1 expected output pinned to these numbers can go stale on the rebase | UNSTATED (promoted) |
| A-002 | The fixes are plan edits only; no change to `source.md` (the spec) is needed | All three propose changes to the plan, none to the spec | If a fix needs a spec change (for example the commit wording), the spec is a pinned input and `/sc:implement` rejects a changed one | UNSTATED (promoted) |
| A-003 | The policy test scans only `src/superclaude/{agents,commands,skills,cli,hooks,core}`, not `docs/` | V1, V2, V3 cite `tests/skills/test_model_alias_policy.py:110` and `:251-266` | The Constraints reason for banning a picker id in the developer guide is wrong, but the spec's explicit ban (`source.md:20`) still stands | STATED |

## Summary
- Total structural differences: 2
- Total content differences: 7
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001
