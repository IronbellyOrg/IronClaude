---
round: 1
role: advocate
variant: 2 (opus analyzer)
lens: root-cause analysis and evidence (architecture domain)
date: 2026-12-01
---

# Round 1, advocate for Variant 2

## Position summary

The evidence supports Variant 2's core claim: the missing criteria make reviews worse, but they are not why issue plans reach Tier 2. So the fix should be small and deterministic: a claim extractor, one block that reflect reads by script, a pinned matcher and an additive 1.10.0 contract, while the cheap path for simple issues stays on the existing `--depth` port that issues 898 and 923 feed. I concede four gaps in V2: the block has no integrity check, its heading rule misses two shapes that exist today, its design-doc append has no fixed path, and it has no rule that plans cite the criteria. The merge should take those pieces from V1.

## Steelman of the other variants

**V1 (architect).** The strongest form of V1: when three producers (claim, brainstorm, design) and one consumer share a format, the only way to keep them in step is one written grammar with one owner and one implementation. The hash makes any reworded block fail loudly instead of drifting quietly. Counting the criteria as labeled rows matches the guard's own purpose, which is to flag coverage that rests mostly on inferred rows. And the `Covers: AC-k` plan-template rule makes exact matching, not word overlap, the main path. V1 also found evidence I missed, and I checked both items: a third issue-derived run (#922), and two open issues with a bare `Acceptance` heading. Its Q3 says plainly that the guard is not what blocks Tier 1. What V1 gets right: integrity, ownership, plan citation, and wider heading coverage.

**V3 (backend).** The strongest form of V3: the safest change to reflect is none at all. It writes IDs in a form `ID_REGEX` already parses (`REQ-899000001`; `coverage-mapping.md:211` matches `REQ-\d+`), so the criteria become ordinary parsed rows with no parser change and no change in any field's meaning. An advisory receipt records provenance but gates nothing. Keeping the whole body means obligations outside the criteria heading are not lost, and an edited issue never silently changes the scope of an approved plan. V3 is also right that design writes a file only with `--output` (`commands/design.md:26`, read today), and that structural tests do not prove an agent follows the protocol. Its eval set is the best of the three: a task that only cites an ID, and a run that escalates despite valid criteria.

## Strengths of Variant 2

1. **The root cause holds against the rubric text.** Row 1 needs `S_domains == 1` and row 2 needs `S_domains <= 2` (`sc-reflect-protocol/SKILL.md:420-421`). The #915 and #926 runs both record `S_domains: 3` (`issue-923/.dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/artifacts/tier_decision.yaml:15`, `.../done/TASK-WF-issueSummary-20261130-031007/.../tier_decision.yaml:14`). So with or without the `parsed-sparse` flag no STOP row can fire, and row 4 (`SKILL.md:424`) escalates both. The #922 run escalates on density 0.5306 and C 0.79 (`issue-923/.dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/tier_decision.yaml:12`), which are rows 5 and 6. I checked 3 of the 5 issue-derived runs in `measurements.md`; the other 2 are UNVERIFIED.
2. **Only V2 finds the second place the depth word is set.** The watcher's plan row hard-codes `--depth standard` (`cli/issue_pipeline/templates/worker-brief.txt:28`, read today), and `--depth quick` outranks the pre-filter (`SKILL.md:396`, `:432`). That is the real lever for Tier 1, and issue 923 must cover both callers.
3. **Matcher reproducibility.** `coverage-mapping.md:53-54` promises "a fixed stopword set" but never lists it (read today). V2 is the only variant that pins the tokenizer, the stopword list and where each task's text ends, for all rows. Its evidence: the same 47 #926 rows give 20 or 25 matches depending on the tokenizer (V2 §2.4, RC4).
4. **The smallest change in meaning.** Criteria rows reuse `source: inferred`, so `coverage_pct = matched_parsed_count / parsed_total_count` (`coverage-mapping.md:68-69`) gets no new way into the parsed set. This is the most conservative reading of the additive-only rule (`SKILL.md:999`).
5. **The fewest hops.** A script appends the block from the canonical `.dev/issues/<N>/criteria.md` straight into the file workflow reads. Workflow snapshots its source byte for byte (`sc-workflow-protocol/refs/input-parse.md:43`), and the watcher already plans from the summary (`worker-brief.txt:28`), so brainstorm and the watcher need no edits.
6. **U-003.** The depth word has to come from complexity, not from the depth the plan happened to get: #915 is medium, was planned at `depth: quick`, and its Tier 2 found 4 blocking defects (V2 §2.1; not re-read today). A plain pass-through of `quick` would have lost them.
7. **U-011, checked today.** #926 records `fired_rule_number: 5` with `S_domains: 3`, but row 4 is the first match (`SKILL.md:416`, `:424`). The audit artifact is computed by hand and can be wrong, which supports computing the numbers by script.

