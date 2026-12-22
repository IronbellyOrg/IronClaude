### V2 (two testable checkpoints, specified from what can be tested), Round 3: Final argument

#### Strongest opposing case

**V1, Round 3** (`round3-V1.md`) answers all four HIGH findings with rules that live in named files: a gate trace before any study (INV-001), a Success Criterion plus a disposition check at the merge (INV-002), a frozen 2-of-4 facet rule for "candidate" (INV-005), and a per-case snapshot by folder timestamp with a canary (INV-006). It also found that a `git archive` extract creates no worktree (INV-007), which I re-checked: `891f61d77` holds 20 Decide eval `.py` files and none of its 3,566 tracked `.dev/brainstorms` paths contains "complexity" (`git ls-tree`, today).

**V3, Round 2** (`round2-V3.md`) holds the strongest remaining limit on the whole eval: the fetcher stores today's title, body, state and labels (`fetch_candidates.py:115-124`, re-read today) and the 6-word audit misses paraphrase, so no issue filter certifies an as-of replay.

I adopt both. My additions below are the tests that catch each rule failing, and two defects in V1's rules that its tests would not catch.

#### Responses to the criticisms of V2 and to the open findings

**Criticism of V2 still open (`round2-V3.md` response 1): `not screened` is incomplete coverage, not R2 compliance. Conceded.** Rule (`refs/reuse-scan.md`, Wave 3 check): on the light path `reuse_check_status` can never be `pass`; it is `degraded` with reason `issues not screened`. Test: an assertion on every light-routed case that the status is `degraded` and the reason is present.

**INV-001 (sufficiency). Adopt V1's gate trace g1 to g4, plus one attribution scorer.** A pass of S1 counts for arm B only when a provenance chain exists: a sibling row in `enrichment/neighbourhood.md` → a Required Design row in the seed brief → the assigned `variant-*.md` section → a disposition row in `merged-requirements.md`, each citing the same file. Where: new grader type `chain_traced` in `.dev/eval-workspaces/sc-brainstorm/grader.py`. Test: an S1 pass without the chain is reported as "not attributable to the change" and does not count toward the case-1 gate. This turns "sufficiency asserted" into a per-run check, not only a pre-study trace.

**INV-002 (merge drops the required design). Adopt V1's two-part rule** (Success Criterion per Required Design, which the adversarial base score already rewards: `requirement_coverage` weight 0.30 is "grep-match source requirements in variant", `~/.claude/skills/sc-adversarial-protocol/SKILL.md:220-222`, read today; and the Wave 3 disposition check). Test I add: a planted-drop fixture, a merged file with one disposition row removed, on which the Wave 3 check must report `required_designs_dropped` of 1. Without it the check itself is never exercised.

**INV-005 ("candidate"). Adopt V1's 2-of-4 facet rule, with one correction.** V1 freezes the rule against rater labels "on the rater-labelled topics"; if those are the 24 scored topics, the rule is tuned on the test set. Rule: the facet threshold is set on the 6 held-out calibration cases only, then frozen; on the 24 scored topics the rates (at most 1 of 12 no-candidate topics triggers an extend design, at least 10 of 12 candidate topics do) are pass lines, never tuning targets. Each facet match carries one quoted line that `evidence-validator` re-Reads; an unverified quote does not count toward the 2.

**INV-006 (replays see the answer). Adopt V1's per-case snapshot, earlier-run exclusion and canary, with one correction.** V1 cuts issues "at the highest number that existed at case time (`fetch_candidates.py:111,155`)", but the script stores no creation date (fields at `:117-123`: number, id, title, state, url, body, labels). Rule: the eval runner freezes a number-to-creation-time list captured once by a read-only API read (UNVERIFIED, no network this round) before the study; without it the issue cut is not applied and issue-side scorers are dropped for that case. Following V3, issue-side scorers (S3) are reported, never gated, on every replay, case 1 included, because #917's body can have changed after the cutoff. Gating scorers on replays: S1, S2, S4 and `chain_traced`.

**Medium findings in my area**

