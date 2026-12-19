## 9. Recording stage (brief question 9)

<!-- Source: V2 s9 (base); V4 s9; plan conflict 9 -->

**Plan only.** Decide shall produce `<output dir>/recording-plan.md` and shall never edit GitHub automatically. Passing the quality gates grants no publication. The owner first sees the card's complete reasoning and answers one card in chat. Silence means no answer and keeps the card open. The runner records the exact words, the message reference, the card revision, the affected option, the scope and the authorized action. An ambiguous answer prompts a clarifying question and updates no authority. A recommendation stays a recommendation. Each edit in the plan names the owner answer that authorizes it; `superclaude review decide record-plan` (a module subcommand, run through the CLI and never by hand) rejects any edit with no answer reference, and any edit for a card the owner has not answered. A changed card revision voids approval for any materially changed action.

**The writer.** A separately authorized recording action, never part of the pipeline run, shows the proposed public change and its target first. Then it:
1. saves the current body and its digest;
2. re-reads the live body immediately before writing;
3. computes a three-way merge of the saved base, the live text and the proposed patch, changing only the approved section;
4. on a changed digest, recomputes the patch; on overlapping edits, stops for review;
5. writes, then re-reads and checks both the approved change and that unrelated content is unchanged, and saves the published body.

Whether GitHub supports a conditional (compare-and-swap) write for an issue body is UNVERIFIED (claim R-022). The writer therefore discloses the remaining race between the live re-read and the write, and relies on the read-back. Repeating the same accepted answer creates no duplicate record. Inferences stay labelled as inferences ("inference, not an owner decision"); a locked-in inference is never turned into an owner answer. Branch deletion or any other destructive step needs its own explicit approval, never acceptance of an advisory card. Nothing in the pipeline blocks a session from calling `gh issue edit` directly, so plan-only recording is a procedure, not a mechanical lock (probe INV-026).

## 10. Failure modes mapped to controls (brief question 10)

<!-- Source: V2 s10 (table); V4 s10 (table); plan: six invariant-probe HIGH rows -->

