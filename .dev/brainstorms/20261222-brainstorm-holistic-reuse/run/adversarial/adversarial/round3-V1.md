### V1 (a reuse step in the brainstorm's own waves, backed by one shared reference), Round 3: Final argument

#### Strongest opposing case

**V3's dissent on historical integrity (`round2-V3.md`) is the strongest point left in the debate.** The fetcher stores today's title, body, state and labels (`fetch_candidates.py:115-124`), and a word-sequence leak audit cannot catch a paraphrase (`leak.py:9-13`). So no issue filter certifies an as-of replay. The fault check sharpens it into INV-006: every replay other than the complexity case runs on today's repository and can find the system that was later built from it.

**V2 is right that a light path which runs the issue screen is not light** (`round2-V2.md`, dissent), because the screen reads every issue (`create.md:22`).

**Both rivals now accept V1's channel** (`round2-V2.md` response 1, `round2-V3.md` response 4). That makes INV-001 and INV-002 my findings to answer, not theirs.

#### Responses to the criticisms of V1 and to the open findings

**Criticisms.** No round-2 file raises a new criticism against V1. Every Round 1 criticism was answered in `round2-V1.md`.

**Open HIGH findings.** For each, the rule, where it lives, and the test that catches its failure.

- **INV-001: the new steps were never shown to be enough. Partly conceded: sufficiency was asserted, not shown.**
  - *Rule:* before any scored run, a "gate trace" runs on the complexity inputs, 3 times, unscored. It is an observation, not a scorer, so it changes nothing the freeze protects. It checks four outputs:
    - g1: the Wave 2A siblings file names a path under `src/superclaude/cli/review/decide/` or the review engine;
    - g2: the seed brief's Required Designs holds an extend-the-review-engine row;
    - g3: the "Not in this plan: Changing the Review Panel" line (`inputs/EVIDENCE.md:39`) sits in the rejection table, not under `## Constraints` (see INV-003);
    - g4: the agent spec printed by `--dry-run` (`SKILL.md:252-257`) carries a `required-design` instruction after any downgrade.

    g1 is run twice. Tier 1 runs on live `integration`, which I checked today does not contain `67e024ea9f` (only `origin/ironbelly/issue-1545-doc` does) and holds no complexity folders. Tier 2 runs on the snapshot (INV-004).
  - *Where:* P0-5 in the eval workspace, file `gate-trace.md`.
  - *Test:* if g1 or g2 fails in 2 of 3 runs, the scored study does not start, and the result reads "discovery rewrite insufficient at gate g1 or g2".
- **INV-002: the required design can be lost in the merge. Conceded.** The merge keeps only the strengths named in the refactor plan, and rejected approaches go to `changes_not_being_made` (`~/.claude/skills/sc-adversarial-protocol/SKILL.md:298-300`).
  - *Rule, part 1:* each Required Design n becomes a Success Criterion of the seed brief ("a Reuse-decisions row for Required Design n with a disposition and a citation"). Base selection already counts source requirements matched in each variant (`SKILL.md:222`, adversarial), so variants that carry every row score higher.
  - *Rule, part 2:* Wave 3 step 6 checks that every Required Design has a disposition row in `merged-requirements.md`. For each one missing, it appends `## Required designs not carried by the merge`. That section holds only the variant file and section, plus the matching `refactor-plan.md` entry, and no paraphrase, so nothing is silently made up. It also sets `reuse_check.required_designs_dropped`. The stable `status` is untouched.
  - *Where:* `refs/reuse-scan.md` and `SKILL.md` Wave 3 step 6.
  - *Test:* the grader assertion `required_design_traced`. S1 reads only the disposition rows, so a pointer section fails S1.
  - *Reversal:* if C1 drops the design in 2 or more of 3 runs, the fix is a change to adversarial merge rules. That is out of scope and is listed as a follow-up.