| Finding | Rule (where) | Test that catches failure |
|---|---|---|
| INV-003 | V1's rule: rejection lines leave `## Constraints` for the rejection table (`SKILL.md:158-159` note) | V1's `grep_regex` assertion; gate g3 |
| INV-004 | Replays run with the remote search tool removed from both arms, because it reads the default branch (`refs/handoff-routing.md:18`), not the extract | `enrichment_used` tier must be `fallback_1` on every replay run; `primary` voids the run |
| INV-007 | `git archive 891f61d77` into an empty temporary folder; no worktree, branch or registration; owner confirms the reading of `CLAUDE.md:149,152` | `git worktree list` identical before and after the study |
| INV-008 | Under `--dry-run`, Wave 2A runs code queries only, no screen, no post-merge check; prints planned slots (`SKILL.md:252-257`) | New dry-run case (dry-run validation is still deferred, `SPEC.md:518`): `dir_count` of `screen-*`, `related-*` and `reuse-check.yaml` is 0 |
| INV-009 | Slots assigned after the downgrade and on the F1 retry (V1); replays fixed at standard depth, 3 proposals. New: the Wave 2B budget arithmetic (`SKILL.md:239-243`, inputs are proposals, depth and personas only) is computed at the start of Wave 2A, and a run that would STOP spawns no screen | `agent_spec` instruction count (`SKILL.md:390`); a deep 3-proposal case must STOP with zero `screen-*` files |
| INV-010 | Behaviour queries in their own route-gated row in every domain (V1) | S9 requires, besides the `routing` label: full route has a query log of at least 2 queries and `related-*` files or a `skipped` reason; light route has at least 1 query and the `not screened` reason |
| INV-011 | Adapter catches `E-NO-ORIGIN`, `E-GH-AUTH` (`create.md:13-14`), `E-RELATED-CHECK-FAILED` (`:22`), `E-WORKER-NO-OUTPUT` (`:24,45`), `E-SCREEN-INVALID`, `E-RELATED-INVALID` and any other `E-` STOP, recording `quality_tier: skipped` with the code | Two fixtures: an invalid repository name, and a run with `gh` unauthenticated; both must finish with issue coverage skipped |
| INV-012 | Screen anchor is a 300-word neighbourhood description (V1); judging stays unbounded as `create.md:34` requires; more than 50 flagged issues sets `screen_overbroad: true` | Index no-truncation test on every Duplicate, Overlap and Blocked-by ruling; flagged counts reported in the cost pilot |
| INV-015 | Conceded: 4 production files, about 250 lines, plus `fetch_candidates.py` at P1 is "substantial" by the adopted bound | Stated in the merged requirements as needing owner acceptance |
| INV-016 | Case 1 is a gate: B passes S1, S2, S4 and `chain_traced` in at least 4 of 5, A in at most 1 of 5 (V1). Corpus unit is the topic. Checked today with `stats.sign_test`: 6 and 0 gives 0.031, 6 and 1 gives 0.125, 8 and 1 gives 0.039, 8 and 2 gives 0.109; so over 12 candidate topics B must win at least 8 discordant topics with at most 1 loss | Frozen analysis plan names `sign_test` over topics and `bootstrap` over topics; Wilson on runs is descriptive only |
| INV-017 | My "minus 1 of 5" rule is withdrawn (a 20-point loss at 5 of 5). New rule: no candidate topic may go from pass to fail and no negative topic may fail; V3's protected list; at most 3 variants in total; the chosen one is confirmed on fresh seeds (V1) | Planted bad citation must give `unverified_claims` at least 1; the synthetic R5 case must run the overflow pass |
| INV-018 | V1's table-to-lines converter and 6 format twins (5 of 6 agreement) | Added blinding check: a judge guesses the arm from 10 converted pairs; above 7 of 10 correct, judge scorers S1 and S4 are reported only and the deterministic scorers (S2, S6, `chain_traced`) gate |

#### Updated assessment

All four HIGH findings now have a rule, a home and a failing test. Two of them narrow what the eval can claim, and the merged requirements must say so: a merge that drops a required design is measured, not repaired (INV-002), and replays gate only on code-side scorers (INV-006). Two corrections to V1's rules matter: the facet threshold must be tuned on held-out cases (INV-005), and the issue cut needs creation dates the fetcher does not store (INV-006). No vote moves a winner; the findings change reasons, not the evidence between variants.

#### Concessions and strongest dissent

Concessions: the light path is partial R2 coverage, so its status is `degraded`; my S9 checked only a label (INV-010); my case-1 line passed at A 2 of 5 (INV-016); my `/ponytail` rule allowed a 20-point loss (INV-017); my calibration did not test arm B's format (INV-018); my dry-run rule ran Wave 2A screens (INV-008); the change is "substantial" (INV-015).

Strongest dissent: the gate trace alone is not enough evidence of sufficiency. It runs 3 times before the freeze and says nothing about the scored runs. Without a per-run provenance chain, a B pass can come from the model's general knowledge or from a live search, and would be credited to the change. `chain_traced` makes every credited pass attributable. Second dissent: the historical replays other than case 1 should not be on the critical path of adoption until a frozen number-to-date list exists; until then they report only.

