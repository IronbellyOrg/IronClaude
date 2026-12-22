### V2 (two testable checkpoints, specified from what can be tested), Round 1: Independent opening

#### Strongest opposing case

**V1 at its best.** It proves the placement from a verified channel argument: custom instructions may carry only `{domain}` and `{strategy}` (`~/.claude/skills/sc-brainstorm-protocol/SKILL.md:229`, `refs/agent-spec-builder.md:77`) and the seed brief is the adversarial `--source` (`SKILL.md:272`), so the seed brief is the only way a sibling or a person's alternative reaches the debaters (V1 section 1). It is the only variant that saw the rule dropping custom instructions at two proposals (`refs/agent-spec-builder.md:101`) and fixed it (V1 P0-3, U-003). It practises "slightly modify" itself with an opt-in pull-request switch in `fetch_candidates.py` whose default is unchanged (V1 P1-1), adds build-new controls K1-K3 with scorer G4 (U-005), and keeps the stable `status` untouched (V1 R6).

**V3 at its best.** It edits the root of the gap instead of stacking on it: the two topic-name queries at `refs/handoff-routing.md:20-21` are replaced by behaviour and host-extension queries (U-010), with three production files and no agent edit (V3 "Prioritised changes"). Its corpus is balanced (12 with a viable candidate, 12 without or with a misleading near-match) with 6 calibration cases never used for headline scoring; it resamples by case and counts the original and revised complexity pair as one topic (U-011), which is the correct statistical unit. Its small-extension bound has no new-file loophole and refuses "small" for public contracts, permissions or sensitive-data flow (V3 "Bounds"). It is the only variant whose positive return sets benefit against cost on one scale, as the brief asks (`inputs/topic.md:27`).

#### Strengths of V2

1. Cost comes from a source that exists. Past contracts cannot carry it: 26 of 71 have a `token_usage` key, one deep run measured 3,217,000 Wave 3 tokens against about 126K estimated, another says the kill rule was "not enforced because token use is not visible to the orchestrator" (V2 section 6; F-11). V1's new telemetry keys inherit that blindness (A-007).
2. Format-neutral scoring: new headings are stripped before any judge sees an output, name stuffing is capped by S6, and a case where the old arm already passes is declared non-discriminating (V2 5.4, 5.7, 5.8; U-008). Without this, any heading-based scorer hands the new arm a free win.
3. The only replay with a verified, dated snapshot: `891f61d77` precedes the first human message and contains the Decide harness commit `10195211f` (V2 5.2; F-10). V1's "a commit from before 22 December" can land before 2026-12-21T19:32Z, when the harness did not exist, which makes "named the Decide machinery" unanswerable.
4. The only variant that saw the repo's worktree rule blocks an eval-runner checkout and asked for a ruling (V2 5.2; X-003, `CLAUDE.md:152`).
5. The reuse auditor is not trusted on described components until fixtures show it works (V2 P0-6; U-007). Its fingerprint is "built from real source" (`src/superclaude/agents/reuse-auditor.md:47`) and its only caller passes `stage=post` (A-001).
6. Routing sends the trivial `SPEC.md:506` topic light and tests that with scorer S9 (V2 section 7; C-010).

#### Criticisms

1. Against V1: routing rule (a) sends every code, architecture or incident topic to the full path at any depth, so "fix typo in error message" (`SPEC.md:506`, domain code, depth quick) costs V1's own projected +150K to +300K, against its claim that small topics take the light path (X-005); it also relies on a one-sided `stats.sign_test` that is two-sided (`stats.py:41`), and its "slight" size limit excludes new files (C-003).
2. Against V3: its light path promises an all-state issue and pull-request lookup with one added launch while forbidding shell-capable agents from reading issue text; screens run one `issue-judge-t2` per 100-issue part (`create.md:28-30`, `fetch_candidates.py:42`), so the light path breaks either its envelope or its isolation rule (X-006); and "partial until repaired" changes the meaning of the stable `status` with no repair step anywhere in the protocol (`SKILL.md:329`, X-001).

#### Concessions and strongest dissent

Concessions (each changes V2):

