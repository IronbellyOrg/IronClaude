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
