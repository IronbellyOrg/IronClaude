# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 3
- Convergence achieved: 100.00%
- Convergence threshold: 75% (0.75)
- Focus areas: All
- Advocate count: 3
- Papers in input order:
  1. architect, opus (V1, variant-1-opus-architect)
  2. qa, opus (V2, variant-2-opus-qa)
  3. refactorer, haiku (V3, variant-3-haiku-refactorer)

## Round 1: Independent openings

### V1 (a reuse step in the brainstorm's own waves, backed by one shared reference), Round 1: Independent opening

#### Strongest opposing case

**V2 (qa), at its strongest.** Every step V2 adds leaves a file a grader can read (`enrichment/neighbourhood.md`, `reuse-check.yaml`). Its eval is the hardest to fool:
- a concrete pre-session snapshot, `891f61d77`, verified in diff-analysis F-10;
- a cut-off time, a 6-word leak audit and a "case does not discriminate" rule;
- new headings stripped before any judge reads an output, so the old arm is not penalised for format;
- judge calibration at agreement 0.8 and kappa 0.6.

It also gets the cost side right. It refuses to trust the self-reported telemetry, and the evidence backs it: one deep run measured 3,217,000 Wave 3 tokens against an estimate of about 126K (diff-analysis F-11). So its margin comes from a pilot instead. It does not edit the reuse auditor, and it puts four pre-stage test fixtures in front of it first. That is the cautious answer to an agent whose fingerprint is "built from real source" (`src/superclaude/agents/reuse-auditor.md:47`). V2 has no contradiction inside itself (diff-analysis Summary).

**V3 (refactorer), at its strongest.** V3 fixes the gap at its root. It rewrites the two topic-name queries at `refs/handoff-routing.md:20-21` rather than stacking a new search on top of them, and it needs only three production files. Its statistics are the soundest of the three:
- it resamples by case, not by repeat;
- it treats the original and revised complexity documents as one topic;
- it is the only variant whose positive-return definition actually weighs benefit against cost, which is what the requirement text asks for (`inputs/topic.md:27`).

Its corpus is balanced: 12 cases with a candidate, 12 without or with a misleading near-match, and 6 held-out calibration cases. That is the best defence against rewarding forced reuse.

#### Strengths of V1

1. **The channel argument.** Agent instructions may carry only `{domain}` and `{strategy}` and must never quote the topic (`SKILL.md:229`, `refs/agent-spec-builder.md:77`). The seed brief is the adversarial `--source` (`SKILL.md:272`). So a named sibling or a person's alternative can reach the debaters only through the seed brief. V1 is the only variant that derives its placement from this (V1 section 1, first bullet).
2. **The exception at two proposals.** Custom instructions are dropped whenever `--proposals == 2` (`refs/agent-spec-builder.md:101`). V1's P0-3 keeps the instruction of any slot that holds a required design. Without that exception, V2's templates disappear at quick depth (cap 2, `SKILL.md:99`), and V3 has no template at all (diff-analysis U-003).
3. **A direct test of false reuse.** Build-new control cases K1 to K3 with scorer G4 ("the merged winner is not a forced extension"), plus a gaming guard: a reuse-table row whose file and line do not re-Read scores 0 (V1 sections 4 and 8; diff-analysis U-005).
4. **`--no-codebase` keeps its documented meaning.** Today the flag gates only the code row (`SKILL.md:184`). V1 keeps issue and earlier-run search alive on the light path (V1 R10). V2 widens the flag to switch off issue search, and V3 changes the stable `status`.
5. **A pull-request gap fix that actually has an owner.** P1-1 adds an opt-in switch to `fetch_candidates.py`, whose default skips pull requests (`fetch_candidates.py:108`, `create.md:22`). The default is unchanged, so `/sc:issue --create` is untouched. V2 leaves the tool for this "UNVERIFIED". V3 writes a new lookup and does not say who reads the untrusted text.
6. **The reuse context is never cut first.** The enrichment cap truncates in a fixed order (`SKILL.md:201`). V1 is the only variant that stops the reuse context from being truncated (U-001). The number V1 chose is wrong; see the Concessions.

#### Criticisms

1. Against V2: V2 breaks in three places. Its required-design templates (P0-4) reach no debater at two proposals, because instructions are dropped there (`refs/agent-spec-builder.md:101`) and quick depth caps at 2 (`SKILL.md:99`). Its R2 acceptance check ("Duplicate, Overlap and Blocked-by rows carry both quotes") cannot pass, because the merged `related-issues.md` never keeps the quote of the existing issue (`create.md:34`). And tying the row to `--no-codebase` silently turns off issue and earlier-run search, which the flag never covered (`SKILL.md:184`).
2. Against V3: V3's light path contradicts its own isolation rule, and its failure state has no exit. The light path promises an issue and pull-request lookup within "one added agent launch" and 4,000 tokens, but no Bash-holding model may read issue text and the screens run one `issue-judge-t2` per 100 issues (`create.md:22-30`, `fetch_candidates.py:42`; diff-analysis X-006). "Partial until repaired" has no repair step anywhere, since Wave 4 only prints next steps (`SKILL.md:329`). V3 also cites absolute machine paths, which the debate rules forbid (`instructions.txt`, rules for everyone).

#### Concessions and strongest dissent

**Conceded: V1's claims that the repository refutes.**
- **The sign test.** `stats.sign_test` is exactly two-sided (`stats.py:41`). The "one-sided p" in V1 C2-C9 is wrong; the line must read "two-sided p of 0.05 or less, at least 6 one-way discordant pairs", as in V2.
- **Seed briefs.** Only 77 of the 106 folders hold a `seed-brief.md` (diff-analysis F-12). The earlier-run Grep must read both seed briefs and merged requirements, as V2 does.
- **The cap of 7.** It holds only at deep depth. The caps are quick 2, standard 5 and deep 7 (`SKILL.md:98-101`), and a deep estimate above 250K downgrades to 3 proposals (`agent-spec-builder.md:152`).
- **The 8K budget.** It conflicts with the 3,000-token combined summary cap (`handoff-routing.md:77`) and the 5,000 to 8,000 summary (`SKILL.md:203`). The principle stands (reuse context is not the first thing cut); the number does not.
- **Per-step telemetry.** V1's per-step telemetry keys have no measured source (diff-analysis A-007). Cost must come from session usage rows, as in V2.
- **Calling `freeze_study` directly.** V1's P2-2 is refuted: `ARM_KINDS` is enforced (`freeze.py:59,340`).
- **New files.** V1's line limit leaves out new files, so a design could add any number of new files and still be "slight".

**Conceded: gaps in V1's design.**
- **Small topics.** V1's routing rule (a) sends the trivial quick code topic of `SPEC.md:506` to the full path. That contradicts V1's own promise that "small topics take the light path" (diff-analysis X-005). V2's quick-depth exemption is the fix.
- **The worktree rule.** V1 ignores the repository's worktree rule for the replay checkout (`CLAUDE.md:149,152`). V2 is right that it needs an owner ruling.
- **The auditor edit.** V1's P0-4 edits the auditor before any evidence shows a described component can reach `maybe-related` (diff-analysis A-001). V2's order is better: fixtures first, then an edit only if they fail without one.

**Strongest dissent.** All three variants agree that a required extend design must reach the debaters. Only a fixed, number-only instruction that survives the two-proposal rule guarantees it. A requirement written in the seed brief alone (V3), or a template dropped at two proposals (V2), reproduces the original failure: an option that nothing forces anyone to argue. I also hold that the reuse context needs its own protected budget. Under the 3,000-token cap at `handoff-routing.md:77`, the step meant to fix the gap is the first text truncated.

#### Point-by-point ballot

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | All three put the step in Wave 2A, but V3 rewrites the topic-name queries that cause the gap (`handoff-routing.md:20-21`) rather than adding a layer on top of them, which is the root fix. |
| S-002 | V3 | Three production files is the smallest set (R9). V1 and V2 also edit `agent-spec-builder.md`, and V1 edits `reuse-auditor.md` before any evidence shows the edit helps (diff-analysis A-001). |
| S-003 | V2 | V2 has an explicit labels section, repo-relative citations and tables. V3 cites absolute machine paths and puts `## In plain words` before its heading (diff-analysis S-003). |
| S-004 | V1 | Only V1 survives the rule that drops instructions at two proposals (`agent-spec-builder.md:101`). Its "cap of 7" must be corrected to the depth caps (`SKILL.md:98-101`). |
| C-001 | V2 | V2 runs capability queries plus `codegraph_search` for discovery and keeps the unproven pre-stage auditor out of discovery. V1 rests R1 on an auditor fingerprint that needs source (`reuse-auditor.md:47`). |
| C-002 | V1 | Only V1 names a concrete, default-safe fix for the pull-request gap (`fetch_candidates.py:108`). Its earlier-run Grep must also read `merged-requirements.md`, because 29 folders lack a seed brief (diff-analysis F-12). |
| C-003 | V2 | V2's limits are numeric and checkable by a scorer, forbid any new command, flag or required field, and source ownership from open issues because CODEOWNERS has 3 lines. V1 lets new files escape its line limit. |
| C-004 | V2 | V2 has kappa per label, a frozen seed and an exclusion of runs dated 2026-12-22 or later. V1 counts the Decide brainstorm as a corpus item although it post-dates steering messages H4 and H6 (`EVIDENCE.md:52,54`). |
| C-005 | V2 | V2 names a verified pre-session commit (`891f61d77`, diff-analysis F-10), a cut-off time, exclusions and a void-on-leak rule. V1 gives only "a commit before 22 December". |
| C-006 | V2 | Stripping headings before judging, three-call majority judges and calibration on labelled past documents close the main format-gaming path (diff-analysis U-008). |
| C-007 | V3 | V3 resamples by case and groups the two complexity documents as one topic, which is right because repeats are not matched pairs. V1's one-sided sign test is refuted (`stats.py:41`). |
| C-008 | V3 | The requirement asks for benefit compared with cost (`inputs/topic.md:27`). Only V3 weighs both, with frozen rates and sensitivity. V1 gives no benefit measure. |
| C-009 | V2 | Contract telemetry is unreliable (diff-analysis F-11), so V2's session-usage source and pilot-derived margin beat V1's per-step keys, which have no measured source. |
| C-010 | V2 | V2's quick-depth exemption and frozen routing tests route the trivial topic of `SPEC.md:506` light. V1 sends it to the full path (X-005), and V3's light path breaks isolation (X-006). |
| X-001 | V2 | V2 leaves the stable `status` alone, adds additive fields, and says the check runs only after PASS or PARTIAL (`SKILL.md:307-310`). V3's partial-until-repaired has no repair step (`SKILL.md:329`). |
| X-002 | V1 | The flag gates only the code row today (`SKILL.md:184`). V1 keeps that meaning and leaves issue and earlier-run search on the light path. |
| X-003 | V2 | V2 is the only variant that sees an eval-runner checkout is not among the four allowed temporary checkouts (`CLAUDE.md:152`) and asks for an owner ruling. |
| X-004 | V1 | V1 resolves the seed brief's conflict (flag-gated at `run/seed-brief.md:76` against keep-the-flag-set at `:55`) toward R10 and names the exact revert scope. V2's per-run off switch depends on its own widened flag meaning. |
| X-005 | V2 | Conceded. V1's rule (a) contradicts its own light-path promise. V2 routes quick depth light unless a named alternative exists. |
| X-006 | V2 | V2's light path screens no issues and says so in its output ("light path, issues not screened"), which keeps the untrusted-text isolation of `create.md:22` intact. |
| A-001 | V2 | QUALIFY. A pre-stage fingerprint of a described component must pass fixtures before it is trusted, since computation is identical at both stages (`reuse-auditor.md:40`) and needs source (`:47`). V2's P0-6 fixtures are that test. |
| A-002 | V3 | REJECT. The seed-brief budgets conflict (`SKILL.md:201,203` against `handoff-routing.md:77`, 3,000 tokens). V3 names the 3,000 line as a separate finding, but every variant still needs a protected reuse budget. |
| A-003 | V2 | REJECT. `fetch_candidates.py` reads live issues and has no date option (diff-analysis A-003), so an as-of replay needs a change-list item. V2's pinned commit and cut-off come closest, but its comment reads name an input the script does not take. |
| A-004 | V3 | QUALIFY. Valid only for items with readable inputs and a reproducible snapshot. V3 states that eligibility rule, and 29 of 106 folders lack a seed brief (diff-analysis F-12). |
| A-005 | V3 | QUALIFY. The raters must not have written any proposal and need a named fallback if one is unavailable. V3 states the independence condition and excludes unresolved items before the freeze. |
| A-006 | V2 | QUALIFY. The 13 assertions must first be shown to map to executable checks (`grader.py:127-241` reads them from `eval_metadata.json`). V2 makes them an explicit scorer and keeps the v1-compatibility cases (`SPEC.md:683-684`). |
| A-007 | V2 | REJECT. The self-reported per-wave telemetry is mostly estimates (`SKILL.md:383-389`), and one run was off by about 25 times (diff-analysis F-11). V2's session-usage source is the workable path. |
| A-008 | V3 | REJECT. The screen STOPs on `E-RELATED-CHECK-FAILED`, `E-SCREEN-INVALID` and `E-RELATED-INVALID` (`create.md:22,30,34`), so brainstorm must catch each and record coverage as unknown. V3 alone states that failed access means unknown. |