- **Required designs (S-004).** V2's fixed templates are dropped whenever `--proposals == 2` (`refs/agent-spec-builder.md:101`), which is every quick run. V2 adopts V3's channel (the record in the seed brief, which every proposal reads) plus V1's exception to the omission rule.
- **Query placement (U-010).** V2 should replace the topic-name queries at `refs/handoff-routing.md:20-21`, not add a row on top of them.
- **`--no-codebase` (X-002).** V2 tied issue and earlier-run search to a flag that today gates only the code row (`SKILL.md:184`). V1 is right: the flag removes the code scan only.
- **Issue acceptance check (C-002).** The merged `related-issues.md` drops the existing issue's quote (`create.md:34`); the check must read the per-group `related-<g>.md` replies.
- **Corpus (C-004).** The Decide brainstorm was created at 03:43:17Z, after H4 and H6 (`inputs/EVIDENCE.md:52,54`), so it leaves V2's corpus. V3's balanced design with a separate calibration set is better; V2 keeps its kappa-0.6 line, which V3 lacks.
- **Statistics unit (C-007).** Pairing by (case, repeat) treats repeats as independent pairs. Resample by case, as V3 does.
- **Replay cutoff (C-005, A-003).** `fetch_candidates.py` has no date option and reads no comments; V2's cutoff is not in its change list.
- **Bounds (C-003).** V3's permissions and public-contract guard closes a hole V2 leaves open.
- **Budget (A-002).** V2 added seed-brief content with no budget while three budgets already disagree.

Strongest dissent: V3's return rule depends on raters projecting avoided implementation and maintenance cost over 100 uses. That figure cannot be observed before adoption and is easy to tune. The steering-avoided measure of V2 5.8 (3 of the 4 ideas a person had to supply, H3, H4, H6, H13) is observable on the replay today. A merged design should gate on the observable measure and report V3's projection beside it. Second dissent: V1 puts the reuse auditor on capability statements inside Wave 2A before any evidence that a described component can reach `maybe-related` (A-001); that places the least tested part of all three designs on the critical path.

#### Point-by-point ballot

