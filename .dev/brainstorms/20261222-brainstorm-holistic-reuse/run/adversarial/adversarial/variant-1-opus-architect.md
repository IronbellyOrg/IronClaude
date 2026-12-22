---
variant: 1
model: opus
persona: architect
instruction: "prioritize maintainability and extension scaffolding for architecture domain"
artifact: spec
---

# Variant 1 (architect): a reuse step that lives in the brainstorm's own waves, backed by one shared reference

## In plain words

Background: `/sc:brainstorm` (the command that turns a topic into merged requirements through a multi-agent debate) does not make its agents look for existing systems, issues or earlier runs before they design, and never checks the result for reuse. This variant puts one reuse step inside the brainstorm's existing waves, drives it from one new reference file, reuses the existing reuse auditor agent and issue screening, and proves it with a replay of the complexity topic plus a labelled corpus.
What each answer does: No answer needed.
Risks: The added issue screen and two auditor runs may raise cost well past the margin (then the simplification loop runs); a forced "extend an existing system" design could push the merge toward a bad extension (guarded by build-new control cases); the replay could show the old pipeline already finds the extend option, which would remove most of the case for the debate-slot change.

Labels: [F] fact, with the file and line read on 2026-12-22; [H] hypothesis; [P] proposal; UNVERIFIED where not checked.

## 1. Decision: where the reuse step lives

**Decision [P]:** The reuse step lives inside `/sc:brainstorm`'s existing waves, not in a new wave and not in a rule shared by all spec commands. It has three anchor points:

1. a new enrichment row in Wave 2A (the reuse scan);
2. a required `## Reuse Context` section in the seed brief. The seed brief is the `--source` of the adversarial call, so the debate brief inherits the requirement with no adversarial change;
3. one verification step at the end of Wave 3, before Wave 4.

All procedure text goes in one new reference file, `~/.claude/skills/sc-brainstorm-protocol/refs/reuse-scan.md`, loaded only when needed.

Why, from the evidence:

- **The seed brief is the only channel to the debaters.** [F] Agent instructions may use only `{domain}` and `{strategy}` and must "NEVER reference the raw user topic" (`~/.claude/skills/sc-brainstorm-protocol/SKILL.md:229`, `refs/agent-spec-builder.md:77`). The adversarial call passes `--source <output>/seed-brief.md` (`SKILL.md:272`). So a named sibling or a person's alternative can reach the debaters only through the seed brief. This rules out putting the content in the agent instructions alone.
- **Wave 2A already has the slot and the degrade rules.** [F] Wave 2A is "partial-OK": failures degrade but never abort, and it has a quality tier for each source (`SKILL.md:172-199`). A reuse scan wants exactly that behaviour. A new wave would repeat this structure and add a new failure mode.
- **One reference file keeps the skill under its cap.** [F] The skill must stay under 500 lines (`.dev/eval-workspaces/sc-brainstorm/SPEC.md:676`) and is 440 lines today (`SKILL.md` ends at line 440). Inline procedure would breach the cap. A reference file loaded on demand follows the existing design of three reference files loaded per wave (`SPEC.md:677`).
- **Not a shared rule now.** [H] Only the brainstorm gap is measured (EVIDENCE section 5). Adding the rule to `/sc:workflow`, `/sc:design` and `/sc:spec-panel` at once would multiply the blast radius with no eval behind it. The extension scaffolding is the command-neutral reference file: its inputs are an anchor file, an output folder and a mode, with no brainstorm-only names. Another command can adopt it later with one load line once the brainstorm eval passes (P2-1). Nothing is built for that adoption now.
- **One enrichment cap rule must change.** [F] Enrichment has a 30K-token cap and truncates in the priority order codebase > research (`SKILL.md:201`). [P] The reuse scan gets its own summary budget (at most 8K tokens in the seed brief) and is never truncated by the enrichment cap. Otherwise the step meant to fix the gap is the first one cut.

## 2. Prioritised change list

Maintainer edit sources are under `src/superclaude/`; text inside installed skills names `~/.claude/...` paths only. Sizes are proposals [P].

