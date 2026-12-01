---
round: 2.5
role: invariant probe (fault-finder, no variant)
written: 2026-12-01
---

# Invariant probe of the emerging consensus (issue 899)

Method: I read the cited refs and ran read-only checks. I ran `ID_REGEX` (`coverage-mapping.md:211`) and the range rule (`SKILL.md:278`) on test strings. I fetched the 147 open issues (2026-12-01) and ran a rough extractor that follows consensus item 1. It is my approximation, not the planned script. Paths are repo-relative. "Probe" means that issue scan.

| ID | Category | Assumption | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | state_variables | A re-claim rewrites the summary from its template, and the script then appends the block again, after the Wave 4 worker (and its one retry) returns. | ADDRESSED | LOW | claim.md:7, :56-64 |
| INV-002 | state_variables | `criteria.md` and the summary block always match. If the script fails on a re-claim, the earlier claim's `criteria.md` stays beside a summary with no block, and the medium/complex append then carries stale criteria. | UNADDRESSED | MEDIUM | claim.md:43 (re-claim allowed); consensus item 1 has no failure rule for the two files |
| INV-003 | state_variables | The orchestrator has the issue body. `scout.md` has no body field, so the orchestrator must fetch it again after the worker's accuracy check, and the block and the summary can come from different revisions. The consensus marker has no body hash. `.dev/issues/<N>/issue-body.md` is already create mode's pre-post draft. | UNADDRESSED | MEDIUM | templates/scout-report.md:1-37; claim.md:27; create.md:57; SKILL.md:103 (issue skill) |
| INV-004 | state_variables | IDs stay stable. Ordinals are positional, so an edited body renumbers them. A design doc made from the old summary keeps the old `REQ-` text, and the append from the new `criteria.md` defines the same IDs with new text. Which span wins after the set dedupe is undefined. | UNADDRESSED | MEDIUM | coverage-mapping.md:27-31, :43-45; claim.md:43 |
| INV-005 | state_variables | A person who rewords the block after the script ran is noticed. Reflect reads the marker without the script, so the audit says `present`. Only `append` and offline runs check the hash. | UNADDRESSED | LOW | consensus item 3 (no script in reflect) |
| INV-006 | state_variables | The worktree copy follows a re-claim (a differing file is replaced and the old copy kept as `.prev`), and a plan's `source.md` freezes the block it was made from. | ADDRESSED | LOW | orca_worktree.py:496-516; input-parse.md:43 |
| INV-007 | state_variables | Stage routes need the carry step. The watcher's `[plan]` stage plans from the summary, so the block reaches reflect with no carry. `[spec-design]` passes only `--report-dir`, with no `--output`, so an append has no target. claim Wave 5 does not name which source the plan stage uses. | UNADDRESSED | MEDIUM | worker-brief.txt:23, :28; design.md:26; claim.md:81 |
| INV-008 | guard_conditions | Only generated IDs become parsed rows. Real open issues #716 and #790 have `R-6` inside their criteria. Inline backticks are not an escape (only fences are skipped), and `T-1000` also matches. The consensus only WARNs, so these rows stay unmapped for good. | UNADDRESSED | MEDIUM | coverage-mapping.md:211, :221-223; probe; regex run `['REQ-899001','R-1','T-2','SPEC-3']` |
| INV-009 | guard_conditions | Criterion text is safe from range expansion. It is not: `rows R-1-3` expands to 3 phantom rows on the spec side. | UNADDRESSED | LOW | SKILL.md:278; regex run |
| INV-010 | guard_conditions | Other `REQ-` families in the same spec are handled. When design copies block IDs into its own `REQ-NNN` family, the advocates still disagree on refuse, WARN, or reject only conflicting definitions. | UNADDRESSED | MEDIUM | round2-advocate-1.md:43; round2-advocate-2.md:32; round2-advocate-3.md:17 |
| INV-011 | guard_conditions | `REQ-<N><ddd>` decodes to exactly one issue and ordinal. Checked for every N < 20000 and ordinals 1-999 (19,979,001 IDs). Ordinal 1000 would render `REQ-8991000`, which has the shape of issue 8991, so the 999 cap is required. | ADDRESSED | LOW | regex run |
| INV-012 | guard_conditions | Generated IDs never clash with a spec's own numbering. In other repos, issues #1-#99 give 4-5 digit IDs (`REQ-1001`) that overlap section-style `REQ-` numbering. | UNADDRESSED | LOW | consensus item 2 |
| INV-013 | guard_conditions | Placeholders are dropped. No open issue has a criteria section made only of placeholders, and an empty result maps to the `empty` audit value. | ADDRESSED | LOW | probe (none found) |
| INV-014 | guard_conditions | Everything under a criteria heading is a required criterion. #918 has an "Out of scope" sub-heading and a `<details>` follow-up inside "Done when". Another issue has "Part C: owner-only decisions". 13 sections mention follow-up and 7 say optional. With "every ID is named by at least one task", the plan must either add out-of-scope work or leave those rows unmapped for good. | UNADDRESSED | HIGH | probe; consensus items 1 and 4 |
| INV-015 | guard_conditions | The marker comment is inert. HTML comments are not skipped by Pass 1 (only fences are), so any ID-shaped text in the marker becomes a row. | UNADDRESSED | LOW | coverage-mapping.md:221-223 |
| INV-016 | guard_conditions | The issue body holds the current criteria. If the accuracy check says `out_of_date`, or a comment amends the criteria (#706), the verbatim block still requires the obsolete items. | UNADDRESSED | MEDIUM | claim.md:56-60; probe (#706) |
| INV-017 | count_divergence | The marker `items` count equals the parsed `REQ-<N>` rows. Reflect takes `criteria_items` from the marker and never compares it with the rows it parsed. | UNADDRESSED | LOW | consensus item 3 |
| INV-018 | count_divergence | Plans cite IDs in a form the parser reads. The tasklist side has no range expansion. These miss in the plan: `Covers: REQ-899001-899003` and `..` (only the first ID matches), `REQ-899001/002`, lowercase `req-`, a U+2011 hyphen, `REQ-899001a`. | UNADDRESSED | MEDIUM | coverage-mapping.md:21-26 vs :46-49; regex run |
| INV-019 | count_divergence | The success metric finds every issue-derived run. Its key, `# Summary: #<N>` in the first 5 lines, misses design-doc sources, which is exactly the carry path. | UNADDRESSED | LOW | claim.md:89; round2-advocate-2.md:63 |
| INV-020 | count_divergence | The density numbers hold inferred rows constant (22 and 47). Pass 2 still infers the paraphrase in "What the issue asks for", so those criteria count twice and the flag still fires. The consensus accepts this. | ADDRESSED | LOW | coverage-mapping.md:38-42; templates/issue-summary.md:12-14 |
| INV-021 | collection_boundaries | 0, 1 and 999+ items. Today: maximum 27 (#716), median 4, and no section with zero items. | ADDRESSED | LOW | probe |
| INV-022 | collection_boundaries | One ID is one checkable criterion. Prose "Done when" sections (17) give one ID per multi-sentence paragraph, and folded nested items (14 issues) let one citation cover several checks. | UNADDRESSED | MEDIUM | measurements.md:6; probe |
| INV-023 | collection_boundaries | The item rule covers each section's structure. 32 open issues have sub-headings inside the criteria section ("C9. ...", "W3. ...", "Part A/B/C"). The rule does not say whether a sub-heading's text is an item, a prefix, or dropped. | UNADDRESSED | MEDIUM | probe |
| INV-024 | collection_boundaries | Each item is one line. 6 issues have unindented continuation lines, and 135 items are over 400 characters (the longest is 1449, #918). An unjoined continuation falls outside the list-item span and becomes an inferred row. | UNADDRESSED | LOW | coverage-mapping.md:27-31; probe |
| INV-025 | collection_boundaries | Criteria split across two headings, and bold-line criteria headings. Neither appears in any open issue, so the bold-line rule is not exercised by real data. | ADDRESSED | LOW | probe; measurements.md:7 |
| INV-026 | interaction_effects | The plan gate accepts `Covers:` lines (neither checkbox nor numbered). The block's plain bullets sit in `source.md`, which the gate does not check. | ADDRESSED | LOW | quality-gates.md:18, :29 |
| INV-027 | interaction_effects | `/sc:implement` ignores IDs in the plan. In fact it enumerates `R-NNN` and `T-NNN` identifiers as tasks, mixed in document order. A task quoting #716 (`R-6`) gains a phantom task. Whether a model reads `REQ-` on a `Covers:` line as R-NNN is UNVERIFIED, and there is no eval. | UNADDRESSED | MEDIUM | sc-implement-protocol/SKILL.md:89-95 |
| INV-028 | interaction_effects | "The tier stays 2." Under issue 898's `--depth quick` pin, reflect stops at Tier 1 with a WARN whatever the flag says, so the claim holds only without the pin. | ADDRESSED | LOW | reflect SKILL.md:396, :432 |
| INV-029 | interaction_effects | The default chain rows carry the block. `/sc:recommend` makes the final pick and `next-steps.md` follows it, so `--output` and the `uv run` append can be dropped on every medium or complex claim run without `--stage`. | UNADDRESSED | HIGH | chains.md:7, :54 |
| INV-030 | interaction_effects | The append runs once. Design may copy the summary's block and marker, and a resumed chain appends again. The result is two markers and duplicate definitions, and reflect's marker read becomes ambiguous. | UNADDRESSED | MEDIUM | consensus items 3 and 5 |
| INV-031 | interaction_effects | The citation rule is followed. It lives only in the template comment. The quick gate is schema-min, and the coverage check at :39 is model-judged. An uncited plan scores worse than today (density 0.7407 vs 0.6818; `coverage_pct` 0.0 vs null). A partial upgrade (install skips a skill that is already installed unless `--force`) also gives uncited plans. | UNADDRESSED | HIGH | quality-gates.md:24-29, :39; install_skill.py:39-44; round2-advocate-2.md:16-20 |
| INV-032 | interaction_effects | The chain's append step can find the script. It runs in the launched agent's session, where `<skill base>` is unknown. It needs `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`, then the project `.claude/` copy, run with `uv run --no-project` and the standard library only. Tests check only `/sc:` spans. | UNADDRESSED | MEDIUM | claim.md:14; CLAUDE.md "Never Hardcode `src/superclaude/` Paths" (dual surface) |
| INV-033 | interaction_effects | The plugin mirror stays in sync. It is identical today, but `verify-sync` compares only `src` with `.claude`, and no test compares `plugins/superclaude` with `src`. | UNADDRESSED | LOW | Makefile:166-178; diff run |
| INV-034 | interaction_effects | The L1 guard lets the append run. Its tamper tokens cover `.claude/settings` and `.claude/hooks`, not `.claude/skills`. Its other Bash classes were not traced. | ADDRESSED | LOW | launch-level-guard.sh:780-782 |
| INV-035 | sufficiency_challenge | A cited ID means a delivered criterion. An exact match is the token on any plan line: Goal, Constraints, or a "Deferred: REQ-..." note all count. A `Covers:` line on a task that does not deliver gives `coverage_pct` 1.0. | UNADDRESSED | HIGH | coverage-mapping.md:46-49, :89-91 |
| INV-036 | sufficiency_challenge | Reviewers judge each criterion's text. The match record has no text field, and Tier 2 briefs carry matrix slices only, so the check depends on a reviewer choosing to read `source.md`. No eval covers it. | UNADDRESSED | MEDIUM | coverage-mapping.md:60; reflect SKILL.md:303 |
| INV-037 | sufficiency_challenge | Bug plans are reviewed against criteria. Medium and complex bugs plan from `remediation-source.md`, which gets no block (consensus item 6 defers it). About 20 open bugs have "Done when" or "Expected Behavior". | UNADDRESSED | MEDIUM | remediation-handoff.md:67-101; measurements.md:8 |
| INV-038 | sufficiency_challenge | A gap reflect finds gets fixed. Workflow's reflect call is advisory, and Wave 4R repairs only Blocking findings. Reflect defines no rule that grades an unmapped `REQ-` row as Blocking (grep found none). | UNADDRESSED | MEDIUM | workflow SKILL.md:95; remediation.md:3, :11; reflect SKILL.md:832 |
| INV-039 | sufficiency_challenge | Issues with no criteria heading (8 open, by the probe) stay on Pass 2, by design. | ADDRESSED | LOW | consensus item 1 |

## Gates between the claim script and the reflect verdict

1. Extraction: passes for 139 of 147 open issues (probe). It over-captures in INV-014, and sub-headings are unspecified (INV-023).
2. Summary write: shown (script after Wave 4). The body source is not shown (INV-003).
3. Route, simple feature: `/sc:workflow <S>` (chains.md:11). Shown to pass.
4. Route, medium/complex without `--stage`: `/sc:recommend` may drop the carry (INV-029). Not shown.
5. Route, watcher stages: `[plan]` reads the summary (worker-brief.txt:28). Passes, with no carry needed.
6. Route, bugs: simple bugs never reach reflect. Medium/complex bugs plan with no block (INV-037). Not shown.
7. Workflow Wave 0 snapshot: byte-exact (input-parse.md:43). Passes.
8. Workflow Wave 2 citation: the model follows a template comment. Not enforced (INV-031).
9. Workflow Wave 3 gate: `Covers:` lines pass (INV-026). Coverage is checked only at standard/deep, by a model.
10. Reflect Pass 1: generated IDs parse, but incidental tokens and ranges add rows (INV-008, INV-009).
11. Reflect matching: exact presence, not delivery (INV-035). The plan-side ID form is unconstrained (INV-018).
12. Tier and review: Tier 2, or Tier 1 under 898. The criterion text is not in the matrix (INV-036).
13. Wave 4R: only Blocking findings are repaired (INV-038).

Falsifier, from gates 4, 8 and 11: a medium feature claim where `/sc:recommend` rewrites the chain, or a plan whose `Covers:` lines name every ID while one task leaves out the behaviour. Both reach a reflect verdict with no review against the issue's real criteria. So the consensus alone is not sufficient.

## Summary

- 39 findings: 11 ADDRESSED (all LOW), 28 UNADDRESSED.
- UNADDRESSED by severity: 4 HIGH (INV-014, INV-029, INV-031, INV-035), 16 MEDIUM, 8 LOW.

## Proposed fixes for UNADDRESSED HIGH

- **INV-014:** the extractor ends a criteria section at any sub-heading or bold line starting "out of scope", "non-goals", "follow-up" or "optional", and skips `<details>` blocks. Pin it with an #918-shaped fixture.
- **INV-029:** claim Wave 5 step 2 adds `--output` and the append line after every `/sc:design` step of the final `next-steps.md` chain, whichever route `/sc:recommend` chose. Test it on a chain that `/sc:recommend` replaced.
- **INV-031:** add one schema-min line to `quality-gates.md` and its plugin mirror. When `source.md` carries the criteria marker, every `REQ-<N>ddd` it defines must appear on a `Covers:` line inside a `## Task` body. This is a grep, applied after INV-014's exclusions.
- **INV-035:** the template rule allows a criteria ID only on a task's `Covers:` line, and deferrals name the item text, not the ID. The evals gain two plans: one that names every ID but leaves out one criterion's behaviour, and one that names an ID only in Constraints.

Not checked: whether `/sc:implement` treats `REQ-` as `R-NNN` (INV-027); the guard's non-tamper Bash classes (INV-034); the probe extractor is an approximation of the planned script.