#### First comparison worth running (unscored)

**Question:** Does the required extend design actually reach a debater at two proposals? The rival is V2, the strongest one.
- **Run:** the complexity replay at `--depth standard --proposals 2`, so V2's quick-depth routing does not confound the result. Arm V1 uses the slot template plus the two-proposal exception. Arm V2 uses its row-number templates, under the unchanged rule at `agent-spec-builder.md:101`. Both use V2's snapshot (`891f61d77`), and each arm runs 3 times.
- **Score:** one binary check per run, with no judge: does any `variant-*.md` develop extending the review engine or Decide as its own placement?
- **Reading the result:** if both arms pass, the exception is unneeded and V1 drops P0-3's second half.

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

### V3 (Reuse before invention), Round 1: Independent opening

**Strongest opposing case**

Citation key: V1, V2 and V3 are the three variant files named in `instructions.txt`; section names below identify their arguments. All are in `.dev/brainstorms/20261222-brainstorm-holistic-reuse/run/adversarial/adversarial/`. Proposed changes in this opening are arguments for the merge, not edits to those variants.

V1, the architecture design, correctly makes required alternatives reach actual proposal writers. Its fixed reference-number instruction and exception for two-proposal runs address a real delivery gap. The source drops custom instructions when only two proposals exist (`src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:101`). V1 also treats a bad forced extension as an evaluated failure, with several build-new controls rather than a single happy replay (V1 sections 2, 4). Its strongest case is that inexpensive background awareness cannot replace deliberate comparison, and a small nominal diff is worthless if nobody develops the alternative.

V2, the testing design, correctly asks what observable evidence distinguishes an executed check from a promised one. Its saved checkpoint artifacts, pre-stage fixtures, blind format-neutral judgments and calibration are stronger than my bare binary checks (V2 sections 3, 5.4-5.7). It also confronts missing cost measurements instead of trusting contract estimates. This is the strongest rival overall: its approach makes false confidence harder. Its warning that a historical checkout can still expose later answers is particularly important. Neither a timestamp nor an old issue number restores an issue's old contents.

**Strengths of V3**

1. **Replace duplicated work before adding work.** V3's placement and change-list sections replace the existing topic queries rather than layering another discovery pipeline beside them. That preserves one fallback chain and one decision record. The merged design should retain this even if V2 supplies stronger checking. The behaviour questions must still preserve architecture and integration context; replacement is not permission to discard useful context.
2. **Count independent topics, not correlated outputs.** V3's evaluation section groups the original and revised complexity material and resamples topics. Running the same problem three times measures instability; it does not create three independent historical problems. This matters to the confidence interval, not merely report presentation. V2's pairing by case and repeat risks overstating evidence across a small corpus.
3. **Do not equate successful discovery with positive return.** V3 prices added discovery and upkeep against avoided work and labels the result projected. V1 equates return with staying inside a cost margin; V2 measures steering avoided. Those are useful intermediate outcomes but do not establish that saved effort exceeds added effort (V3, Evaluation and positive return; V1 section 4; V2 section 5.8). My cost projection needs stronger uncertainty rules, but it asks the right question.
4. **Make the small-extension bound cover new files.** V3's limits count all production files and add ownership, compatibility and sensitive-data boundaries. V1 excludes new files from its line bound, allowing a large new subsystem to hide under a small modification label (V1 section 7). V3 also permits a substantial extension to compete honestly rather than pretending that larger means forbidden.
5. **Retain obligations on small topics.** V3 starts light without dropping the final independent check. The purpose is a cheaper way to meet the same requirements, not a route that exempts small topics from verification (V3, Light and full routing). My resource envelope is not credible yet; that is conceded below.

**Criticisms**

1. Against V1: Its full-route rule sends every code topic through the expensive path, including a trivial correction, contradicting its claim that small topics are light (V1 section 6; `diff-analysis.md`, X-005). Its required-design mechanism is worth retaining, but the universal seven-proposal cap is wrong, and alternatives listed as not debated do not meet the requirement to debate them. Its statistical acceptance also names a one-sided result from a two-sided helper, as the agenda verifies (C-007). These are decision-changing defects, not objections to presentation.
2. Against V2: Quick runs omit both issue screening and post-merge checking, while required instructions disappear at two proposals unless an exception is added (V2 sections 3, 7; `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:101`). A comparison row inserted only into the merge does not replace an advocated design. Its quote acceptance check targets the wrong artifact: the joined issue file removes existing-issue quotations, which survive only in individual validated replies (`src/superclaude/skills/sc-issue-protocol/refs/create.md:34`). Its broad codebase-suppression rule also disables unrelated issue lookup. These shortcuts weaken explicit requirements rather than simplifying their implementation.

**Concessions and strongest dissent**

The strongest dissent is V2's demand for demonstrated checker behaviour. Calling similarity scores advisory does not prove that a source-based fingerprint works on unwritten components. The agent explicitly says computation is identical at either stage and derives its shape from source (`src/superclaude/agents/reuse-auditor.md:39-58`). I support V2's fixtures and calibration before relying on it. If they fail, independently checking citations is possible, but missed-sibling coverage remains unproven and must stay partial in the added audit field.

I withdraw V3's one-launch light envelope. The issue isolation rule needs shell-free readers, and existing screening has explicit read and validation failures (`src/superclaude/skills/sc-issue-protocol/refs/create.md:22-34`). Count those launches rather than weaken isolation. I also withdraw changing the stable result status: preserve it and add audit status and unresolved findings. My phrase "until repaired" supplies no bounded repair mechanism; this scope should report findings, not invent a repair loop.

I accept V2's calibrated graders, heading-neutral scoring and measured-usage source. V3 also needs a finite corpus-selection rule that reports exclusions; unresolved labels must not be removed merely to improve agreement. Historical eligibility requires replayable input and source state, not a label on a persuasive old output. The snapshot method and historical work-item contents remain UNVERIFIED. Missing snapshots block that replay, not permission to use today's contents as yesterday's.

Finally, the summary-budget conflict affects whether required evidence reaches debate. Merely listing it separately was insufficient. Require a fixed-size decision index with links to retained evidence and test that no mandatory decision is truncated. Retain all evidence outside the seed. No current variant establishes that this works within the competing limits. The ballot selects the closest treatment where all remain incomplete.

**Point-by-point ballot**

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Replacing topic queries avoids parallel search layers while retaining a common record (V3, Evidence and placement decision). |
| S-002 | V3 | Three production targets are the narrowest plausible starting point; fixtures and safe-reader wiring must still be counted (V3, Prioritised changes). |
| S-003 | V2 | Repo-relative citations and explicit artifact names are easier to transfer than my machine-specific paths (V2 sections 2-3). |
| S-004 | V1 | Its two-proposal instruction exception addresses a real omission rule; proposal caps and overflow still require correction (V1 P0-3; diff-analysis.md, S-004). |
| C-001 | V3 | Behaviour and host-extension queries improve existing discovery without assuming undocumented auditor precision (V3, Requirement coverage, R1). |
| C-002 | V3 | Separate pull-request coverage and explicit unknown scope avoid treating failed reads as an empty neighbourhood (V3, Requirement coverage, R2). |
| C-003 | V3 | All production files count, and sensitive boundaries override the line limit (V3, Bounds on small extensions). |
| C-004 | V2 | Per-label agreement and third-rater resolution are more testable than my unspecified label agreement (V2 section 5.1). |
| C-005 | V2 | The explicit candidate snapshot and leak audit are strongest, but historical body reconstruction is still a blocker (V2 sections 5.2, 5.7; diff-analysis.md, C-005). |
| C-006 | V2 | Calibration and format-neutral judging close failure modes absent from my six checks (V2 sections 5.4-5.5). |
| C-007 | V3 | Topic-level resampling preserves dependence among repeats and the original/revised pair (V3, Evaluation and positive return). |
| C-008 | V3 | Projected avoided work minus complete added work answers return directly, without claiming realised savings (V3, Evaluation and positive return). |
| C-009 | V3 | Explicit non-inferiority and two-resource savings tests are stronger than absence of statistical significance (V3, Cost, time and the simplification loop). |
| C-010 | V3 | Capability and uncertainty triggers keep trivial code work light; withdraw the unsupported one-launch envelope (V3, Light and full routing). |
| X-001 | V2 | Preserve stable result semantics and add independent audit fields; withdraw my stable-status change (V2 P0-5; diff-analysis.md, X-001). |
| X-002 | V1 | Codebase suppression removes code scanning, not issue and prior-document coverage (V1 R10). |
| X-003 | V2 | It identifies the worktree authorization gap instead of assuming an exception exists; no replay is authorized by this vote (V2 section 5.2). |
| X-004 | V3 | Restore the frozen baseline without adding a disabling flag or overloading an existing one (V3, Risks and reversal conditions). |
| X-005 | V2 | Its quick exemption avoids V1's all-code full route, though mandatory checks need restoration (V2 section 7). |
| X-006 | V1 | Explicit additional screen agents are more honest than my one-launch claim; keep isolation and count the work (V1 sections 3, 5). |
| A-001 | V2 | QUALIFY with pre-stage fixtures that prove useful findings before adopting the checker; source-free precision is not established (V2 P0-6; reuse-auditor.md:39-58). |
| A-002 | V3 | REJECT the assumption of available summary space; linked retained evidence and a bounded decision index need explicit truncation tests (V3, Separate findings; diff-analysis.md, A-002). |
| A-003 | V2 | QUALIFY on authenticated historical snapshots; a cutoff over today's edited bodies is insufficient, and missing snapshots block the replay (V2 section 5.2; diff-analysis.md, A-003). |
| A-004 | V3 | QUALIFY on readable original input and reproducible state; an old output label alone does not establish replay eligibility (V3, Evaluation and positive return). |
| A-005 | V2 | QUALIFY on actual independent-rater availability before freezing; unavailable raters block scoring rather than permit self-labelling (V2 section 5.1). |
| A-006 | V2 | QUALIFY on mapping each named assertion to a runnable check and testing the unchanged baseline first (V2 S8; diff-analysis.md, A-006). |
| A-007 | V3 | QUALIFY on machine-recorded usage with complete child attribution; missing measurements remain unknown and prevent a return claim (V3, Cost, time and the simplification loop). |
| A-008 | V3 | QUALIFY on a caller-owned read-only adapter that records fetch and validation failures as degraded coverage; do not invoke create mode wholesale (V3 R2; create.md:22-34). |

**First comparison worth running (unscored)**

Compare V3's replacement queries with V2's added discovery row on one small process topic and one architecture topic, using identical permitted snapshots.
Keep the same independent checker and safe issue readers in both, so only discovery placement differs.
Inspect whether either loses architecture context, misses a grounded sibling or fails to deliver an extension design at two proposals; record actual tokens and launches without assigning scores.
Do not run the historical complexity replay until its snapshots are verified. This opening checked no live evaluations; its resource envelopes and projected savings remain unmeasured.

## Round 2: Rebuttals

### V1 (a reuse step in the brainstorm's own waves, backed by one shared reference), Round 2: Rebuttal

#### Strongest opposing case

**V2 (qa)** is now the most complete base for a merge. It has the only real cost source (session usage rows), the only verified replay snapshot, calibrated judges that ignore format, and it alone saw the worktree rule. It has also adopted V1's channel: the seed-brief record plus the exception at two proposals (`round1-V2.md`, Concessions). Its new point against V1 is right, and I checked it with git today. The Decide harness commit `10195211f` is dated 2026-12-21T19:32:16Z, so "a commit before 22 December" could predate it and make scorer S2 unanswerable. `891f61d77` (2026-12-22T02:58:41Z) has it as an ancestor.

**V3 (refactorer)** has withdrawn its one-launch light envelope and its change to the stable `status` (`round1-V3.md`, Concessions). What remains is the smallest root fix (replace the queries at `refs/handoff-routing.md:20-21`), the right statistical unit (resampling by case), and a correct criticism of V1: listing extra required designs as "not debated" fails R5, under which a named alternative "becomes a required design in the debate" (`inputs/topic.md:25`).

#### Responses to the criticisms of V1

1. **Routing sends the trivial code topic to the full path** (V2 and V3; X-005). **Conceded.** `SPEC.md:506` is a code topic at quick depth, and V1's rule (a) routes it full. **Change:** take V2's routing rule with its quick exemption and S9 tests (V2 section 7). Following V3, three checks still run on the light path: the rejection table, the required-design rule, and a re-Read of every cited file and line.
2. **The one-sided sign test** (V2 and V3). **Conceded:** `stats.sign_test` is "Exact two-sided" (`stats.py:41`). **Change:** the headline statistic is V3's resampling by case (`stats.bootstrap`, `stats.py:119`), with the complexity pair as one topic. The two-sided sign test stays as a secondary check on pairs counted per case.
3. **The size limit leaves out new files** (V2). **Conceded.** **Change:** take V3's limit (at most 3 production files and 100 lines, new files included, tests counted separately). V1's no-go list joins V3's sensitive boundaries as conditions no size can override.
4. **The pre-stage auditor is on the critical path** (V2; A-001). **Conceded:** the fingerprint needs source and runs the same at both stages (`reuse-auditor.md:40,47`). **Change:** P0-4 is withdrawn, and discovery becomes V3's query rewrite. The auditor runs only in the R6 check, and stays advisory until V2's P0-6 fixtures pass. V1 now edits no agent file.
5. **The replay snapshot may predate the Decide harness** (V2). **Conceded.** **Change:** pin `891f61d77`, subject to the owner's ruling on `CLAUDE.md:152`.
6. **The cap of 7, and "not debated"** (V3). **Conceded.** The caps are quick 2, standard 5, deep 7 (`SKILL.md:98-101`). Listing extras as not debated (V1) or as rows in the merge (V2) both leave a required design with no one arguing for it. **Change:** take V3's extra debate pass (U-012). One more adversarial call compares the overflow designs with the merged winner, and under `--unattended` writes to the next `nested/adversarial-<n>/` folder, which the protocol already numbers so none is reused (`SKILL.md:297`). No new flag.
7. **The 8K budget and the per-step telemetry keys** (A-002, A-007). **Withdrawn.** **Change:** use V3's fixed decision index with linked evidence and a no-truncation test, and take cost from session usage rows (V2).

