---
round: 1
role: advocate
variant: 1 (opus architect)
lens: maintainability and extension scaffolding
written: 2026-12-01
---

# Round 1: advocate for Variant 1

## Position summary

Variant 1's structure should be the skeleton of the merged decision. Claim owns the issue shapes. Reflect owns one published block format with exactly one implementation of its grammar, and a hash check makes a reworded copy fail loudly. Plans cite the criterion IDs. On depth, reflect only consumes the central system's depth word. I concede two things. Variant 1 overclaimed on X-001. Its new "Pass 1b" is the wrong way to get the rows in: the merge should take Variant 3's IDs that the existing regex already reads, Variant 2's pinned matcher and evidence, and Variant 2's single-step carry.

## Steelman of the other variants

**Variant 2 (analyzer).** Its strongest argument is evidence. It works through each rubric gate for the two issue-derived runs (V2 §2.2). Labels alone would not have moved either run to Tier 1: the flag still fires (22 > 5, 47 > 2), and so do row 4 (`S_domains` 3) and row 6 (C 0.67 and 0.77 even with coverage at 1.0). It also measured 200 distinct runs and found that the flag alone decided at most 3 of 123 Tier 2 runs, while row 4 decided 80 (V2 §2.3). From that it concludes, correctly, that the parsed-sparse rule is not the lever. The real lever is a depth word arriving on reflect's existing port. It also found a second consumer that hard-codes the depth word; I verified it: `worker-brief.txt:28` passes `--depth standard` for every issue. And it showed that the containment matcher is not reproducible: the same 47 rows give 20 or 25 matches depending on the tokenizer (V2 RC4). Its choice to count criteria as inferred rows is the most conservative reading of the additive-only rule: no existing definition changes at all.

**Variant 3 (backend).** Its strongest argument is ID form. `REQ-<issue><ordinal>` already matches `ID_REGEX` (`coverage-mapping.md:211`). So the criteria become ordinary parsed rows with no change to reflect's parser and no redefinition of "parsed". Old reflect versions also read them, so rollback is safe (V3 §7). It is also right about three other things. A design file exists only when `--output` is passed (`design.md:26`, verified). Bodies are hashed as decoded UTF-8, not as the JSON envelope. And comments must never be merged into the criteria silently. Its rule that "declared does not mean complete" (V3 §9) correctly keeps Pass 2 running on the rest of the spec.

## Strengths of Variant 1

1. **One grammar implementation (invariant I5).** Variant 1 has one tool, `criteria_block.py`, that renders, carries and checks the block (V1 §4.2). Variant 2 implements the grammar twice: a writer in claim (`issue_criteria.py append`, V2 §5.1) and a reader in reflect (`coverage_match.py criteria`, V2 §5.2). Two parsers of one format drift apart.
2. **Dependency direction.** The general checker depends on nothing issue-specific, and the producers depend on the format the consumer publishes (V1 §2 Q2). Variant 3 inverts this: reflect's receipt calls the issue skill's helper and reports `helper-unavailable` without it (V3 §5 receipt, §7 "Missing helper").
3. **Tamper signal.** The strict grammar plus `items_sha256` turns any rewording into `invalid` and a fall back to today's behaviour (V1 §4.1, §6). In Variant 2, a count mismatch is only logged, and "the lines found win" (V2 §5.2).
4. **Plans cite the IDs.** A one-line template rule (V1 §4.5) makes exact ID matching the main path. Variant 2's own numbers show that containment alone misses (#926 AC1 scores 0.5333, below 0.6; V2 §2.2; not re-run here). The plan gate bans only checkbox and numbered lines (`quality-gates.md:29`), so a `Covers:` line is allowed.
5. **Size measures versus review-risk measures.** Variant 1 lists reflect's size measures (`S_scope`, `S_domains` and the `composite_score`) as overlap that waits for issue 923 (V1 §5). That gives 923 a concrete boundary to replace. The repo already calls the composite "*recording*, not deciding" (`SKILL.md:460`).
6. **Few new fields.** Variant 1 adds two flat scalars, `criteria_status` and `criteria_count` (V1 §4.3). Variant 2 adds four fields, including a third coverage number (V2 §5.2). Variant 3 adds a nested object (V3 §5).
7. **Room to grow.** The `source=` attribute and the `v1` version in the marker let brainstorm or troubleshoot become producers later without a new rule (V1 §4.1). The invariance eval `pre-no-block-invariance` pins invariant I3 (V1 §7).