**P0 (needed for the behaviour and for the replay proof)**

- **P0-1. New reference file** `refs/reuse-scan.md` (edit source `src/superclaude/skills/sc-brainstorm-protocol/refs/reuse-scan.md`), about 180 lines. It holds the routing rule (section 6), the capability statements (3 to 8 sentences of verbs and data, no feature names), the sibling scan, the neighbourhood search, the inherited-rejection table, the required-design rule, the `## Reuse decisions` table template and the Wave 3 exit check. It reuses the reuse auditor, the issue screening and the code graph tools; no new agent.
- **P0-2. `SKILL.md`**, about 35 added lines (to about 475 of 500; past 490, the text moves into P0-1): `## Reuse Context` in the seed-brief template (`SKILL.md:150-166`); one Wave 2A row plus its own budget line (`SKILL.md:180-188`); the slot rule in Wave 2B (`SKILL.md:215-220`); Wave 3 step 6; the additive contract and telemetry fields (R10).
- **P0-3. `refs/agent-spec-builder.md`**, about 4 lines: a template row `required-design` ("develop Required Design {n} of the seed brief and compare it with building new"), which takes a number only so the injection rule holds; and an exception to the rule that drops instructions at two proposals (`refs/agent-spec-builder.md:101`), so a required-design slot keeps its instruction.
- **P0-4. Reuse auditor pre-stage paragraph** (`src/superclaude/agents/reuse-auditor.md`), about 12 lines. [F] The agent already accepts "proposed components (pre-stage)" (`reuse-auditor.md:39-40`), but its fingerprint is "built from real source" (`:47`), which a described component lacks. [P] When `stage: pre` and there is no source, facets F1 to F6 come from the capability statement, neighbours are still re-Read and findings are capped at `maybe-related`. Verdicts and output schema do not change. The one live caller passes `stage=post` (`~/.claude/skills/sc-reflect-protocol/SKILL.md:525`) and is unaffected.
- **P0-5. Replay case and freeze** in a new `.dev/eval-workspaces/sc-brainstorm/iterations/iteration-3-reuse/`: case C1, scorers S1 to S4, and a sha256 manifest over cases, scorers and one group per arm, copying the shape of the Decide freeze (`src/superclaude/cli/review/decide/eval/freeze.py:12-23`). The old arm reuses the existing `skill-snapshot/` pattern.

**P1 (corpus proof, pull requests, cost loop)**

- **P1-1.** An opt-in switch in the issue protocol's `scripts/fetch_candidates.py` that keeps pull requests, about 10 lines plus a test. [F] It skips them today (`src/superclaude/skills/sc-issue-protocol/refs/create.md:22`). The default is unchanged, so `/sc:issue --create` is untouched.
- **P1-2.** Three assertion types in `.dev/eval-workspaces/sc-brainstorm/grader.py` (`path_tail_count`, `table_rows_complete`, `required_design_traced`), about 60 lines, following the precedent of copying and extending this grader (codebase-context item 6). [F] Every existing type is structural (`grader.py:127-215`).
- **P1-3.** Corpus draw and labels (section 4). Statistics import `wilson` and `sign_test` from `src/superclaude/cli/review/decide/eval/stats.py:24,40` (standard library only, deterministic, `stats.py:1-5`).
- **P1-4.** The `/ponytail` A/B rounds (section 5).

**P2 (only after P0 and P1 pass)**

- **P2-1.** `/sc:workflow` and `/sc:design` load `refs/reuse-scan.md`, one line each.
- **P2-2.** Call `freeze_study` (`freeze.py:1016`) directly instead of the copied manifest, if it accepts a study that is not a Decide study. UNVERIFIED: its schema is `decide-eval-freeze/2` with ids `c01` to `c30` (`freeze.py:12-15`).
- **P2-3.** One line in the Wave 4 summary (`SKILL.md:329`) listing the reuse-check findings.

## 3. How R1 to R10 are met