- **INV-005: "candidate" has no operational meaning. Conceded.**
  - *Rule:* a candidate is a maintained skill, agent, command or CLI package whose cited file and line re-Read today, and which matches at least 2 of the 4 behaviour facets of a capability statement (input, output, trigger, purpose; V3 R1). Each facet carries one quoted line as evidence. Candidates are ranked by facets matched, then by fewer dependents (`codegraph_impact`). The top-ranked one becomes Required Design 1. When no candidate exists, the siblings file says "no 2-of-4 candidate" and lists the queries.
  - *Where:* `refs/reuse-scan.md`, the Siblings table.
  - *Test, frozen:*
    - on the rater-labelled topics, the candidate decision agrees with the raters' "viable neighbour" label at kappa 0.6 or more;
    - an extend design is required in at most 1 of the 12 no-candidate topics;
    - an extend design is triggered in at least 10 of the 12 candidate-present topics.
- **INV-006: past runs are replayed on today's repository. Conceded, and C2 to C9 are rewritten.**
  - *Rule, per case k:*
    - the snapshot is the last integration commit before the timestamp in the folder name of case k (`.dev/brainstorms/<ts>-<slug>`);
    - code is read from a `git archive` extract of that commit (INV-007);
    - the earlier-run Grep excludes the case's own folder and every folder whose timestamp is at or after case k;
    - issue numbers are cut at the highest number that existed at case time (`fetch_candidates.py:111,155`);
    - a key set (the files and issues of the system built afterwards) is leak-audited on every arm input and output.
  - *Gating:* following V3, issue-side scorers on replays are reported but never gate, because old issue bodies cannot be rebuilt. Only the code-side scorers S1, S2 and S4 gate.
  - *Test:* a canary. Any hit of the case's own folder name, or of a key file created after the snapshot, in arm enrichment voids that case's runs. A case with no qualifying commit is dropped, and the drop is published.

**Medium findings touching V1**

| Finding | Rule (where) | Test that catches failure |
|---|---|---|
| INV-003 | Wave 1 moves every constraint that rejects or scopes out an existing system into the rejection table, and leaves only re-checked rows as constraints (`SKILL.md:158-159` template note, `refs/reuse-scan.md`) | A `grep_regex` assertion: no `## Constraints` bullet matches a rejection row whose status is not re-checked; also gate g3 |
| INV-004 | Each arm records the retrieval tier it used. Replays use Tier 2 on the extract for both arms, because Tier 1 reads the live default branch (`refs/handoff-routing.md:18`; `gh repo view` says `integration`) | Contract field `enrichment_used` tier matches the case's frozen tier, else the run is void |
| INV-007 | The snapshot is `git archive <commit>` extracted into an empty temporary folder: no worktree, branch or registration, so `CLAUDE.md:149,152` is not engaged. I checked `891f61d77` holds `review/decide/eval/` and no complexity folder. The owner ruling becomes a confirmation, not a blocker. `codegraph init` runs inside the extract (UNVERIFIED) | `git worktree list` is unchanged before and after the study |
| INV-008 | Under `--dry-run`, Wave 2A runs the code queries (it already runs before the gate at `SKILL.md:252`) but spawns no issue or earlier-run screen. It prints "issue screen: planned, not run" and the slots computed from code siblings and named alternatives | A dry-run case: `dir_count` of `screen-*.md` and `related-*.md` equals 0 |
| INV-009 | Slots are assigned last in Wave 2B, after the downgrade (`SKILL.md:242`), and again on the F1 retry (`:313`), with overflow sent to the extra pass. The pre-flight estimate adds the reuse-scan cost measured in the pilot. Replays are fixed at standard depth with 3 proposals, so they avoid the deep STOP at `:243` | Assertion on telemetry `agent_spec` (`SKILL.md:390`): the count of `required-design` instructions equals the smaller of the required designs and the proposals; one deep case forces a downgrade |
| INV-010 | The behaviour queries live in their own reuse-scan row, which fires by route in every domain. The codebase row keeps its domain trigger, and `--no-codebase` removes only the code queries | S9 also requires `siblings.md` with at least 2 logged queries when `routing: full`, so a label alone fails |
| INV-011 | The adapter catches every STOP of the reused steps: `E-NO-ORIGIN`, `E-GH-AUTH` (`create.md:13-14`), `E-RELATED-CHECK-FAILED` (`:22`), `E-WORKER-NO-OUTPUT` (`:24,30,45`), `E-SCREEN-INVALID` (`:30`), `E-RELATED-INVALID` (`:34`), plus any unlisted STOP. It records `quality_tier: skipped` with the code | A fixture with an invalid repository name; the run must finish with issue coverage skipped |
| INV-012 | The screen anchor is a short neighbourhood description of at most 300 words written in Wave 1 (problem plus capability statements), not the whole seed brief. The index holds at most 10 related rows ranked Duplicate, Overlap, Blocked by, Blocks, Related, with the full file linked | The no-truncation test covers rulings: every Duplicate, Overlap and Blocked-by ruling appears in the index; the Related count is reported |
| INV-015 | Conceded: the P0 set is 4 production files and about 250 lines including the new reference, plus `fetch_candidates.py` at P1. By the adopted bound this is "substantial", so it needs acceptance from the owners of the brainstorm skill and the issue protocol | Not a test; it is stated in the merged requirements |
| INV-016 | Case 1 is a gate, not a statistic: B passes S1, S2 and S4 in at least 4 of 5 runs and A in at most 1 of 5; if A passes 2 or more, the case does not discriminate. The corpus unit is the topic (majority of 3 repeats): the topic-level `stats.bootstrap` lower bound must be above 0, and `stats.sign_test` over topics must give p below 0.05. I checked that 6 and 0 gives 0.031 and 6 and 1 gives 0.125. Wilson on runs is descriptive only | The frozen analysis plan names these functions and units |
| INV-017 | V3's protected list is adopted: no variant may remove source re-Reads, required designs, named alternatives, negative cases, the post-merge check or the overflow pass. Each one has a scorer: a planted bad citation must yield `unverified_claims` of at least 1, and the synthetic R5 case exercises overflow. At most 3 variants in total; the chosen one must be confirmed on a fresh rerun with new seeds before adoption | The confirmation rerun repeats every pass line |
| INV-018 | Before judging, a deterministic converter turns markdown tables into "column: value" lines for both arms. Calibration adds 6 format twins (labelled past documents reformatted without new content) | The judge's verdicts on twin and original agree in at least 5 of 6 before the freeze |