The first seven rows are root causes 1 to 7 from section 6 of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md`. The last six are the high-severity gaps from the invariant probe. "Enforcer" says whether a script, an agent or a procedure carries the control.

| # | Root cause | Control | Enforcer | Failing assertion |
|---|---|---|---|---|
| 1 | No definition of done | Blind reader, grader and script verdict (section 1) | Script plus two agents | A card with one unquoted or unsupported answer is not PASS, and the pack is not READY |
| 2 | No fixed output schema | JSON cards, deterministic rendering (section 2) | Script `pack` | A missing or empty field fails with the card id and field name |
| 3 | No authority vocabulary | Seven labels, per-record legend map, owner routes (section 3) | Script `legend` and `pack`; verifier | A premise on an ACCEPTED row labelled as an owner answer fails; DECIDED without an owner-labelled quote is downgraded to OPEN |
| 4 | Self-debate by one primed agent | Neutral briefs, three isolated stances, separate judge, producer-identity check (section 6) | Skill procedure; script `pack` | An advocate input holding a recommendation field, or a defender run equal to the judge run, fails the run |
| 5 | No claim verification | Script extraction plus verifier inventory, 100 percent disposition (section 7) | Script `claims`; verifier | One unchecked claim among forty fails coverage |
| 6 | Edit before review | Plan-only recording, revision-bound owner answer (section 9) | Procedure; script `record-plan` | An edit with no owner answer reference fails; no answer means zero GitHub writes |
| 7 | No sensitivity step | Flip table per non-owner premise (section 8) | Judge brief; script `pack` | A card with no flip and no tested-conditions list fails |
| 8 | Dependencies unknown, so answers under-invalidate (INV-001) | `edges.json` and reverse reachability (sections 5, 8) | Script `deps` | An answered card's dependents not re-run through the full gate fail the run |
| 9 | Authority words in caller text (INV-008) | Treated as Unverified until matched (section 3) | Script `intake`; verifier | "Q17 (owner, accepted)" in the input without a matched row leaves Q17 Unverified |
| 10 | Repair loop reopens the 4-of-40 failure (INV-010) | Two repairs per card; re-verify claims after any claim edit (section 7) | Script counts `checks.json` | A claim-field edit followed by a blind read without re-verification fails |
| 11 | One failed card withholds 39 good ones (INV-013) | BLOCKED plus dependents; PARTIAL pack (section 2) | Script `pack` | A pack with a BLOCKED card labelled READY fails |
| 12 | Answer changes premises but cards stay stale (INV-016) | Fixed re-entry order and full re-gate (section 8) | Skill procedure; script `pack` | A regenerated card shown before the full gate passes fails |
| 13 | Owner identity faked by a login (INV-021) | Three owner routes; login alone never counts (section 3) | Script `pack`; verifier | An OWNER label with only a login match fails |

Controls address propagation, not just wording: correcting a label after the debate means reconsidering every conclusion that used it.

## 11. Skill, agents and scripts (brief question 11)

<!-- Source: V3 s11 (layout); plan amendments 7 and 8; reuse audit -->

**Split.** The skill owns stage order, source boundaries, neutral briefs, permissions, repair limits and the one-card chat interaction. Agents own interpretation and argument. The module's checks own everything checkable and never judge truth or intent.

**Skill plus module (owner answered yes in chat on 2026-11-27 to the recommendation in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`).** The checks live in the review engine as a `decide` module under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/decide/` (proposed), reached as `superclaude review decide ...`. The skill runs the whole pipeline, because the agent stages need a session, and calls the module. It is not a thin skill and not yet the `sweep` pattern (where the command does all the work and a thin skill only starts it), because the engine's review commands cannot start agents today. The first slice starts inside the engine, in that folder.

**Proposed layout** (all proposals; maintainers edit the matching files under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/` and run `make sync-dev`; no installed primitive names a `src/superclaude` path; the module row below is package code reached by the `superclaude` command):

| File | Purpose |
|---|---|
| `/home/coder/.claude/commands/sc/decide.md` | The `/sc:decide` command; invokes the skill first, blocking |
| `/home/coder/.claude/skills/sc-decide-protocol/SKILL.md` | The skill: stage order, briefs, one-card chat rules |
| `/home/coder/.claude/skills/sc-decide-protocol/refs/stages.md` | Stage table, data not code: one row per stage with inputs, outputs, gate id, agent alias |
| `/home/coder/.claude/skills/sc-decide-protocol/refs/rubric.md` | The frozen grader rubric for the blind-read grade and the verifier brief |
| `/home/coder/.claude/skills/sc-decide-protocol/templates/card.json` | The card template (section 2) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/decide/` (proposed module folder, reached as `superclaude review decide ...`) | The checks, the card schema, the contract files and the deterministic subcommands (below). Registered by adding `decide_cmd` to the module list in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/__init__.py` lines 19 to 38 (verified: the loader skips a missing module) |

**Module subcommands** of `superclaude review decide` (proposals): `contract` (prints the schema strings, the module version and the minimum CLI version), `intake` (rejects recommendation fields, flags authority words), `legend` (quoted legend line verbatim, unknown state to Unverified), `evidence` (quotation re-fetch, searched-sources rule), `deps` (edge validation, cycles), `claims` (extraction, 100 percent disposition, per-card counts), `pack` (schema, labels, coverage, answer-line check, repair count, delivery state), `render`, `blind-score` (the verdict of section 1), `answer` (an owner answer re-enters a card at the earliest affected stage, only for a card the answer names in `edges.json`) and `record-plan` (section 9). `run` is listed as "reserved, not available until piloted" (one advocate in the debate would omit it; owner decision 11, section 15). Per run, the runner also writes `edges.json` and `models.jsonl`; the review core's telemetry has no writer today, so Decide writes `models.jsonl` itself.

