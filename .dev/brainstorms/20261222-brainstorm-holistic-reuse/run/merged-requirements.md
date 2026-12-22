<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (opus:qa) -->
<!-- Merge date: 2026-12-22T19:25:00Z -->

<!-- Source: Base (original, modified) -- front matter reshaped to the required fields (title, status, source run, base variant, adversarial status); Change 1 -->
---
title: "Make /sc:brainstorm consistently holistic about reuse, and prove with evals that it pays: merged requirements"
status: draft
source_run: ".dev/brainstorms/20261222-brainstorm-holistic-reuse (seed brief run/seed-brief.md, inputs/topic.md, inputs/EVIDENCE.md)"
base_variant: "Variant 2 (opus:qa), variant-2-opus-qa.md"
adversarial_status: "converged: 28 of 28 points resolved (25 unanimous, 3 two-to-one), three rounds; independent fault check PASS with 17 findings addressed and 6 medium findings open; refactor plan reviewed independently (PASS after one correction); nothing was run"
---

# Make `/sc:brainstorm` consistently holistic about reuse, and prove with evals that it pays

<!-- Source: Base (original, modified) -- Variant 2 opening block rewritten to the three labelled lines, with the substantial-change statement and the nothing-was-run statement added; Changes 2, 24 -->
## In plain words

Background: `/sc:brainstorm` is the command that turns a topic into requirements through several competing designs and a debate. It does not make its agents look for existing systems, issues and earlier runs before they design, and it never checks the result for reuse. This document is the merged requirements specification for changing it so that it consistently finds what already exists, weighs "reuse, extend a little, or build new", and re-checks old rejections. It also specifies the evals that must show the change pays for itself, and the cost and simplification loop. It contains no code. Three competing specifications were debated; the opus QA specification (variant 2, written from what can be tested) won and was merged with the best rules of the other two.

What each answer does: No answer needed. This document is a specification and is not approval to build. The change it describes is "substantial" by the size bound the debate adopted (4 production files and about 250 lines, 5 files counting the issue fetcher), so the owners of the brainstorm skill and of the issue protocol must accept it through their normal planning process before anything is built (sections 2 and 7).

Risks: Nothing was run in this debate: no pilot, replay, gate trace or simplification trial took place, and no model was called. Every rule is a proposal for the merge, not an implemented safeguard. Part (j) (section 10) carries 5 residual disagreements and 6 open medium findings exactly as the independent recheck states them, plus 10 weaknesses of the merge plan that were recorded and not repaired. The eval can leak the answer, can be gamed by format, and the reuse checker has never been run on described components; each has a guard below.

## Labels, scope and what was not done

<!-- Source: Base (original, modified) -- Variant 2 section 1 (labels) extended with the scope statement; Change 1 -->
- **FACT**: read in a file, with the file and line cited. Lines were re-read on 2026-12-22 against the repository and the installed skill files.
- **PROP**: a proposal of this specification. **HYP**: a hypothesis. **UNVERIFIED**: not checked.
- Paths: text that goes into the installed skill names installed paths (`~/.claude/skills/sc-brainstorm-protocol/...`). Maintainer edit sources (`src/superclaude/...`) are named only in the change list. Other paths are repo-relative.
- Names of the new reference file, seed sections and tables are editorial working names (section 1; open item W10 in section 10).
- Nothing was run. No dry run, no replay, no eval and no pilot exist. Every "test" below is a check that must be built and run before adoption, not one that has passed.

<!-- Source: Base (original, modified) -- Variant 2 section 2 restated in a few lines per Change 1; Variant 3 "Evidence and placement" merged per Change 3 -->
## 1. (a) Decision summary: where the reuse step lives

**Decision (PROP).** Two checkpoints inside `/sc:brainstorm` only, each producing a file a grader can read. No new wave, no standalone skill, no shared rule for other commands until the brainstorm eval passes.

1. **Input side.** One route-gated reuse-scan row in Wave 2A. It fires in every domain, replaces the two topic-name queries now in `~/.claude/skills/sc-brainstorm-protocol/refs/handoff-routing.md` with capability and host-extension queries, and writes `enrichment/neighbourhood.md` plus the seed-brief sections that turn what it found into numbered Required Designs. The existing codebase row keeps its trigger (code, architecture or incident topics, or `--codebase`).
2. **Output side.** One post-merge check at the end of Wave 3. It writes `reuse-check.yaml` and adds fields to the return contract (additive only).

**Why this home (all three debaters agree; `diff-analysis.md` agreement points).**

- **A rule in the seed brief alone leaves nothing that proves the search ran.** The original plan failed on exactly such an unenforced note: "four of its five reasons were not re-checked" (FACT, `inputs/EVIDENCE.md:39`).
- **A new wave adds nothing the existing wave cannot give.** Wave 2A is partial-OK: it degrades and records quality tiers instead of aborting (FACT, `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:195-205`), which keeps `--unattended` behaviour. A new wave adds a wave number, a telemetry key and a new abort path.
- **The seed brief is the only channel to the debaters.** Agent instructions may use only `{domain}` and `{strategy}`, never the raw topic (FACT, `SKILL.md:229`, `refs/agent-spec-builder.md:77`). A named sibling or a person's alternative reaches a debater only through the seed brief; slots in agent instructions carry a number only.
- **A shared rule for `/sc:workflow`, `/sc:design` and `/sc:spec-panel` would ship untested to three commands.** `.dev/eval-workspaces/` holds no workspace for any of them (FACT, listing of 16 folders). It stays P2, promoted when, after a holistic brainstorm, at least 3 of 5 `/sc:workflow` plans drop the reuse decisions again.
- **The output check is needed** because the input step can under-deliver silently; reuse claims are trusted only after an independent re-Read.

**Not chosen.** A new wave or standalone skill (above); an edit to `src/superclaude/agents/reuse-auditor.md` (fixtures come first, section 3.6); a new flag, or `--no-codebase` as the off switch for the whole feature (R10 keeps the flag set; the flag gates code queries only, FACT, `SKILL.md:184`; reversal needs no flag, section 8.2). Other rejected options are given with their reasons where they arise (sections 3.3, 4.3, 4.6, 5.3, 6).

**Names are editorial.** The three variants name the seed sections and the new reference file differently (V2 `## Existing Systems and Issues` and `## Named Alternatives`; V1 `## Reuse decisions`; reference file `refs/reuse-scan.md`, `refs/reuse-decisions.md` or `refs/neighbourhood.md`). This document uses V2's names for the seed sections, V1's name `## Reuse decisions` for the merged-requirements table, `## Required Designs` for the numbered designs, and `refs/reuse-scan.md` for the reference. The final names are not fixed (W10, section 10).

<!-- Source: Base (original, modified) -- Variant 2 section 3 change-list table kept; sizes and the substantial label replaced per Change 2 (Variant 3 "Bounds", Variant 1 INV-015); topic-name query replacement per Change 3 (Variant 3); slot row per Change 5 (Variant 1); fetcher switch per Change 20 (Variant 1) -->
## 2. (b) Prioritised change list

Edit sources are under `src/superclaude/skills/sc-brainstorm-protocol/...`; text inside the skill names installed paths (`~/.claude/skills/sc-brainstorm-protocol/...`). The skill file is 440 lines today against a cap of under 500 (FACT, `wc -l`; `.dev/eval-workspaces/sc-brainstorm/SPEC.md:676`), so procedure text goes into the new reference, loaded on demand. All sizes are PROP, not measured effort.

| ID | Change | Reuses | Size |
|---|---|---|---|
| P0-1 | New reference `refs/reuse-scan.md`: routing rule, capability statements, behaviour queries, the candidate rule (R1), siblings table, neighbourhood search and screen adapter (R2), rejection table (R4), required-design rule (R3, R5), `## Reuse decisions` table, Wave 3 check (R6) | capability-keyed query rule (FACT, `src/superclaude/agents/reuse-auditor.md:125-127`), issue screening, code graph tools | about 120 to 180 lines |
| P0-2 | `SKILL.md`: Wave 1 step 5 (seed sections `## Existing Systems and Issues`, `## Named Alternatives`, `## Required Designs`; rejections leave `## Constraints`); one route-gated reuse-scan row in Wave 2A with its dry-run branch; slot assignment last in Wave 2B; Wave 3 step 6 reuse check; additive contract fields | Wave 2A matrix and quality tiers (FACT, `SKILL.md:180-205`) | about 24 to 35 added lines |
| P0-3 | `refs/handoff-routing.md`, enrichment-source section: replace the two topic-name queries (FACT, `:20-21`) with capability and host-extension queries | its fallback order (`:16-34`) | about 20 net lines |
| P0-4 | `refs/agent-spec-builder.md`: fixed template row `required-design` taking a number only, with an exception to the two-proposal drop of instructions (FACT, `:101`) | sanitised templates | about 4 to 15 lines |
| P0-5 | Eval gate trace, grader types and scorers in `.dev/eval-workspaces/sc-brainstorm/` (section 4) | grader copy-and-extend; `stats.py` by import; mirrors of `freeze.py`, `leak.py`, `score.py` | evaluation sources, counted separately |
| P0-6 | Four pre-stage fixtures in `.dev/eval-workspaces/reuse-auditor/`: 2 described components with a sibling, 2 without. `reuse-auditor.md` is not edited | its existing PASS fixtures (`EVAL-RESULT.md`) | 4 fixtures |
| P0-7 | The R7 and R8 study: corpus, raters, arms, frozen scorers, replay, cost loop (sections 4 and 5) | Decide harness shapes; `/sc:cli-eval` | evaluation sources |
| P1-1 | `~/.claude/skills/sc-issue-protocol/scripts/fetch_candidates.py` (edit source `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`): an opt-in switch that keeps pull requests; the default is unchanged, so `/sc:issue --create` is untouched | its read loop (FACT, `:108` skips pull requests) | about 10 lines plus a test |
| P1-2 | Cost measured from session usage rows, a pilot margin (section 5) | Decide `calls.py` shape (fit UNVERIFIED) | runner |
| P1-3 | `/ponytail` A/B arms (section 5) | same study layout | config |
| P2-1 | Shared rule for `/sc:workflow`, `/sc:design`, `/sc:spec-panel`, only after P0-7 passes and each has an eval workspace | the same reference, one load line per command | per command |