## Weaknesses of Variants 1 and 3

V1:
1. **It contradicts itself on X-001.** Its Position says the flag "stops firing falsely". But its own §6 "One criterion" row and its Q3 say the flag still fires. With 2 criteria and 47 inferred rows (#926), no deduplication brings inferred rows down to the parsed count.
2. **Pass 1b adds parsed rows that `ID_REGEX` does not match.** That changes what `source: parsed` means; Pass 1 is "authoritative for labeled IDs" (`SKILL.md:278`). V1 itself says the owner may read this as a 2.0.0 change (V1 §7).
3. **The new spec-side deduplication is fuzzy.** It drops any inferred row that is at least 0.6 contained in a criterion, so it can delete a genuine requirement that shares words with a criterion. That lowers `inferred_count` and hides rows.
4. **The carry touches many files.** Carrying the block hop by hop through model-written files edits brainstorm `SKILL.md`, `design.md`, `chains.md`, and the workflow template and its plugin mirror. Any hop can end `invalid`, and three skills gain a runtime dependency on reflect's script (V1 §8 concedes this).
5. **The free-form fallback adds a model step to the claim** for only 6 of 145 issues (`measurements.md`: 15 free-form, of which 9 are bugs).

V3:
1. **More rows, not fewer.** It puts the whole issue body and an "Other issue text" projection into the spec, which means more Pass 2 rows and more Tier 2 runs (V3 §9 concedes this). Pass 1 skips fenced code (`coverage-mapping.md:221-223`), but Pass 2 reads "the FULL spec body" (`SKILL.md:278`) with no exemption for fences, so it may infer rows from the embedded JSON body (UNVERIFIED).
2. **The revision stop goes beyond this issue.** `E-CRITERIA-REVISION-CHANGED` blocks re-claims, which `claim.md:43` calls "allowed and idempotent". It adds a new STOP for every edited issue.
3. **It leaves the matcher as it is,** so the RC4 drift stays, and it reproduces none of the measurements (V3 §9: "not independently reproduced here").
4. **It edits the same file as issue 898.** Its changes to Wave 0 and Wave 2 are in `sc-workflow-protocol/SKILL.md`, the file issue 898 is changing now, so the two branches risk a conflict.
5. **The dependency points the wrong way.** Reflect checks the block with the issue skill's helper, so the consumer depends on the producer. Flattening parent and child items into separate rows also inflates the row count.
6. **`REQ-899000001` IDs are opaque** to plan writers. They make the criteria parsed rows, which has the same near-zero effect on the flag as V1's approach.

## Concessions about Variant 2

- **The block has no integrity check.** A count mismatch is only logged, and the lines found win (V2 §5.2). V1's `items_sha256` is cheap and strictly better.
- **The heading rule misses a shape.** `acceptance criteria` does not match the 2 bare `Acceptance` headings (#961, #487; `measurements.md`: `'AC-heading(no checkbox)': 2`). My "8 free-form" was really 6 free-form issues plus those 2. The merge should adopt V1's rule: any heading that starts with "acceptance".
- **The design-doc append has no path.** The chain step appends to `<design doc>`, but design writes a file only with `--output` (`design.md:26`), and the medium and complex rows pass none (`chains.md:12-13`). V1's `--output` addition is needed.
- **No rule that plans cite the criteria.** My own arithmetic shows word containment misses (#926 AC1 scores 0.5333). The merge should adopt V1's `Covers: AC-k` rule.
- **Tagging criteria as inferred can tip a spec into `parsed-sparse`.** A spec with a few `R-` IDs gains inferred rows and can cross the line. The effect is small: the flag alone decided at most 3 of 123 classifiable runs.
- **"Touches no gate" (V2 §4, row E) overstates it.** For specs that carry a block, the criteria rows change the union and density values, and density feeds row 5. That is the same kind of change as V1's; only V2's definitions stay unchanged.
- **My counts are approximate or superseded.** The row tallies (80/22/17/4) come from the recorded `fired_rule_number`, which U-011 shows can be wrong. My 200/181/156 is superseded by `measurements.md`: 193 distinct runs, 181 at Tier 2, 157 `parsed-sparse`.
- **`/sc:recommend` can drop the append step,** because it makes the final pick of chain (`chains.md:7`).

## Shared assumptions: A-004, A-005, A-006, A-008

- **A-004: QUALIFY.** It holds only if the plan template requires `Covers: AC-k` (V1 §4.5). Even then a cited ID points at a task; it does not prove the task does the work (see V3's eval with a task that only cites the ID). So `coverage_pct_criteria` stays advisory and no gate reads it.
- **A-005: QUALIFY (now mostly checked).** `install_all_skills` installs each skill through `install_skill_command` (`install_skills.py:106`), which copies the whole directory with `shutil.copytree` (`install_skill.py:52`), and 8 skills already ship a `scripts/` folder (glob, today). Conditions: an existing install is skipped without `--force` (`install_skills.py:102-104`), so callers must fail open with a WARN when the script is missing, and they must use the dual-surface lookup. Whether `make sync-dev` copies `scripts/` is UNVERIFIED.
- **A-006: QUALIFY.** At claim time the body is the best deterministic source, but scope decided later in comments or `Decided` blocks is not in it. Conditions: the block is a snapshot that a re-claim refreshes in place; the summary prose still feeds Pass 2; criteria never gate; no revision stop.
- **A-008: QUALIFY.** A minor bump is right only if no existing field changes its definition, including what `source: parsed` means, and no gate reads a new field (`SKILL.md:999-1000`; "gate condition tightening" is the major example). V2's inferred-tagged rows and V3's regex-native IDs meet this. V1's Pass 1b is the borderline case.

## Point-by-point verdicts

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | V2 | 60 | The success criteria require cited counts and a "why"; V2 puts the evidence before the options. |
| S-002 | V2 | 70 | A dedicated root-cause section is what showed that rows 4, 5 and 6 decide the issue runs, not the flag (`SKILL.md:420-426`). |
| S-003 | MERGE: V2's short plain-bullet block plus V1's `items_sha256` | 70 | V3's whole-body JSON adds Pass 2 rows and privacy risk (V3 §9); V2 alone has no tamper signal. |
| C-001 | MERGE: V2's core (claim extract and append, reflect Pass 0, pinned matcher) plus V1's hash, heading list and citation rule | 65 | Every variant converges on E or C; V2's core is the smallest, and V1 fills its three gaps. |
| C-002 | V1 | 70 | A hash over the item lines catches rewording; V2's count check does not. |
| C-003 | V2 (`AC-<n>`, `ID_REGEX` unchanged) | 60 | Readable for plan writers, and it avoids widening `coverage-mapping.md:211`; V3's `REQ-` form is the contract-safe alternative. |
| C-004 | V2 | 65 | Tagged inferred rows keep the parsed-only `coverage_pct` definition (`coverage-mapping.md:68-69`). |
| C-005 | MERGE: V1's `criteria_status` plus V2's `criteria_total`, `coverage_pct_criteria`, `unmapped_criteria` | 60 | It reports both whether the block is valid and how well it is covered, and all four fields are additive. |
| C-006 | V2 | 70 | The stopword list is promised but never listed (`coverage-mapping.md:53-54`); 20 vs 25 matches on the same rows. |
| C-007 | MERGE: one reflect-owned script that checks the block (V1) and matches rows (V2) | 60 | The format owner owns the code; two reflect scripts would duplicate parsing. |
| C-008 | MERGE: V2's single append from `criteria.md` plus V1's `--output` on the design rows | 70 | `design.md:26` writes a file only with `--output`; one hop from the canonical file beats three model hops. |
| C-009 | V1 | 75 | Containment alone missed #926 AC1 at 0.5333 (V2 §2.2); an exact ID is the reliable path. |
| C-010 | MERGE: V1 and V2 (`Expected Behavior`; simple bugs untouched; carry follow-up) | 65 | Simple bugs bypass reflect (`chains.md:14`), so only a follow-up is needed. |
| C-011 | V2 | 60 | Only 6 of 145 are non-bug free-form (`measurements.md`); a model quote step costs more than it gains. |
| C-012 | V1/V2 (replace in place) | 75 | `claim.md:43` makes a re-claim idempotent; V3's stop adds a new STOP for every edit. |
| C-013 | MERGE: V2's "word comes from complexity" plus V1's overlap list (`S_scope`, `S_domains`, `composite_score`) | 70 | `worker-brief.txt:28` and `SKILL.md:445-460` show two local scorers that issue 923 must absorb. |
| C-014 | V2 | 80 | Checked today: `S_domains: 3` for #915 and #926 blocks rows 1 and 2 regardless of the flag. |
| C-015 | MERGE: V2's hash-keyed re-measure plus V1's invariants pinned by tests | 65 | Counting copies inflated runs from 193 to 5,012 files (`measurements.md`); invariant I3 guards old inputs. |
| X-001 | V2 | 85 | 47 inferred against 2 parsed (#926) still sets the flag; V1's own Q3 and §6 concede it fires. |
| X-002 | V2 (V3's regex-native IDs are equally clean) | 65 | Minor is safe only when `source: parsed` keeps its meaning (`SKILL.md:278`, `:999-1000`); V1's Pass 1b blurs it. |
| A-004 | MERGE: V1's citation rule plus V2's "advisory only" | 70 | An exact `AC-k` citation is needed for matching, and it still does not prove the task satisfies the criterion. |
| A-005 | V2 | 70 | V2 alone marked it UNVERIFIED; checked today: `copytree` (`install_skill.py:52`), with the `--force` caveat. |
| A-006 | MERGE: V1/V2 snapshot plus re-claim refresh; criteria never gate | 65 | Later scope changes live in comments; an advisory field limits the harm from stale criteria. |
| A-008 | V2 | 65 | The `SKILL.md:999` definitions stay intact only when the parsed set is unchanged. |

## What the merged decision should contain

- **The decision.** Option E: both claim and reflect change. The §5.3 rubric and the `parsed-sparse` text stay word for word. `decision.md` cites the fresh counts (193 distinct runs, 157 `parsed-sparse`, 181 at Tier 2; all 5 issue-derived runs sparse and at Tier 2) and quotes the issue's 110 of 122 and 114 as taken as given.
- **The root cause, stated plainly.** Rows 4, 5 and 6 decide the issue runs; missing criteria are a review-quality defect. Tier 1 for simple issues comes from the depth word: issue 898 carries it, and issue 923 decides it from complexity, not from the plan's own depth.
- **Claim script.** `sc-issue-protocol/scripts/issue_criteria.py` with `extract` and `append`. It uses V1's heading list (starts with "acceptance", "done when", "definition of done", "expected behavior", and bold lines), drops placeholders and folds nested items into their parent. The orchestrator runs it after Wave 4; a failure is non-fatal, and the summary template does not change.
- **Block.** Plain `- AC-<n>: <text>` bullets between `sc:issue:criteria v1` markers, with `count` and V1's `items_sha256`. No size, depth or complexity fields.
- **One reflect script.** It lives in `sc-reflect-protocol/scripts/` and does two jobs: `check` reads the block and verifies the hash, and `match` uses the pinned tokenizer, stopword list and task boundary, trying exact `AC-n` first and then containment. Callers use the dual-surface lookup and fail open with a WARN.
- **Criteria rows in reflect.** They are an inferred subset tagged with `criteria_id`. Pass 1 skips the block, and Pass 2 drops only rows that overlap the block's lines, with no fuzzy spec-side deduplication.
- **Contract.** A minor bump to 1.10.0 with `criteria_status`, `criteria_total`, `coverage_pct_criteria`, `unmapped_criteria`, an optional row key, and the same keys in `tier_decision.yaml`. All are advisory and no gate reads them.
- **Carry.** The medium and complex chain rows add `--output <dir>/design-spec.md` to `/sc:design`, plus one append from `.dev/issues/<N>/criteria.md` into that file. The watcher plan path is unchanged. Workflow's reflect call is not touched.
- **Plan citation.** The workflow plan template gets V1's `Covers: AC-k` rule.
- **Bugs.** The `Expected Behavior` shape is extracted; simple bugs are untouched. Carrying the block from troubleshoot into a bug's workflow package is a follow-up.
- **Tests and evals.** V2's matcher and extractor tests, V1's no-block invariance test (I3) and token-boundary tests, and V3's eval cases (a task that only cites the ID, and an escalation despite valid criteria).
- **One linked follow-up after issue 923.** It covers the complexity-to-depth mapping (the 898 call and `worker-brief.txt:28`), a re-test of row 4 and the pre-filter on the labelled set, the overlap of `S_scope` and `composite_score`, and writing `tier_decision.yaml` by script (U-011). V3's revision stop and whole-body embedding are explicitly rejected.
