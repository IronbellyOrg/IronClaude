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