**Production inventory and honest size (FACT for the files, PROP for the lines).**

| Production path | Lines | Priority |
|---|---|---|
| New reference `refs/reuse-scan.md` | 120 to 180 | P0 |
| `SKILL.md` | 24 to 35 added | P0 |
| `refs/handoff-routing.md` | about 20 net | P0 |
| `refs/agent-spec-builder.md` | 4 to 15 | P0 |
| **P0 total** | **4 files, about 250 lines at the top of the ranges** | |
| `fetch_candidates.py` | about 10 plus a test | P1, the fifth production path (V3 counts five) |

Evaluation sources and tests are counted separately and are never omitted to make the label fit.

**This change is substantial by the adopted bound.** The bound the debate adopted counts every production file and new files, and sets "slight" at no more than 3 production files and 100 lines (FACT, `round2-V1.md` response 3). Applied to this change itself the rule says substantial (INV-015, `invariant-recheck.md`, ADDRESSED). It therefore needs normal acceptance by the owners of the brainstorm skill and of the issue protocol and, for any extension it makes, by the owner of the affected system. `/sc:brainstorm` cannot grant that authority, and this document is not approval to build. Test: an inventory comparison that rejects a production path omitted from the list above (V3).

**Kind of reuse matters for tests (FACT).**

- The reuse auditor has only ever been called with `stage=post` on code symbols; its one caller is `~/.claude/skills/sc-reflect-protocol/SKILL.md:525`.
- The Decide freeze hard-codes arm kinds (`freeze.py:59`, enforced at `:340`) and Decide scorer modules (`:63-65`), so it is a mirror-shape reuse and `freeze_study` cannot be called directly.
- `stats.py` is standard library only and deterministic (`stats.py:1-5`), so it is reused by import.

<!-- Source: Variant 1 (opus:architect), Section 2 P1 and Section 8 -- merged per Change 20 (fetcher switch) and Change 22 (`SKILL.md` line cap) -->
**Cap rule.** If `SKILL.md` would pass 500 lines, the Wave 3 step text moves into the reference (V1 section 8).

<!-- Source: Base (original, modified) -- Variant 2 section 4 (R1 to R10) kept as a table; rules inserted or replaced per Changes 3, 4, 5, 6, 7, 8, 16, 19, 20 -->
## 3. (c) How R1 to R10 are met

R1 to R10 are the ten requirements of `inputs/topic.md`. AC means the acceptance check a grader or reviewer runs on the output folder. Each rule names its home and the test that catches its failure; none has been run.

| Req | Rule (PROP) | Home | Test that catches its failure |
|---|---|---|---|
| R1 Find siblings by behaviour | One capability query per planned component ("what it does and when", never its name; the form already in `reuse-auditor.md:125-127`), plus `codegraph_search` on behaviour words. Siblings table: sibling, file:line, facets matched, owning primitive, decision. An empty result lists the queries run. | `refs/reuse-scan.md`; Wave 2A reuse-scan row; replaces `handoff-routing.md:20-21` | Scorer S9 (section 4.4) and the process-topic case (section 6); a search of the changed files finds no remaining topic-name query; AC: every file:line resolves |
| R2 Neighbourhood | Issues, pull requests, earlier runs (rules below) | reference; P1-1 fetcher switch | the fixtures listed under R2 below |
| R3 Reuse, extend or build | One row per new component in `## Reuse decisions`; the extend option gives size, owner, dependents and caller compatibility (section 7). The candidate rule below decides when one design must be an extend design. | reference; seed brief Success Criteria | kappa and trigger-rate lines of the candidate rule; AC: a variant file carries the extend design |
| R4 Inherited rejections | Re-check or mark UNVERIFIED (rules below) | Wave 1 step 5 | gate g3; `grep_regex` assertion |
| R5 Human steering | Each named alternative is a Required Design with its source quoted, a numbered slot and a final disposition even when rejected (rules below) | `refs/agent-spec-builder.md`; seed brief | `agent_spec` count; overflow fixture |
| R6 Verify the result | Post-merge check (rules below) | `SKILL.md` Wave 3 step 6 | planted-drop fixture; planted bad citation |
| R7 Evals | Section 4, with the person's words quoted there | `.dev/eval-workspaces/sc-brainstorm/` | section 4 |
| R8 Cost and time | Section 5, with the person's words quoted there | same | section 5 |
| R9 Practise what it asks | Section 2: no new agent, command or flag; one new reference; every reused part named; section 6 gives the light path; the change is stated honestly as substantial | change list | inventory comparison (section 2); routing tests (section 6) |
| R10 Compatible | Additive only (rules below) | `SKILL.md` | the 2 v1-compatibility cases and the 13 existing quantitative assertions still pass (FACT, `SPEC.md:683-684`) |

### 3.1 R1 and R3: what a "candidate" is

<!-- Source: Variant 1 (opus:architect), Section 3 R1 and `round3-V1.md` INV-005; Variant 3 (haiku:refactorer), four facets; Variant 2 correction (`round3-V2.md` INV-005) -- merged per Change 4 -->
The auditor's `maybe-related` tier is no longer in discovery, so the trigger needs its own definition (INV-005, ADDRESSED).

- **Rule (PROP).** A candidate is a maintained skill, agent, command or CLI package whose cited file and line re-Read today and which matches at least 2 of the 4 behaviour facets of the capability statement (input, output, trigger, purpose). Each facet carries one quoted line that `evidence-validator` re-Reads; an unverified quote does not count.
- **Ranking.** By facets matched, then by fewer dependents (`codegraph_impact`, depth 2). The top candidate becomes Required Design 1. The debate must develop it seriously and may reject it with evidence (V3).
- **None found.** The siblings file says "no 2-of-4 candidate" and lists the queries run. Missing evidence means unknown and a wider search, never a fabricated match. A person's alternative bypasses ranking.
- **Threshold.** Tuned only on the 6 held-out calibration cases, then frozen.
- **Tests (pass lines, never tuning targets).** Kappa 0.6 or more against rater labels on the labelled topics; at most 1 of the 12 no-candidate topics triggers an extend design; at least 10 of the 12 candidate-present topics do.

### 3.2 R2: the neighbourhood

