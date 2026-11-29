# Round 2: Rebuttal from Advocate for Variant 3 (refactorer)

## Response to Criticisms
Model note: this advocate ran on the session's current model. No backend identity is claimed for any reviewer or agent.

Path legend (as in Round 1; `X:N` means line N of that file): `PLAN` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md`; `SRC` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md`; `STORY` = `.dev/iterations/iteration-3/stories/915.md`; `SPEC` = `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`; `POLICY` = `tests/skills/test_model_alias_policy.py`; `CMJ` = `src/superclaude/skills/ccsession-tag/ccsession-models.json`; `RT` = `src/superclaude/cli/review/data/review-tiers.default.json`; `PROXY` = `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; `RP` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre`; `ADV` = `RP/merge/adversarial`; `V1`, `V2`, `V3` = `ADV/variant-1-original.md`, `ADV/variant-2-original.md`, `ADV/variant-3-original.md`; `RULES` = `ADV/debate-rules.md`; `R1-3` = `ADV/transcripts/round1-advocate-3.md`. I read every line cited below myself.

1. **C-003 (F1): the basis was overstated. CONCEDE the basis; COUNTER on the grade, and the other two advocates now agree on the grade.**
   - **The basis concession from Round 1 stands** (R1-3:87-90). SPEC:621 is about framework code, not slot data. SPEC:361-363 puts campaign slot data under `.dev/evals/<campaign>/`, and the policy scan reaches only `src/superclaude` (POLICY:50, POLICY:107-111). V3's "contradicted by framework design" claim is rejected, and its "could fail future lab slot maps" claim (V3:15) is SPECULATIVE.
   - **The grade rests on the second Decision branch** ("the stated reason ... is false or unsupported", RULES:45). Advocate 1 (`ADV/transcripts/round2-advocate-1.md:39-52`) and Advocate 2 (`ADV/transcripts/round2-advocate-2.md:45-65`) moved to Blocking-Decision on that same basis.
   - **V3's own cell already held that basis:** "Grounding searched current files but not spec" (V3:15). The grounding file confirms it (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21`).
2. **C-002 (F4): Blocking with no named consumer. CONCEDE. I move C-002 and X-002 from Blocking-Decision to Medium** (reasoning in P1).
   - **"Picker ids" means the tier-first list.** In this codebase the term names the list the shim shows, not `picker.show`: "The picker ids are what the shim shows: it names their tiers' models first" (`src/superclaude/skills/ccsession-tag/models.py:880-882`). My Round 1 claim "Read literally, the picker list would reject the plan's own pilot model" (R1-3:53) relied on the `picker.show` reading. That reading is not this codebase's meaning.
   - **The source has to be static, and one file fits.** The policy test is static: "Enforcement type: STATIC (file text and ast)" (POLICY:11). The only repository file that lists gateway tier members by ID is RT:5-10, with Terra at RT:8.
   - **The facts stay, as hazards.** CMJ:70-127 holds slot names only; image models sit at CMJ:143-146; extra IDs at CMJ:167-168; review seats at RT:11-13. These belong in the merged C-002 correction, not in a Blocking grade.
3. **C-001 (F2): Missing is the wrong criterion. CONCEDE** (already in Round 1, R1-3:86).
   - No source, story or acceptance line names a scratch-cleanup step (RULES:46).
   - The fix changes the outcome of the PLAN:60 verify-sync check (RULES:45), so the criterion is Decision. V1 takes C-001 and X-001.
4. **C-005 (F3): the D7 `sc-bare-review` extension is unsupported. CONCEDE** (already in Round 1, R1-3:91).
   - STORY:38 covers only "the D6 exception", and skills stay alias-only (SRC:20).
   - The finding stands on D6 alone: `src/superclaude/agents/auggie-reviewer.md:6` and `src/superclaude/agents/eval-suite-author.md:6`.
5. **No Required correction section, C-004 omitted, shorthand citations. CONCEDE** (already in Round 1, R1-3:92 and R1-3:95-98).
   - The merged card takes V2's structure (V2:27-29; S-003 to S-005) and V2's C-004.

## Contested Points P1-P5
**P1. C-002 / X-002: I CHANGE from Blocking-Decision to Medium. Winner V1, confidence 60%.**

