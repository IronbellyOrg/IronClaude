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