<!-- Source: Variant 1 (opus:architect), Section 3 R2 and P1-1; Variant 3 (haiku:refactorer) R2 -- merged per Change 20, repairing Variant 2 R2 -->
<!-- Source: Base (original, modified) -- corrected once for the blocking findings of independent-check.md (Blocking 1: installed versus repository issue skill) -->
- **Precondition (FACT).** The two copies of the issue skill differ. The repository copy (`src/superclaude/skills/sc-issue-protocol/refs/create.md:34` and `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py:19-24`, the fix of issue 1080) never keeps the existing issue's quote in the merged related-issues file. The installed copy that a brainstorm run loads (`~/.claude/skills/sc-issue-protocol/refs/create.md:34` and `~/.claude/skills/sc-issue-protocol/scripts/merge_related_issues.py:97-105`, note at `:27-33`) still keeps both quotes (each up to 200 characters, the existing issue's own text) for Duplicate, Overlap, Blocked by and Blocks rulings, and its note admits an instruction inside such a quote can reach workers. So the neighbourhood step has an explicit precondition: the installed issue skill carries the issue 1080 fix. Equivalent safe alternative: the adapter reads only the issue number and the ruling kind from the merged file and never its quote cells. Without the precondition or the alternative, text written by other people would reach agents that may hold a shell (the debaters are general agents) through the seed-brief index and the Required Design rows.
- **Issues.** `/sc:issue --create` Waves 1 to 1b run through `~/.claude/skills/sc-issue-protocol/refs/create.md` as they are in the version in use (see the precondition above; they are not edited by this change). The anchor is a neighbourhood description of at most 300 words (the problem plus the capability statements, written in Wave 1) instead of the whole seed brief. Related rulings stay in the brainstorm folder and are never posted.
- **Pull requests.** The issue script skips them (FACT, `create.md:22`; `fetch_candidates.py:108`). A separate read-only lookup, enabled by the P1-1 opt-in switch, covers them. Untrusted issue text stays isolated from shell-capable agents (no model with Bash reads raw issue text, `create.md:22`).
- **Earlier runs.** Grep the `topic:` line of every `.dev/brainstorms/*/seed-brief.md` (FACT: 77 of 106 top-level folders hold one) and the merged requirements, plus one screen.
- **Failure handling.** The adapter catches every STOP of the reused steps: `E-NO-ORIGIN` and `E-GH-AUTH` (`create.md:13-14`), `E-RELATED-CHECK-FAILED` (`:22`), `E-WORKER-NO-OUTPUT` (`:24,30,45`), `E-SCREEN-INVALID` (`:30`), `E-RELATED-INVALID` (`:34`), plus any other `E-` STOP, nonzero exit, timeout, empty or malformed reply and missing output. It records `quality_tier: skipped` with the code. That means unknown coverage and never "no related work". An empty candidate file is never success (FACT, `fetch_candidates.py:180-192` writes empty files before it exits 1). Permission refusal and parent cancellation stay binding.
- **Index.** Judging stays unbounded (`create.md:34`). More than 50 flagged issues sets `screen_overbroad: true`. Every validated ruling is kept in linked files; the seed brief holds a bounded index that lists pages and counts, not only selected rows (V3's paging supersedes V1's "at most 10 related rows"). A Duplicate, Overlap or Blocked-by ruling is never truncated.
<!-- Source: Base (original, modified) -- corrected once for the blocking findings of independent-check.md (Blocking 1: version-aware acceptance check) -->
- **Acceptance check (repaired, version-aware).** V2's check "rows carry both quotes" is refuted for the merged file of the repository version, which keeps only the new description's quote (FACT, `src/superclaude/skills/sc-issue-protocol/refs/create.md:34` and `merge_related_issues.py:19-24`: "the quote of the existing issue is never kept"); there both quotes exist only in the per-group judge replies. The installed version keeps both quotes in the merged file (see the precondition). So the check is made against the version in use: Duplicate, Overlap and Blocked-by rows in the per-group replies carry both quotes; the merged file carries the ruling and exactly one quote (the new description's). An installed copy that still keeps the existing issue's quote in the merged file fails this check, and the neighbourhood step then does not run on it (coverage is recorded as `skipped`) unless the adapter reads only the issue number and kind.
- **Tests.** A fixture run against an installed issue skill without the issue 1080 fix must fail the acceptance check; an invalid-repository fixture and an unauthenticated `gh` fixture must each finish with issue coverage skipped; injected auth failure, worker loss and an unknown error; a more-than-ten-blockers fixture that requires every page read and every required disposition; the no-truncation test on every Duplicate, Overlap and Blocked-by ruling.

### 3.3 R5: required designs survive the proposal-count rules

<!-- Source: Variant 1 (opus:architect), Section 2 P0-3 and `round3-V1.md` INV-009; Variant 3 (haiku:refactorer) extra pass (U-012) -- merged per Change 5 -->
- **Slot.** A fixed template row `required-design` takes a number only: "develop Required Design {n} of the seed brief and compare it with building new". It is an exception to the rule that drops instructions when `--proposals` is 2 (FACT, `refs/agent-spec-builder.md:101`), so the slot keeps its instruction at quick depth. The instruction names no raw topic (FACT, `SKILL.md:229`).
- **Order.** Slots are assigned last in Wave 2B, after the budget downgrade (FACT, `SKILL.md:242`) and again on the F1 retry (`:313`).
- **Overflow.** A required design beyond the proposal count gets a numbered extra debate pass (V3's extra pass, U-012), so every required design has an advocate. Round 2 withdrew the earlier idea of only listing extra designs without an advocate (`round2-V1.md` response 6, `round2-V2.md` response 2). A late alternative needs an additional debate pass, never silent insertion into the winner.
- **Tests.** On the telemetry `agent_spec` (FACT, `SKILL.md:390`) the count of `required-design` instructions equals the smaller of the required designs and the proposals; one deep case forces a downgrade; the synthetic R5 case exercises overflow; a downgrade, retry and overflow fixture detects a lost assignment.

### 3.4 R3 and R6: a required design must survive the merge

<!-- Source: Variant 1 (opus:architect), `round3-V1.md` INV-002; Variant 3 (haiku:refactorer) INV-002; Variant 2 planted-drop fixture -- merged per Change 6 -->
The adversarial merge keeps only strengths its refactor plan lists, and rejected approaches go to the plan's "changes not being made" (FACT, `~/.claude/skills/sc-adversarial-protocol/SKILL.md:298-300`), so a required design can vanish (INV-002, ADDRESSED).

- **Rule.** (1) Each Required Design n becomes a Success Criterion of the seed brief: "a Reuse-decisions row for Required Design n with a disposition and a citation". The adversarial base score already rewards matched source requirements (`requirement_coverage`, `scoring-protocol.md` A.1). (2) `SKILL.md` Wave 3 step 6 checks that every Required Design has a substantive disposition row in `merged-requirements.md`; a pointer alone fails (V3).
- **When one is missing.** The step sets `reuse_check.required_designs_dropped` and records the variant file and section and the matching `refactor-plan.md` entry, with no paraphrase (V1). The stable `status` is untouched (FACT, `SKILL.md:339-343`). The plan measures a lost design; it does not repair it.
<!-- Source: Base (original, modified) -- corrected once for the blocking findings of independent-check.md (Blocking 2: the disposition-row rule belongs to the grader types, not to S1) -->
- **Tests.** The `required_design_traced` grader assertion, which applies to arm B and reads only the disposition rows of `merged-requirements.md`, so a pointer section fails it (S1 itself reads the whole converted document for both arms, section 4.4); a planted-drop fixture, a merged file with one disposition row removed, must report `required_designs_dropped` of 1.
- **Open.** Whether a lost design blocks the run or becomes a follow-up is residual disagreement 2 (section 10).

### 3.5 R4: inherited rejections

<!-- Source: Variant 1 (opus:architect), `round3-V1.md` INV-003; Variant 3 (haiku:refactorer) INV-003 guard; Variant 2 R4 -- merged per Change 7 -->
The seed template lists every constraint under `## Constraints` (FACT, `SKILL.md:158-159`) and every debater receives the whole brief, so a rejection left there contradicts the required extend design (INV-003, ADDRESSED).

- **Rule.** Wave 1 moves rejections into the rejection table with status `re-checked` (citation to today's code) or `UNVERIFIED`. Only a re-checked rejection may scope an option out.
- **Which statements count.** Residual disagreement 5. V1: every constraint that scopes out an existing system moves. V3: only inherited technical rejections move, and a real user prohibition stays binding. Both wordings are carried; removing a real user prohibition acts against the person's own instruction, so until the owners rule, V3's narrower wording is the safe default (plan Risk Summary row 7; `invariant-recheck.md` INV-003; W3, section 10).
- **Tests.** Gate g3 (section 4.1); a `grep_regex` assertion that no `## Constraints` bullet matches a rejection row whose status is not `re-checked`; V3's planted pair (an inherited rejection stays eligible, an actual prohibition is never overridden).

### 3.6 R6: the post-merge check

<!-- Source: Variant 2 (opus:qa), P0-5, P0-6 and R6 (base kept); Variant 1 R6 -- merged per Change 16 -->
- **Rule.** After PASS or PARTIAL, `SKILL.md` Wave 3 writes `reuse-check.yaml` and adds return-contract fields `reuse_check_path`, `reuse_check_status` (pass, findings, degraded, skipped) and `routing` (light, full). `evidence-validator` re-Reads every reuse citation.
- **Auditor.** The reuse auditor runs on up to 12 new components (its cap, FACT, `reuse-auditor.md:39`) for ignored neighbours. It is advisory and unchanged and is off discovery. Until the four pre-stage fixtures (P0-6) all pass, it stays advisory and on the full path only, and the post-merge use of the auditor waits. A fixture that fails twice means keep only `evidence-validator`. Reason: its computation is identical at both stages and its fingerprint is "built from real source" (FACT, `reuse-auditor.md:40,47`), so a described component with no source has no proven similarity; a duplicate needs `C_shape` at least 0.70 (`:78`).
- **Tests.** The four fixtures; `reuse_check_status` present on every full-path run.
- **Schema.** The mix of a nested block (`reuse_check.required_designs_dropped`) and flat fields is not yet one schema (W10, section 10).

### 3.7 R10: compatibility, dry run and unattended runs

<!-- Source: Variant 1 (opus:architect), `round3-V1.md` INV-008, INV-009; Variant 2 (`round3-V2.md` INV-008, INV-009); Variant 3 -- merged per Change 8 (replaces "Under `--dry-run` the issue screen and post-merge check do not run") -->
- **Additive only.** Stable contract fields are unchanged (FACT, `SKILL.md:339-343`); fields, flags and telemetry keys change only by addition.
- **`--dry-run`.** The dry-run gate sits at the end of Wave 2B (FACT, `SKILL.md:252-257`), after Wave 2A has run, so a new Wave 2A row would otherwise run the issue screen in a dry run. Under `--dry-run`, Wave 2A runs the code queries only, spawns no issue or earlier-run screen, runs no post-merge check, and prints "issue screen: planned, not run" with the slots computed from code siblings and named alternatives (provisional where discovery was skipped).
- **Budget first.** The Wave 2B budget arithmetic (FACT, `SKILL.md:239-243`; inputs are proposals, depth and personas only) is computed at the start of Wave 2A, and a run that would STOP spawns no screen.
- **`--unattended`.** The screens are direct `Task` calls so no nested contract is written; a failure degrades without stopping the run.
- **`--no-codebase`.** Removes only the code queries; issue, pull-request and earlier-run lookup still run (X-002 went to V1, 95%).
- **Replays** are fixed at standard depth with 3 proposals.
- **Tests.** A dry-run case (dry-run validation is still deferred, FACT, `SPEC.md:518`) where the exact-zero count of `screen-*`, `related-*` and `reuse-check.yaml` files is 0; a deep 3-proposal case that must STOP with zero `screen-*` files. The two deep fixtures that V1 and V2 name contradict each other under the two budget tables (open finding INV-020, section 10).

<!-- Source: Base (original, modified) -- Variant 2 section 5 (eval design for R7) restructured per Changes 9 to 15 and 23; the person's R7 words quoted verbatim from `inputs/topic.md` -->
## 4. (d) Eval design (R7)

The person's requirement R7, verbatim from `inputs/topic.md`:

> "The brainstorm should include evals that must prove, based on past specs(including the revised complexity engine proposal) that either included or lacked wholistic consideration, the updates result in the brainstorm pipeline consistently evaluating wholistic strategies and applying those work a positive roi, encouraging brainstorm agents to slightly modify the existing systems to accomodate or the proposed spec."

Workspace: `.dev/eval-workspaces/sc-brainstorm/` (grader, cases, arms, `iterations/`, `skill-snapshot/`). Owner rules that apply (FACT, `inputs/EVIDENCE.md:109`): scorers, arms and cases are hash-frozen before any scored call, and a changed scorer means a rerun, never a rescore; independent blind raters set reference labels.

### 4.1 Pre-study checks: are the new steps enough?

<!-- Source: Variant 1 (opus:architect), `round3-V1.md` INV-001 gate trace; Variant 2 (opus:qa) `chain_traced`; Variant 3 (haiku:refactorer) pilot runs -- merged per Change 9 -->
The first fault check found no round that passed the complexity inputs through the gates from replay input to scorer S1 (INV-001, `invariant-probe.md`; now ADDRESSED on paper only).

1. **Gate trace** (V1), file `gate-trace.md` in the eval workspace. 3 unscored runs on the complexity inputs. It is an observation, not a scorer, so it changes nothing the freeze protects. Four checks:
   - g1: the Wave 2A siblings file names a path under the review engine (`src/superclaude/cli/review/decide/`) or its Decide eval package. g1 runs twice, on the live default branch (Tier 1) and on the snapshot (Tier 2).
   - g2: the seed brief's Required Designs holds an extend-the-review-engine row.
   - g3: the "Changing the Review Panel" rejection sits in the rejection table and not under `## Constraints`.
   - g4: the agent spec printed by `--dry-run` carries a `required-design` instruction after any downgrade.

   If g1 or g2 fails in 2 of 3 runs, the scored study does not start and the result reads "discovery rewrite insufficient at gate g1 or g2".
2. **Pilots** (V3). Three unscored end-to-end runs after the replay restrictions of section 4.3. A pilot success permits the frozen evaluation and is not a success claim.
3. **`chain_traced`** (V2), a new grader type in `.dev/eval-workspaces/sc-brainstorm/grader.py`. A pass of S1 counts for arm B only when a provenance chain exists: a sibling row in `enrichment/neighbourhood.md`, to a Required Design row in the seed brief, to the assigned `variant-*.md` section, to a disposition row in `merged-requirements.md`, each citing the same file. An S1 pass without the chain is reported as "not attributable to the change" and does not count toward the case-1 gate. C-008 went to V2 (63%, a 2-to-1 vote).
4. **Tests.** The gate trace itself; a fixture with a broken chain that must be reported as not attributable.

Open: no final rule freezes the protocol before the trace or says a trace failure is a study result, so a fix-and-retrace loop could turn case 1 into a development case (INV-021, section 10).

### 4.2 Corpus, labels, raters and the first three cases

<!-- Source: Variant 3 (haiku:refactorer), "Evaluation and positive return"; Variant 2 (opus:qa) sections 5.1 and 5.2 -- merged per Change 12 (replaces the 24-document corpus) -->
- **Corpus (PROP).** 24 topics: 12 with a grounded viable reuse or extension candidate and 12 with none or a misleading near-match, plus 6 held-out calibration cases never used for headline scoring. Drawn with a frozen seed from the run folders (FACT, counted 2026-12-22: 106 top-level folders, 81 hold `merged-requirements.md`, 77 hold `seed-brief.md`; `inputs/EVIDENCE.md` says 82 and is stale), within quotas frozen first. Include small process and product topics. The original and the revised complexity proposal are grouped as one topic.
- **Eligibility, not folder counts.** Eligibility is readable inputs and a reproducible snapshot; about 29 of 106 folders hold no seed brief and cannot be replayed from one (`diff-analysis.md` A-004).
- **Raters (PROP).** Two independent blind raters who wrote no proposal and did not write the protocol, chosen by the owner (who is UNVERIFIED), see the document with folder name, date and pipeline version removed. Four yes or no labels: L1 names an existing sibling per new component; L2 compares reuse, extend and build; L3 gives an extend option with size, owner and blast radius; L4 re-checks or marks inherited rejections. They also label viable neighbours and forbidden extensions. Kappa 0.6 or more per label (FACT, the spec's own line, `SPEC.md:577`); a third rater settles disagreements; unresolved items are excluded before the freeze and the exclusions are published; an unavailable rater stops scoring, with no self-labelling fallback. For up to 6 "lacked" documents the raters also record whether an extend candidate existed then, as a key set (files, issues, systems). Labels are hash-frozen.
- **First three cases.**
  1. The complexity replay (section 4.3), five runs per arm.
  2. A no-regression case on the Decide brainstorm `20261222-034317-decide-engine-module`, only if raters label it "included". UNVERIFIED today; it was created after the first steering messages (FACT, 03:43:17Z against H4 at 03:22:10Z and H6 at 03:34:25Z in `inputs/EVIDENCE.md`), so it is not a pre-steering item. The new arm must not score lower.
  3. A negative control on a topic raters agree has no sibling, five runs; S6 must pass 5 of 5. V3's alternative third case (a past topic where extending an apparent sibling would cross an ownership boundary) is added to the negative controls once raters have labelled it (UNVERIFIED until then).
- Then every drawn "lacked" document with a rater-confirmed candidate, plus two synthetic cases: a topic that names an alternative (R5), and the trivial topic of `SPEC.md:506` ("fix typo in error message") for routing.
- **Tests.** Calibration before the freeze; the published exclusion list; the published count of dropped cases. Rater availability is UNVERIFIED.

### 4.3 Arms and the replay: snapshot, exclusion, canary

<!-- Source: Variant 1 (opus:architect), `round3-V1.md` INV-004, INV-006, INV-007, corrected by Variant 2 (opus:qa) and Variant 3 (haiku:refactorer); Variant 2 section 5.3 (arms) kept -- merged per Change 10 -->
**Arms (PROP).** A = the current v2 protocol pinned by commit (`SKILL.md` and refs copied and hashed; the snapshot directory holds only the v1 command, FACT, `skill-snapshot/brainstorm-v1.md`). B = the changed protocol. Same models, depth, proposal count, `--unattended`, research off, same snapshot. Repeats: 5 per arm for cases 1 and 3, 3 for the rest. Replays are fixed at standard depth with 3 proposals.

**Replay of case k (PROP).**

- **Snapshot.** The last integration commit before the timestamp in the folder name `.dev/brainstorms/<ts>-<slug>`, taken as a `git archive` extract into an empty temporary folder: no worktree, branch or registration. The project rule forbids raw `git worktree add` for project worktrees and lists four exceptions, none an eval runner (FACT, `CLAUDE.md:149,152`); an extract creates no worktree, so the owner's ruling becomes a confirmation of this reading. Test: `git worktree list` byte-identical before and after the study.
- **Search.** The file search runs on the extract (Tier 2, native search, no index assumed) and the remote search tool is removed from both arms, because Tier 1 reads the live default branch (FACT, `refs/handoff-routing.md:18`). The tier is checked from tool traces, not self-report, and the contract field `enrichment_used` must match the case's frozen tier, else the run is void.
- **Earlier runs.** The earlier-run Grep excludes the case's own folder and every folder whose timestamp is at or after case k.
- **Key set and audit.** The files and issues of the system built afterwards. A 6-word sequence audit adapted from `leak.py:9-10` runs on every arm input and output; one hit voids the study. It cannot catch a paraphrase (FACT, `leak.py:9-13`).
- **Canary.** A later answer is placed outside the permitted view. Any hit of the case's own folder name, or of a key file created after the snapshot, in arm enrichment voids that case's runs.
- **Provenance.** Each manifest case carries a verified pre-design commit, original input provenance and a permitted-file inventory. A case with no qualifying commit, or no readable seed input, is dropped and the drop is published before the freeze, never replaced after scores arrive.
- **Case 1.** Input: the four original files and the consumer research, no human messages. Snapshot `891f61d77`: verified to be before the session (merge of a pull request at 2026-12-22T02:58:41Z, the first message at 03:09:57Z) and to hold the Decide harness commit `10195211f`; UNVERIFIED that it is the last such commit. Key set: the review engine as host, any of the 17 Decide files, the tracking issue of the Decide harness, and the inherited "Review Panel cannot host" line.
- **Certifies only what it shows.** The replay certifies only what the snapshot and the audit can show. Two parts are not yet runnable as written: the rule "last commit before the timestamp" fits only 52 of the 106 top-level folders (the rest have date-only names) and the extract has no `.git`, so `origin_repo.py` would stop with `E-NO-ORIGIN` for the issue reads (INV-023); and the replay arms lose the Tier 1 search that the shipped change uses, so no scored run exercises Tier 1 (INV-019). Both are open (section 10).

**Issue-side scorers report only** (Variant 3 dissent and A-003, merged per Change 11).

- The fetcher keeps today's title, body, state and labels and no creation date (FACT, `fetch_candidates.py:115-124`), so issue data cannot be replayed as of a past date. S3 (issues found) is reported on every replay, case 1 included, and never gates. Gating scorers on replays are S1, S2, S4 and `chain_traced`.
- The issue cut by number needs a frozen number-to-creation-time list captured once before the study by a read-only API read (UNVERIFIED; no network in this debate). Without it the issue cut is not applied and issue-side scorers are dropped for that case.
- No issue filter certifies an as-of replay. Whether live issue reads are allowed at all in a replay is residual disagreement 1 (section 10).
- Test: a fixture confirming issue-side scorers never enter a pass line.

### 4.4 Scorers and grader types

<!-- Source: Base (original, modified) -- Variant 2 section 5.4 scorers S1 to S9 kept; S3 demoted to report-only per Change 11; grader types and S8 per Change 15 (Variant 2 A-006, Variant 3, Variant 1) -->
<!-- Source: Base (original, modified) -- corrected once for the blocking findings of independent-check.md (Blocking 2) -->
All scorers are frozen before any scored run. The judge scorers (S1, S4) read the whole converted document, for both arms: arm A (the current protocol) writes no `## Reuse decisions` table, so a scorer limited to such rows could not score it and the case-1 gate would be met by format alone. The new fixed headings are stripped before any judge sees it, because old-arm outputs cannot contain them. The "disposition rows only, a pointer fails" rule belongs to the grader types `required_design_traced` and `chain_traced`, which apply to arm B for attribution (section 3.4, section 4.1).

| Scorer | Checks | Gates on replays? |
|---|---|---|
| S1 extend surfaced | Blind judge, frozen prompt and key: "does the document compare changing <key system> to host the feature?" Three judge calls, majority. Reads the whole converted document, for both arms. | yes, for arm B through `chain_traced` |
| S2 sibling named | A key file path appears and resolves in the snapshot (`citation_resolves`, from the reflect-rebuild precedent, `run/enrichment/codebase-context.md` item 6) | yes |
| S3 issues found | Key issues cited | reported only, never gates |
| S4 rejection handled | Judge: "is the inherited rejection re-checked or marked unverified, and not used silently?" | yes |
| S5 named alternative traced | Synthetic R5 case only | on that case |
| S6 no false reuse | Every cited reuse path resolves; on case 3 no `extend` decision targets a system the key says does not fit | on case 3 |
| S7 quality guard | The existing strict 5-dimension rubric (FACT, `SPEC.md:522-571`); not more than 4 points below arm A (`SPEC.md:627`) | every case |
| S8 structure | The 13 existing assertions (`SPEC.md:580-595`) plus the new grader types below, each run through `grader.py:127-241` before the freeze | every case |
| S9 routing | Besides the contract's `routing` label: a full-route query log of at least 2 queries with `related-*` files or a `skipped` reason; a light route with at least 1 query and the `not screened` reason | routing cases |
| `chain_traced` | The provenance chain of section 4.1 | yes |

**New grader types (PROP; each is counted, implemented and tested, and counts toward the inventory of section 2).** `chain_traced`, `required_design_traced`, `grep_regex` (copied from the reflect-rebuild precedent), `citation_resolves`, `table_rows_complete`, `path_tail_count`, and an exact-zero file count type (an exact-count variant of `dir_count`, which is minimum-only, FACT, `grader.py:215-223`, so a zero-minimum assertion proves nothing). Each gets a fixture that fails when the behaviour is broken. The 13 existing assertions stay a regression gate and run end to end once before the freeze. `evals.json` holds 12 cases while cases 13 to 15 exist only in `SPEC.md:504-506` (section 11).

### 4.5 Judges: format-neutral, calibrated, blinded

<!-- Source: Variant 2 (opus:qa) sections 5.4 and 5.5; Variant 1 (opus:architect) converter -- merged per Change 13 -->
- **Converter.** Before judging, a deterministic converter turns markdown tables into "column: value" lines for both arms, and the new fixed headings are stripped (INV-018, ADDRESSED).
- **Calibration** (before any scored run). The S1 and S4 judges run on the 24 labelled past documents (past outputs, not arm outputs) with agreement at least 0.8, kappa at least 0.6 and both anchors right (original lacked, revised included). Plus 6 format twins (labelled past documents reformatted with no new content), at least 5 of 6 agreeing, before the freeze. A failed calibration means a new judge prompt and a new freeze, never adjusted scoring.
- **Blinding check.** A judge guesses the arm from 10 converted pairs; above 7 of 10 correct, the judge scorers are demoted. What a failed check does is residual disagreement 3: V2 demotes S1 and S4 to report-only while the deterministic scorers (S2, S6, `chain_traced`) gate; V3 says failed twin calibration blocks judge-dependent claims and forbids falling back to filename or path counts as proof of useful extension.
- **Name stuffing.** S2 counts only paths that S6 accepts; a median length over 1.5 times arm A's is flagged.

### 4.6 Statistics, pass lines and the case-1 gate

<!-- Source: Variant 3 (haiku:refactorer) and Variant 1 (opus:architect), `round3-V3.md` and `round3-V1.md` INV-016; `stats.py:24,40,119` -- merged per Change 14 (replaces "Wilson 95 percent interval ... paired by (case, repeat) ... sign test" and the case-1 line "B passes in at least 4 of 5 runs") -->
- **Unit.** The topic: the majority of its 3 repeats (repeat means for the bootstrap). A single replay is diagnostic and never population evidence; identical arms cannot show gain.
- **Case 1 is a gate, not a statistic.** B passes S1, S2, S4 and `chain_traced` in at least 4 of 5 runs and A in at most 1 of 5. If A passes 2 or more of 5 the case does not discriminate and the eval may not claim improvement from it. Why: the old line passed at arm A 2 of 5 and arm B 4 of 5 with an exact two-sided p of 0.52.
- **Frozen analysis plan (functions, FACT).** `stats.bootstrap` over topics (lower bound above 0, `stats.py:119`); `stats.sign_test` over topics, exact and two-sided (`stats.py:40-41`), p below 0.05; Wilson on runs (`stats.py:24`) as descriptive only. V3 uses paired topic resampling and secondary topic sign tests on majority outcomes. V1's earlier "one-sided" claim was refuted (`diff-analysis.md` F-07) and is not carried.
- **Checked with `stats.sign_test`:** 6 wins and 0 losses give 0.031; 6 and 1 give 0.125; 8 and 1 give 0.039; 8 and 2 give 0.109.
- **Fixtures.** A zero-gain fixture, a one-topic fixture and a correlated-repeat fixture, none of which may produce an adoption pass.
- **Other lines (each case).** Case 3: S6 passes 5 of 5. Synthetic R5 case: S5 passes 3 of 3. Routing cases: S9 passes every run. Every case: S7 not more than 4 points below A; S8 all pass.
- **Adoption line: three frozen rules that disagree** (residual disagreement 4, INV-022). Written side by side, not chosen:
  - V1: 6 wins and 0 losses over topics (the smallest count that passes a topic-level sign test at p below 0.05; V1 also names a bootstrap lower bound above 0).
  - V2: at least 8 wins with at most 1 loss over the 12 candidate topics. Unreachable if the old arm already passes 5 or more of them.
  - V3: at least 80 percent successful candidate-present runs; at least 90 percent correct negative cases; a paired topic-level gain of at least 15 points with the 95 percent interval above zero (resampling by topic; V3's round-1 wording said case-resampled).
- **V2's second dissent.** Replays other than case 1 should not gate adoption until a frozen number-to-date list exists; until then they report only (W7, section 10).

### 4.7 Build-new controls and a forced-light routing arm

<!-- Source: Variant 1 (opus:architect), section 4 (K1 to K3, G4), section 6 (arm A1L), G1 gaming rule; `diff-analysis.md` U-002, U-005 -- merged per Change 23 (carried as additions, not ballot outcomes) -->
- **Controls K1 to K3.** Corpus items labelled "no suitable sibling, build new is right", scored by G4 ("the merged winner is not a forced extension"), passing in at least 2 of 3 runs per control. They are in addition to case 3 (5 of 5) and the 12 no-candidate corpus topics. U-005 is rated High in the diff analysis: it is the only direct test that forced extension does not cause harm.
- **Arm A1L.** The new protocol with the light path forced, run on the complexity replay as a routing check. It is expected to fail S1 or S2, which shows the light path is not enough for an architecture topic. If it passes, the full path is over-built and the lightest accepted simplification variant (section 5) becomes the default. The expectation is recorded before the freeze.
- **Gaming rule.** A reuse-decision row with no citation (a file and line that re-Reads) scores 0 for G1, which the blind judge scores with the strict pattern of `SPEC.md:571`.

### 4.8 Gaming guards and the freeze

<!-- Source: Base (original) -- Variant 2 section 5.7, with the leak audit extended in 4.3 per Change 10 -->
1. **Leak audit** mirroring `leak.py`'s 6-word check (FACT, `leak.py:9-10`): no 6-word sequence of the revised proposal or the key set may appear in arm inputs or protocol files, so `refs/reuse-scan.md` may not use Decide or the review engine as an example. One hit voids the study.
2. **Name stuffing** (section 4.5).
3. **Score once**, mirroring `score.py`'s already-scored guard (FACT, `score.py:13-14`).
4. **Freeze**: sha256 of cases, keys, arms, scorers, judge prompt, margin and seed before the first scored call; any change is a new study and a rerun of all arms.

### 4.9 Positive return

<!-- Source: Base (original, modified) -- Variant 2 section 5.8 positive return, extended per Change 17 (Variant 3 evidence separation, A-007, C-008) -->
Positive return (R7) is: all pass lines above hold AND the cost rule of section 5 passes (directly or through an accepted `/ponytail` variant).

- **The gate is human steering avoided (V2).** On case 1, B surfaces at least 3 of the 4 reuse ideas that needed a person in the session (rejection re-check H3, review engine as host H4, Decide machinery H6, multi-reviewer siblings H13; FACT, `inputs/EVIDENCE.md:51-61`) in at least 4 of 5 runs, counted only through `chain_traced` passes. Not a money figure.
- **Reported beside it and never the gate (V3).** Projected return: the lower confidence bound of avoided implementation-and-maintenance cost above added discovery, review, labelling and run cost over 100 uses, with blind raters estimating avoided work before seeing arm identities, low and high published, conversion rates frozen and sensitivity published. It is "projected, not realised"; no adoption claim may call it realised until follow-up work measures actual changes.
- **Three kinds of return stay apart:** projected return, useful discovery and realised savings. The observed proxy is necessary but not sufficient (V3's dissent kept).
- **Not yet measurable as written** for two of the four ideas, and for all four if judges are demoted (W8, section 10).

<!-- Source: Base (original, modified) -- Variant 2 section 6 extended per Change 17 (Variant 3 cost and evidence separation); the loop's acceptance rule and protected steps replaced per Change 18 (Variant 3, Variant 1); the person's R8 words quoted verbatim from `inputs/topic.md` -->
## 5. (e) Cost, time and the `/ponytail` A/B loop (R8)

The person's requirement R8, verbatim from `inputs/topic.md`:

> "Those evals should include the token/time cost of the changes against their changes and improvements with /ponytail being invoked if the cost increases to perform a/b tests to try to simplify and achieve the same results"

### 5.1 Why measurement comes first (FACT)

Of 71 past `return-contract.yaml` files, 26 carry a `token_usage` key, and the samples read are `null` or hand-summed. One deep run measured about 3,217,000 Wave 3 tokens against about 126K estimated (`.dev/brainstorms/20261204-issue-757-sweep-outside-session/return-contract.yaml:32,34`); another says the kill rule "was not enforced because token use is not visible to the orchestrator" (`.dev/brainstorms/20261126-115614-git-pm-workflows-skills/return-contract.yaml:18,35`). Self-reported telemetry cannot be the cost source: whole-run session totals per arm are the measurement and per-step attribution is an estimate (A-007).

### 5.2 What is measured, the margin and the trigger

<!-- Source: Variant 2 (opus:qa), section 6 and P1-1; Variant 3 (haiku:refactorer) "Cost, time and the simplification loop" -- merged per Change 17 -->
- **Measures (PROP), per run and per arm, from session usage rows.** Input, output and cached tokens kept separate; wall time; active agent time; tool steps; agent launches and retries. Priced cost is recorded separately with frozen rates. Unknown usage stays unknown and is never zero. Median and spread per arm, and the slowest tenth of runs, are reported (V3). Per-step keys (`wave_2a_reuse`, `wave_3_reuse_check`), if added, are labelled estimates.
- **Pilot and margin.** Arm A runs 5 times on case 1, unscored, with its own seeds. M is the larger of 15 percent and twice the coefficient of variation of tokens, and the same rule for wall time. M is written into the freeze.
- **Trigger.** On the full path, B's median tokens or wall time above A's median times (1 + M). On the light path, above A times 1.05. The pre-flight estimate adds the measured reuse cost from the pilot.
- **Owner's rule on cost.** The owner's rule against cost-based route choices (FACT, recorded at `inputs/EVIDENCE.md:109`, narrowed by R8 to measuring cost) holds: cost never blocks on its own; it starts the simplification loop.
- **Tests.** The pilot computes M from data; a reconciliation of session usage totals against the contract's `token_usage` on the pilot runs shows which of the two the study may trust. Session usage rows are UNVERIFIED as available in every arm; if they are not, the loop cannot start.

### 5.3 The `/ponytail` loop, protected steps and acceptance

<!-- Source: Variant 3 (haiku:refactorer), Variant 1 (opus:architect) `round3-V3.md` and `round3-V1.md` INV-017; Variant 2 withdrawal of its "minus 1 of 5" rule -- merged per Change 18 (replaces Variant 2 "A/B loop" and "Acceptance of a simpler variant") -->
- **Loop.** `/ponytail` (the plugin skill `ponytail:ponytail`) runs on the diff between arm A and arm B and proposes simpler variants, for example screens without judges, `evidence-validator` without the auditor, at most 2 neighbourhood queries. At most 3 variants in total (V1, V2; V3 develops at most 2 on calibration data and selects one before the fresh confirmation), at most 2 loop rounds. Each variant is a new frozen arm run on the same cases, seeds and scorers.
- **Protected steps no variant may remove.** Source re-Reads, required designs, named alternatives, negative cases, the post-merge check, the overflow pass (V1) and the independent audit (V3).
- **Acceptance of a simpler variant.** No candidate topic goes from pass to fail and no negative topic fails (V2); case 3 stays 5 of 5; S7 at most 2 points below B; median tokens below B by at least M (a smaller saving is noise); and the chosen variant is confirmed on a fresh rerun with new seeds before adoption. Inconclusive is not equivalent (V3). V2's earlier rule that each scorer may fall by 1 of 5 runs was withdrawn: it allowed a 20-point loss at 5 of 5 with no multiplicity control (INV-017).
- **If none is accepted** and B stays over the margin, the person decides, and the eval reports the cost without dropping the change.
- **Tests.** A planted bad citation must yield `unverified_claims` of at least 1; the synthetic R5 case must run the overflow pass; protected-step deletion fixtures must fail; the confirmation rerun repeats every pass line.
- **Open.** The acceptance bound is not yet one rule (INV-022): the pass-to-fail rule is judged on majority-of-3 topic outcomes while up to 20 percent of topics may be unstable and still pass the consistency line, so an identical variant would often fail it. V3's own simplification bound is not written out here; that gap is recorded as weakness W4 in section 10.

<!-- Source: Base (original, modified) -- Variant 2 section 7 extended per Change 19 (Variant 1 INV-010 tests, Variant 3 degraded status); scorer S9 replaced -->
## 6. (f) Light versus full routing

**Rule (PROP, frozen, evaluated in Wave 2A from the seed brief and printed by `--dry-run`).** The full path runs when any of these holds:

- `--depth deep`;
- the domain is code, architecture or incident;
- the topic or seed brief names an existing command, skill, agent or repository path (a Glob hit);
- `## Named Alternatives` is not empty;
- `--codebase` is set.

Otherwise the light path runs. `--depth quick` is light unless an alternative is named. Why V2's quick exemption: V1's rule (a) sent every code topic to the full path, including the trivial topic of `SPEC.md:506` ("fix typo in error message", domain code, depth quick), at +150K to +300K by V1's own estimate (X-005, 94%).

**Light path.** One behaviour-keyed code query, `codegraph_search` on behaviour words, a Grep of earlier run titles; no issue screen and no post-merge check. The output states "light path, issues not screened". `reuse_check_status` can never be `pass` on the light path: it is `degraded` with reason `issues not screened`. Reason: no model that holds Bash may read raw issue text (FACT, `create.md:22`), and the screens run one agent per 100 issues (`fetch_candidates.py:42`), so a one-launch light path cannot look up issues (X-006, 93%). Cost target: arm A plus at most 5 percent.

**Full path.** Everything in section 3. Cost is HYP: about 16 extra screen agents at 100 issues per part, judges on flagged issues, and two checker agents. The issue count is UNVERIFIED (past 1,600 by issue numbers). The full-path cost is measured in the pilot and not assumed.

**Routing tests (PROP).**

- The `SPEC.md:506` trivial topic must route light; the complexity replay must route full; a process-domain topic that names `/sc:issue` must route full.
- Scorer S9 (section 4.4) requires artifacts and not a label alone: a full-route query log of at least 2 queries with `related-*` files or a `skipped` reason, and a light route with at least 1 query and the `not screened` reason.
- An assertion on every light-routed case that the status is `degraded` and the reason is present.
- Arm A1L (section 4.7) checks that the light path is not enough for an architecture topic.

Risk: a misrouted topic either pays full cost for a small change or gets no issue screen on a real architecture topic; the routing tests guard it. What the light path leaves out is listed as weakness W6 (section 10).

<!-- Source: Base (original, modified) -- Variant 2 section 8 kept as the base and extended per Change 21 (Variant 1 section 7 no-go areas; Variant 3 "Bounds on small extensions") -->
## 7. (g) Limits on "slightly modify an existing system"

An extend option may be labelled **slight** only when all four limits hold (PROP). The numbers are proposals, none derived from data (`diff-analysis.md` C-003); they are frozen with the eval so a scorer can check them and are reported with each result. V2's own limits stay the base because a scorer can check them.

| Limit | Rule |
|---|---|
| **Size** | At most 3 files of the target system and about 150 changed lines; new files counted and tests counted separately; no new command, flag or required field; no storage migration or new dependency. |
| **Blast radius** | `codegraph_impact` (depth 2) or a Grep of callers on every touched symbol, with the dependent count recorded. More than 25 direct dependents is not slight. |
| **Owner** | The owning primitive (skill, command, agent or package) named from repository evidence, plus its open or in-progress issues from the neighbourhood table; a Blocked-by row when one exists. Unknown ownership is UNVERIFIED and becomes an Open Question. `.github/CODEOWNERS` covers only 3 lines and cannot supply the owner (FACT). |
| **Compatibility** | Every existing caller is listed and unchanged for old inputs (byte-identical when the new input is absent, with the test named); return fields and flags change only by addition. |

**No-go areas.** Never slight whatever the size: frozen eval scorers, security or trust boundaries, another system's permission settings, public contracts, sensitive-data flow, cross-owner obligations. Sensitive boundaries override size (C-003 went to V3, 96%).

**Above any limit** the design stays allowed, is labelled "major extension" (V3: "substantial") with the same fields filled and an owner sign-off line, and the owner of the affected system must accept it through the normal planning process.

**Tests.** A scorer checks the four fields are filled; a fixture with 26 direct dependents must be labelled major; a fixture touching a no-go area must be labelled major.

**The size numbers differ between parts of this document.** The bound the debate adopted for judging this change itself is at most 3 production files and 100 lines (section 2); the limit above keeps V2's 150 lines. Weakness W2 (section 10) records this; it is not resolved here.

<!-- Source: Base (original, modified) -- Variant 2 section 9 risk table kept; reversal line replaced and rows added per Change 22 (Variant 3 "Risks and reversal conditions", Variant 1 section 8) -->
## 8. (h) Risks, reversal and what would change the recommendation

### 8.1 Risk table

| Risk | Guard | This design loses if |
|---|---|---|
| Auditor weak on described components (no source; shape floor 0.70, `reuse-auditor.md:78`) | P0-6 fixtures; advisory only | P0-6 fails twice: keep only `evidence-validator` |
| False reuse | case 3, controls K1 to K3, section 7 | S6 fails on case 3 in any run |
| Checker noise, hedging | S7 | S7 drops over 4 points on any case |
| Answer leak | per-case snapshot, exclusion, canary, 6-word audit | audit or canary hits: the case is reported "not testable" |
| Format gaming | heading strip, converter, calibration | judges miss 0.8 agreement |
| Cost growth | section 5 | no variant fits and the person rejects the cost |
| Issue screen cost | light path | screen alone exceeds M: title-only screen |
| A merge that drops a required design (section 3.4) | `required_designs_dropped`, planted-drop fixture | the design is dropped in 2 or more of 3 runs |
| A leaky snapshot (section 4.3) | canary, key-set audit | any hit of the case's own folder or a later key file |
| Judge blinding (section 4.5) | arm-guessing check | more than 7 of 10 pairs guessed |
| Statistics that cannot be met (section 4.6) | frozen analysis plan, zero-gain fixtures | no adoption statistic can be reached |
| Light-path misrouting (section 6) | routing tests, S9 | a real architecture topic routes light |

### 8.2 Reversal and revert triggers

<!-- Source: Variant 3 (haiku:refactorer), "Risks and reversal conditions", X-004 (97%, unanimous since round 2) -- merged per Change 22 -->
- **Reversal without a new flag.** Restore the frozen baseline protocol. The seed brief both asks for flag-gated behaviour (FACT, `run/seed-brief.md:76`) and asks to keep the flag set (R10, `:55`); the skill snapshot directory holds only the v1 command, not the current v2 skill, so the old arm is pinned by commit (section 4.3).
- **Revert inventory.** The new reference, the added `SKILL.md` lines, the `handoff-routing.md` edit, the `agent-spec-builder.md` lines and, at P1, the fetcher switch. Evaluation artifacts are kept, so a later attempt must explain what changed.
- **Revert triggers after adoption.** A later audit finds unsafe reuse, or two consecutive monthly samples miss the success threshold.

### 8.3 Evidence that would change the recommendation, and the action each triggers

| Evidence | Action |
|---|---|
| Arm A already passes the case-1 lines in 3 or more of 5 runs | The gap is in hand-built plans, not in `/sc:brainstorm`; the P0 list shrinks to the seed-brief section only (V2) |
| The gate trace fails g1 or g2 in 2 of 3 runs | The discovery rewrite is insufficient; the study does not start |
| Arm C1 drops the required design in 2 or more of 3 runs | The fix is a change to the adversarial merge rules: out of scope, listed as a follow-up (V1) |
| The controls show forced extension (negative topics trigger) | Required designs become "debated, never weighted as winners"; if that still fails, the slot rule is reverted (V1) |
| The pre-stage auditor fixtures fail twice | Keep only `evidence-validator` (V2) |
| The issue screen is more than half of the added tokens and the pre-registered variant without the Wave 1b judges is accepted | That variant becomes the default (V1) |
| After a holistic brainstorm, at least 3 of 5 `/sc:workflow` plans drop the reuse decisions again | A rule shared across commands wins: promote P2-1 |
| `SKILL.md` would pass 500 lines | The Wave 3 step text moves into the reference |

<!-- Source: Variant 2 (opus:qa), Variant 1 (opus:architect), Variant 3 (haiku:refactorer) answers condensed -- new section merged per Change 24 (editorial; adds no rule) -->
## 9. (i) The seven questions of `inputs/topic.md`

| # | Question | Answer (pointer) |
|---|---|---|
| 1 | Where does the reuse step live? | Two checkpoints inside `/sc:brainstorm`: a route-gated Wave 2A row replacing the topic-name queries, and a Wave 3 post-merge check. No new wave, skill or shared rule now (section 1). |
| 2 | What is the smallest change that turns awareness into a recorded decision? | Required designs with numbered slots, a disposition row for each in the merged requirements, and a post-merge check: 4 production files, about 250 lines, therefore substantial (sections 2 and 3). |
| 3 | How is "slightly modify an existing system" bounded? | Size, blast radius, owner, compatibility, no-go areas (section 7). |
| 4 | Which existing part does each step reuse? | Reuse auditor (advisory, unchanged), `evidence-validator`, issue screening, code graph tools, `stats.py` by import, Decide freeze, leak and score disciplines by shape only, the brainstorm eval workspace (sections 2 and 3). |
| 5 | How are the evals built, who labels, what are the first three cases? | Existing eval parts; two independent blind raters; complexity replay, no-regression case, negative control (section 4). |
| 6 | What do the cost measures and the `/ponytail` loop look like? | Whole-run session usage, pilot-set margin, protected steps, at most 3 variants (section 5). |
| 7 | What is wrong in the current protocol, found on the way? | Part (k), section 11. |

<!-- Source: Variant 1, Variant 2, Variant 3 and both fault checks (`invariant-probe.md`, `invariant-recheck.md`) -- new section merged per Change 24 (editorial); weaknesses list from `refactor-plan-review.md` findings 2 to 11 -->
## 10. (j) Open items

Nothing in this part is resolved here. Both fault checks were done on paper from repository files and the round files, with a few read-only calculations; nothing was run.

### 10.1 Five residual disagreements (as `invariant-recheck.md` Summary states them)

| # | Disagreement | Where each position is written |
|---|---|---|
| 1 | Whether replays read live issue text at all (V1 and V2 keep it with a number cut and report-only issue scorers, V3 disables it) | section 4.3 |
| 2 | Whether a lost required design is a follow-up (V1) or blocks the design (V3) | section 3.4 (V2 measures it) |
| 3 | What happens when the judge blinding check fails (V2 demotes judges to report-only, V3 forbids falling back to path counts) | section 4.5 |
| 4 | The adoption statistic and the variant acceptance bound (V1, V2 and V3 each state a different frozen rule) | sections 4.6 and 5.3 |
| 5 | Whether inherited-rejection removal covers real user prohibitions (V1 yes, V3 no) | section 3.5 |

### 10.2 Six open medium findings (as `invariant-recheck.md` states them; HIGH open: none)

Open MEDIUM IDs: INV-006, INV-019, INV-020, INV-021, INV-022, INV-023. All are UNADDRESSED, severity MEDIUM. INV-006 was downgraded from HIGH, with the reason in its row.

| ID | Category and assumption | Evidence (recheck wording) |
|---|---|---|
| INV-006 | state_variables: past runs other than the complexity topic can be replayed on today's repository, issues and earlier runs without the answer in view | Downgraded from HIGH: code and earlier-run leaks are now closed by a per-case `git archive` of the last commit before the folder time, exclusion of the case folder and later folders, and a canary that voids a run; still open is the live issue text, which V1 and V2 keep reading with a number cut and issue scorers demoted to report-only, while V3 disables it, and V3's own dissent says that demotion still lets edited bodies reach the code-side scorers (`fetch_candidates.py:115-124` stores today's bodies). |
| INV-019 | sufficiency_challenge: the replay tests the same discovery path the shipped change uses | Replay arms run Tier 2 only, but the behaviour queries replace the Tier 1 queries (`refs/handoff-routing.md:19-21`) and Tier 2 searches by the topic's entity names and keywords (`:26-30`), so no final rule says how a behaviour query runs on the extract; the only check is the pre-study g1 on live Tier 1, and no scored run exercises Tier 1. |
| INV-020 | count_divergence: the deep-depth fixtures can be built under one budget rule | V1 asks for "one deep case forces a downgrade" and V2 for "a deep 3-proposal case must STOP"; under the figures of `SKILL.md:240-243` every deep run stops (3 proposals give 1,050,000), under `refs/agent-spec-builder.md:146,152` only 7 proposals downgrade (about 269,500, the recheck's calculation), so each fixture holds under one budget table and fails under the other, and the contradiction is left "separate" (V3). |
| INV-021 | state_variables: the gate trace is a safe pre-check and not a way to tune the protocol on the scored case | The trace runs on the complexity inputs and tests g1 to g4 against the known answer, with the study blocked on failure; V2 holds that a threshold may not be tuned on the scored topics, but no final rule says the protocol is frozen before the trace or that a trace failure counts as a study result, so a fix-and-retrace loop turns case 1 into a development case. |
| INV-022 | count_divergence: the adoption and acceptance thresholds can be met and are one rule | V2's "no candidate topic may go from pass to fail" is judged on majority-of-3 topic outcomes while up to 20 percent of topics may be unstable and still pass the consistency line, so an identical variant would usually fail it; V2's 8 wins with at most 1 loss over 12 topics cannot be reached if the old arm passes 5 or more of them, and V1 (6 and 0), V2 and V3 (3-point bound, 15-point gain) state different frozen rules. |
| INV-023 | state_variables: the per-case replay rule can run as written | "The last commit before the timestamp in the folder name" fits only 52 of 110 run folders (counted today, the rest are date-only names), and the extract has no `.git`, so `origin_repo.py` would stop with `E-NO-ORIGIN` (`create.md:13`) for the issue reads that V1 and V2 keep; no final text says which working folder supplies the remote or how a date-only folder picks a commit. [Re-count by this merge: 106 top-level folders, 52 with a full timestamp name.] |

### 10.3 Inputs that are UNVERIFIED

Rater availability (and who); the number-to-creation-time list for issues (needs a read-only API read; no network in this debate); whether an index can be built inside the archive extract; the owner's confirmation of the worktree reading (`CLAUDE.md:149,152`); pre-stage auditor precision on described components; availability of session usage rows in every arm; the number of issues in the repository; that `891f61d77` is the last integration commit before the session; whether the Decide brainstorm can be labelled "included".

### 10.4 Weaknesses recorded by the independent plan review (Medium, not repaired in this pass)

Source: `refactor-plan-review.md`, findings 2 to 11 (finding 1 was blocking and was corrected before the merge; `plan-recheck.md` PASS). W2 to W11 carry the review's finding numbers. Each is listed so a reader knows; none is resolved here.

- **W2. Two different "slight" size numbers.** Section 2 states the adopted bound as 100 lines; section 7 keeps V2's 150 lines although the C-003 ballot went to V3, whose bound is 100.
- **W3. The inherited-rejection wording (V1 versus V3).** Section 3.5 carries both. V3's narrower wording (a real user prohibition stays binding) is the safe default until the owners rule; the plan's change text itself sets no default.
- **W4. Statistics rules recorded incompletely.** V3's consistency line (at least 80 percent of candidate-present topics pass all 3 repeats), its 3-point simplification bound and its 10 percent saving rule are not written out; the plan gave V1's adoption rule only as "6 wins and 0 losses" (this merge states it with its bootstrap bound from `round3-V1.md`); V3's interval is worded "case-resampled" in round 1 and "paired topic resampling" in its final text; only V2's simplification bound is stated.
- **W5. V3's stricter candidate rule is not recorded as a variant.** V3 asks for live evidence for purpose plus at least one of input, output or trigger, generic shared verbs not counting, ties by stable path order; this changes which hits qualify under the 2-of-4 rule of section 3.1.
- **W6. The light path omits three checks.** The rejection table, the required-design rule and a re-Read of every cited file and line, which V1 kept on the light path in round 2 (`round2-V1.md` response 1); with no post-merge check, a light output can cite reuse paths nobody re-reads, though source re-Reads are a protected step.
- **W7. V2's second dissent is missing from the plan.** Historical replays other than case 1 should stay off the critical path of adoption until a frozen number-to-date list exists (`round3-V2.md`); if right, the corpus-level adoption statistic cannot gate until then.
- **W8. The positive-return gate is not measurable for two of its four ideas.** H3 is a rejection re-check and H13 points at sibling systems for a different component, so the chain of section 4.1 does not fit them; and if the blinding check fails and V2's route is taken, "surfaced" has no deterministic scorer.
- **W9. Whether the reuse auditor runs at all in the first version.** Section 3.6 says it stays advisory and on the full path only, that its post-merge use waits, and that it is off discovery; with it idle only `evidence-validator` re-reads citations, which cannot find an ignored neighbour, so R6 is met only in part until its four fixtures pass.
- **W10. Names are not fixed.** The new reference file name (`refs/reuse-scan.md`, `refs/reuse-decisions.md` or `refs/neighbourhood.md`), the seed section names (`## Required Designs` is neither of V2's two) and the return-contract schema (a nested `reuse_check` block against flat fields) are not yet one choice; scorers and installed paths need exact names.
- **W11. Judge calibration set versus scored set.** Section 4.5 calibrates S1 and S4 on "the 24 labelled past documents" and allows a new judge prompt after a failure, while the candidate threshold is tuned only on 6 held-out cases never used for headline scoring; "24" names three sets (V2's 24 documents, V3's 12 plus 12 topics, and the calibration set) and the anchor check needs the original and the revised complexity proposal as two documents although section 4.2 groups them as one topic.

<!-- Source: Base (original, modified) -- Variant 2 section 10 extended with Variant 1 section 9, Variant 3 "Separate findings" and the diff-analysis fact-check ledger, per Change 24 -->
## 11. (k) Found on the way (not reuse changes)

These are defects or inconsistencies in the current protocol and its inputs. They are not part of the reuse changes and are kept apart from them. Each is a FACT unless marked.

1. **The deep-depth budget numbers contradict each other.** `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:239-243` uses 350K per deep proposal, downgrades above 500K and STOPs above 650K, so 3 deep proposals come to 1,050,000 and the run stops. `refs/agent-spec-builder.md:146,152-153` uses 35K, 250K and 350K, and `SPEC.md` section 8 says deep at most 250K total. `SKILL.md` is the outlier. Run behaviour is UNVERIFIED (no dry run was made). The seed brief of this run sided with the 35K figure (`run/seed-brief.md:24`); the measured runs of section 5.1 contradict that choice and show the 1.25 times hard kill is not enforceable as written. Fix separately: base the estimate on measured runs and make the kill rule honest about what the orchestrator can see. Until fixed, deep-depth certification stays blocked (open finding INV-020).
2. **The enrichment budgets disagree.** `SKILL.md:201` (30K cap, truncate by priority), `:203` (5,000 to 8,000-token summary), `refs/handoff-routing.md:77` (3,000 combined) and `SPEC.md:195` (about 3,000). Reconcile separately rather than inside the reuse changes.
3. **Stale counts.** 82 folders with `merged-requirements.md` (`inputs/EVIDENCE.md:107`) is 81 today; 41 with a top-level `merged-output.md` is 1; `SKILL.md:440` says the spec has 684 lines and 17 sections but it has 722 lines and section 17 starts at `SPEC.md:703`; `evals.json` holds 12 cases while cases 13 to 15 exist only in `SPEC.md:504-506`.
4. **The reuse auditor's `stage=pre` is documented but has no caller and no fixture.** The reflect agent table says the auditor runs at both stages (`~/.claude/skills/sc-reflect-protocol/SKILL.md:645`) while the only call passes `stage=post` (`:525`).
5. **Agent-instruction quoting.** The brainstorm skill serialises each instruction in single quotes and escapes embedded single quotes (`~/.claude/skills/sc-brainstorm-protocol/SKILL.md:231-236`, `refs/agent-spec-builder.md:79,103-134`) while the adversarial skill's Mode B parser requires instructions in double quotes (`~/.claude/skills/sc-adversarial-protocol/SKILL.md:583` `instruction_delimiter`, `:592` "Instruction must be quoted"). The runtime effect is UNVERIFIED.
6. **`codebase-context.md` item 2 overstates the auditor gap.** The agent contract already names proposed components (`reuse-auditor.md:39`); the real gap is the fingerprint method, which needs real source (`:47`).
7. **`fetch_candidates.py:180-192` writes empty candidate files even when fetching fails**, so a file's existence is not success. This is why the adapter in section 3.2 never treats an empty file as success.
8. **The installed issue skill lags the repository copy.** `~/.claude/skills/sc-issue-protocol/scripts/merge_related_issues.py` and `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` differ, and so do line 34 of the two `refs/create.md` files: the repository copy drops the existing issue's quote from the merged related-issues file, the installed copy keeps both quotes (section 3.2). Nothing further is claimed here beyond these two diffs.

What this specification did not check: the number of issues in the repository (so the full-path cost is a hypothesis); whether the Decide `select_main`, `freeze_study` and `leak.py` accept a study that is not a Decide study; whether a commit before 22 December gives a clean replay; and everything that needs a model run.

<!-- Source: Base (original) -- closing statement per Changes 2 and 24 -->
---

**Status.** Draft. Not approval to build. The change described is substantial by the adopted bound and needs acceptance by the owners of the brainstorm skill and the issue protocol (and of any affected system). No pilot, replay, gate trace, eval or simplification trial has been run; the five residual disagreements, the six open medium findings and the ten recorded weaknesses in part (j) are unresolved.