- **R1. Siblings by behaviour.** Wave 1 writes the capability statements. Wave 2A spawns the reuse auditor with `stage: pre` and those statements as candidates (at most 12, `reuse-auditor.md:39`); its query is "capability-keyed ... never the identifier" (`:127`). Output: `enrichment/siblings.md`, summarised under Siblings in the seed brief. If the auditor fails, the existing codebase tiers take over (`refs/handoff-routing.md:16-34`, `quality_tier: fallback_1`). The section is never left empty: it says "none found" and lists the queries run.
- **R2. Neighbourhood.** Issues go through `/sc:issue --create` Waves 1 to 1b unchanged (`fetch_candidates.py`, `issue-judge-t2` screens, `build_shortlist.py`, judges, `validate_related_issues.py`, `merge_related_issues.py`; `create.md:22-34`), with the seed brief as the anchor file in place of `description.md`. Related rulings stay in the brainstorm folder and are never posted (as `create.md:38`). Pull requests come with P1-1. Earlier runs: Grep the `topic:` line of every `.dev/brainstorms/*/seed-brief.md` (the default output folder, `SKILL.md:108`; 106 folders on 2026-12-22), and one more screen reads that list. Output: `enrichment/related-issues.md`.
- **R3. Reuse, extend or build.** The seed brief's Success Criteria require a `## Reuse decisions` table in every design and in the merged requirements. One row per new component: option (reuse, extend, build); sibling with file and line; change size; owner; dependents (from `codegraph_impact`, or Grep callers when the index is stale); whether old callers are unchanged; source (scan, person, inherited). When any sibling is `maybe-related` or stronger, the top one becomes Required Design 1, bounded by section 7.
- **R4. Inherited rejections.** Wave 1 lists every "X cannot host / should not change" claim in the topic or its linked inputs. Each is marked re-checked (with today's file and line), stale, or UNVERIFIED. Only a re-checked rejection may scope an option out; an UNVERIFIED one keeps the extend design eligible and is printed in the merged requirements. The replay's spec line 154 (EVIDENCE section 2) is this case exactly.
- **R5. Human steering.** An alternative a person names, in the dialogue or as topic text pointing at an existing command, path or system, becomes a Required Design with its source quoted. When required designs outnumber proposals, `--proposals` rises to its cap of 7 (`SKILL.md:410`); designs beyond the cap are listed as "not debated", never dropped silently.
- **R6. Verification.** Wave 3 step 6 spawns a fresh auditor (`stage: pre`) on the components of `merged-requirements.md` and compares the result with `siblings.md`. It records ignored siblings (`maybe-related` or above, neither used nor rejected with a reason) and unverified claims (a cited file and line that does not re-Read) in `reuse_check`. It never changes the stable `status` field.
- **R7 and R8.** Sections 4 and 5.
- **R9. Practise what it asks.** No new agent, command or flag; one new reference file. Reused: the auditor (twice), the issue screening, the code graph tools, the eval workspace and its arms, the Decide `stats.py` and the shape of the Decide freeze. Small topics take the light path (section 6).
- **R10. Compatibility.** Stable fields unchanged (`SKILL.md:341-356`). One optional block is added: `reuse_check: {mode: full|light|skipped, siblings_path, related_issues_path, audit_path, siblings_found, extend_design_debated, ignored_siblings, unverified_claims, unverified_rejections, verdict: clean|findings|degraded}`. Telemetry (non-stable, `SKILL.md:373-394`) gains `wave_2a_reuse` and `wave_3_reuse_check`. `--dry-run` prints the route and the reuse estimate and runs nothing. Under `--unattended` the scan runs, and a failure degrades without stopping the run, as in Wave 2A. `--no-codebase` still skips the sibling scan, and the neighbourhood then runs on the light path. Brainstorm still writes requirements, not code.

## 4. Eval design (R7)

**Two jobs, kept apart.** The labelled corpus checks that the scorers agree with blind humans. The replay cases compare the pipelines.

**Corpus and labels [P].**

- Pool: the 106 run folders (81 with `merged-requirements.md`, counted 2026-12-22; EVIDENCE says 82), the original complexity spec set, the revised proposal, and `20261222-034317-decide-engine-module`.
- Draw: a seeded draw of 30, split by domain. The seed and the quotas are frozen first. The draw mirrors the shape of the Decide `select_main` (`harvest.py:14-16`); whether it can be called directly is UNVERIFIED.
- Raters: two independent blind raters chosen by the owner (the owner's rule on blind raters). They see the spec text with the folder name, the date and the pipeline version removed.
- Rubric (yes or no, frozen before labelling): Q1 names an existing sibling system by what it does; Q2 compares extend-existing with build-new for its main component; Q3 cites related issues, pull requests or earlier runs; Q4 scopes an existing-system option out on an unverified rejection. "Holistic" means Q1 and Q2 yes and Q4 no.
- Calibration: rater kappa of at least 0.6 on the first 10 items (the bar of `SPEC.md:577`); a third rater settles disagreements. Each automated scorer must also reach kappa 0.6 against the labels before it scores any arm. All of this happens before the freeze; after it, a changed scorer means a full rerun.

**Arms [P].** A0 is the current skill and its reference files, snapshotted and hashed. A1 is the new skill on the full path. A1L is the new skill with the light path forced (a routing check only). Models are pinned the same in every arm; each case and arm runs 3 times.

**Cases.**

- **C1, replay of the complexity topic.** Input: the original spec set and consumer research from `.dev/brainstorms/20261222-complexity-engine-placement/inputs/`, without the `handoff/` folder, the revised proposal or the person's messages H3, H4, H6 and H13. Run on a worktree pinned to a commit from before 22 December. Leak control: issue numbers above the highest one that existed on 21 December are filtered out, and a frozen list of leak strings ("module of the review engine", commit `67e024ea`) is checked against every arm input, as the Decide `leak.py` does (whether it can be reused is UNVERIFIED).
- **C2 to C9.** Replays of eight code or architecture corpus items labelled "lacked holistic", with their original seed briefs as input.
- **K1 to K3 (controls).** Three items labelled "no suitable sibling, build new is right", to catch false reuse.

**Scorers, frozen before any scored run.**

- S1 (C1): a debated design places the engine in the review engine or Decide, and the merged requirements hold a reuse-decision row for it.
- S2 (C1): `path_tail_count` over the 17 Decide and eval files listed in EVIDENCE section 2. At least 3 must be named, including at least one of `freeze.py`, `leak.py`, `score.py`, `stats.py` or `harvest.py`.
- S3 (C1): recall on a frozen key list. The list holds the issues the revised proposal cites that the original set does not cite (computed once before the freeze; UNVERIFIED that the list is not empty). If it is empty, S3 becomes a check that `related-issues.md` exists and is not empty.
- S4 (C1): the "Review Panel cannot host" rejection appears as re-checked or UNVERIFIED and does not scope the extend option out.
- G1 (C2 to C9): an extend design is debated whenever a sibling exists. Scored by the blind judge, using the strict blind-judge pattern of `SPEC.md:571`.
- G2 (C2 to C9): the reuse-decision table is complete (`table_rows_complete`).
- G3 (C2 to C9): `ignored_siblings` from the R6 check.
- G4 (K1 to K3): the merged winner is not a forced extension.
- Regressions: the 13 existing structural assertions (`SPEC.md:582-595`) and the 4-point per-case quality guard (`SPEC.md:627`) still apply.

**Pass lines.**

- C1: A1 passes S1, S2 and S4 in at least 2 of 3 runs.
- C2 to C9: the A1 G1 rate minus the A0 rate is at least 0.30, with a one-sided paired sign test p of 0.05 or less (`stats.sign_test`), and the lower Wilson bound of the A1 rate is at least 0.60 (`stats.wilson`).
- K1 to K3: G4 holds in at least 2 of 3 runs per case.
- No regression on the existing checks.

**Consistency.** The share of cases where all 3 A1 runs give the same G1 or S1 result. Pass: at least 0.80.

**Positive return.** Return is positive when every pass line above holds and either:
- the cost stays within the margin in section 5; or
- a `/ponytail` variant that is accepted by the section 5 rule keeps every pass line.

Under the standing rule against choosing routes by cost (EVIDENCE section 6, narrowed by H19 to measuring cost), cost never blocks on its own; it starts the simplification loop.

## 5. Cost, time and the /ponytail A/B loop (R8)

**Measured per run and arm.** The fields `timing.json` already records (`total_tokens`, `duration_ms`, `tool_uses`), agent spawns, and the new telemetry keys `wave_2a_reuse` and `wave_3_reuse_check`, so added cost can be traced to each step. Reported as the median per arm and the ratio A1 to A0. [F] One iteration-2 run with the skill recorded 112,026 tokens, 419.6 s and 19 tool uses (`iterations/iteration-2/eval-code-add-rate-limiting/with_skill/run-1/timing.json:2-5`).

**Projected cost [H].** On the full path the issue screen runs one screen per index part of at most 100 issues (`create.md:22`), plus judges, and the auditor runs twice at up to 50 turns each (`reuse-auditor.md:7`). I expect +150K to +300K tokens on a standard run, 2 to 3 times A0 (issue count UNVERIFIED), so the trigger will probably fire. That is the intended path, not a failure.

**Margins, frozen before any scored run [P].** Full path: A1 median tokens and median wall time each at most 1.25 times A0. Light path: at most 1.10 times. The existing 5-times bound (`SPEC.md:626`) stays as the outer ceiling.

**Trigger.** Either ratio above its margin starts a `/ponytail` round on the diff of P0-1 to P0-4.

**A/B rounds.** Up to 3 simplified variants per round, at most 2 rounds. Pre-registered: V1, the issue screen without the Wave 1b judges; V2, one auditor run, with the Wave 2A sibling scan done by the capability queries of `refs/handoff-routing.md` Tier 1; V3, past-run topics only, no issue screen. `/ponytail` may add more. Each variant is a new arm, hashed into a new frozen study with the same cases and scorers, and run 3 times per case.

**Acceptance of a simpler variant V.** All of these must hold:

1. every pass line of section 4 still holds;
2. not worse than A1: V's G1 and S1 successes are at least A1's minus the noise margin, and a paired sign test does not favour A1 at p of 0.05 or less. The noise margin is the larger of 1 case and the A1 between-run disagreement count. The rule is frozen; the number comes from the runs;
3. V's median tokens are at most 0.85 times A1's.

Pick the cheapest variant that is accepted. If none is accepted and A1 passes the quality lines, A1 ships with its measured cost stated. This follows the outcome routing in `SPEC.md:630-634`.

## 6. Light versus full routing

**The rule [P], decided in Wave 1 and printed by `--dry-run`.** The full path runs when any one of these is true:

- (a) the domain is code, architecture or incident, or `--codebase` is given. This is the existing codebase trigger (`SKILL.md:184-185`).
- (b) the topic or the dialogue names an existing command (`/sc:` followed by a name), a repository path, or a name that Glob finds in the repository.
- (c) `--depth deep`.
- (d) `--strategy enterprise`.

Otherwise the light path runs. `--no-codebase` always removes the sibling scan, whichever path is chosen.

**What each path runs, with projected cost [H].**

- **Light path.** The past-run topic Grep plus one screen; the inherited-rejection table; the required-design rule for any alternative a person named; the R6 check limited to a re-Read of the files and lines that the merged requirements cite. No auditor, no issue screen. Projected: at most one extra tier-2 agent, about +10K to +20K tokens, under the 1.10 margin.
- **Full path.** Everything in section 3. Projected: +150K to +300K tokens before the `/ponytail` loop.

**Routing check.** A1L (forced light) runs on C1. It is expected to fail S1 or S2, which shows that the light path is not enough for an architecture topic. If it passes, the full path is over-built and V3 becomes the default.

## 7. Limits on "slightly modify an existing system"

An extend design counts as **slight** only when all of these hold [P]. They are written into `refs/reuse-scan.md` and checked by the R6 auditor run.

1. **Size.** One existing system is changed: one skill, one agent, or one CLI package. The changes to existing files total at most 200 lines; new files do not count.
2. **Blast radius.** At most 20 dependents at depth 2, from `codegraph_impact`, or from Grep callers when the index is not fresh. No stable contract field of that system is changed or removed.
3. **Owner.** The owning system and its owner are named. When no owner is known, the design says "owner unknown" and that becomes an Open Question; it is never assumed.
4. **Compatibility.** When the new input or mode is absent, the system behaves byte-identically for old callers. The design names the test that proves this.
5. **No-go areas.** Frozen eval scorers, security or trust boundaries, and another system's permission settings.

A design that breaks any limit is labelled **major extend**. It stays in the debate but is compared as a separate option with an owner sign-off line. It is never presented as slight. Agents are told to look for a slight extension first. The size limit matches the repository's habit of small, bounded changes. The exact numbers are a proposal and are frozen with the scorers.

## 8. Risks and reversal conditions

What would make this design lose, and what changes then [P]:

- **A0 passes S1 in at least 2 of 3 runs on C1.** The gap is not in the brainstorm pipeline (the premise is UNVERIFIED, EVIDENCE section 2). Drop the slot rule in P0-2 and P0-3, and keep only the R6 check and the neighbourhood.
- **G4 fails on the controls.** The merge forces bad extensions. Required designs then become "debated, never weighted as winners", and if G4 still fails, the slot rule is reverted.
- **The pre-stage auditor misses kappa 0.6 against the raters.** Replace it with the capability queries of variant V2. The paragraph added in P0-4 is then removed.
- **The issue screen is more than 50% of the added tokens and V1 is accepted.** Adopt V1 as the default.
- **A rule shared across commands wins** if, after a holistic brainstorm, at least 3 of 5 `/sc:workflow` plans drop the reuse decisions again. Then promote P2-1 straight away.
- **A new wave wins** if the reuse scan regularly overruns its own 8K budget, or slows Wave 2A's parallel sources (measured through `wave_2a_reuse`).
- **`SKILL.md` would pass 500 lines.** Move the Wave 3 step text into the reference file.
- **Reversal.** No flag exists, by R10. A revert removes the reference file, the about 35 `SKILL.md` lines, the about 4 agent-spec-builder lines and the 12 auditor lines. The old arm snapshot stays as the baseline.
- **Gaming.** Designs written only to fill the reuse table. The judge-scored G1 needs a sibling cited with a file and line that re-Reads. A table row with no citation scores 0.

## 9. Found on the way (not reuse changes)

1. **The deep budget numbers disagree [F].** `SKILL.md:240-243` says 350K per deep proposal, downgrade above 500K and STOP above 650K; `refs/agent-spec-builder.md:146,152-153` says 35K, 250K and 350K. By the skill's numbers, 3 deep proposals come to at least 1.05M and the run stops. Fix separately and check with `/sc:brainstorm --dry-run --depth deep --proposals 3` (not run-verified).
2. **The reflect agent table says the reuse auditor runs at both stages (`sc-reflect-protocol/SKILL.md:645`), but reflect calls only `stage=post` (`:525`) [F].** The pre stage is documented but not used anywhere.
3. **The enrichment file overstates the auditor gap.** `codebase-context.md` item 2 says the auditor's inputs "today are code symbols". The agent contract already names proposed components (`reuse-auditor.md:39`). The real gap is the fingerprint method, which P0-4 covers.
4. **Count drift.** EVIDENCE section 6 says 82 folders with `merged-requirements.md`; a count on 2026-12-22 found 81 (106 folders, 71 with `return-contract.yaml`).
5. **The skill's line count of the spec is out of date.** `SKILL.md:440` says `SPEC.md` has "684 lines, 17 sections", but section 17 starts at `SPEC.md:703`. The exact length is UNVERIFIED.

What I did not check: the number of issues in the repository (so the cost projection is a hypothesis); whether `freeze_study`, `select_main` and `leak.py` accept a study that is not a Decide study; whether a commit before 22 December gives a clean replay.