## Weaknesses of Variants 2 and 3

1. **V2 leaves `coverage_pct` null for every issue plan.** Criteria arrive as `source: inferred`, and `coverage_pct` is null when no rows are parsed (`coverage-mapping.md:68-69`). Row 1 reads `coverage_pct` (`SKILL.md:432`), so it can never use the issue's criteria. V2 then adds `coverage_pct_criteria`, which makes three parallel coverage numbers.
2. **V2 has two grammar implementations and no integrity check** (strengths 1 and 3).
3. **V2 has no citation rule.** It relies on reviewers and on containment that its own numbers show is volatile, between 0.20 and 0.50 on one row (V2 §4, option C row).
4. **V2's carry step can be dropped.** The step lives only in the advisory `chains.md` route, and `/sc:recommend` may drop it (V2 §9 Risks).
5. **V3 copies the whole issue body into the spec.** The body goes in as a JSON string, plus an "Other issue text" projection (V3 §4). That adds Pass 2 rows ("more inferred rows and more Tier-2 reviews", V3 §9), enlarges artifacts and keeps sensitive text locally.
6. **V3 adds a new claim STOP.** `E-CRITERIA-REVISION-CHANGED` fires before Wave 3 (V3 §4). That is a behaviour change to claim that issue 899 did not ask for, and V3 admits it "may interrupt routine edits" (V3 §9).
7. **V3 touches the most files and inflates rows.** It edits workflow Wave 0 and Wave 2, brainstorm Waves 1 and 3, design, and the troubleshoot chain (V3 §5 table). It keeps duplicate criteria and parent/child pairs as separate rows (V3 §4 steps 4 and 6). It rejects unknown fields in schema 1, which is the opposite of the repo's read-and-ignore rule for contracts (`SKILL.md:1017`).
8. **V3 brings no new evidence.** It reports the brief's counts as UNVERIFIED and gives no counterfactual (V3 §9).

## Concessions about Variant 1

1. **The position overclaims.** "Stops firing falsely" is wrong for typical summaries. The cheatsheet, analysis and process rows still produce more inferred rows than there are criteria (V2 §2.2). Variant 1's own text admits this ("the guard still fires if more than 1 inferred row survives", V1 §6; "the main gain is correct coverage", V1 §2 Q3).
2. **Pass 1b redefines "parsed".** It adds rows that do not come from the regex as `source: parsed`. Yet `coverage_pct` is defined as parsed-only (`coverage-mapping.md:67-69`), and §9.4 forbids "semantic change to existing fields" in a minor bump (`SKILL.md:999-1000`). Variant 1's case for a minor bump rests on I3 (old inputs give the same output), not on unchanged definitions. Variant 3's ID form removes the question entirely.
3. **The multi-hop carry costs more than it buys.** It edits two general-purpose primitives (brainstorm `SKILL.md:308`, `design.md:28-34`). It would also be the first cross-skill script call in the repo: every `~/.claude/skills/sc-X/scripts/` reference in `src/superclaude` sits inside skill X itself (grep, 2026-12-01). Variant 2's single append after `/sc:design` is smaller.
4. **The free-form quote fallback adds a worker step for about 6 of 145 issues.** Variant 2's "none, count 0" is the smaller choice.
5. **The stopword list is pinned for criteria rows only.** Variant 2 shows the matcher for inferred rows is not reproducible either, so the pin belongs to every row.
6. **Variant 1 missed two facts.** It missed the hard-coded depth in `worker-brief.txt:28`, and it missed the evidence that row 4 dominates (80 of 123, V2 §2.3, UNVERIFIED here).
7. **One open item from Variant 1 is now resolved.** Tests do read `chains.md`. `test_every_chain_flag_exists_in_its_command` (`tests/skills/test_issue_protocol.py:839-850`) requires every flag to exist in its command, and `--output` does exist (`design.md:23`). The 6-row count is pinned at `:855`.

## Shared assumptions