**Contract.** Callers may depend only on three file formats: `decide-request/1`, `decide-card/1` and `decide-result/1` (the result carries the state, the absolute path of the pack, `blocked_ids[]` and the engine schema strings it saw). Script paths, imports and agent file names are private. Adding an optional field keeps `/1`; renaming, removing or changing the meaning of a field bumps the number. Result states: READY, PARTIAL, EMPTY and AWAITING_OWNER (a delivery state in the result file, not an exit code). Exit codes are Decide's own: 0 READY, 10 PARTIAL, 11 EMPTY, 12 engine or schema mismatch, 1 failure, 2 usage. Warning: 10 and 11 already mean REVISE and ESCALATE in the engine's ledger command, and the skill script `stoprule` uses 3 and 4; the contract therefore names Decide's meanings and tests them, and they must never be read as the ledger's.

**Version guard.** Before any other call the skill runs `superclaude review decide contract` and compares every schema string, the module version, a minimum CLI version, and the sha256 digests of the rubric, the stage table, the card template, the legend parser and the `decide-*` agent files; any difference stops the run with a named error. An older CLI has no `decide` command, so click exits 2 ("No such command"), the same code as a usage error; the skill therefore probes `decide contract` itself and says "installed CLI too old: run the install step". The result file records the digests, and a resume refuses a run whose digests differ from the files now on disk.

**Reuse.** Other skills reuse Decide by loading `sc-decide-protocol` (the stage order lives there); the CLI alone gives only the deterministic checks. No other reuse claim stands until `run` is piloted. An agent needs Bash in its `tools:` list to call the CLI, and a sub-agent does not inherit the parent's loaded skills. A tools-free agent such as `decide-reader` can run neither the CLI nor a skill script, so its parent runs the check and passes the result in.

**Long runs.** Any stage over 120 seconds runs in the background and writes a state file the skill polls. The contract states a per-stage timeout and the per-run call cap. The thresholds stay provisional until a 40-card dry run is measured before the first release (run time is UNVERIFIED).

**Agent files** at `/home/coder/.claude/agents/`, aliases only (a tier id appears only in the three existing issue-worker pins, enforced by `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py`):

| Agent file | Alias | Tools | Job |
|---|---|---|---|
| `decide-collector.md` | haiku-alias | Read, Grep, read-only Bash | Evidence and legend reading (section 4) |
| `decide-advocate.md` | sonnet-alias | Read | One stance per launch (section 6) |
| `decide-judge.md` | sonnet-alias | Read | Judge; also the classifier and sensitivity briefs |
| `decide-grader.md` | sonnet-alias | Read | Blind-read grade and, in a fresh context with a separate input contract, the verifier brief |
| `decide-reader.md` | haiku-alias | None | The blind reader (section 1) |

Five agent files plus briefs, not ten: V3's ten-agent list is not adopted.

**Model policy** (verified in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/model-aliases.md` and this workspace, per the owner's instruction on 2026-11-27): in a tier workspace the `sonnet` alias is Tier 1b, `haiku` is Tier 2 (a ladder of models, some not Anthropic's), and real Claude Haiku is Tier 4 slot 2. The opus alias is never used. Which tiers the owner may use is UNVERIFIED. Pinning Tier 3 or 4 would need the alias-policy test's allow-list extended and an `E-TIER-UNAVAILABLE` stop (a proposed stop code meaning the requested tier cannot be used). Every run records requested alias, launched model and served model or "unknown" (section 6). Risk: "haiku-alias" means Tier 2 here, not real Claude Haiku (section 14).

**Decide is a skill plus a module of the review engine** (owner direction 2026-11-27: required; owner answered yes in chat the same day to the recommendation that the first slice starts inside the engine, in `review/decide/`). The reuse audit is at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md` and the engine code is under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`. The engine's unification (GitHub issues 520 and 549, open and unassigned as of 2026-11-27 with 0 of 14 acceptance boxes ticked) is a target, not built, and its shadow-mode exit gate failed on 2026-11-13. The dependence on it is soft (assessment of 2026-11-27, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`): the first slice changes no engine behaviour, and each of the five engine needs below is either an engine edit filed as a sub-item under issue 549 or a Decide-owned copy with a recorded deletion trigger. The earlier phrase "at most two engine edits" is not used. When 520 and 549 close, re-assess this section using `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/reassessment-notes-after-520-549.md`. No GitHub issue exists yet for the Decide module (checked 2026-11-27).