*What I argued in Round 1.* The plan defines its Task 2 fixtures through "maintained named picker IDs" (PLAN:45), taken "from repository model data and the existing models.py alias builder" (PLAN:42). It names no source or order. The launcher data lists no tier members (CMJ:70-127). So I said the acceptance check rested on an unmade choice, and that a literal reading of "picker" (`picker.show`, CMJ:130-147) would reject the plan's own pilot model Terra (PLAN:55).

*Why I changed.* The Decision clause (RULES:45) has two branches, and neither applies once the other advocates' evidence is read:
1. **No stated reason is false.** PLAN:42 is an instruction with a missing input, not a claim of fact. The second branch needs a stated reason that is false or unsupported. This line has none, which is exactly where C-002 differs from C-003 (P2).
2. **Under the natural reading, a correction changes no named item.**
   - The repository's own meaning of "picker ids" is the tier-first list (`src/superclaude/skills/ccsession-tag/models.py:880-882`), so my `picker.show` reading was a misreading, not the plain one.
   - The test is static (POLICY:11), so it must take tier members from repository files. The only file listing gateway tier members by ID is RT:5-10, with Terra at RT:8.
   - `RP/reuse-audit.yaml:37` already excludes the review-seat entries.
   - On that reading Terra is accepted, raw native IDs are rejected and pins stay exact (PLAN:45). The scratch pilot is outside the scan anyway (POLICY:85-89).
   - So naming the source would not change the PLAN:45 outcome. It would only rule out misreadings. That makes it "a real defect in substance that nothing named rests on" (RULES:48): Medium.
3. **The consumer harm is SPECULATIVE.** The harm to #916 and #917 agent files under the one rule (SRC:17) is not shown by any line. Lead rule 8 therefore keeps V1's nonblocking grade.

*Residual check (Ember).* I tested the one plan-named ID that sits outside the natural source, using Advocate 2's own flip test (`ADV/transcripts/round2-advocate-2.md:43`):
- **Where Ember appears.** `muse-ember-1.0` is named in PLAN:55 as "optional Muse Ember 1.0 only after its smoke check". It appears in RT only at RT:13 (the tier5c review seat), RT:19 and RT:26. A Grep of `src/superclaude/skills/ccsession-tag/` for "ember" finds no model ID, only the words "remember" and "member".
- **It does not meet the flip test.** Ember is not maintained under either plausible source: RT tiers without the review seats (`RP/reuse-audit.yaml:37`), or `picker.show` plus `one_million_context`.
- **No named item flips.** PLAN:55 already gates Ember on a smoke check rather than treating it as maintained, and the pilot is outside the scan.
- **One open question.** Whether PLAN:23's "Use only maintained picker IDs in agent definitions" would bar an Ember scratch smoke file is SPECULATIVE; the specific PLAN:55 instruction most likely governs.

Ember therefore belongs in the merged C-002 correction as a hazard: the named source must say whether review seats count. It is not a ground for Blocking. Both V1 F4 ("Ember in review data only", V1:18) and V3 F4 ("Ember only reviewseat", V3:18) already carry it, so this is not a new finding.

*Refactorer note on the correction.* The cheapest correct fix is one sentence in PLAN:42: tier members from RT:5-10 in tier order, then `picker.show`, through `assign_aliases` (`src/superclaude/skills/ccsession-tag/models.py:361-378`), with no review seats. It should not add a new data file or a second ID list.