- **A-004: QUALIFY.** Today's plans do not reliably restate the criteria: containment matched 3 of 5 and 1 of 2 (V2 §2.2, not re-run). The assumption holds only under two conditions. First, the workflow template gains the citation rule (V1 §4.5, V3 Wave 2). Second, an eval measures how often plans cite the IDs. Until then, the criteria view must stay advisory and must not become a gate.
- **A-005: QUALIFY.** The install half is verified. `install_skill.py:52` copies the whole skill directory, protocol skills are installed standalone (`install_skills.py:13-20`), and a skill script already runs from its installed path (`sc-workflow-protocol/SKILL.md:101`). The conditions: no skill calls another skill's script today, so keep any such call one-way (producer to format owner), look in the installed folder first and then the project `.claude/` copy, and fail open with a WARN. An already-installed skill is skipped unless force is set (`install_skills.py:102-104`; `main.py:206` passes a flag).
- **A-006: QUALIFY.** The body is the right source for *declared* criteria, but decisions that change scope live in comments. The owner's 30 November decisions on 923, 899, 898, 930 and 721 are comments (`seed-brief.md:39-40`). Conditions: the block records `body_sha256`, comments stay in the summary prose where Pass 2 still reads them, and nothing merges comments into the block automatically (as V3 also says).
- **A-008: QUALIFY.** A minor bump is right only when no existing field's *definition* changes. That holds with Variant 3's IDs that the regex already reads, or with Variant 2's inferred-row tag. It is only arguable with Variant 1's Pass 1b. With regex-read IDs, the only contract change is the advisory status fields: minor 1.10.0, or no bump at all if the receipt is dropped.