#### Point-by-point ballot

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Behaviour queries replace the topic queries (`refs/handoff-routing.md:20-21`), now in a route-gated row that fires in every domain (INV-010). |
| S-002 | V3 | V3's principle of counting the complete change; the honest set is 4 production files and about 250 lines, "substantial" by the adopted bound (INV-015, `round2-V3.md` response 4). |
| S-003 | V1 | Held. V1 and V2 both use repo-relative and installed paths with front matter; V3 originally cited absolute machine paths (diff S-003). |
| S-004 | V1 | Number-only slots that survive `agent-spec-builder.md:101`, assigned after the downgrade and on retry (INV-009), with a disposition check and a planted-drop fixture at the merge (INV-002). |
| C-001 | V3 | Behaviour queries plus V3's four facets give the 2-of-4 candidate rule, tuned on held-out cases only (INV-005); the auditor stays off discovery (`reuse-auditor.md:47`). |
| C-002 | V1 | The only concrete pull-request change (`fetch_candidates.py:108`), with a 300-word screen anchor and an overbroad flag for the flagged set (INV-012). |
| C-003 | V3 | Every production file counts and sensitive boundaries override size (V3 "Bounds"); applied to this change it says "substantial" (INV-015). |
| C-004 | V3 | Balanced 12 and 12 topics with 6 held-out calibration cases and kappa 0.6 (`SPEC.md:577`); the held-out set is also where the candidate rule is tuned (INV-005). |
| C-005 | V2 | The verified snapshot `891f61d77` and leak audit, now an archive extract with remote search removed (INV-004, INV-007); issue-side scorers report only because the fetcher stores today's bodies and no dates (`fetch_candidates.py:117-123`). |
| C-006 | V2 | Format-neutral calibrated judges plus format twins and an arm-guessing blinding check that demotes judges to report-only when blinding fails (INV-018). |
| C-007 | V3 | The topic is the unit; checked today, over 12 candidate topics B needs at least 8 wins with at most 1 loss (`stats.sign_test` 8 and 1 gives 0.039); case 1 is a gate (INV-016). |
| C-008 | V2 | Gate on observable steering avoided, now counted only through `chain_traced` passes (INV-001); V3's projection is reported beside it, never the gate. |
| C-009 | V2 | Session usage and a pilot margin; the minus-one-run rule is withdrawn for no pass-to-fail topic, V3's protected list, at most 3 variants and a fresh-seed confirmation (INV-017). |
| C-010 | V2 | Quick exemption and S9, which now checks route-consistent artifacts, not the label alone, and a light-path status of `degraded` (INV-010). |
| X-001 | V1 | Held. Stable `status` never changes (`SKILL.md:339-343`); dropped designs and light coverage go to additive `reuse_check` fields only (INV-002). |
| X-002 | V1 | The flag gates only code queries (`SKILL.md:184`), now inside the route-gated row (INV-010). |
| X-003 | V2 | V2 raised the rule (`CLAUDE.md:152`); the archive extract creates no worktree, so the ruling becomes a confirmation, tested by an unchanged `git worktree list` (INV-007). |
| X-004 | V3 | Revert the frozen protocol without a new flag (`run/seed-brief.md:55` against `:76`), with revert triggers after adoption. |
| X-005 | V2 | V2's quick exemption fixes V1's rule (a) on the `SPEC.md:506` topic. |
| X-006 | V2 | No issue screen on the light path, recorded as `not screened` with status `degraded`, and no screen at all under `--dry-run` (INV-008). |
| A-001 | V2 | QUALIFY: computation is identical at both stages and needs source (`reuse-auditor.md:40,47`), so the auditor stays advisory and full-path only until the four pre-stage fixtures pass. |
| A-002 | V3 | REJECT: three budgets disagree (`SKILL.md:201,203`, `handoff-routing.md:77`); a fixed index with linked evidence and a no-truncation test on every Duplicate, Overlap and Blocked-by ruling (INV-012). |
| A-003 | V2 | REJECT: the fetcher keeps today's bodies and no creation date (`fetch_candidates.py:117-123`), so issue data cannot be replayed; issue-side scorers report only on every replay (INV-006). |
| A-004 | V3 | QUALIFY: only cases with a readable seed input and a commit before the folder timestamp are replayed, with own-folder and later-folder exclusion and a canary; drops are published (INV-006). |
| A-005 | V3 | QUALIFY: raters must have written no proposal and their availability is unverified; an unavailable rater stops scoring, and exclusions are published. |
| A-006 | V2 | QUALIFY: each of the 13 named assertions must run through `grader.py:127-241` before the freeze, as scorer S8, beside the new `chain_traced`, `grep_regex` and zero `dir_count` types. |
| A-007 | V2 | QUALIFY: whole-run session totals per arm (F-18); per-step attribution is an estimate, and the Wave 2B budget arithmetic now runs before any screen (INV-009). |
| A-008 | V3 | REJECT: the adapter must catch all six STOP codes of the reused steps (`create.md:13-14,22,24,30,34,45`) and any other `E-` STOP, tested by invalid-repository and unauthenticated fixtures (INV-011). |