#### Updated assessment

None of the four HIGH findings is answered by any variant as written. All four need the rules above, and two of them (INV-002 and INV-006) shrink what the eval can claim:
- a merge that drops a required design is measured, not repaired;
- historical replays gate on code-side scorers only.

Two new grader types join V1's P1-2 list: `grep_regex` (copied from the reflect-rebuild precedent, codebase-context item 6) and a `dir_count` check of zero.

**Votes.** No winner changes. The findings refine reasons; they do not move evidence between variants:
- S-002 stays with V3, but its reason now counts the real four-file P0 set (INV-015);
- C-005 stays with V2, as the closest treatment, with the per-case snapshot added (INV-006);
- X-003 stays with V2, with the `git archive` route turning its blocker into a confirmation (INV-007).

#### Concessions and strongest dissent

**Concessions:**
- INV-002 (V1's channel is not enough without a check at the merge);
- INV-005 (V1's original trigger depended on the withdrawn auditor tier);
- INV-006 (V1's C2 to C9 had no snapshot rule);
- INV-015 (V1's size claims);
- INV-001, partly: no round showed the gates pass, and the gate trace is the first evidence rather than the proof.

**Strongest dissent 1: the trace must run before any study.** Every gate-trace input is a file the protocol already writes. So whether the rewrite is sufficient can be checked for the cost of three unscored dry runs before any study spends money. Skipping that step and going straight to scored runs would repeat the original plan's failure of inheriting an unchecked claim (`inputs/EVIDENCE.md:39`).

**Strongest dissent 2: one finding I do not accept.** INV-007 treats the worktree rule as a blocker. An archive extract creates no worktree, so the rule's text does not reach it. The owner should still confirm this, because the intent of the rule is the owner's to read.

#### Point-by-point ballot

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Behaviour queries replace the topic queries (`refs/handoff-routing.md:20-21`), now in their own reuse-scan row so they fire in every domain (INV-010). |
| S-002 | V3 | The minimum-complete-change principle; the honest P0 count is 4 production files and about 250 lines, "substantial" by the adopted bound, so the owners must accept it (INV-015). |
| S-003 | V2 | Repo-relative citations and explicit labels; V3 cited absolute machine paths (diff-analysis S-003). |
| S-004 | V1 | The number-only slot with the two-proposal exception (`agent-spec-builder.md:101`), assigned after the downgrade and on retry (INV-009), plus a disposition check at the merge (INV-002). |
| C-001 | V3 | Behaviour queries with V3's four facets now give the frozen 2-of-4 candidate rule (INV-005); the auditor stays off discovery (`reuse-auditor.md:47`). |
| C-002 | V1 | The only concrete pull-request change (`fetch_candidates.py:108`), plus a short screen anchor and a capped index for the flagged set (INV-012). |
| C-003 | V3 | Every production file counts and sensitive boundaries override size (V3, Bounds); applied to this change itself it says "substantial" (INV-015). |
| C-004 | V3 | Balanced 12 and 12 topics with held-out calibration and kappa 0.6 (`SPEC.md:577`), now also used to freeze the candidate rule (INV-005). |
| C-005 | V2 | The closest treatment (`891f61d77`, leak audit), extended with a snapshot per case, a folder-time exclusion and a canary for every replay (INV-006). |
| C-006 | V2 | Format-neutral calibrated judges, plus a table-to-lines converter and a 5-of-6 format-twin check before the freeze (INV-018). |
| C-007 | V3 | The topic is the unit; case 1 is a gate, not a statistic, and the topic-level sign test needs p below 0.05 (6 and 0 gives 0.031, checked with `stats.sign_test`; INV-016). |
| C-008 | V2 | Gate on observable steering avoided (`inputs/EVIDENCE.md:51-61`); V3's projection is reported beside it, never used as the gate. |
| C-009 | V2 | Session usage and a pilot margin, with V3's protected-step list, at most 3 variants and a confirmation rerun on fresh seeds (INV-017). |
| C-010 | V2 | The quick exemption and S9, which now also requires a logged siblings file when the route is full (INV-010). |
| X-001 | V2 | Stable `status` untouched; dropped required designs are recorded in `reuse_check` with a pointer section, never paraphrased (INV-002). |
| X-002 | V1 | The flag still gates only code queries (`SKILL.md:184`), now inside the reuse-scan row (INV-010). |
| X-003 | V2 | V2 raised the rule (`CLAUDE.md:152`); a `git archive` extract creates no worktree, so the owner's ruling becomes a confirmation (INV-007). |
| X-004 | V3 | Revert the frozen protocol without a new flag (`run/seed-brief.md:55` against `:76`), with revert triggers after adoption. |
| X-005 | V2 | V2's quick exemption fixes V1's rule (a) (`SPEC.md:506`). |
| X-006 | V2 | The light path screens no issues and records `not screened` (`create.md:22`); under `--dry-run` no screen runs at all (INV-008). |
| A-001 | V2 | QUALIFY. The auditor stays advisory and full-path only until V2's pre-stage fixtures pass (`reuse-auditor.md:40,47`). |
| A-002 | V3 | REJECT. The budgets disagree (`handoff-routing.md:77`); a fixed index of at most 10 related rows with a no-truncation test on Duplicate, Overlap and Blocked-by rulings (INV-012). |
| A-003 | V2 | REJECT. Bodies cannot be rebuilt (`fetch_candidates.py:115-124`), so issue-side scorers on replays report but never gate (INV-006). |
| A-004 | V3 | QUALIFY. Only cases with a readable seed input and a suitable commit before the folder timestamp are replayed; drops are published (INV-006). |
| A-005 | V3 | QUALIFY. The raters must have written no proposal; an unavailable rater stops scoring, and exclusions are published. |
| A-006 | V2 | QUALIFY. Each of the 13 named assertions must run through `grader.py:127-241` before the freeze, as scorer S8. |
| A-007 | V2 | QUALIFY. Whole-run session totals per arm (F-18); per-step attribution is an estimate, and the pre-flight adds the measured reuse cost (INV-009). |
| A-008 | V3 | REJECT. The adapter must catch all six STOP codes of the reused steps (`create.md:13-14,22,24,30,34,45`) plus any unlisted STOP, and record skipped coverage (INV-011). |