## Point-by-point verdicts

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | V2 | 60% | Putting evidence before the answers suits a decision record that must cite counts (seed success criteria). |
| S-002 | V2 | 75% | V2's root-cause section holds the only counterfactual arithmetic in the debate (V2 §2.2). |
| S-003 | V1 | 75% | A grammar plus three commands is enough to build from. V2's 5-line example has no integrity check; V3's whole-body JSON is far too heavy (V3 §4). |
| C-001 | MERGE (V1 tool and ownership, V3 ID form, V2 pinned matcher) | 65% | All three agree on the core; each part fixes a weakness of another variant (see the weaknesses above). |
| C-002 | V1 | 75% | Hash plus strict grammar gives a loud `invalid`. V2 lets "lines found win"; V3 needs a copy of the whole body. |
| C-003 | V3 | 65% | `REQ-<N>…` already matches `coverage-mapping.md:211`, so no Pass 1b and no redefinition of "parsed". |
| C-004 | MERGE (V1's outcome through V3's mechanism) | 70% | Criteria should be parsed rows so that `coverage_pct` means "criteria covered". V2 leaves it null (`coverage-mapping.md:68-69`). |
| C-005 | V1 | 65% | Two flat scalars fit the top-level stable-field lint (`panel_lint.py:34`). V2 adds a third coverage metric. |
| C-006 | V2 | 80% | V2 pins the tokenizer, stopwords and task boundary for all rows, with a measured drift of 0.106 (V2 RC4). Variant 1 pins them for criteria rows only. |
| C-007 | MERGE (one reflect script: V1 grammar commands plus V2 matcher) | 65% | This keeps one grammar and a one-way dependency. V3's reflect depends on the issue helper. |
| C-008 | MERGE (V2 single append after design, V1 `--output` on the design rows, V1 hash) | 70% | No edits to the generic brainstorm and design protocols. `design.md:26` still needs `--output`. |
| C-009 | V1 | 75% | A one-line template rule. Containment misses long criteria (V2 §2.2 #926 AC1 0.5333). |
| C-010 | MERGE (V1 and V2: `Expected Behavior`; troubleshoot carry as a follow-up) | 70% | No variant verified which source troubleshoot passes to workflow (`chains.md:15-16`). |
| C-011 | V2 | 60% | About 6 to 8 free-form issues of 145; Pass 2 already covers their prose. V1's worker step is not worth adding. |
| C-012 | V1 (same as V2) | 75% | Replace the block in place and keep old snapshots. V3's new claim STOP is out of scope. |
| C-013 | MERGE (V1 freeze list, V2 row-4 data and `worker-brief.txt:28`) | 75% | Both feed the single linked follow-up to 923. |
| C-014 | V2 | 85% | Arithmetic for each gate plus a 200-run measurement (V2 §2.2 to §2.3; counts not re-run here). |
| C-015 | MERGE (V1 invariants I1 to I6 as tests, V2 re-measure keyed by spec hash) | 70% | Tests catch regressions; the re-measure checks the effect. |
| X-001 | V2 | 80% | Inferred rows still outnumber the criteria (V2 §2.2), and V1 §6 concedes it. |
| X-002 | V3 | 70% | IDs the regex already reads keep every definition, so the minor bump is beyond dispute (`SKILL.md:999-1000`). |
| A-004 | MERGE (V1 or V3 citation rule plus an eval) | 75% | Plans today do not reliably restate the criteria (V2 §2.2). |
| A-005 | MERGE (installs, verified; one-way cross-skill calls with fail-open) | 80% | `install_skill.py:52` copytree; no cross-skill script call exists yet (grep). |
| A-006 | MERGE (V1 and V2 body-only extraction, V3 no comment merge) | 70% | Scope decisions live in comments (`seed-brief.md:39-40`); `body_sha256` exposes staleness. |
| A-008 | V3 | 70% | A minor bump needs unchanged definitions, not only unchanged outputs (`SKILL.md:999-1000`). |

## What the merged decision should contain

- **Both sides change, and claim owns the issue shapes.** `sc-issue-protocol/scripts/issue_criteria.py` uses Variant 1's heading list and item rules (V1 §4.4). The orchestrator runs it after Wave 4, the template stays unchanged, and a failure is a WARN, never a STOP.
- **One block grammar with one implementation, owned by reflect.** `sc-reflect-protocol/scripts/criteria_block.py` provides `render` and `verify`, with Variant 1's marker, `body_sha256`, `items_sha256` and strict grammar.
- **Item IDs the existing `ID_REGEX` already reads, scoped to the issue** (Variant 3's `REQ-<N><ordinal>`; the exact width is set at build time). There is no Pass 1b, and "parsed", `coverage_pct` and the guard keep their text. The existing span rule drops in-block restatements (`coverage-mapping.md:38-42`).
- **Reflect gains only advisory `criteria_status` and `criteria_count`, a minor bump to 1.10.0.** `invalid` gives a WARN and today's behaviour. The smaller option is no receipt and no bump.
- **One pinned containment matcher for all rows:** tokenizer, stopword list and task-text boundary (Variant 2's `coverage_match.py`), placed in the same reflect script. The CHANGELOG notes that hand-computed numbers will shift.
- **A one-line rule in the workflow template:** each task names the criterion IDs it delivers (V1 §4.5). Workflow's reflect call is not touched (issue 898).
- **Carry:** one deterministic append to the design document after `/sc:design`, taken from the criteria file claim saved (V2 §5.1). The chain rows gain `--output` (`design.md:26`). Brainstorm and design protocols are not edited, and the hash exposes a lost or reworded block.
- **Bugs:** extract from `Expected Behavior`. Simple bugs are unchanged. Carrying the block from troubleshoot into workflow is a follow-up. Free-form issues get an empty block, and Pass 2 runs as today.
- **`decision.md` states plainly that the criteria alone give neither measured run Tier 1** (V2 §2.2). The gain is coverage quality. Tier 1 for simple issues comes from the depth word that issues 898 and 923 deliver.
- **Central fit:** reflect consumes `--depth` only. It keeps its review-risk rows, and the size measures `S_scope`, `S_domains` and `composite_score` stay frozen. One linked 923 follow-up lists the row-4 dominance (V2) and `worker-brief.txt:28`.
- **Tests:** a pin on the `ID_REGEX` line and the guard sentence; block tests (hash, grammar, fences); extractor tests on real issue shapes; and the lint updates (`test_panel_contract_lint.py:110,112,226-229`) plus a new 1.10.0 fixture.
- **Evals:** a verified case, a tampered case, a no-block invariance case, and a criteria-citation-rate case. After shipping, re-measure keyed by spec hash (V2 §7).