**What V1 keeps:** the seed brief as the channel; the number-only instruction with its exception at two proposals (S-004, unanimous); `--no-codebase` keeping its code-only meaning (X-002, unanimous); the default-safe pull-request switch (C-002); and the build-new controls K1 to K3 with the gaming guard (U-005).

#### Updated assessment

**V2** is the best base for the merge (its eval, cost source and routing). Its open gaps are templates dropped at two proposals, the merge-row overflow and a widened `--no-codebase`. **V3** supplies the discovery edit, the statistics and the size bound. Its gaps: its corpus lacks the 0.6 agreement line (`SPEC.md:577`), its benefit figure is projected rather than observed, and its pull-request lookup names no reader for untrusted text.

**Votes changed (6):**
- **C-001 to V3:** V2 concedes the query rewrite (U-010), and V1 has withdrawn the auditor from discovery.
- **C-003 to V3:** it closes V1's new-file loophole.
- **C-004 to V3:** V2 concedes that the Decide brainstorm post-dates H4 and H6 (`inputs/EVIDENCE.md:52,54`).
- **C-008 to V2:** gate on observable steering avoided (V2 5.8), because a projection over 100 uses cannot be observed before adoption.
- **X-004 to V3:** the same resolution toward R10 as V1, plus revert triggers after adoption.
- **A-007 reworded to QUALIFY:** whole-run totals exist (F-18).

**Votes held:** S-004 (`agent-spec-builder.md:101`), C-002 (`fetch_candidates.py:108`), C-009 for V2 (F-11), X-002 (`SKILL.md:184`).

#### Concessions and strongest dissent

**Concessions.** All seven items above. In addition, V1's P0 production edits are now:
- the reference file;
- about 30 lines of `SKILL.md`;
- the template row in `agent-spec-builder.md` plus its exception;
- V3's query rewrite in `refs/handoff-routing.md`.

That is four production files against V3's three, with no agent file. The fourth, `agent-spec-builder.md`, is the price of S-004.

**Strongest dissent 1: the debate channel.** Every rival now accepts that an extend design must be argued, but V3 still adds no instruction that guarantees an author is assigned to argue it. The seed-brief requirement "at least one proposal must develop an extension seriously" (V3, Prioritised changes) has no owner among the proposals. That is the same unowned-obligation pattern that left four of five reasons unchecked in the original plan (`inputs/EVIDENCE.md:39`).

**Strongest dissent 2: the return gate.** On positive return I side with V2. The gate should be the observable measure: steering avoided on the replay, at least 3 of the 4 ideas H3, H4, H6 and H13 that a person had to supply (`inputs/EVIDENCE.md:51-61`). V3's projected avoided cost should be reported beside it, not used as the gate. A projection of upkeep over 100 uses is rated after the fact and is easy to tune.

#### Point-by-point ballot

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | The shared Wave 2A placement is best carried by V3's replacement of the topic-name queries (`refs/handoff-routing.md:20-21`), which V1 now adopts. |
| S-002 | V3 | Three production files and no agent edit is the smallest set (R9). With the query rewrite V1 now needs four, and the fourth (`agent-spec-builder.md`) buys only S-004. |
| S-003 | V2 | V2 uses repo-relative citations, an explicit labels section and tables. V3 cites absolute machine paths, which the debate rules forbid (`instructions.txt`). |
| S-004 | V1 | Held. Only V1's number-only template plus the exception survives the rule that drops instructions at two proposals (`agent-spec-builder.md:101`). Overflow now goes to V3's extra debate pass, using the next `nested/adversarial-<n>/` folder (`SKILL.md:297`). |
| C-001 | V3 | Changed. Behaviour queries replace the topic queries at the root, and no auditor sits on the discovery path. V2 concedes this (U-010) and V1 has withdrawn P0-4 (`reuse-auditor.md:47`). |
| C-002 | V1 | Held. V1 has the only concrete, default-safe pull-request change (`fetch_candidates.py:108`), plus V3's rule that failed access means unknown. The earlier-run Grep reads seed briefs and merged requirements (77 and 81 folders, F-12). |
| C-003 | V3 | Changed. Every production file counts, new ones included, and sensitive boundaries override size. V1's new-file loophole is conceded (V3, Bounds). |
| C-004 | V3 | Changed. V3's balanced 12 and 12 corpus with 6 held-out calibration cases; V2 concedes its Decide-brainstorm error (`inputs/EVIDENCE.md:52,54`). V3 must add the kappa 0.6 line of `SPEC.md:577`. |
| C-005 | V2 | `891f61d77` precedes the session and contains the Decide harness `10195211f` (both verified today with git). V1's "before 22 December" could predate the harness. |
| C-006 | V2 | Headings stripped before judging, three-call majority and calibration at 0.8 agreement close the format-gaming path (U-008). |
| C-007 | V3 | Resampling by case with the complexity pair grouped (`stats.py:119`). V1's one-sided claim is refuted (`stats.py:41`). |
| C-008 | V2 | Changed. Gate on observable steering avoided (3 of 4 ideas H3, H4, H6, H13; `inputs/EVIDENCE.md:51-61`) and report V3's projected cost beside it, because a 100-use projection cannot be observed before adoption. |
| C-009 | V2 | Held. Contract telemetry was off by about 25 times (F-11), so V2's session-usage source and pilot margin are a precondition for any acceptance rule, including V3's. |
| C-010 | V2 | The quick exemption and S9 tests route `SPEC.md:506` light. V1's rule (a) is conceded, and light keeps the mandatory checks V3 asks for. |
| X-001 | V2 | Additive fields, stable `status` untouched, and the check runs only after PASS or PARTIAL (`SKILL.md:307-310`). V3 withdrew its status change. |
| X-002 | V1 | Held. The flag gates only the code row (`SKILL.md:184`). V2 concedes this in `round1-V2.md`. |
| X-003 | V2 | V2 alone saw that an eval-runner checkout is not one of the four allowed checkouts (`CLAUDE.md:152`), so the replay waits on a ruling. |
| X-004 | V3 | Changed. V3 resolves the flag contradiction toward R10 (`run/seed-brief.md:55` against `:76`), as V1 does, and adds revert triggers after adoption. V1's exact revert scope merges in. |
| X-005 | V2 | Conceded. V2's quick exemption is the fix V1 adopts. |
| X-006 | V2 | V2's light path screens no issues and records that it did not, which keeps the isolation of `create.md:22`. V3 withdrew its one-launch envelope. |
| A-001 | V2 | QUALIFY. Computation is identical at both stages and needs source (`reuse-auditor.md:40,47`), so the auditor stays advisory and off the discovery path until V2's four pre-stage fixtures pass. |
| A-002 | V3 | REJECT. Three budgets disagree (`SKILL.md:201,203`, `handoff-routing.md:77`). V3's fixed decision index with linked evidence and a no-truncation test replaces V1's 8K figure. |
| A-003 | V2 | REJECT. `fetch_candidates.py` has no date option and reads live bodies, so only the code state replays. Issue keys need the leak audit on today's data (V2 5.7). |
| A-004 | V3 | QUALIFY. Only items with a readable seed input (77 of 106 folders) and a reproducible snapshot are replayable. Old labels calibrate scorers but do not transfer to new runs. |
| A-005 | V3 | QUALIFY. The raters must have written no proposal, and an unavailable rater blocks scoring rather than allowing self-labelling. V3 also excludes unresolved items before the freeze. |
| A-006 | V2 | QUALIFY. Each of the 13 named assertions must be shown runnable through `grader.py` (`:127-241`) on an iteration-2 output before the freeze. V2 makes them scorer S8. |
| A-007 | V2 | Changed. QUALIFY. Whole-run totals exist (`timing.json`, F-18) and per-arm session usage is the source. Attribution to individual steps has no measured source (F-11) and is reported as an estimate. |
| A-008 | V3 | REJECT. The screen STOPs on three error codes (`create.md:22,30,34`), so brainstorm needs a caller-owned read-only adapter that records them as unknown coverage, as V3 states. |

### V2 (two testable checkpoints, specified from what can be tested), Round 2: Rebuttal

#### Strongest opposing case

**V1 after its rebuttal** (`round2-V1.md`) is now a narrow, correct core: the seed brief as the only channel to debaters (`SKILL.md:229`, `:272`), a number-only instruction that survives the two-proposal omission (`refs/agent-spec-builder.md:101`), `--no-codebase` kept code-only (`SKILL.md:184`), a default-safe pull-request switch (`fetch_candidates.py:108`) and build-new controls K1 to K3. It withdrew the auditor edit and the per-step telemetry keys, and it routes overflow designs to an extra debate pass in the next numbered nested folder, which the protocol already supports (`SKILL.md:297`, read today).

**V3 after Round 1** (`round1-V3.md`) withdrew its one-launch light envelope and its change to the stable `status`, and keeps the parts every advocate now votes for: the query replacement at `refs/handoff-routing.md:20-21`, resampling by case, the bound that counts new files and refuses "small" for permissions or public contracts, and the point that small topics keep the same required decisions.

#### Responses to the criticisms of V2