**P2. C-003 / X-003: I HOLD Blocking-Decision. Winner V3 for C-003, NONE for X-003; confidence raised from 55% to 65%.**
- **The other advocates now agree.** Both moved to this grade on the same basis (`ADV/transcripts/round2-advocate-1.md:39-52`; `ADV/transcripts/round2-advocate-2.md:45-65`). I checked their added link myself: `.dev/issuecleanup/b/7/scratch/i489.txt:4` names "a spec for a re-useable eval framework (#487)", `:22` names SPEC, and `:24` names the framework's `slots/live.yaml` policy file.
- **The stated reason is unsupported.**
  - PLAN:42 says "the reserved shipped location for eval slot-map data, since no slot map ships today".
  - STORY:41 makes any `src` entry conditional and UNVERIFIED, and names a check.
  - That check resolves to SPEC:361-363, which puts slot data under `.dev/evals/<campaign>/`, not `src/`.
  - The plan never ran the check (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21`).
  - Only "since no slot map ships today" is supported.
- **Named items rest on it.**
  - STORY:23 and SRC:17 require the rule to name the folder for "the eval slot-map data".
  - PLAN:46 tests "reserved eval slots".
  - PLAN:55 documents "eval slots are reserved, not built".
  - #487/#489 follow the one rule (SRC:17).
- **The correction keeps lead rules 2 and 3.** Use V1's remedy (V1:19): state the reserve as an unverified assumption in the plan, the docs and the PR, and do not require the path to exist (no copy of POLICY:246-249). Name no replacement package and build nothing. This changes the PLAN:55 documentation, which is why the grade is Decision.
- **Refactorer note.** The reserve adds an allow-list entry, location tests (PLAN:46) and docs (PLAN:55) for an empty folder under `src/superclaude/cli/eval/`, a package SPEC:621 says not to use as the host. Recording it as unverified is cheaper than that machinery, as well as correct.
- **X-003 is NONE.** Both consequence statements are wrong. V1's "harmless" (V1:19) ignores the unsupported stated reason. V3's "could fail future lab slot maps" (V3:15) is SPECULATIVE (POLICY:50, POLICY:107-111).

**P3. A-011: QUALIFY. I CHANGE the winner token from V2 to V1+V2+V3. C-004 confidence rises from 60% to 65%.**
- **Why I changed.** The A row asks whether the shared assumption is well founded, not which card leaned on it hardest. All three cards rely on the same thing: SRC lines that assign work carry weight. V1 relies on SRC:16 and SRC:20, V2 on SRC:24, V3 on SRC:19. That assumption is well founded because SRC is the plan's declared source (PLAN:3, PLAN:14). V1's misuse of SRC:21 is a reading error, already scored at C-006 and X-009, not a flaw in the assumption.
- **Sufficiency for C-004.** SRC:24 assigns three questions "to the probe". The story does not conflict with it.
  - STORY:33 records the proxy's forward-as-sent override, which matches PROXY:706-711. That is local forwarding, not gateway acceptance.
  - STORY:33 also hands that override "From 915 to 917", and #917's eval layer "waits on them" (STORY:31). So the gateway half of the fact has a named recipient.
- **The edge case holds.** An unknown `claude-gw-` alias logs "WARN unknown alias" (PROXY:687-699) and the request still goes out (PROXY:711). So a failed smoke call cannot tell "unknown model" from "no allowed tier".
- **The weight.** It is below a Decided-block line (STORY:23 omits the question), but enough for Missing (RULES:46).

**P4. A-010: QUALIFY, Drift for every upheld finding. Winner V1+V2+V3; position unchanged and now converged.**
- **C-003 is not a Necessary deviation.** The check STORY:41 names could be done (`.dev/issuecleanup/b/7/scratch/i489.txt:22`, `:24`; SPEC:361-363).
- **C-008 is not an Authorized expansion.** `docs/reference/model-aliases.md:48` documents fable only for the Agent call. `tests/skills/test_implement_launch_alias.py:29-31` keeps that set apart from `ALIASES` on purpose. Grep finds no "fable" in SRC or STORY.
- **Advocate 1 has withdrawn its alternative reading** (`ADV/transcripts/round2-advocate-1.md:63-69`).
- **The rest.** C-009 is a form-only Note. C-006 and C-007 are rejected and take no category.

**P5. C-011, the blocking set: C-001 (Decision), C-003 (Decision), C-004 (Missing), C-005 (Missing). Winner NONE. Changed: C-002 removed (P1).**
- **No card's FAIL rests on this set.**
  - V1 rests on C-001 alone (V1:15).
  - V2 rests on C-004 alone (V2:15).
  - V3 has C-002 in place of C-004 and gives C-001 the wrong criterion (V3:15-18).
- **FAIL is robust.** It holds on C-001 and C-005 alone, which all three advocates graded the same way in Round 1 (`ADV/scoring/convergence-round1.md:15`, `:19`).

## Updated Assessment of Other Variants
- **Variant 1: the right base for C-001, C-002, C-010 and the C-003 fix. Its Round 2 defence changed my C-002 grade.**
  - **The decisive evidence.** Advocate 1 showed that "picker ids" means the tier-first list in this codebase (`src/superclaude/skills/ccsession-tag/models.py:880-882`; `ADV/transcripts/round2-advocate-1.md:29-34`). That removes the literal misreading my Blocking claim needed.
  - **An honest correction.** Advocate 1 withdrew its Round 1 claim that `RP/reuse-audit.yaml:37` "already steers the implementer" (`ADV/transcripts/round2-advocate-1.md:14`). That withdrawal is right: the audit's positive advice ("gateway tiers from ccsession data") cannot be followed as written, because CMJ:70-127 holds no model IDs. Only its exclusion of the review seats survives.
  - **C-003.** Its change to Blocking-Decision on the "stated reason unsupported" basis (`ADV/transcripts/round2-advocate-1.md:39-52`) matches my corrected basis, and its fix (V1:19) is the one the merged card should carry.
  - **Remaining weaknesses** are all conceded: C-006, C-007, X-008, C-004 and the "harmless" wording.
- **Variant 2: its one finding is stronger than I graded it in Round 1, and its structure remains the template.**
  - **C-004 is better grounded.** Advocate 2's edge case is right, and I read both locations myself. An unknown `claude-gw-` alias is logged and forwarded (PROXY:687-699, PROXY:711), and a no-tier model is forwarded as sent (PROXY:706-711), so the planned smoke calls cannot answer the no-tier question by accident.
  - **It has a named recipient.** The STORY:33 handoff to #917 (`ADV/transcripts/round2-advocate-2.md:100`) gives the finding a recipient, even though harm to #917 is SPECULATIVE. I raise C-004 to 65%.
  - **Its static-test point carried P1.** "The policy test is static" (POLICY:11) together with RT:5-10 is the second half of the reason I moved C-002 to Medium.
  - **It adopts nothing from my over-grading.** It conceded that its coverage count must not enter the merge (`ADV/transcripts/round2-advocate-2.md:21`).
- **Variant 3 (self): four upheld findings, plus hazard detail for C-002.**
  - **Upheld:** C-005 (Blocking-Missing, D6 only), C-003 (Blocking-Decision, corrected basis), C-008 (Medium) and C-009 (Note).
  - **Hazard detail for the merged C-002 correction:** image models (CMJ:143-146), extra `display_overrides` IDs (CMJ:167-168), review seats (RT:11-13), and slot-name-only tier blocks (CMJ:70-127).
  - **Lost:** the C-001 criterion, the D7 part of C-005, the Blocking grade on C-002, and the original "contradicted by cli/lab" basis of C-003.

## New Evidence
1. **Ember's place in repository data (bears on P1, C-002).**
   - **Where it appears.** `muse-ember-1.0` appears in RT only at RT:13 (`tier5c`, alias `review-seat-5c`), RT:19 (names) and RT:26 (classes). It is in no ccsession tier: a Grep of `src/superclaude/skills/ccsession-tag/` for "ember" finds no model ID, only the words "remember" and "member", and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40-46` lists no Ember.
   - **What follows.** Under the natural static source (RT tiers without the review seats, `RP/reuse-audit.yaml:37`), Ember, the optional pilot model named in PLAN:55, is not a maintained named ID.
   - **Why it does not flip the grade.** The pilot is outside the scan (POLICY:85-89), and PLAN:55 already gates Ember on its smoke check. The merged C-002 correction should still say whether review seats count. This detail is not a new finding: V1:18 and V3:18 already name Ember's review-only status.
2. **Verified this round, first cited by other advocates:**
   - **"Picker ids" means tier-first.** `src/superclaude/skills/ccsession-tag/models.py:880-882`.
   - **The test is static.** POLICY:11 reads "Enforcement type: STATIC (file text and ast)".
   - **Unknown aliases are forwarded.** PROXY:687-699 logs "WARN unknown alias (not in upstream /v1/models)", then PROXY:711 forwards.
   - **The 487 spec is SPEC.** `.dev/issuecleanup/b/7/scratch/i489.txt:4` (the #487 spec), `:22` (names SPEC) and `:24` (`slots/live.yaml` policy file).
   - **The no-tier override has a recipient.** STORY:31 ("#917: its eval layer 'waits on them'") and STORY:33 (the access override listed "From 915 to 917").

   I list these because they changed my positions on P1 and P3, not because they are mine.

## Shared Assumption Responses
| A-NNN | Response | Conditions or counter-evidence (full path:line) |
|---|---|---|
| A-009 | QUALIFY | Unchanged. It holds on current files: the scan is POLICY:85-89, and the only skill frontmatter `model:` line is `src/superclaude/skills/sc-bare-review/SKILL.md:5`. Condition: `Makefile:115` also treats a lowercase `skill.md` as a skill, which the POLICY:87 glob does not match; none exists today (Glob). Record it as a precondition, not a finding. |
| A-010 | QUALIFY | Unchanged; now converged. Drift fits every upheld finding: C-001 to C-005, C-008, C-010, and C-009 nominally (RULES:52). **C-003** is not a Necessary deviation, because the check named at STORY:41 could be done (`.dev/issuecleanup/b/7/scratch/i489.txt:22`, `:24`; SPEC:361-363). **C-008** is not an Authorized expansion (`docs/reference/model-aliases.md:48`; `tests/skills/test_implement_launch_alias.py:29-31`; no "fable" in SRC or STORY). **C-006 and C-007** take no category. |
| A-011 | QUALIFY | Changed winner token (P3). SRC is the declared source (PLAN:3, PLAN:14), and SRC:24 assigns three questions "to the probe". STORY governs on conflict, and there is none: STORY:33 records local forward-as-sent (PROXY:706-711) and hands it to #917 (STORY:31, STORY:33). The weight is below a Decided-block line (STORY:23) but enough for Missing (RULES:46). |
| A-012 | ACCEPT | Unchanged. POLICY:95-98 (exact pin check first); PLAN:42, PLAN:45; `RP/reuse-audit.yaml:40` (no context suffix on pins). |
| A-013 | ACCEPT | Unchanged. POLICY:43; STORY:42 (the allow-list moves with the file under #520/#549, outside #915). |
| A-014 | QUALIFY | Unchanged. SRC:31 and PLAN:55 allow route, failover and allow-list facts on `docs/reference/model-aliases.md`. STORY:32 says #915 builds on #922's failover and Agent-call-limit facts and "does not restate them". Condition: #915 writes only its own decisions there, so the page does not hold two copies of the same failover rules. STORY:15 orders only the two shared files. |
| A-015 | ACCEPT | Unchanged. PLAN:21, PLAN:55, PLAN:58; SPEC:590 (null-stub executor); SPEC:621 (the lab package is only proposed). |

## Per-Point Positions
Changes from Round 1:
- **Winner or grade:** C-002 and X-002 (V3 Blocking-Decision becomes V1 Medium), S-010 (V3 becomes NONE), X-009 (grade token n/a becomes Not-a-defect, because the point concerns one finding's validity), A-011 (V2 becomes V1+V2+V3).
- **Basis:** C-011 (C-002 removed from the blocking set).
- **Confidence only:** C-003, X-003, C-004.

| Point | Winner | Grade or response | Grounded evidence (full path:line) | Confidence |
|---|---|---|---|---|
| S-001 | V3 | n/a | Only V3's header gives the grade breakdown (V3:9). Keep V2's "time unavailable" (V2:7). | 60% |
| S-002 | V1+V3 | n/a | A consequence column (V1:13, V3:13) forces the affected action that grading needs (RULES:44). | 70% |
| S-003 | V2 | n/a | Required correction with a success condition (V2:27-29). V3 has none (`RP/reviewer-cards/reviewer-3-calibration.md:15`). | 80% |
| S-004 | V2 | n/a | Full-path location (V2:15). Shorthand must be resolved (RULES:27). | 80% |
| S-005 | V2 | n/a | Every V2 citation resolves. V3's "story572" means STORY:38 (`RP/reviewer-cards/reviewer-3-calibration.md:35`). V1's never-stage rule has no line (`CLAUDE.md:16-18`). | 80% |
| S-006 | V2+V3 | n/a | Their headers match their rows (V2:9, V2:15; V3:9, V3:15-20). V1:24 refers to a count that V1:9 does not hold. | 75% |
| S-007 | V2 | n/a | Unit list including SRC:24 (V2:19; `RP/coverage.md:36-41`). The merged card should extend it to STORY:29-42 and to conflicts between plan steps, and add a row map. | 65% |
| S-008 | V1+V2+V3 | n/a | All three use "LABEL; Grade". RULES:50 treats the label as information only, so the merged card should show the two as separate fields. | 60% |
| S-009 | V2 | n/a | One bullet per disposition (V2:23-25). | 60% |
| S-010 | NONE | n/a | Changed. Merged mix: 4 Blocking (C-001 and C-003 Decision; C-004 and C-005 Missing), 2 Medium (C-002, C-008), 2 Note (C-009, C-010, plus V1's stale-comment sub-note under C-008), with C-006 and C-007 rejected. V3's 4/1/1 (V3:9) has C-002 where C-004 belongs, and V1 and V2 are further off. | 65% |
| C-001 | V1 | Blocking-Decision | `Makefile:126-130` (copy only), `Makefile:218-226` (drift for a `.claude/agents/*.md` with no `src` twin), `Makefile:348-353` (exit 1). PLAN:29 preserves scratch; PLAN:60 requires verify-sync. `CLAUDE.md:16-22`: evidence goes to the staged artifacts (PLAN:22). Fold in V3's discovery risk (`RP/t1-card.md:13`) and its no-global-scratch warning. Deduplicated (lead rule 7). | 80% |
| C-002 | V1 | Medium | Changed. PLAN:42 has an unnamed input, not a false stated reason (RULES:45 vs RULES:48). The natural static source (POLICY:11) is RT:5-10 (Terra at RT:8), read as "picker ids" in the codebase's sense (`src/superclaude/skills/ccsession-tag/models.py:880-882`), with review seats excluded (`RP/reuse-audit.yaml:37`). No named outcome flips: the PLAN:45 checks hold and the pilot is outside the scan (POLICY:85-89). Fold V3's hazards into the correction: CMJ:70-127, CMJ:143-146, CMJ:167-168, RT:11-13, and Ember's review-only status (RT:13; V1:18, V3:18). The consumer is SPECULATIVE, so V1's nonblocking grade stays (lead rule 8). | 60% |
| C-003 | V3 | Blocking-Decision | PLAN:42's stated reason ("the reserved shipped location for eval slot-map data") is unsupported. STORY:41 makes it conditional and UNVERIFIED and names a check that resolves to SPEC:361-363 (`.dev/issuecleanup/b/7/scratch/i489.txt:4`, `:22`, `:24`). That check was not run (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21`). Items resting on it: STORY:23 and SRC:17 (the one rule), PLAN:46 (tests), PLAN:55 (docs). V3's correct basis is at V3:15; its "contradicted" and "fail future lab slot maps" claims are rejected. Fix: V1's remedy (V1:19), with no existence check and no replacement location (lead rules 2 and 3). | 65% |
| C-004 | V2 | Blocking-Missing | Affected action: the Task 1 probe record (PLAN:29-34). Named by SRC:24. PROXY:687-699, PROXY:711 and PROXY:706-711 forward unknown and no-tier models, so the PLAN:55 smoke calls cannot answer it. STORY:33 hands the override to #917 (STORY:31). An observed result or evidence-backed inability satisfies it; the headless hold stays (lead rule 5). | 65% |
| C-005 | V3 | Blocking-Missing | Affected action: the Task 2 policy test (PLAN:42-47). STORY:38 names the line. POLICY:24 accepts `opus`, so `src/superclaude/agents/auggie-reviewer.md:6` and `src/superclaude/agents/eval-suite-author.md:6` are unprotected once agent files may carry tier IDs (PLAN:42). D6 only; the D7 extension is dropped (SRC:20). No #916 migration (lead rule 6). | 75% |
| C-006 | V2 | Not-a-defect | SRC:21 ("when it starts"); STORY:15, STORY:50; V1:17. | 75% |
| C-007 | V2 | Not-a-defect | STORY:59; PLAN:22, PLAN:29, PLAN:55, PLAN:58; V1:16. | 70% |
| C-008 | V3 | Medium | No "fable" in SRC or STORY (Grep). Adding it widens POLICY:99 and POLICY:180. `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40`; `tests/review/test_review_panel_reflect_profile.py:121-129`; SPEC:197; `docs/reference/model-aliases.md:48` covers the Agent call only. Keep V1's sub-note: the comment at `tests/skills/test_implement_launch_alias.py:29-31` goes stale. | 65% |
| C-009 | V3 | Note | 3 `tiers_sha256` occurrences in `tests/review/fixtures/panel-golden-packaged-tiers.json` (Grep); `tests/review/test_review_panel_reflect_profile.py:77`, `:89`; `src/superclaude/cli/review/panel.py:714`; PLAN:55 "update only that hash". The tests catch a miss, so this is wording only. | 60% |
| C-010 | V1 | Note | PLAN:29 names no probe prompt. `src/superclaude/agents/issue-worker-t2.md:5` grants Write and Bash, but its rules at `:28-30` keep gh read-only and writes inside `.dev/issues/`. Label kept (lead rule 8). | 65% |
| C-011 | NONE | n/a | Changed basis: FAIL on C-001 (Decision), C-003 (Decision), C-004 (Missing) and C-005 (Missing). No card's set matches (V1:15; V2:15; V3:15-18). FAIL holds on C-001 and C-005 alone (`ADV/scoring/convergence-round1.md:15`, `:19`). | 70% |
| X-001 | V1 | Blocking-Decision | No line names a cleanup step (RULES:46). The fix changes the outcome of the PLAN:60 check (RULES:45). Conceded by V3's advocate (R1-3:86). | 75% |
| X-002 | V1 | Medium | Changed. As in C-002: an unnamed input with no false stated reason, resolvable from RT:5-10 by a static test (POLICY:11; `src/superclaude/skills/ccsession-tag/models.py:880-882`). | 60% |
| X-003 | NONE | Blocking-Decision | V1's "harmless" (V1:19) ignores the unsupported stated reason that PLAN:46 and PLAN:55 rest on. V3's "could fail future lab slot maps" (V3:15) is SPECULATIVE (POLICY:50, POLICY:107-111; SPEC:361-363). The correct ground is the second Decision branch (RULES:45). | 65% |
| X-004 | V3 | Blocking-Missing | STORY:38 against PLAN:42-47. V2's implicit coverage (V2:19) read the SRC:19 values, not the named line. D6 only. | 75% |
| X-005 | V2 | Not-a-defect | STORY:15, STORY:50; SRC:21. | 75% |
| X-006 | V2 | Not-a-defect | STORY:59; PLAN:22, PLAN:55. | 70% |
| X-007 | V3 | Note | As in C-009. | 60% |
| X-008 | V2+V3 | n/a | Their headers match their rows (V2:9, V3:9). V1's "three Medium" sentence (V1:24) is dropped. | 75% |
| X-009 | V2 | Not-a-defect | Changed grade token. V1 F3 claims more than its cited start-only requirement (V1:17 against STORY:15, STORY:50). V1 withdrew it (`ADV/transcripts/round2-advocate-1.md:6-9`). | 75% |
| X-010 | V1 | n/a | Intra-V3 consistency point; the finding's grade is settled at C-003 and X-003. V3's caveat (V3:28) is right, and the layout it asked for is SPEC:361-363, which V1 cited (V1:19). | 65% |
| A-009 | V1+V2+V3 | QUALIFY | POLICY:85-89; `src/superclaude/skills/sc-bare-review/SKILL.md:5`; `Makefile:115` (POLICY:87 does not scan a lowercase `skill.md`; none exists). | 70% |
| A-010 | V1+V2+V3 | QUALIFY | Drift for every upheld finding (RULES:52). STORY:41: the check could be done. `docs/reference/model-aliases.md:48` and `tests/skills/test_implement_launch_alias.py:29-31`: fable is Agent-call only. | 70% |
| A-011 | V1+V2+V3 | QUALIFY | Changed token. PLAN:3, PLAN:14; SRC:24; STORY:23, STORY:31, STORY:33; PROXY:706-711. | 65% |
| A-012 | V1+V2+V3 | ACCEPT | POLICY:95-98; PLAN:42, PLAN:45; `RP/reuse-audit.yaml:40`. | 75% |
| A-013 | V1+V2+V3 | ACCEPT | POLICY:43; STORY:42. | 75% |
| A-014 | V1+V2+V3 | QUALIFY | SRC:31; PLAN:55; STORY:32; STORY:15; `docs/reference/model-aliases.md:48`, `:56`. | 60% |
| A-015 | V1+V2+V3 | ACCEPT | PLAN:21, PLAN:55, PLAN:58; SPEC:590; SPEC:621. | 75% |