| Component | What the Decide module does inside the engine |
|---|---|
| Model-slot resolution | Uses the engine's own resolver (`panel resolve`, which picks a model for each reviewer slot). Defect D11 is ignored for now by owner direction, so `--strict-distinct` is not required; `models.jsonl` still reports a collision as "independence unknown" |
| Alias policy | The alias-policy test stays a build gate; whether the module may name tier ids or model ids is an open decision (sections 11 and 15) |
| Run manifest (need 1) | Stage list: planned in the research (step M1-12), not started; per-card digests are not planned. Decide-owned copy inside `review/decide/`, deleted when the M1-12 edit merges. The 9-name stage tuple in `manifest.py` is pinned by `test_review_manifest.py`, so any engine edit must be additive |
| Quotation and citation check (need 3) | Engine edit, proposed sub-item 1 under issue 549, made when needed: lift `verify_cmd._check` (the engine's missing-file, line-range and quote-found check) with a `hard_fail` parameter, keeping its snapshot, path-boundary and cited-line checks; until then a Decide-owned copy. Quotation matching never replaces semantic verification |
| Repair cap (need 4) | Decide-owned: a per-card count. The engine plans only per-loop caps, so no engine edit exists to delete it; it stays in Decide until the owner files one under 549 |
| Claim schema and lens (need 2) | The engine's lens list is a closed tuple today (spec, reflect-pre, reflect-post) and a data registry is only planned (step M1-04). Open choice (owner decision 10, section 15): add `decide` to the tuple now (engine edit, proposed sub-item 2, replaced when M1-04 merges) or only when a Decide card goes through the engine's own validation. Whether any test pins the tuple is UNVERIFIED |
| Dispatch (need 5) | Decide-owned: left undefined on purpose in the engine plan (owner item O-2). The engine's tier file says "dispatch mechanism per model not defined yet" (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/review-tiers.default.json`, note under environments); Decide picks its own launch route first (see Model policy above and section 6) |
| Blind grader | `decide-grader` with its own rubric; never replaces the rubric of the existing shared `finding-grader` agent, a blind grader that replies in JSON lines |
| Built inside the module (nothing comparable exists in the engine) | Authority labels and legend parser, recording writer, pack checker, card rendering, debate, dependency graph |

**Lookup precedence.** Agents are read from the project `.claude/agents/` first and then the installed copy; skills from the installed copy first (claim R-015, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` line 96). The installed `sc-review-ledger` skill exists (claim R-012), but Decide does not depend on it; this is not a silent substitute, because Decide keeps its own downgrade ledger in `checks.json`.

## 12. Test plan

<!-- Source: V4 s11 (plan, mutations); V2 s11 (tests); V3 s12 (fixtures); round 3 amendments -->

Proposed fixtures: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/decide/fixtures/` (exemplar, counterexample, frozen issue 409 inputs, mutations). Proposed runner: `uv run pytest /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_decide_protocol.py`. Neither exists (claims R-019, R-020). Live-agent steps run on release, not in automatic CI. Each assertion below names what must pass or fail.

1. **Exemplar replay (converted, not literal).** The exemplar is not a uniform fixture: Decision 1 appears twice, as first written and as re-evaluated (claim R-001 qualification). Convert it once to cards, making the repeated decision one card with a revision history, and Q9, Q11, Q17 and Q18 Agent-accepted default. Pass: `pack` succeeds; the reader recovers the alternatives, implications, authority correction and combined what-if from the rendered pack alone; all nine blind answers PASS per card. Manual replay on live issue 409 inputs: Q9 and Q17 flagged as agent defaults and never listed as blockers under DECIDED.
2. **Counterexample unchanged.** Fail with named findings: no options per decision, no choice and timing, unexplained Q17, Q9 and "item 9", bare "75%", Q17 and Q9 treated as owner rulings, five decisions in one accept question, no flip, no implications. A pass decided by word count alone is forbidden.
3. **Field deletion.** Remove each required field in turn, or set it to an empty string: validation fails naming card and field. Remove the do-nothing option: coverage fails.
4. **Forged-authority mutation.** (a) Change an Agent-accepted default row to an owner answer: the script fails. (b) Keep the agent default's source but forge an owner label on the text: the verifier fails. (c) An agent-posted comment under the owner's login without a listed comment id: no owner label. Q9 and Q17 are rejected as owner-decided in all three.
5. **Reader and render mutations.** Insert an unexplained reference: rendering fails. Replace its glossary entry with misleading text: the blind read fails. Hide missing context behind an existing link: the tool-free reader still fails. Delete a supporting quote: `evidence` fails. Remove one claim row among forty: `claims` fails coverage.
6. **Owner-answer re-entry.** Answer one card that others depend on: each dependent re-enters in the section 8 order; a stale approval is voided; a cycle terminates; no regenerated card is shown before the full gate passes.
7. **40-card partial pack.** Make one card exhaust two repairs: that card and its dependents are BLOCKED and listed first, unaffected cards are delivered, the pack is labelled PARTIAL, and the per-run call cap stops further launches.
8. **Served-model collision.** Make `models.jsonl` show two roles served by one model, or one served-model entry "unknown": the run reports "independence unknown" and does not report a pass for independence.
9. **Boundaries.** 0 decisions yields EMPTY with no agent launched; 1 decision yields a full card with do-nothing and ask-the-owner; 40 decisions follow section 2.
10. **Recording and resume.** Concurrent edit outside the approved section survives; overlapping edit stops; a repeated answer makes no duplicate; no owner response means zero writes; interrupted debate cannot yield PASS. Unit tests cover `blind-score` on canned reader output and rejection of an invented legend line.
11. **Contract and version guard.** `decide contract` prints the schema strings, module version and minimum CLI version; a mismatch exits 12 with a named error. An older CLI (no `decide` command, click exit 2 "No such command") makes the skill report "installed CLI too old", not a usage error. Changing the rubric file, the stage table or a `decide-*` agent file after a run makes resume refuse it (digests differ).
12. **Exit-code collision.** A test asserts 10 means PARTIAL and 11 means EMPTY for Decide, never the ledger's REVISE and ESCALATE, and that no Decide code equals 3 or 4 (used by `stoprule`).
13. **Owner answer through the CLI.** `answer` re-enters only the cards the answer names in `edges.json`; the result state is AWAITING_OWNER while waiting; `record-plan` rejects an edit for an unanswered card.
14. **40-card dry run and background poll.** Measured before the first release; a stage over 120 seconds writes a state file the skill polls; the per-stage timeout and the call cap stop further launches.
15. **Engine-edit guard.** For any engine edit filed under issue 549, a test that the default manifest output, the pinned stage tuple and the 13 recorded manifests are unchanged; before any lens edit, check whether a test pins the `LENSES` tuple (UNVERIFIED today).
16. **Tools-free reader.** The parent runs the checks and passes the results in; the reader never calls the CLI or a script.

## 13. Cost and time

<!-- Source: V2 s11 and V4 s11 (budgets); probe INV-025; amendment 9 -->

All figures are planning estimates. None is measured. The four candidate drafts disagreed (57 calls versus about 90 for similar inputs), so no draft's figure is trusted. Each run records its actual agent count and elapsed time.

**Unbatched baseline (not an upper bound).** At least four sonnet-alias calls per open card: the judge, the sensitivity brief, the claim verifier and the semantic grader. For 40 open cards that is 4 x 40 = 160 or more calls, before collectors, option work, rebuttals, blind reads and repairs.

**Batched plan.** Advocates take up to five cards per call, claim checks run per card. For N open cards, with B = N / 5 batches rounded up:

| Duty | Alias | Calls | N = 5 | N = 40 |
|---|---|---|---|---|
| Evidence collectors (one per card) | haiku | N | 5 | 40 |
| Legend reading (once per record) | haiku | 1 | 1 | 1 |
| Classification brief | sonnet | B | 1 | 8 |
| Advocates (3 stances) | sonnet | 3 x B | 3 | 24 |
| Rebuttals | sonnet | 3 x B | 3 | 24 |
| Judge | sonnet | B | 1 | 8 |
| Sensitivity brief | sonnet | B | 1 | 8 |
| Claim verifier (per card) | sonnet | N | 5 | 40 |
| Semantic grader (per card) | sonnet | N | 5 | 40 |
| Blind reader (per card) | haiku | N | 5 | 40 |
| Total | | | 30 (19 sonnet, 11 haiku) | 233 (152 sonnet, 81 haiku) |

**Repair allowance.** Each repair adds one rewrite, one claim re-check, one blind read and one grade (4 calls). Worst case, 2 repairs on every card adds 8 x N calls: 40 for N = 5, 320 for N = 40. This is a bound on the plan, not an expectation.

**Per-run cap.** The run takes a call cap as an input and stops launching agents when it is reached, then delivers PARTIAL with the remaining cards BLOCKED and the reason "cap reached". A proposed default is 1.5 times the batched total (about 45 for N = 5 and 350 for N = 40); that default is the orchestrator's judgement, not a measured value.

**Time.** For five open decisions the drafts estimated 25 to 40 elapsed minutes (V2) and 25 to 35 (V4), with advocates in parallel and without owner response time or repairs; a repair adds 5 to 10 minutes. No time estimate exists for 40 cards: UNVERIFIED. Scripts take under a minute.

**Comparison.** The old process was five agents of about two minutes each, with about 4 of 40 claims checked (claim R-005, a documented historical figure). Decide is more costly but checks every claim.

## 14. Risks

<!-- Source: new; V2 s11 (main weakness and cheapest control); V1 s12; V3 s14; V4 s11 -->

Likelihood and impact are Low, Medium or High and are the orchestrator's judgement, not measurements.

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Agents share one mistaken interpretation (V2's main weakness) | Medium | High | Cheapest control: require direct owner quotations, the local legend and a "what would disprove this?" line for every binding premise. This costs less than another debate panel and targets the authority error |
| Legend misread, so every label is wrong (V3) | Medium | High | Script checks the quoted line exists; the verifier re-checks the mapping every run; the map is shown with the first card |
| The evidence pack is a single point of failure (V1) | Medium | High | Quotation re-fetch, searched-sources rule, searched list shown on each card |
| Blind reader confidently reconstructs missing meaning (V4) | Medium | Medium | Every answer needs an exact quoted passage graded against the card; deletion mutations prove the gate notices missing substance |
| Reader and grader are weaker or same-family models with correlated misses; "haiku-alias" is Tier 2, not real Claude Haiku | Medium | Medium | Report as a tested proxy; manual replay before release; record served model |
| Served-model collision makes "independent" agents one model (defect D11 is ignored for now by owner direction, so the resolver may re-admit a used model) | Medium | Medium | `models.jsonl` records the served model of every agent and the run reports "independence unknown"; revisit when D11 is fixed |
| Authority claim enters through caller text or an agent-posted comment under the owner's login | Medium | High | Owner routes (section 3); caller text Unverified |
| Instructions hidden in issue comments steer a collector; read-only Bash is an instruction only | Low | High | Snapshot text is data; collectors never write; tool-list limits cannot restrict Bash (probe INV-009), so the risk stays open |
| Cost grows with card count; a loop of repairs runs long | Medium | Medium | Per-card repair cap, per-run call cap, recorded actuals |
| The Decide module depends on the unfinished review engine (issues 520 and 549 are open; the shadow-mode exit gate failed on 2026-11-13) | High | High | Soft dependence (assessment of 2026-11-27): the first slice lives inside `review/decide/` and changes no engine behaviour; the five engine needs are handled in section 11; owner decision 6 was answered yes on 2026-11-27; no standalone fallback exists because the owner requires a module |
| Conditional GitHub writes unsupported, so the write race stays | Medium | Medium | Disclose the race, three-way merge, read-back |
| Owner fatigue from many one-at-a-time cards | Medium | Medium | Index table linked by path; the owner picks the order; multi-card replies handled per card |
| A session edits GitHub directly, bypassing plan-only recording | Low | High | Procedure rule in the skill; no mechanical lock (section 9) |
| Output-style text injected into the reader shapes its answers | Low | Medium | Record supplied bytes; section 15 open item |
| Skill, agent files, CLI and engine data carry versions and only the engine schema was checked (probe INV-001) | Medium | High | The version guard of section 11 (schema strings, module version, minimum CLI version, digests) |
| The rubric lives in the skill while the CLI computes the verdict, so one card could flip with no record (INV-002) | Medium | High | Digests recorded in the result file; verdict and resume refuse mixed digests |
| An older CLI has no `decide` command, so click exits 2 and exit 12 is never reached (INV-006) | Medium | High | The skill probes `decide contract` and reports "installed CLI too old" |
| Owner answers arrive days after the run ended (INV-004) | High | High | `answer` and `record-plan` subcommands; AWAITING_OWNER result state; an answer counts only for a card it names |
| "Two engine edits" hid five needs (INV-012) | High | High | The section 11 handling table: each need is an engine edit under issue 549 or a Decide-owned copy with a deletion trigger |
| A 40-card run does not fit one foreground call (INV-018) | Medium | High | Background stages with a polled state file; timeout and call cap; a measured dry run |
| Reuse is claimed for the arrangement alone, and "thin skill" hides that the skill runs the pipeline (INV-027, INV-028) | High | High | Reuse means loading `sc-decide-protocol`; the wording is "skill plus module"; `run` is not promised until piloted |
| Engine edits filed under issue 549 have no reviewer, and 549 has no assignee (INV-030) | High | High | The owner names the reviewer and a dated checkpoint in chat (owner decision 8); sub-items do not change 549's close rule |
| Collision with the engine unification and with tests that pin the stage tuple and the lens list | Medium | High | Additive edits only; no unification branch exists today; the guard test in section 12 |
| Exit codes 10 and 11 collide with the ledger's meanings | Medium | Medium | The contract names Decide's meanings and a test asserts them |
| Ownership of `cli/review/` is undecided and an unreconciled ledger twin already exists | High | Medium | A copy register with a deletion trigger for each Decide-owned copy; the owner names the reviewer |

## 15. Open items and unverified claims

<!-- Source: repo-claims verification; invariant probe; plan section 15 -->

Facts still unverified:
- R-017: no `--owner-login` flag exists; owner identity is an explicit input in this spec, and the final input form is not designed.
- R-022: whether GitHub supports conditional writes to an issue body (no local use found; GitHub itself not tested).
- Which tiers the owner may use in this workspace.
- Stability of the review core's `panel resolve`, manifest and citation pieces: the auditor did not read the manifest validator or several module bodies.
- Which model actually served each agent in this brainstorm: not recorded.
- Whether the installed `sc-review-ledger` skill can be depended on (present today, claim R-012; not required).
- Whether the reader launch receives injected output-style text, and whether read-only collector Bash can be enforced.
- Whether the Coordinator checkout holds the issue 409 record file at the path in section 3.
- The time cost of a 40-card run, and every number in section 13.

Decisions: decision 6 was answered by the owner in chat on 2026-11-27 (yes); the others are still open and this spec records none of them:
1. Approve or change the proposed file names, paths and the `/sc:decide` command name.
2. Whether an owner-answer regeneration resets the two-repair count of a card; until decided, it counts against the same two.
3. Whether to extend the alias-policy test to pin Tier 3 or 4, with an `E-TIER-UNAVAILABLE` stop.
4. The per-run call cap default (section 13).
5. Whether to open a GitHub issue for this spec (the launch brief's Step 2). Yes: the issue is filed only after the owner has seen this spec. No: nothing is filed. As of 2026-11-27 no issue exists for the Decide module; the engine itself is tracked by issues 520 (Centralized Review Panel) and 549 (Review-Panel Merged Efforts), both open and unassigned.
6. ANSWERED (owner, chat, 2026-11-27): adopt the recommendation "skill plus module" and start the first slice inside the engine, in `review/decide/`. How to sequence the Decide module with the engine work (original question, kept for the record). The module needs changes in the engine: a profile-declared stage list for the manifest, a `decide` lens entry or a data-driven lens registry, a shared hard-fail quotation check, a per-card repair cap, and a defined dispatch for every model (section 11). Build them inside the unification work of issues 520 and 549, or as a Decide-led first slice of the engine? Consequence of waiting: the Decide build is blocked until those changes exist.
7. Model configuration for broad evals across all tiers (Tier 1 to 4) through ccsession model ids. The risk evaluation is in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`. Until decided, section 11 keeps aliases only. Related issues filed on 2026-11-27: issue 915 (Allow agent calls to accept ccsession model IDs as well as standard CC model aliases) and issue 916 (Refactor all agents to use ccsession model IDs instead of CC aliases, a sub-issue of 915).
8. Who reviews the engine edits, and by what date is the first checkpoint? Name a person and a date. No answer: engine edits are not filed and Decide keeps every copy inside its module.
9. May Decide file its engine edits as sub-items under issue 549, leaving 549's close rule unchanged? Yes: the sub-items are filed and 549 stays the single record. No: the engine edits wait for the unification plan, which has no date.
10. Add `decide` to the engine's lens list and lift `_check` now, or only when a Decide card needs them? Now: two small pull requests go first. Only when needed: neither is made until then.
11. List `run` in the first contract as "reserved, not available until piloted", or omit it? Reserved: callers see where it will go. Omit: nothing is promised before a pilot.
12. Approve Decide's own exit codes (0, 10, 11, 12, 1, 2)? Yes: they are written into the contract and tested. No: the scheme and the tests change.
13. Approve a measured 40-card dry run before the first release? Yes: run time and the call cap are set from data. No: the thresholds stay provisional.

## 16. References

- Launch brief: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/00-LAUNCH-BRIEF.md`
- Context preamble: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/01-CONTEXT-PREAMBLE.md`
- Process evaluation (root causes, its section 6): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md`
- Exemplar: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`
- Counterexample: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/04-COUNTEREXAMPLE-original-summary.md`
- Refactor plan: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/refactor-plan.md`
- Base selection: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/base-selection.md`
- Invariant probe: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/invariant-probe.md`
- Diff analysis: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/diff-analysis.md`
- Round 3 amendments: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/round3-amendments.md`
- Round 3 responses: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/round3-responses.md`
- Reuse audit: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`
- Repo claims verification: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/repo-claims-verification.md`
- Engine versus skill recommendation (adopted 2026-11-27): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/merged-recommendation.md`
- Dependency assessment of issues 520 and 549: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`
- Follow-up notes for when 520 and 549 close: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/reassessment-notes-after-520-549.md`
- Model alias risk evaluation: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`
- V1 scribe: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-1-sonnet-scribe.md`
- V2 analyzer (base): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-2-haiku-analyzer.md`
- V3 architect: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-3-sonnet-architect.md`
- V4 qa: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-4-haiku-qa.md`
- Merge log: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/merge-log.md`