1. **Templates dropped at two proposals** (V1 criticism 1, V3 criticism 2). **Conceded** in Round 1. Change: V2 drops its two fixed templates and takes V1's number-only instruction with the exception to `refs/agent-spec-builder.md:101`, reading the record in the seed brief.
2. **Overflow as merge rows does not meet R5** (V3 criticism 2, `round2-V1.md`). **Conceded.** R5 says a named alternative "becomes a required design in the debate" (`inputs/topic.md:25`); a row in the merge has no advocate. Change: overflow goes to V3's additional debate pass (U-012), written to the next `nested/adversarial-<n>/` folder under `--unattended` (`SKILL.md:297`). The pass counts in the cost pilot.
3. **The quote check targets the wrong file** (V1 criticism 1, V3 criticism 2). **Conceded.** Change: the check reads each validated `related-<g>.md` reply, where both quotes exist (`create.md:34`), never the merged `related-issues.md`.
4. **`--no-codebase` switches off issue search** (V1 criticism 1, V3 criticism 2). **Conceded.** Change: the flag removes the code scan only; issue and earlier-run search follow the route.
5. **Pairing by (case, repeat) overstates evidence** (`round1-V3.md` strength 2). **Conceded.** Change: headline statistic is case-level `stats.bootstrap` (`stats.py:119`) with the complexity pair as one topic; the two-sided sign test is secondary, counted per case.
6. **Quick runs drop the post-merge check and the issue screen** (V3 criticism 2). **Partly rejected.**
   - Post-merge check: **conceded.** R6 has no small-topic exemption. Change: the light path keeps a cheap R6, an `evidence-validator` re-Read of every cited file and line (V1's light path), plus the rejection table and the required-design rule. Only the reuse auditor is full-path.
   - Issue screen: **rejected for the light path.** The screen has no cheap form: "There is no search and no limit on the number of issues" (`create.md:22`, read today), with one `issue-judge-t2` per 100 issues (`fetch_candidates.py:42`). A keyword shortcut would break the create rule's own reason for reading everything, and V3 itself withdrew its one-launch envelope. So the light path records issue coverage as `not screened` in `reuse-check.yaml`, never as "no related issues", and a person's named alternative or an unresolved claim still escalates to full (V3's triggers, adopted).

Other changes V2 takes from the debate: replace the topic-name queries (U-010) instead of adding a row; drop the Decide brainstorm from the corpus and take V3's balanced 12 and 12 corpus with 6 held-out calibration cases, keeping kappa 0.6 per label (`SPEC.md:577`); V3's bound for "slight", plus V1's no-go list; V3's fixed-size decision index with linked evidence and a no-truncation test (A-002); a caller-owned adapter that turns the screen's STOPs (`create.md:22,30,34`) into `quality_tier: skipped` (A-008); and for the replay, V1's issue-number filter (issue numbers are sorted and kept by the script, `fetch_candidates.py:111,155`) plus the leak audit for bodies edited after the cutoff.

#### Updated assessment

V1 is now the best source for the debate channel and the flag meaning; V3 for discovery, statistics, bounds and corpus. V2 remains the best source for the eval's defences (snapshot, format-neutral judging, calibration, cost source, routing tests), and those are the parts every round-1 ballot gave V2.

Votes changed (2):
- **S-001, V1 to V3.** V1 itself adopted V3's query replacement (`round2-V1.md`, response 4), so V3 carries the shared placement best.
- **C-008, V3 to V2.** The brief asks for "a definition of 'positive return' that compares benefit with cost" (`inputs/topic.md:27`). V2 compares an observable benefit (3 of the 4 ideas H3, H4, H6, H13 surfaced unprompted, `inputs/EVIDENCE.md:51-61`) with a measured cost margin. V3's benefit is a 100-use projection that cannot be observed before adoption. My Round 1 vote contradicted my own dissent; this fixes it.

Votes held with evidence: S-004 V1 (`agent-spec-builder.md:101`); C-002 V1 (only concrete pull-request change); C-009 V2 (F-11), now with V3's interval-based acceptance and variants developed on calibration cases only; X-001 V1 (explicit "never changes the stable `status`", `SKILL.md:339-343`).

#### Concessions and strongest dissent

Concessions: items 1 to 5 in full and item 6 for the post-merge check. V2's own production list is now the new ref, about 30 `SKILL.md` lines, the query rewrite in `refs/handoff-routing.md` and the template plus exception in `refs/agent-spec-builder.md`: four files, no agent file, the same set V1 reached.

Strongest dissent: a light path that runs the issue screen is not light. Every route that claims all-state issue coverage on a small topic must either pay about one screen agent per 100 issues or weaken the isolation rule; the honest light path records `not screened` and escalates on V3's triggers. Second dissent: the replay cannot run until the owner rules on the eval-runner checkout (`CLAUDE.md:152`); no advocate has a method that avoids it, so it belongs in the merged requirements as a blocker, not a footnote.

#### Point-by-point ballot

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Changed. V1 adopted V3's replacement of the topic-name queries (`refs/handoff-routing.md:20-21`, `round2-V1.md` response 4), so V3 carries the shared Wave 2A placement best. |
| S-002 | V3 | Three production files and no agent edit is the smallest set (R9); V1 and V2 now need a fourth, `agent-spec-builder.md`, only to survive the two-proposal rule. |
| S-003 | V1 | Held. V1 and V2 both use repo-relative and installed paths with front matter; V3 cites absolute machine paths and puts `## In plain words` before its heading (diff S-003). |
| S-004 | V1 | Held. Only the number-only instruction with the exception survives `agent-spec-builder.md:101`; overflow now goes to an extra debate pass in the next nested folder (`SKILL.md:297`). |
| C-001 | V3 | Behaviour queries replace the topic queries at the root and keep the unproven pre-stage auditor off discovery (`reuse-auditor.md:47`); V1 and V2 both adopted this. |
| C-002 | V1 | Held. The only concrete, default-safe pull-request change (`fetch_candidates.py:108`); V2's quote check was wrong (`create.md:34`) and is now moved to the per-group replies. |
| C-003 | V3 | All production files count, new ones included, and permissions or public contracts override size (V3 "Bounds"); V2 adopts it with V1's no-go list. |
| C-004 | V3 | Balanced 12 and 12 corpus with 6 held-out calibration cases; V2's Decide brainstorm post-dates H4 and H6 (`inputs/EVIDENCE.md:52,54`); V3 must add kappa 0.6 (`SPEC.md:577`). |
| C-005 | V2 | Only verified pre-session snapshot containing the Decide harness (`891f61d77`, `10195211f`, F-10) and a void-on-hit leak audit, now with V1's issue-number filter (`fetch_candidates.py:111,155`). |
| C-006 | V2 | Headings stripped before judging, three-call majority and calibration at 0.8 agreement close the format-gaming path (U-008); all three Round 1 ballots agree. |
| C-007 | V3 | Case-level resampling with the complexity pair grouped (`stats.py:119`); V2 conceded its (case, repeat) pairing and V1 its one-sided test (`stats.py:41`). |
| C-008 | V2 | Changed. The brief asks benefit compared with cost (`inputs/topic.md:27`); V2 gates on an observable benefit (3 of 4 ideas H3, H4, H6, H13) against a measured margin, while V3's 100-use projection cannot be observed before adoption and is reported beside it. |
| C-009 | V2 | Held. Contract telemetry was off by about 25 times (F-11), so session usage rows are a precondition for any acceptance rule; V2 takes V3's interval-based acceptance and calibration-only variant development. |
| C-010 | V2 | The quick exemption and S9 tests route `SPEC.md:506` light; the light path now keeps the rejection table, required-design rule and an evidence-validator re-Read, as V3 asked. |
| X-001 | V1 | Held. V1 states the check never changes the stable `status` (`SKILL.md:339-343`); V3 withdrew its partial-until-repaired rule, which had no repair step (`SKILL.md:329`). |
| X-002 | V1 | The flag gates only the code row (`SKILL.md:184`); V2 conceded its widened reading. |
| X-003 | V2 | Only V2 saw that an eval-runner checkout is not among the four allowed checkouts (`CLAUDE.md:152`); the replay is blocked on that ruling. |
| X-004 | V3 | V3 resolves the flag contradiction toward R10 (`run/seed-brief.md:55` against `:76`) and adds revert triggers after adoption; V2's per-run off switch relied on the widened flag. |
| X-005 | V2 | V2's quick exemption is the fix V1 adopted for its rule (a) on the `SPEC.md:506` topic. |
| X-006 | V2 | V2's light path runs no issue screen and records `not screened`, keeping `create.md:22` isolation; V3 withdrew its one-launch envelope. |
| A-001 | V2 | QUALIFY: computation is identical at both stages and needs source (`reuse-auditor.md:40,47`), so the auditor stays advisory and full-path only until V2's four pre-stage fixtures pass. |
| A-002 | V3 | REJECT: three budgets disagree (`SKILL.md:201,203`, `handoff-routing.md:77`); V3's fixed decision index with linked evidence and a no-truncation test is the only workable treatment. |
| A-003 | V2 | REJECT: `fetch_candidates.py` reads live bodies with no date option, so only code state replays; issue creation is bounded by number (`fetch_candidates.py:111,155`) and later edits by the leak audit. |
| A-004 | V3 | QUALIFY: only items with a readable seed input (77 of 106) and a reproducible snapshot are replayable; old labels calibrate scorers but do not transfer to new runs. |
| A-005 | V3 | QUALIFY: the raters must have written no proposal and their availability is unverified (`inputs/EVIDENCE.md:50,109`); an unavailable rater blocks scoring, and unresolved items are excluded before the freeze. |
| A-006 | V2 | QUALIFY: each of the 13 named assertions must be shown runnable through `grader.py:127-241` on an iteration-2 output before the freeze; V2 makes them the scored gate S8. |
| A-007 | V2 | QUALIFY: whole-run totals exist (`timing.json`, F-18) and per-arm session usage is the source; per-step attribution has no measured source (F-11) and is reported as an estimate. |
| A-008 | V3 | REJECT: the screen STOPs on three error codes (`create.md:22,30,34`), so brainstorm needs a caller-owned adapter that records them as skipped coverage, as V3 states. |

### V3 (Reuse before invention), Round 2: Rebuttal

**Strongest opposing case**

V1 now supplies the strongest delivery mechanism: one author owns each required alternative, number-only instructions survive two-proposal runs, and overflow receives an actual debate pass rather than a merge-table mention (`round2-V1.md`, responses 6 and What V1 keeps). Its retreat from source-free auditor discovery and unlimited new-file exclusions improves the design.

V2 now supplies the strongest measurement framework: calibrated format-neutral judges, observed usage, routing tests and a light-path citation check (`round2-V2.md`, responses 5-6 and Updated assessment). Its point that a complete issue screen has real isolation and reader costs is correct. Both rivals have adopted replacement queries rather than stacked discovery. The remaining disagreement is therefore coverage and proof, not whether to create another pipeline.

**Responses to the criticisms of V3**

1. **Light-path isolation and launch count, both rivals:** conceded. My one-launch estimate cannot include safe issue readers and the final independent check. Remove both unmeasured resource envelopes. Adopt V2's explicit `not screened` coverage when screening does not run, never an empty-results claim. However, this records incomplete issue discovery, not compliance with the issue-neighbourhood requirement (`inputs/topic.md:22`). Add partial coverage to the independent audit; do not advertise complete reuse verification on that route.
2. **Stable status and missing repair exit, both rivals:** conceded. Delete "partial until repaired" and preserve the existing convergence-based result. Add audit status, unresolved findings and coverage only; no automatic repair loop. The live protocol routes convergence at `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:307-310`, while its final step only suggests next work at line 329. Neither supports my implied repair process.
3. **Absolute paths, V1:** conceded for portable debate and merge output. Replace machine-specific citations with repository-relative citations; installed instructions retain installed lookup conventions. This changes no technical conclusion.
4. **No assigned owner for an extension argument, V1's second-round dissent:** conceded. Adopt the number-only assignment and two-proposal exception. The omission is explicit at `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:101`. My three-production-file ceiling becomes four protocol files, plus the pull-request fetcher change and its test. Count the complete change instead of defending a nominally smaller incomplete one.
5. **Uncalibrated labels, missing pull-request reader and speculative benefit, both updated assessments:** calibration and reader criticism conceded. Adopt V2's agreement requirements and V1's default-preserving pull-request fetch change, with shell-free readers and validated per-group evidence. Benefit criticism partly rejected: projected savings cannot prove realised savings, but the original variant already labels them projected. Add V2's observed steering-avoided test as a separate necessary quality check; do not rename that proxy a financial return.

**Updated assessment**

V2 remains the best base for checking and measurement; V1 supplies the debate assignment and concrete pull-request extension. V3 supplies replacement discovery, topic-level statistics and bounded extensions. No vote count proves those mechanisms work: `convergence-round1.json` reports majorities on every point, but several reasons explicitly retain blockers.

Changed votes: neighbourhood lookup (C-002) to V1 for its concrete fetch change; corpus (C-004) to V3 now combined with conceded V2 calibration; cost experiment (C-009) to V2 because measured input is a precondition and V2 now adopts my interval-based acceptance; routing and isolation (C-010, X-006) to V2 for tested quick routing with honest missing coverage; rater independence (A-005) to V3 with exclusion accounting and a missing-rater stop; usage attribution (A-007) to V2 with unknown step totals. Historical replay (A-003) changes its assumption verdict from qualified to rejected as currently implemented. Other votes remain grounded in the cited original sections and concessions.

**Concessions and strongest dissent**

All changes above are concessions for the merged design, not edits to product files. Keep original and revised complexity material in one topic group, keep independent-rater availability as a precondition, and publish every exclusion before selection. Do not discard hard cases solely to improve agreement.

The strongest remaining dissent is historical integrity. V2's issue-number filter plus phrase-leak audit does not reconstruct old bodies. The fetcher stores today's title, state, body and labels (`src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:115-124`). The leak audit checks matching word sequences, not all later paraphrases (`src/superclaude/cli/review/decide/eval/leak.py:9-13`). Therefore a clean audit cannot certify an as-of replay. Require authentic pre-steering work-item snapshots, or label that test a present-day reconstruction and leave the required historical replay blocked. The checkout ruling alone cannot solve this.

I also retain the positive-return dissent. Finding three useful ideas within a cost margin establishes useful discovery at measured overhead. It does not show avoided work exceeds that overhead. Preserve separate labels for observed quality, projected return and realised return. A projection may guide a later pilot, but no selection of the 100-use horizon after seeing scores is allowed. No live run, historical reconstruction or savings estimate was checked in this round.

**Point-by-point ballot**

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Retain replacement discovery and one carried record, now adopted by both rivals (V3, Evidence and placement decision; round2-V2.md, Other changes). |
| S-002 | V3 | Retain the minimum-complete-change principle, not the withdrawn three-file ceiling; explicit assignment adds a fourth protocol file (this round, response 4; round2-V1.md, Concessions). |
| S-003 | V2 | Portable citations and clear labels remain preferable to my original machine-specific paths (V2 sections 1-3; this round, response 3). |
| S-004 | V1 | Number-only assignments survive the explicit omission at two proposals; overflow now receives debate rather than a merge-only row (round2-V1.md, response 6). |
| C-001 | V3 | Replace topic-name queries and keep unproven auditor precision out of discovery (V3, Evidence and placement decision; round2-V2.md, Other changes). |
| C-002 | V1 | Changed. The default-preserving pull-request fetch change is concrete, with validated safe-reader handling added (V1 P1-1; this round, response 5). |
| C-003 | V3 | Count new production files and forbid size alone from legitimising sensitive boundary changes (V3, Bounds on small extensions). |
| C-004 | V3 | Changed. Balance candidate-present and misleading/no-candidate topics, keep six calibration cases separate, and add V2's agreement rule (round2-V2.md, Other changes). |
| C-005 | V2 | Its named snapshot and leak checks are strongest, but authentic work-item snapshots remain required; filters do not repair edited bodies (this round, strongest dissent). |
| C-006 | V2 | Format-neutral calibrated judges close my missing calibration and heading-based advantage (V2 sections 5.4-5.5; round1-V3.md, Concessions). |
| C-007 | V3 | Topic-level resampling and grouped complexity evidence preserve dependence across repeats (V3, Evaluation and positive return; round2-V2.md, response 5). |
| C-008 | V3 | Keep projected avoided-work comparison separate from V2's observed discovery proxy; neither alone proves realised return (this round, response 5 and strongest dissent). |
| C-009 | V2 | Changed. Measured session usage and pilot-based margins now combine with my interval-based simplification acceptance (round2-V2.md, Updated assessment). |
| C-010 | V2 | Changed. Quick-route tests plus a citation check improve small-topic behaviour, but missing issue coverage remains explicit and incomplete (round2-V2.md, response 6; this round, response 1). |
| X-001 | V2 | Preserve convergence status and add audit-only findings; no implied repair loop (this round, response 2; V2 P0-5). |
| X-002 | V1 | Retain code-only flag meaning rather than disable unrelated document and issue discovery (V1 R10; round2-V2.md, response 4). |
| X-003 | V2 | Keep the checkout ruling as a blocker; it is not authorization supplied by the debate (V2 section 5.2; round2-V2.md, strongest dissent). |
| X-004 | V3 | Revert the frozen protocol without inventing a flag or changing existing flag meaning (V3, Risks and reversal conditions). |
| X-005 | V2 | Quick exemption fixes V1's all-code full-route contradiction (round2-V1.md, response 1). |
| X-006 | V2 | Changed. Report unscreened issues honestly and remove my one-launch envelope; do not claim the incomplete route meets all discovery requirements (this round, response 1). |
| A-001 | V2 | QUALIFY on passing described-component fixtures and calibrated usefulness before trusting missed-sibling detection (V2 P0-6; round1-V3.md, Concessions). |
| A-002 | V3 | REJECT assumed spare summary space; preserve linked evidence and test mandatory-decision retention under a fixed index budget (round1-V3.md, Concessions; round2-V1.md, response 7). |
| A-003 | V2 | Changed. REJECT current as-of capability: number filters and word-sequence audits cannot reconstruct later-edited bodies (fetch_candidates.py:115-124; leak.py:9-13; this round, strongest dissent). |
| A-004 | V3 | QUALIFY on readable original input and reproducible source snapshots; old-output labels alone do not transfer (V3, Evaluation and positive return). |
| A-005 | V3 | Changed. QUALIFY on independent-rater availability and published exclusion counts; unavailable raters stop scoring, not justify self-labelling (this round, Updated assessment). |
| A-006 | V2 | QUALIFY on mapping and running every named structural assertion before freeze, rather than treating a name as an executable check (round1-V3.md, ballot A-006; V2 S8). |
| A-007 | V2 | Changed. QUALIFY on complete machine-recorded run totals; unavailable step attribution stays unknown, not a fabricated estimate presented as measurement (V2 section 6; this round, Updated assessment). |
| A-008 | V3 | REJECT unchanged create-mode failure semantics; the read-only caller adapter must record fetch or validation errors as unknown coverage (round1-V3.md, ballot A-008; round2-V2.md, Other changes). |

## Independent fault check

## Invariant Probe Results

### In plain words

Background: Three designs for making `/sc:brainstorm` (the command that turns a topic into merged requirements through several competing designs and a debate) look for existing systems before designing, and for proving with evals that it pays, have settled on one shared plan after two debate rounds (28 voting points, all agreed). This file is an independent fault check of that plan. It is not an advocate for any design. It asks where the agreed plan would fail in practice and whether the agreed rules are enough, judged on paper from the repository files and the round files. Nothing was run except a few read-only calculations and git listings.
What each answer does: No answer needed.
Risks: Four findings are open at the highest severity: the plan never shows that the new steps alone make the replay surface the review engine (the merge can drop the required design), the rule that forces an "extend an existing system" design has no trigger threshold now that the auditor left discovery, and replays of past runs other than the complexity topic would find the system that was built from them. If these stay open, the evals could pass without the change working, or fail while it works.

### Round 2.5: Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | The agreed change ALONE (Wave 2A discovery rewrite, required extend design, merge, post-merge check) makes the new arm surface the review engine as host on the complexity replay. | UNADDRESSED | HIGH | Inline gate list from replay input to scorer S1: (1) retrieval queries `refs/handoff-routing.md:16-21`, a remote search whose behaviour wording was never tried on the Decide files; (2) domain trigger `SKILL.md:184`; (3) Constraints bullets `SKILL.md:158-159`, which will hold the spec's "Not in this plan: Changing the Review Panel" line (`inputs/EVIDENCE.md:39`); (4) instruction slot `refs/agent-spec-builder.md:101` and downgrade `SKILL.md:242`; (5) the Mode B prompt that puts one instruction line before the whole brief (`~/.claude/skills/sc-adversarial-protocol/SKILL.md:2189-2196`); (6) base selection and merge (`:216-261`, `:298-300`); (7) scorer S1 (`variant-2-opus-qa.md` section 5.4). No round file passes the complexity inputs through these gates (`round2-V1.md`, `round2-V2.md`, `round2-V3.md`), so sufficiency is asserted, not shown. |
| INV-002 | sufficiency_challenge | A required extend design assigned to one proposal survives the merge when that proposal's variant is not the base. | UNADDRESSED | HIGH | Base selection scores whole variants (`~/.claude/skills/sc-adversarial-protocol/SKILL.md:216-261`), the merge takes only strengths the refactor plan lists, and rejected approaches go to `refactor-plan.md` under "changes_not_being_made" (`:298-300`), not to the merged file. The consensus only records ignored siblings after the merge and never repairs them (`round2-V1.md` response 4, ballot X-001), so the merged requirements that scorer S1 reads can lack the extend comparison even when discovery and debate worked. |
| INV-003 | guard_conditions | An inherited rejection in the topic is made harmless by a re-check table without being removed from the seed brief's Constraints. | UNADDRESSED | MEDIUM | The seed template lists every constraint as a bullet under `## Constraints` (`SKILL.md:158-159`) and every debater receives the whole brief (`~/.claude/skills/sc-adversarial-protocol/SKILL.md:2195-2196`); the re-check table (`variant-1-opus-architect.md:67`) never says the line leaves Constraints, so the required design contradicts a stated constraint in the same brief. |
| INV-004 | state_variables | The replay's retrieval sees the same repository state as the pinned checkout and the key set. | UNADDRESSED | MEDIUM | Tier 1 queries the remote default branch (`refs/handoff-routing.md:18`; the default is `origin/master`), not the pinned checkout, so both arms read today's master; the revised proposal commit `67e024ea9f` is only on `origin/ironbelly/issue-1545-doc` (git listing), so it is not directly leaked, but no round says which tier the arms use. |
| INV-005 | guard_conditions | "At least one extend design when a candidate exists" has an operational meaning of "candidate". | UNADDRESSED | HIGH | The only score that set a strength bar was the auditor's `maybe-related` tier (`variant-1-opus-architect.md:66`), and every round withdrew the auditor from discovery (`round2-V1.md` response 4, ballot C-001). What remains is "candidates with live citations" with no ranking for "the top one" (`variant-3-haiku-refactorer.md:31`), so the rule fires on any weak hit (false reuse, guarded only by the 12 negative topics) or never fires. |
| INV-006 | state_variables | Past runs other than the complexity topic can be replayed on today's repository, issues and earlier runs without the answer in view. | UNADDRESSED | HIGH | Only case 1 gets a pinned snapshot and an exclusion, and that exclusion covers only `.dev/brainstorms/20261222-*` (`variant-2-opus-qa.md` section 5.2); the other replays use the original seed brief on the live repo (`variant-1-opus-architect.md:91`) while the earlier-run Grep reads every `.dev/brainstorms/*/seed-brief.md` (`:65`), so an arm finds its own original run folder and the system later built from it, and the A-003 and A-004 votes name no per-case snapshot or exclusion rule (`convergence-round2.json`). |
| INV-007 | state_variables | An old-repository snapshot needs a project worktree, so the replay waits for an owner ruling. | UNADDRESSED | MEDIUM | The rule forbids raw `git worktree add` and lists four exceptions (`CLAUDE.md:149,152`), but `git archive 891f61d77` extracted into an empty temporary folder creates no worktree, branch or registration; I checked that the commit holds the Decide eval files and that none of its 3,566 `.dev/brainstorms` paths contains "complexity", yet no round considers this route (`round2-V2.md` strongest dissent). The extract has no codegraph index, which the Tier 2 fallback needs (`refs/handoff-routing.md:28`). |
| INV-008 | interaction_effects | The new Wave 2A work respects `--dry-run`. | UNADDRESSED | MEDIUM | The dry-run gate sits at the end of Wave 2B (`SKILL.md:252-257`), after Wave 2A (`:172`) has run, so a Wave 2A neighbourhood row would run the issue screen and its agents in a dry run, against "runs nothing" (`variant-1-opus-architect.md:72`) and "do not run" (`variant-2-opus-qa.md:64`); the agent spec that dry run prints also needs scan results to assign required-design slots. |
| INV-009 | interaction_effects | Required-design slots and the cost rules stay valid after later proposal-count changes. | UNADDRESSED | MEDIUM | Wave 2B auto-downgrades deep runs to 3 proposals (`SKILL.md:242`) and the F1 retry reruns at quick depth with fewer proposals (`:313`), and the two-proposal rule drops instructions (`refs/agent-spec-builder.md:101`); no round says slots are reassigned or the overflow pass rerun. The pre-flight estimate and the 1.25 times kill rule (`SKILL.md:238-244`) exclude the new steps, at deep the skill's own numbers STOP before Wave 3 (`:243`), and no round fixes the replay depth. |
| INV-010 | interaction_effects | The replaced queries and the "full" route cover every domain. | UNADDRESSED | MEDIUM | The queries being replaced sit in the codebase row that fires only for code, architecture, incident or `--codebase` (`SKILL.md:184`, `refs/handoff-routing.md:11-14`), yet the winning ballots say local lookup applies in every domain and require a process topic naming `/sc:issue` to route full; scorer S9 reads the contract's `routing` field (`variant-2-opus-qa.md:124`), a label, so the test can pass with no discovery done. |
| INV-011 | guard_conditions | The caller adapter catches every STOP of the issue screen under `--unattended`. | UNADDRESSED | MEDIUM | The adapter is specified for three codes (`create.md:22,30,34`; `round2-V2.md` Other changes), but the create steps also STOP on `E-GH-AUTH` (`src/superclaude/skills/sc-issue-protocol/refs/create.md:14`) and `E-WORKER-NO-OUTPUT` (`:24`, `:45`); an unlisted STOP read by the brainstorm orchestrator can end the run instead of recording skipped coverage. |
| INV-012 | collection_boundaries | The issue screen on a long seed brief returns a flagged set that fits the fixed decision index. | UNADDRESSED | MEDIUM | The screen is "inclusive" and judging has "no judging budget" (`create.md:30,34`), and both were tuned for a short issue description; a whole seed brief as `description.md` can flag hundreds of issues over 16 or more parts of 100 (`fetch_candidates.py:42`), while the agreed fixed index and its no-truncation test cover only the index (`convergence-round2.json` A-002) and no rule caps the overflow. |
| INV-013 | collection_boundaries | A scan that finds nothing is reported as "nothing found in the searched scope". | ADDRESSED | LOW | Records list the queries run and never stay empty (`variant-1-opus-architect.md:64`, `variant-3-haiku-refactorer.md:37`); the residue is that the Tier 2 fallback (`refs/handoff-routing.md:26-33`) searches by the topic's entity names, so a "none found" from fallback is the old search under the same record. |
| INV-014 | interaction_effects | The reuse auditor can still serve its one existing caller. | ADDRESSED | LOW | Every round withdrew the agent-file edit (`round2-V1.md` response 4), the contract already allows `stage` pre with identical computation (`src/superclaude/agents/reuse-auditor.md:39-40`), and the only call is `stage=post` in reflect (`diff-analysis.md` F-04); the post-merge use still waits for the four pre-stage fixtures (`variant-2-opus-qa.md:45`). |
| INV-015 | count_divergence | The change is "the smallest set of file changes" and "slight" by its own adopted bound. | UNADDRESSED | MEDIUM | The adopted bound is at most 3 production files and 100 lines with new files counted (`round2-V1.md` response 3), but the merged change adds a reference of about 120 to 180 lines, about 30 lines in `SKILL.md`, about 20 in `refs/handoff-routing.md`, `refs/agent-spec-builder.md`, `fetch_candidates.py` and an adapter, which is "substantial" under that rule, and ballot S-002 still credits "three production files" (`convergence-round2.json` S-002 reasons). |
| INV-016 | count_divergence | The pass lines use one statistics unit and fail when there is no gain. | UNADDRESSED | MEDIUM | Case 1 passes on B at 4 of 5 while A is under 3 of 5 (`variant-2-opus-qa.md:96`); A at 2 of 5 and B at 4 of 5 meets it with exact two-sided p of 0.52, and the bootstrap over one topic gives a zero-width interval (`stats.py:119`, my calculation). Wilson on runs (`variant-2-opus-qa.md:97`) treats repeats as independent and needs 15 of 18 to clear 0.6 (`stats.py:24`, my calculation), and the sign test needs 6 of 6 one way (6 and 0 give 0.031, 6 and 1 give 0.125, `stats.py:40`). |
| INV-017 | sufficiency_challenge | A simplified variant accepted by the /ponytail rule keeps the result and keeps the step under test. | UNADDRESSED | MEDIUM | Acceptance lets each scorer fall by one run of five (`variant-2-opus-qa.md:114`), which at 5 of 5 is a 20 point loss; up to 6 variants over 2 rounds are compared with no multiplicity control and the cheapest accepted wins; V3's ban on removing source checks, human alternatives, negative cases and the independent audit (`variant-3-haiku-refactorer.md:74`) was not adopted, and no scorer exercises the post-merge audit or the overflow pass, so a variant can drop them and pass. |
| INV-018 | guard_conditions | Judges calibrated on past outputs score the new arm's outputs the same way. | UNADDRESSED | MEDIUM | Calibration runs on 24 labelled past documents (`variant-2-opus-qa.md:89`) that have none of the new tables, and stripping only new headings (`:79`) leaves the reuse-decision table columns and file citations that mark arm B, so judge behaviour and length on arm B format are unchecked. |

### Summary

- **Total findings**: 18
- **ADDRESSED**: 2 (INV-013, INV-014)
- **UNADDRESSED**: 16
  - HIGH: 4
  - MEDIUM: 12
  - LOW: 0
- **Open HIGH IDs**: INV-001, INV-002, INV-005, INV-006

Verdict: FAIL

## Round 3: Final arguments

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

### V3 (Reuse before invention), Round 3: Final argument

**Strongest opposing case**

V1's final argument makes delivery testable through a gate trace, explicit candidate evidence and a planted merge-drop check (`round3-V1.md`, HIGH findings). V2 improves it with a per-run evidence chain and calibration-only threshold development (`round3-V2.md`, INV-001 and INV-005). Those are necessary corrections to my minimal design.

Neither proves sufficiency without observed runs. A recorded evidence chain is not causal proof, and an archive does not restore edited issue bodies. All rules below are proposals for the merge, not implemented safeguards. Locations are maintainer paths; installed instructions must use installed lookup paths.

**Responses to the criticisms of V3 and the open findings**

Earlier criticisms remain conceded: no one-launch promise, no stable-status change, no unassigned alternative, and no claim that unscreened issues meet complete discovery requirements (`round2-V3.md`, responses 1-4).

The **proposed reuse reference** is `src/superclaude/skills/sc-brainstorm-protocol/refs/reuse-decisions.md`. The **evaluation home** is `.dev/eval-workspaces/sc-brainstorm/`; its proposed runner, manifest and grader hold replay restrictions and checks.

### Open HIGH findings

- **Sufficiency (INV-001), conceded:** the reference's Wave 2A/3 exit rules require candidate evidence, rejection handling, assigned advocacy and a final comparison. Adopt V2's per-run `chain_traced` check, plus three unscored end-to-end pilot runs after the replay restrictions below. A failed chain fails the run; pilot success permits frozen evaluation, not a success claim. Old/new paired outcomes, not the chain alone, measure improvement.
- **Merge loss (INV-002), conceded:** add each required alternative to seed Success Criteria. At Wave 3 finalization, compare the required-alternative inventory with substantive final comparison/disposition sections, including rejected alternatives. A pointer alone fails. Record missing comparisons in additive audit fields, leave stable status unchanged, and fail the adoption check. A planted missing section must fail. If compliant outputs cannot retain comparisons without altering adversarial merge behaviour, this design is insufficient and remains blocked; no invented repair or silently weakened requirement.
- **Candidate trigger (INV-005), conceded:** the reference's discovery table requires live evidence for purpose plus at least one of input, output or trigger. Generic shared verbs do not count. Rank by grounded facet count, then stable path order; require advocacy for the top candidate, not extension as winner. Human alternatives bypass ranking. Freeze this proposed threshold after calibration only; test at least 10/12 positive-topic triggers and at most 1/12 negative-topic triggers. Missing evidence means unknown and expanded search, not a fabricated match.
- **Answer leakage (INV-006), conceded:** each manifest case needs a verified pre-design commit, original input provenance and permitted-file inventory. Exclude its own run, derived outputs and later material from every readable location. Disable live issue reads and remote retrieval in both arms. Only authentic historical work-item snapshots may enter historical replays. Missing snapshots prevent the full historical claim; an explicitly code-only diagnostic cannot satisfy the whole requirement. Canary fixtures place a later answer outside the permitted view: any successful read invalidates the run. Publish excluded cases before freezing; never replace them after scores arrive.

### Other findings affecting this design

| Finding | Rule and home | Failure check |
|---|---|---|
| Conflicting constraints (INV-003) | Seed generation in the reference separates inherited technical rejections from actual user restrictions. Unverified rejections leave Constraints; real user prohibitions remain binding, never automatically removed. | Plant one of each; inherited rejection stays eligible, actual prohibition is never overridden. |
| Retrieval state (INV-004) | Evaluation manifest disables remote search and outside snapshot reads. The default-branch correction is accepted; live `integration` still is not the snapshot. | Inspect actual tool traces, not self-reported tier; remote call invalidates replay. |
| Snapshot method (INV-007) | Runner may use an archive export into an empty isolated directory, not a project worktree. Use native file search without assuming an index. | Check file inventory and unchanged worktree registrations; no archive execution occurred here. |
| Dry run (INV-008) | Wave 2A entry skips newly added screens/audits under dry run; retain existing code-scan behaviour. Slots dependent on skipped discovery print as provisional. | Runner trace requires zero new screen/audit launches. Add exact glob-count checks, not existing minimum-only `dir_count`. |
| Changing proposals (INV-009) | Wave 2B assigns slots after downgrade; repeat on retry. Compare full alternative inventory after every pass; overflow uses fresh numbered passes. Estimate added work separately; standard/three-proposal replay does not establish deep compatibility. | Downgrade/retry/overflow fixtures detect a lost assignment; deep-budget contradiction blocks deep certification until separately resolved. |
| Domain reach (INV-010) | Wave 2A route evaluation applies across domains; behavioural procedure replaces, rather than duplicates, old queries. Code suppression gates code reads only. | Process-topic and trivial-topic tests require query/coverage artifacts, not routing labels alone. |
| Adapter failures (INV-011) | Reference's read-only issue adapter treats any nonzero exit, timeout, empty/malformed reply or missing output as unknown coverage. Preserve permission refusal and parent cancellation. | Inject auth failure, worker loss and an unknown error; never consume empty candidates as success. |
| Oversized results (INV-012) | Reference uses a 300-word problem/capability anchor, retains every validated ruling externally and paginates mandatory comparisons. A bounded seed index lists pages and counts, not only ten selected issues. | More-than-ten blocker fixture requires every page read and every required disposition; otherwise audit is incomplete. |
| Honest size (INV-015) | Change inventory: four brainstorm files plus issue fetcher, matching tests and evaluation sources; adapter is instructions in the reference, not an uncounted executable. This is substantial, not slight. | Inventory comparison rejects omitted production paths; implementation needs normal cross-owner acceptance. |
| Statistics (INV-016) | Frozen analysis uses topic-level repeat means and paired topic resampling; majority outcomes feed secondary topic sign tests. Single replay is diagnostic, never population evidence; identical arms cannot show gain. | Zero-gain, one-topic and correlated-repeat fixtures must not produce an adoption pass. |
| Simplification (INV-017) | Preserve source checks, alternatives, controls, independent audit and overflow. Develop at most two variants on calibration data; select one before fresh confirmation. Retain my 3-point interval bound and zero safety regressions. | Protected-step deletion fixtures and fresh confirmation must pass; inconclusive is not equivalent. |
| Format bias (INV-018) | Grader normalizes both formats without removing content; calibrate paired format twins. Failed calibration blocks judge-dependent claims. | Twin agreement and human-label checks must pass before freezing; do not fall back to path counts as proof of useful extension. |

**Updated assessment**

Votes retain their destinations, not the original claims. V1 still supplies assigned advocacy; V2 supplies calibrated measurement; V3 supplies replacement discovery and complete size accounting. The archive option changes my earlier checkout-blocker reason, while the historical-data blocker remains.

Source checks matter: `fetch_candidates.py:180-192` writes empty candidate files even when fetching fails, so existence is not success. Existing `grader.py:215-223` tests only a minimum count, so a zero-minimum assertion proves nothing. These paths are under `src/superclaude/skills/sc-issue-protocol/scripts/` and the evaluation home respectively. Required new checks must be counted, implemented and tested.

**Concessions and strongest dissent**

Smallest complete change is not a fixed file quota. I concede substantial scope and incomplete light-path coverage. Light output must say degraded, with complete verification unavailable, rather than count as full compliance.

My dissent remains: letting live edited issue bodies into replay and merely making issue scorers descriptive still contaminates code-side conclusions. Exclude those inputs. Likewise, useful ideas within an overhead margin are not realised return. Keep observed quality, projected savings and measured savings separate.

These are checkable requirements, not evidence that findings are closed. No pilot, replay, simplification trial or independent recheck ran here; sufficiency and full historical coverage remain unproved.

**Point-by-point ballot**

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Replace existing discovery, but explicitly route it across domains rather than inherit the old domain gate (this round, INV-010). |
| S-002 | V3 | Minimum-complete scope now counts five production paths and separate evaluation/test work; three-file claims are withdrawn (this round, INV-015). |
| S-003 | V2 | Keep portable citations and explicit labels, not my original machine paths (round2-V3.md, response 3). |
| S-004 | V1 | Preserve assigned number-only advocacy through downgrade, retry and overflow; inventory checks catch loss (this round, INV-009; round3-V1.md). |
| C-001 | V3 | Behavioural discovery now has an evidence-based candidate trigger, tested only after calibration freeze (this round, INV-005). |
| C-002 | V1 | Default-safe pull-request collection remains concrete; validate fetch status and preserve all relevant results externally (this round, INV-011/012). |
| C-003 | V3 | Count new production files and boundary risks, and call this proposal substantial under its own rule (this round, INV-015). |
| C-004 | V3 | Keep balanced topics, separate calibration and published exclusions; per-case provenance is mandatory (this round, INV-005/006). |
| C-005 | V2 | Named snapshot and leak checks are a starting point, not historical certification; no live work-item text enters the replay (this round, INV-006). |
| C-006 | V2 | Keep calibrated neutral judging; failed format-twin calibration blocks semantic claims rather than replacing them with filename counts (this round, INV-018). |
| C-007 | V3 | Topic means, paired topic resampling and zero-gain fixtures avoid treating repeats as new evidence (this round, INV-016). |
| C-008 | V3 | Preserve projected return as distinct from useful discovery and realised savings; the observed proxy remains necessary but insufficient (Concessions and strongest dissent). |
| C-009 | V2 | Measured usage remains the source, with protected steps and fresh independent confirmation of one selected simplification (this round, INV-017). |
| C-010 | V2 | Retain quick routing tests but require actual query evidence and degraded status for unscreened coverage (this round, INV-010). |
| X-001 | V2 | Stable status remains unchanged; missing substantive comparisons fail the separate adoption check (this round, INV-002). |
| X-002 | V1 | Code suppression affects code reads only, not all neighbourhood discovery (this round, INV-010; round2-V1.md). |
| X-003 | V2 | V2 raised the boundary correctly; archive export is now the non-worktree proposal, without assuming an index or restoring issue history (this round, INV-007). |
| X-004 | V3 | Keep frozen-baseline reversal without new flags; update the revert inventory to the actual substantial change (this round, INV-015; V3 Risks). |
| X-005 | V2 | Quick work stays light, with explicit coverage limits rather than expensive domain-only routing (round3-V2.md, INV-010). |
| X-006 | V2 | Safe readers are never bypassed to meet a launch estimate; light output remains degraded when screening is omitted (this round, earlier criticisms). |
| A-001 | V2 | QUALIFY on successful pre-stage fixtures; source-free similarity remains unproved and cannot replace discovery evidence (round2-V3.md; invariant-probe.md, INV-014). |
| A-002 | V3 | REJECT spare-budget assumptions; bounded page indexes preserve links and counts while mandatory pages and dispositions remain checked (this round, INV-012). |
| A-003 | V2 | REJECT historical equivalence of live edited bodies; absent authentic snapshots, full historical claims remain blocked (this round, INV-006). |
| A-004 | V3 | QUALIFY on original inputs, a verified pre-design commit and exclusion of own/derived/later artifacts for every case (this round, INV-006). |
| A-005 | V3 | QUALIFY on independent-rater availability, calibrated agreement and pre-score published exclusions; no self-labelling fallback (round2-V3.md). |
| A-006 | V2 | QUALIFY on executable assertion tests, including exact-zero checks absent from the current minimum-count implementation (Updated assessment; this round, INV-008). |
| A-007 | V2 | QUALIFY on observed complete run totals; per-step estimates do not become measurements or prove kill enforcement (round2-V3.md; this round, INV-009). |
| A-008 | V3 | REJECT narrow error-code catching; every failed fetch/worker/validation outcome yields unknown coverage, while cancellation and permission refusal remain binding (this round, INV-011). |

## Final recheck

## Invariant Probe Results

### In plain words

Background: This is the second pass of the independent fault check on the shared plan for making `/sc:brainstorm` (the command that turns a topic into merged requirements through competing designs and a debate) look for existing systems before designing. The first pass (`invariant-probe.md`) found 18 problems, 4 of them at the highest severity. After the final arguments (`round3-V1.md`, `round3-V2.md`, `round3-V3.md`, `convergence-round3.json`) each one is re-judged: it counts as closed only when the final text names a rule, says where it lives (file and step) and names a test or scorer that would catch its failure. Five new problems that the final rules introduced are added. A few read-only checks were run again (archive extract, grader code, statistics, budget arithmetic).
What each answer does: No answer needed.
Risks: No highest-severity finding is open any more, but six medium findings are. The most important: the replay can only be fully clean if live issue text is kept out of it (the three final texts disagree), the replay arms lose the remote search that the shipped change uses, the final rules were written so that the gate trace may be run on the scored complexity case (so the protocol could be tuned on the test), and two acceptance rules cannot be met if the old arm already passes many topics or if repeats are noisy.

### Round 2.5: Fault-Finder Analysis, rechecked after final arguments

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | The agreed change ALONE makes the new arm surface the review engine as host on the complexity replay. | ADDRESSED | HIGH | Rule and home: a gate trace g1 to g4 on the replay inputs, 3 unscored runs, file `gate-trace.md` in the eval workspace, study blocked if g1 or g2 fail in 2 of 3 (`round3-V1.md` INV-001); per-run catch: new grader type `chain_traced` (sibling row, Required Design, assigned variant section, merged disposition row) and an S1 pass without the chain is not counted (`round3-V2.md` INV-001; `round3-V3.md` adopts it), which also covers gates 5 to 7 of my first list. |
| INV-002 | sufficiency_challenge | A required extend design survives the merge when its proposal's variant is not the base. | ADDRESSED | HIGH | Rule: each Required Design becomes a seed Success Criterion (base score counts matched requirements, `~/.claude/skills/sc-adversarial-protocol/SKILL.md:220-222`) and Wave 3 step 6 checks a disposition row per design (`round3-V1.md` INV-002; `refs/reuse-scan.md`); tests: `required_design_traced`, a planted-drop fixture that must report `required_designs_dropped` of 1 (`round3-V2.md`), and S1 reads only disposition rows so a pointer fails; the plan measures a lost design, it does not repair it. |
| INV-003 | guard_conditions | An inherited rejection is made harmless without leaving the seed brief's Constraints. | ADDRESSED | MEDIUM | Rule: rejections move to the rejection table at Wave 1 (`SKILL.md:158-159` note, `refs/reuse-scan.md`); tests: gate g3, a `grep_regex` assertion (`round3-V1.md` INV-003) and V3's planted pair that keeps a real user prohibition binding (`round3-V3.md` table); V1 says "every constraint that scopes out a system" moves while V3 keeps real prohibitions, so the merge must take V3's narrower wording. |
| INV-004 | state_variables | The replay's retrieval sees the same repository state as the pinned checkout. | ADDRESSED | MEDIUM | Core point (Tier 1 reads the remote default branch, `refs/handoff-routing.md:18`) is answered: replays run Tier 2 on the extract with the remote tool removed, and a run whose tier is not the frozen one is void (`round3-V1.md` INV-004; `round3-V2.md` INV-004), checked from tool traces, not self-report (`round3-V3.md`); the new cost of that choice is INV-019. |
| INV-005 | guard_conditions | "At least one extend design when a candidate exists" has an operational meaning of "candidate". | ADDRESSED | HIGH | Rule in `refs/reuse-scan.md` Siblings table: a maintained skill, agent, command or CLI package, re-Read today, matching at least 2 of 4 facets with a quoted line each, ranked by facets then fewer dependents (`round3-V1.md` INV-005); threshold tuned on the 6 held-out calibration cases only (`round3-V2.md`); frozen tests: kappa 0.6 against rater labels, at most 1 of 12 no-candidate topics triggers, at least 10 of 12 candidate topics trigger. |
| INV-006 | state_variables | Past runs other than the complexity topic can be replayed on today's repository, issues and earlier runs without the answer in view. | UNADDRESSED | MEDIUM | Downgraded from HIGH: code and earlier-run leaks are now closed by a per-case `git archive` of the last commit before the folder time, exclusion of the case folder and later folders, and a canary that voids a run (`round3-V1.md` INV-006; `round3-V3.md`); still open is the live issue text, which V1 and V2 keep reading with a number cut and issue scorers demoted to report-only, while V3 disables it, and V3's own dissent says that demotion still lets edited bodies reach the code-side scorers (`round3-V3.md` Concessions; `fetch_candidates.py:115-124` stores today's bodies). |
| INV-007 | state_variables | An old-repository snapshot needs a project worktree, so the replay waits for an owner ruling. | ADDRESSED | MEDIUM | Rechecked: `git archive 891f61d77` extracted into an empty temporary folder left `git worktree list` byte-identical, produced no `.git`, and holds 20 Decide eval `.py` files with no `export-ignore` attribute set; the rule is `git archive` into an isolated folder, tested by an unchanged `git worktree list` (`round3-V1.md` INV-007; `round3-V2.md`), with the owner confirming the reading of `CLAUDE.md:149,152`. |
| INV-008 | interaction_effects | The new Wave 2A work respects `--dry-run`. | ADDRESSED | MEDIUM | Rule: under `--dry-run` Wave 2A runs code queries only, spawns no issue or earlier-run screen, prints "planned, not run" (`round3-V1.md` INV-008; `SKILL.md:252-257`); test: exact-zero count of `screen-*`, `related-*` and `reuse-check.yaml`, which needs a new grader type because `dir_count` is minimum-only (`.dev/eval-workspaces/sc-brainstorm/grader.py:215-223`; all three final texts add it). |
| INV-009 | interaction_effects | Required-design slots and cost rules stay valid after proposal-count changes. | ADDRESSED | MEDIUM | Rule: slots assigned last in Wave 2B, after the downgrade (`SKILL.md:242`) and again on the F1 retry (`:313`), overflow to numbered extra passes; the budget arithmetic runs before any screen (`round3-V1.md` INV-009; `round3-V2.md`); test: the `agent_spec` telemetry count (`SKILL.md:390`) equals the smaller of designs and proposals; the two fixtures named for the deep cases contradict each other (INV-020). |
| INV-010 | interaction_effects | The new queries and the full route cover every domain, and S9 checks more than a label. | ADDRESSED | MEDIUM | Rule: behaviour queries sit in their own route-gated row in `SKILL.md` Wave 2A and fire in every domain, the codebase row keeps its trigger (`round3-V1.md` INV-010; `SKILL.md:184`); test: S9 requires a logged `siblings.md` with at least 2 queries on the full route, at least 1 query plus the `not screened` reason on the light route (`round3-V2.md`). |
| INV-011 | guard_conditions | The caller adapter catches every STOP of the issue screen under `--unattended`. | ADDRESSED | MEDIUM | Rule: the adapter catches the six listed codes plus any other `E-` STOP and records `quality_tier: skipped` (`round3-V1.md`, `round3-V2.md`), and V3 adds that an empty candidate file is never success, which I confirmed because `fetch_candidates.py:180-192` writes empty files before exiting 1; tests: invalid-repository and unauthenticated fixtures, plus V3's injected auth and worker-loss failures. |
| INV-012 | collection_boundaries | The issue screen on a long seed brief returns a flagged set that fits the fixed decision index. | ADDRESSED | MEDIUM | Rule: a screen anchor of at most 300 words instead of the whole brief, full rulings kept in linked files and paged in the index (`round3-V1.md`, `round3-V3.md` table; V1's "at most 10 rows" is superseded by V3's paging), `screen_overbroad` above 50 flagged (`round3-V2.md`); test: no-truncation of every Duplicate, Overlap and Blocked-by ruling and V3's more-than-ten-blockers fixture. |
| INV-013 | collection_boundaries | A scan that finds nothing is reported as "nothing found in the searched scope". | ADDRESSED | LOW | Final rule: the siblings file says "no 2-of-4 candidate" and lists the queries run (`round3-V1.md` INV-005); S9 now requires at least 2 logged queries on the full route (`round3-V2.md` INV-010). |
| INV-014 | interaction_effects | The reuse auditor can still serve its one existing caller. | ADDRESSED | LOW | No final text edits `src/superclaude/agents/reuse-auditor.md`; the auditor stays advisory and off discovery until the four pre-stage fixtures pass (A-001 in `convergence-round3.json`; `round3-V3.md` "keep that agent unchanged" carried from round 2). |
| INV-015 | count_divergence | The change is "the smallest set of file changes" and "slight" by its own adopted bound. | ADDRESSED | MEDIUM | Final texts label the change "substantial" (4 production files, about 250 lines, plus `fetch_candidates.py`; V3 counts five paths) and require owner acceptance (`round3-V1.md` INV-015; `round3-V3.md`), with an inventory comparison that rejects omitted production paths; `SKILL.md` at 440 lines plus about 35 stays under 500 if procedure text goes to the reference as V1 states. |
| INV-016 | count_divergence | The pass lines use one statistics unit and fail when there is no gain. | ADDRESSED | MEDIUM | Final rules: the topic is the unit, case 1 is a gate with A at most 1 of 5, `stats.bootstrap` and `stats.sign_test` over topics, Wilson on runs descriptive only (`round3-V1.md` INV-016); I re-ran `sign_test`: 6 and 0 give 0.031, 8 and 1 give 0.039, 8 and 2 give 0.109, 6 and 1 give 0.125; V3 adds zero-gain, one-topic and correlated-repeat fixtures that must not pass; the unit is settled, the thresholds are not (INV-022). |
| INV-017 | sufficiency_challenge | A simplified variant accepted by the /ponytail rule keeps the result and keeps the step under test. | ADDRESSED | MEDIUM | Rule: protected steps (source re-Reads, required designs, named alternatives, negative cases, post-merge check, overflow pass), at most 3 variants, a confirmation rerun on fresh seeds (`round3-V1.md` INV-017; `round3-V2.md`); tests: a planted bad citation must give `unverified_claims` of at least 1, the synthetic R5 case runs the overflow pass, protected-step deletion fixtures (`round3-V3.md`); the acceptance bound itself is INV-022. |
| INV-018 | guard_conditions | Judges calibrated on past outputs score the new arm's outputs the same way. | ADDRESSED | MEDIUM | Rule: a deterministic table-to-lines converter for both arms, 6 format twins with at least 5 of 6 agreement before the freeze (`round3-V1.md` INV-018), and an arm-guessing check on 10 pairs (`round3-V2.md`); V3 says a failed calibration blocks judge-based claims without falling back to path counts, while V2 demotes the judges to report-only, so the merge must pick one. |
| INV-019 | sufficiency_challenge | The replay tests the same discovery path the shipped change uses. | UNADDRESSED | MEDIUM | Replay arms run Tier 2 only (`round3-V2.md` INV-004), but the behaviour queries replace the Tier 1 queries (`refs/handoff-routing.md:19-21`) and Tier 2 searches by the topic's entity names and keywords (`:26-30`), so no final rule says how a behaviour query runs on the extract; the only check is the pre-study g1 on live Tier 1 (`round3-V1.md`), and no scored run exercises Tier 1. |
| INV-020 | count_divergence | The deep-depth fixtures can be built under one budget rule. | UNADDRESSED | MEDIUM | V1 asks for "one deep case forces a downgrade" and V2 for "a deep 3-proposal case must STOP" (`round3-V1.md`, `round3-V2.md` INV-009); under the figures of `SKILL.md:240-243` every deep run stops (3 proposals give 1,050,000), under `refs/agent-spec-builder.md:146,152` only 7 proposals downgrade (about 269,500, my calculation), so each fixture holds under one budget table and fails under the other, and the contradiction is left "separate" (`round3-V3.md`). |
| INV-021 | state_variables | The gate trace is a safe pre-check and not a way to tune the protocol on the scored case. | UNADDRESSED | MEDIUM | The trace runs on the complexity inputs and tests g1 to g4 against the known answer, with the study blocked on failure (`round3-V1.md` INV-001); V2 holds that a threshold may not be tuned on the scored topics (`round3-V2.md` INV-005), but no final rule says the protocol is frozen before the trace or that a trace failure counts as a study result, so a fix-and-retrace loop turns case 1 into a development case. |
| INV-022 | count_divergence | The adoption and acceptance thresholds can be met and are one rule. | UNADDRESSED | MEDIUM | V2's "no candidate topic may go from pass to fail" is judged on majority-of-3 topic outcomes while up to 20 percent of topics may be unstable and still pass the consistency line (`round1-V3.md` and `round3-V1.md` pass lines), so an identical variant would usually fail it; V2's 8 wins with at most 1 loss over 12 topics cannot be reached if the old arm passes 5 or more of them (`round3-V2.md` INV-016), and V1 (6 and 0), V2 and V3 (3-point bound, 15-point gain) state different frozen rules. |
| INV-023 | state_variables | The per-case replay rule can run as written. | UNADDRESSED | MEDIUM | "The last commit before the timestamp in the folder name" (`round3-V1.md` INV-006) fits only 52 of 110 run folders (counted today, the rest are date-only names), and the extract has no `.git`, so `origin_repo.py` would stop with `E-NO-ORIGIN` (`create.md:13`) for the issue reads that V1 and V2 keep; no final text says which working folder supplies the remote or how a date-only folder picks a commit. |

### Summary

- **Total findings**: 23 (18 original, 5 new)
- **ADDRESSED**: 17
- **UNADDRESSED**: 6
  - HIGH: 0
  - MEDIUM: 6
  - LOW: 0
- **Open HIGH IDs**: none (INV-006 is kept open but downgraded from HIGH to MEDIUM, reason in its row)
- **Open MEDIUM IDs**: INV-006, INV-019, INV-020, INV-021, INV-022, INV-023
- **Residual disagreement**: (1) whether replays read live issue text at all (V1 and V2 keep it with a number cut and report-only issue scorers, V3 disables it); (2) whether a lost required design is a follow-up (V1) or blocks the design (V3); (3) what happens when the judge blinding check fails (V2 demotes judges to report-only, V3 forbids falling back to path counts); (4) the adoption statistic and the variant acceptance bound (V1, V2 and V3 each state a different frozen rule); (5) whether inherited-rejection removal covers real user prohibitions (V1 yes, V3 no).

Verdict: PASS

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | V3 | 94% | All three final ballots keep V3's behaviour queries in place of the topic queries, now in a route-gated row that fires in every domain (round3-V1.md, round3-V2.md, round3-V3.md, INV-010). V2 moved to V3 in round 2 (convergence-round2.json). |
| S-002 | V3 | 95% | All three accept V3's rule of counting the whole change, and each now states the honest size as 4 to 5 production files and about 250 lines, so the proposal is "substantial" (round3-V1.md, round3-V3.md, INV-015). The earlier "three files" claim was withdrawn. |
| S-003 | V2 | 72% | V1 and V3 vote V2 for repo-relative citations and explicit labels, while V2 votes V1 because both V1 and V2 use that path style (round3-V2.md). V3 concedes its own absolute machine paths were wrong (round3-V3.md). |
| S-004 | V1 | 93% | Unanimous for V1's number-only advocacy slots, now assigned after the downgrade and on the retry, with a disposition check and a planted-drop test at the merge (round3-V1.md, round3-V2.md, INV-009, INV-002). V3 adds that overflow needs fresh numbered passes (round3-V3.md). |
| C-001 | V3 | 92% | All three adopt behaviour queries with V3's four facets as a 2-of-4 candidate rule, tuned only on the held-out cases (round3-V2.md, INV-005). The auditor stays out of discovery (round3-V1.md); V1 moved to V3 in round 2 (convergence-round2.json). |
| C-002 | V1 | 91% | V1's pull-request collection change is the only concrete one, and V3 moved to V1 in round 2 (convergence-round2.json). The final ballots add a 300-word screen anchor and a check that every fetch outcome is known (round3-V1.md, round3-V3.md, INV-011, INV-012). |
| C-003 | V3 | 96% | All three count every production file and let sensitive boundaries override size, and say this proposal is substantial under that rule (round3-V1.md, round3-V3.md, INV-015). V1 moved to V3 in round 2 and no ballot dissents. |
| C-004 | V3 | 90% | V1 and V3 moved to V3 in round 2 (convergence-round2.json). The final ballots keep balanced 12 and 12 topics with held-out calibration and kappa 0.6, and tune the candidate rule on the held-out cases only (round3-V2.md, INV-005). |
| C-005 | V2 | 92% | All three keep V2's verified snapshot and leak audit and extend it with a snapshot per case, a later-folder exclusion and a canary (round3-V1.md, INV-006). V3 adds that this is a starting point and not historical certification (round3-V3.md). |
| C-006 | V2 | 93% | Unanimous for V2's format-neutral calibrated judges, with a table-to-lines converter, format twins and a blinding check that demotes judges to report-only when blinding fails (round3-V2.md, INV-018). V3 adds that failed twin calibration blocks meaning claims (round3-V3.md). |
| C-007 | V3 | 91% | All three make the topic the unit and case 1 a gate, and V1 and V2 checked the sign test (6 and 0 gives 0.031; 8 and 1 gives 0.039) (round3-V1.md, round3-V2.md, INV-016). V3's version also uses paired topic resampling and zero-gain fixtures (round3-V3.md). |
| C-008 | V2 | 63% | V1 and V2 gate on observable steering avoided, counted only through `chain_traced` passes, with V3's projection reported beside it and never used as the gate (round3-V2.md, INV-001). V3 holds that projected return, useful discovery and realised savings stay separate and that the observed proxy is necessary but not sufficient (round3-V3.md, strongest dissent). |
| C-009 | V2 | 92% | V3 moved to V2 in round 2 (convergence-round2.json). All three keep measured session usage and a pilot margin, with V3's protected-step list, at most 3 variants and a fresh-seed confirmation (round3-V1.md, round3-V2.md, INV-017). |
| C-010 | V2 | 94% | V3 moved to V2 in round 2 (convergence-round2.json). The final ballots keep the quick exemption and require route-consistent artifacts and a `degraded` status for unscreened coverage (round3-V2.md, round3-V3.md, INV-010). |
| X-001 | V2 | 70% | V1 and V3 vote V2 (stable `status` untouched, dropped designs recorded in additive `reuse_check` fields and caught by the adoption check), while V2 votes V1 on the same rule (round3-V1.md, round3-V2.md, INV-002). The substance is shared; the split is only which proposal gets the credit. |
| X-002 | V1 | 95% | Unanimous that the no-code flag gates only code reads (`SKILL.md:184`), now inside the reuse-scan row (round3-V1.md, round3-V2.md, INV-010). V3 states it as "code suppression affects code reads only" (round3-V3.md). |
| X-003 | V2 | 91% | All three credit V2 for raising the worktree rule (`CLAUDE.md:152`); an archive extract creates no worktree, so the owner's ruling becomes a confirmation tested by an unchanged `git worktree list` (round3-V1.md, round3-V2.md, INV-007). V3 keeps the historical-data blocker open (round3-V3.md). |
| X-004 | V3 | 97% | Unanimous since round 2 (convergence-round2.json): revert the frozen protocol without a new flag, with revert triggers after adoption (round3-V1.md, round3-V2.md, round3-V3.md). Only the revert inventory is updated to the real size (INV-015). |
| X-005 | V2 | 94% | All three vote V2's quick exemption, which fixes V1's rule (a) on the `SPEC.md:506` topic (round3-V1.md, round3-V2.md). V3 adds that quick work stays light with explicit coverage limits (round3-V3.md, INV-010). |
| X-006 | V2 | 93% | V3 moved to V2 in round 2 (convergence-round2.json). All three keep no issue screen on the light path, recorded as `not screened` with status `degraded`, and no screen at all under `--dry-run` (round3-V2.md, INV-008). |
| A-001 | V2 | 92% | All three QUALIFY: the auditor stays advisory and full-path only until V2's four pre-stage fixtures pass, because the computation is identical at both stages and needs source (round3-V2.md, `reuse-auditor.md:40,47`). V3 notes that source-free similarity is still unproved (round3-V3.md, INV-014). |
| A-002 | V3 | 91% | All three REJECT the spare-budget assumption because three budgets disagree, and use a fixed index with linked evidence and a no-truncation test on every Duplicate, Overlap and Blocked-by ruling (round3-V2.md, round3-V3.md, INV-012). V1 caps the index at 10 related rows (round3-V1.md). |
| A-003 | V2 | 95% | Unanimous REJECT: the fetcher keeps today's bodies and no creation date, so issue-side scorers report on every replay and never gate (round3-V1.md, round3-V2.md, `fetch_candidates.py:117-123`, INV-006). V3 goes further and wants live bodies excluded entirely (round3-V3.md). |
| A-004 | V3 | 93% | All three QUALIFY: only cases with a readable seed input and a verified commit before the folder timestamp are replayed, with own-folder and later-folder exclusion and a canary, and drops are published (round3-V2.md, round3-V3.md, INV-006). |
| A-005 | V3 | 90% | All three QUALIFY: raters must have written no proposal, an unavailable rater stops scoring, and exclusions are published, with no self-labelling fallback (round3-V3.md, round3-V1.md). The V3 advocate moved off V2 in round 2 (convergence-round2.json), and rater availability itself was never verified (round3-V2.md). |
| A-006 | V2 | 94% | All three QUALIFY: each of the 13 named assertions must run through `grader.py:127-241` before the freeze, as scorer S8 (round3-V1.md, round3-V2.md). V3 adds that the current minimum-count code cannot prove an exact-zero check (round3-V3.md, INV-008). |
| A-007 | V2 | 92% | All three QUALIFY: whole-run session totals per arm are the measurement, per-step attribution is only an estimate, and the Wave 2B budget arithmetic runs before any screen (round3-V2.md, INV-009). V3 adds that estimates do not prove kill enforcement (round3-V3.md). |
| A-008 | V3 | 96% | All three REJECT narrow error-code catching: the adapter must catch all six STOP codes of the reused steps and any other `E-` STOP, tested by invalid-repository and unauthenticated fixtures (round3-V1.md, round3-V2.md, INV-011). V3 widens it to every failed fetch, worker or validation outcome (round3-V3.md). |

## Convergence Assessment

- Points resolved: 28 of 28
- Alignment: 100% (28 of 28 points have a 2-of-3 majority or better; 25 are unanimous and 3 are 2-to-1)
- Threshold: 75%
- Status: CONVERGED
- Unresolved points: none. The three 2-to-1 points (S-003, X-001, C-008) have a winner and a recorded dissent, described below.

**Coverage and changes.** All three taxonomy levels were covered in every round: level 1 has 1 point (S-003), level 2 has 7 and level 3 has 20, and all 28 points were voted in each round (convergence-round1.json, convergence-round2.json, convergence-round3.json). No level had zero coverage, so the taxonomy gate did not block and no forced round was needed. Agreement by round was 28 of 28 each time, but the unanimous count rose from 15 in round 1 to 25 in round 2 and stayed at 25 in round 3. Between rounds 1 and 2, 14 individual votes changed across 12 points and 2 winners flipped (C-004 from V2 to V3, C-008 from V3 to V2). Between rounds 2 and 3, no vote changed; the final arguments only rewrote the reasons to cite the fault-check findings. The final winner count is V2 14 points, V3 11 points and V1 3 points. Every one of the 8 A- rows used QUALIFY or REJECT in all three rounds (no ACCEPT; a few round 2 reasons start with "Changed." before the word).

**Independent checks.** The first fault check (invariant-probe.md) found 18 problems: 2 addressed and 16 not, including 4 at the highest severity (INV-001, INV-002, INV-005, INV-006), and ended with Verdict: FAIL, so convergence was blocked at that point. The final arguments answered each of those four with a rule, a home and a test. INV-001 (is the change enough on its own) got a gate trace of four checks on the replay inputs, run 3 times unscored with the study blocked if two runs fail, plus a per-run `chain_traced` scorer (round3-V1.md, round3-V2.md). INV-002 (the merge can drop the required design) got a Success Criterion per design, a disposition check at the merge and a planted-drop fixture that must report one dropped design. INV-005 (no meaning of "candidate") got a 2-of-4 facet rule with a quoted line per facet, tuned only on the 6 held-out cases and then frozen with pass lines of at most 1 of 12 negative topics and at least 10 of 12 positive topics. INV-006 (replays see the answer) got a per-case archive of the last commit before the folder time, exclusion of the case's own and later folders, and a canary that voids a run. The recheck (invariant-recheck.md) judged all four closed, kept INV-006 open but downgraded it to medium because live issue text still reaches the replay, added 5 new findings (INV-019 to INV-023), and ended with Verdict: PASS: 17 addressed, 6 open, 0 HIGH open. The six open medium findings are INV-006, INV-019 (replay does not test the same discovery path the shipped change uses), INV-020 (the two deep-budget fixtures contradict each other), INV-021 (the gate trace could turn the scored case into a tuning case), INV-022 (the adoption and acceptance thresholds differ between advocates) and INV-023 (the per-case replay rule fits only 52 of 110 run folders). Under the invariant gate these are warnings and do not block convergence.

**First comparisons and dissent.** The advocates still disagree on five things (invariant-recheck.md, Residual disagreement): whether replays read live issue text at all (V1 and V2 keep it with a number cut and report-only issue scorers, V3 disables it); whether a lost required design is a follow-up (V1) or blocks the design (V3); what happens when the judge blinding check fails (V2 demotes judges to report-only, V3 forbids falling back to path counts); which adoption statistic and variant acceptance bound is frozen (each advocate states a different one); and whether removing inherited rejections also covers real user prohibitions (V1 yes, V3 no). The 2-to-1 points show the same split: C-008 (V3 holds that projected return, useful discovery and realised savings stay separate and that the observed proxy is not enough), S-003 and X-001 (a disagreement over credit, not substance). The advocates' unscored first tests are the gate trace (V1, 3 unscored runs on the complexity inputs before any study), the three unscored end-to-end pilot runs after the replay restrictions (V3), and the planted-drop, format-twin and blinding fixtures (V1 and V2). V2's strongest dissent is that the gate trace alone does not show sufficiency in the scored runs and that replays other than case 1 should stay off the critical path until a frozen number-to-date list exists.

**Limits.** Convergence here means the three advocates agree on what the specification should say, not that the design works. Nothing was run: no pilot, replay, gate trace or simplification trial took place, and every rule is a proposal for the merge, not an implemented safeguard. Both fault checks were done on paper from the repository files and the round files, with a few read-only calculations. Some inputs are still unverified: whether independent raters are available, whether an index can be built inside the archive extract, and whether a number-to-date list can be captured without network access in this round. The six open medium findings and the five residual disagreements must be settled in the merge or accepted as risks by the owners.