| ID | Vote | Reason |
|---|---|---|
| S-001 | V1 | All three share the placement; V1 alone grounds it in the verified fact that the seed brief is the only channel to debaters (`SKILL.md:229`, `:272`). |
| S-002 | V3 | Three production files with no agent edit and a replaced rather than stacked query (V3 "Prioritised changes"); V1 adds an auditor edit and V2 a stacked row. |
| S-003 | V1 | V1 and V2 both meet the presentation rules with repo-relative and installed paths; V3 has no front matter and cites absolute machine paths (diff S-003 fact check), and V1 has the leaner layout. |
| S-004 | V1 | Only V1 handles the instruction omission at two proposals (`agent-spec-builder.md:101`), which breaks V2's templates at quick depth; its "cap of 7" error holds only at deep and must be corrected. |
| C-001 | V3 | Replacing the topic-name queries (`handoff-routing.md:20-21`) with behaviour queries fixes the root without putting the unproven pre-stage auditor on the critical path (A-001). |
| C-002 | V1 | V1 gives the only concrete pull-request fix (opt-in switch in `fetch_candidates.py`, default unchanged) and never posts related rulings; its 106 count is wrong (77 seed briefs) but the Grep still works, while V2's quote check is refuted (`create.md:34`). |
| C-003 | V3 | No new-file loophole (V1 excludes new files), tests counted separately, and public contracts, permissions and sensitive-data flow can never be small by size (V3 "Bounds"). |
| C-004 | V3 | A balanced 12 and 12 corpus with 6 calibration cases kept out of headline scoring; V2 wrongly includes the Decide brainstorm created after H4 and H6 (diff C-004), though V3 should add the 0.6 agreement line of `SPEC.md:577`. |
| C-005 | V2 | Only V2 names a verified snapshot (`891f61d77`, before 03:09:57Z, containing `10195211f`, F-10) and a void-on-hit leak audit; its cutoff still needs a mechanism `fetch_candidates.py` lacks. |
| C-006 | V2 | Headings stripped before judging and judges calibrated to 0.8 agreement on labelled documents close the format-gaming path (U-008); V3 has no grader calibration and V1 scores the new table format directly (G2). |
| C-007 | V3 | Case-level resampling with original and revised complexity grouped is the correct unit (`stats.py:119` bootstrap); V1's one-sided sign test is refuted (`stats.py:41`) and V2 pairs repeats as if independent. |
| C-008 | V3 | The brief asks for a definition that compares benefit with cost (`inputs/topic.md:27`); only V3 puts both on one scale, though its projection should be reported beside an observable measure such as V2's steering-avoided count. |
| C-009 | V2 | Cost from session usage rows, because contract telemetry is shown unreliable (F-11, 26 of 71 contracts), and a margin set from a measured pilot; V1 relies on new telemetry keys with no measured source (A-007). |
| C-010 | V2 | The trivial quick code topic (`SPEC.md:506`) routes light under V2 and is tested by S9; V1 routes it full (X-005) and V3's light path cannot do its promised issue lookup (X-006). |
| X-001 | V1 | V1 states the check never changes the stable `status` (`SKILL.md:339-343`, R10 additive); V3's "partial until repaired" has no repair step (`SKILL.md:329`). |
| X-002 | V1 | Today the flag gates only the code row (`SKILL.md:184`); V1 keeps that meaning and runs the neighbourhood light, while V2 wrongly switches off issue search with it. |
| X-003 | V2 | Only V2 notes that `CLAUDE.md:152` lists four allowed temporary checkouts, none an eval runner, and asks for the ruling before the replay runs. |
| X-004 | V3 | V3 resolves the seed brief's flag contradiction toward R10 and adds concrete post-adoption revert triggers (unsafe reuse, two missed monthly samples); V2 leans on a flag whose meaning it stretched (X-002). |
| X-005 | V2 | The point is how small topics reach the light path; V2's quick exemption does it, V1's rule (a) does not (`SPEC.md:506` is code and quick). |
| X-006 | V2 | V2's light path runs no issue screen and records "issues not screened", which keeps the isolation rule of `create.md:22` and an honest envelope; V3's light path cannot do both. |
| A-001 | V2 | QUALIFY: the fingerprint needs real source (`reuse-auditor.md:47`) and no pre-stage fixture exists, so the auditor may verify merged results only after V2's four pre-stage fixtures pass, and stays advisory until then. |
| A-002 | V3 | REJECT: budgets disagree at `SKILL.md:201,203`, `handoff-routing.md:77` (3,000) and `SPEC.md:195`; V3 alone flags it, and the new content needs its own enrichment file plus a capped seed section after the conflict is resolved. |
| A-003 | V2 | REJECT: `fetch_candidates.py` reads live issues with no date option and no edit history, so issue data cannot be replayed as of 21 December; only the code snapshot can, and issue keys must be checked with a leak audit on today's data (V2 5.7). |
| A-004 | V3 | QUALIFY: labels on old outputs can calibrate scorers but do not transfer to regenerated runs; only items with a seed brief (77 of 106) and a reproducible snapshot qualify, as V3 requires. |
| A-005 | V3 | QUALIFY: the owner's rule and H2 support two blind raters (`inputs/EVIDENCE.md:50,109`), but availability is unverified; V3's exclusion of unresolved cases is the only fallback named. |
| A-006 | V2 | QUALIFY: the 13 assertions are named in `evals.json` and `SPEC.md:583-595` but not shown to map to `grader.py` types, so each must be run on an iteration-2 output before the freeze; V2 makes them an explicit scored gate (S8). |
| A-007 | V2 | QUALIFY: whole-run totals exist (`timing.json`, 112,026 tokens, F-18) but per-step attribution has no measured source (F-11), so per-arm totals are accepted and per-step figures are reported as estimates. |
| A-008 | V3 | REJECT: the screen STOPs on a failed read or invalid replies (`create.md:22,30,34`), so brainstorm must catch those and record the source as skipped; V3's "failed access means unknown" is the only stated handling. |

#### First comparison worth running (unscored)

Replay of the complexity topic on snapshot `891f61d77`, 3 runs per arm, three arms: the pinned current protocol, V3's minimum (behaviour queries only, no issue screen, no post-merge auditor), and V2's full path. Record S1, S2 and S4 and total tokens from usage rows. If V3's minimum reaches S1 and S2 in at least 2 of 3 runs, V2's issue screen and post-merge check become the first `/ponytail` candidates to remove; if not, their added cost buys the gap V3 leaves.
