# Round 2: Rebuttal from Advocate for Variant 2 (qa)

## Response to Criticisms
Model note: this advocate ran on the session's current model. No backend identity is claimed for any reviewer or agent.

Path keys, as in Round 1. Each key stands for one full repository-relative path:
- `PLAN` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md`
- `SRC` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md`
- `STORY` = `.dev/iterations/iteration-3/stories/915.md`
- `POLICY` = `tests/skills/test_model_alias_policy.py`
- `SPEC` = `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`
- `PROXY` = `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`
- `MODELS-JSON` = `src/superclaude/skills/ccsession-tag/ccsession-models.json`
- `TIERS-JSON` = `src/superclaude/cli/review/data/review-tiers.default.json`
- `RP` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre`
- `ADV` = `RP/merge/adversarial`

1. **Criticism: Variant 2 missed C-001, implicitly passed C-005 as covered, and was silent on C-002, C-003 and C-008. CONCEDE, and the concession is now larger than in Round 1** (`ADV/transcripts/round1-advocate-2.md:68-70`).
   - In P2 below I move C-003 to Blocking-Decision. Variant 2's implicit "covered" verdict on INF-007 (`ADV/variant-2-original.md:19`) therefore passed a blocking defect, not just a Medium one.
   - Variant 2's audit units were source rows only (INF001-020 plus `SRC:24`). It never tested the plan's location reserve against the check `STORY:41` names, never tested `STORY:38`'s exception line, and never compared two plan steps with each other (`PLAN:29` against `PLAN:60`). A full-spec QA card must audit both the story's cross-issue rows (`STORY:29-42`) and conflicts between plan steps. Variant 2 did neither.
   - So "21 substantively covered" (`ADV/variant-2-original.md:19`) hides four defects inside, or between, units it counted as covered: C-001 and C-003 (Blocking-Decision), C-005 (Blocking-Missing) and C-002 (Medium). The merged card must not adopt Variant 2's coverage count.
2. **Criticism: C-004's Blocking weight depends on A-011, because `STORY:23` omits the no-tier question and `STORY:33` records forward-as-sent as decided. COUNTER, with a qualification.**
   - `SRC` is the plan's declared source (`PLAN:3`, `PLAN:14`). `SRC:24` is a work assignment: "Unverified by the accuracy check and left to the probe". It is not a remark about the issue's state. The plan picks up two of the three assigned questions (`PLAN:29`, `PLAN:32`; `PLAN:23`, `PLAN:55`), which shows the executor was expected to work from this list.
   - `STORY:33` does not conflict with `SRC:24`. The decided item is "the access override (a request for a model in no allowed tier is forwarded as sent)". That is the proxy's local behaviour, and it matches `PROXY:706-711`. `SRC:24` asks about the gateway beyond the proxy. The two statements cover different hops.
   - `STORY:33` is also the consumer. The access override is listed under "From 915 to 917", so #915 hands it to #917, and `STORY:31` says #917's eval layer "waits on them". A handoff that says "forwarded as sent", with no observed gateway result and no recorded inability to check, gives #917 half a fact (New Evidence 1).
   - Qualification: the `STORY:23` Decided block does not list the question, so its weight is below a Decided-block line. It is still enough for Missing (`ADV/debate-rules.md:46`), which needs only an item that the source names and the plan leaves absent in substance. I keep Blocking-Missing and raise my confidence from 65% to 70%. All three Round 1 advocates already graded it this way (`ADV/scoring/convergence-round1.md:18`).
3. **Criticism: the consumer consequence of C-004 is shallow (`RP/reviewer-cards/reviewer-2-calibration.md:15`). PARTLY CONCEDE, PARTLY COUNTER.**
   - Concede: `PLAN:59` keeps unsupported runs explicit and unscored, so leaving the question open cannot produce a wrong pilot score.
   - Counter: the consequence is that #917 receives the access override with no evidence about the gateway (`STORY:31`, `STORY:33`). The Missing criterion does not require a consumer at all (`ADV/debate-rules.md:46`), so a shallow consumer lowers the impact, not the grade.
   - Note: the calibrator scored risk coverage at 0.65 but still said "Carry F1 into Wave4 as grounded" (`RP/reviewer-cards/reviewer-2-calibration.md:24`).

## Contested Points P1-P5
**P1. C-002 / X-002: I hold Medium. Position unchanged; confidence 60%.**

*Steelman of Advocate 3.* `PLAN:45` makes the Task 2 fixtures "accept ... maintained named picker IDs". `PLAN:42` defines them only as derived "from repository model data and the existing models.py alias builder". I read `MODELS-JSON:70-89`. The ccsession tier blocks hold only `models_env` slot names (`T0Model01`, `T1aModel01`, ...), not model IDs, so Advocate 3 is right that the launcher's own data does not name tier members. At runtime the picker is built from environment tier lists first (`PROXY:340-346`), and from `picker.show` only outside tier mode (`PROXY:367-369`). Any static source is a choice the executor makes, and #916 and #917 follow the rule (`SRC:17`).

*Why it stays Medium (QA lens).*
1. **The input has to be static and repository-only.** The policy test is "Enforcement type: STATIC (file text and ast)" (`POLICY:11`), so it cannot read the environment tier lists that `PROXY:340-346` and `src/superclaude/skills/ccsession-tag/models.py:879-890` use. The only repository data naming gateway tier members as IDs is `TIERS-JSON:5-10` (tier1a to tier4, Terra in tier2b at `:8`), and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:44` also lists Terra in Tier 2b. The package's reuse audit already excludes the review-seat entries (`RP/reuse-audit.yaml:37`, "not review-seat tier5 entries"). The choice is therefore narrow, and its natural result accepts Terra, the plan's named maintained pilot model (`PLAN:55`).
2. **No stated reason is false.** `PLAN:42` is an instruction with an unnamed input. The second Decision branch (`ADV/debate-rules.md:45`, "the stated reason ... is false or unsupported") needs a stated reason, and this line has none.
3. **No named outcome flips under the natural reading.** Raw native IDs are still rejected and pins stay exact (`PLAN:45`). The scratch pilot is outside the scan (`POLICY:85-89`). The failures Advocate 3 names (`picker.show` alone, or a union including `display_overrides` `MODELS-JSON:167-168`) need a misreading.
4. **An edge case I checked shows the ambiguity is real but harmless to named items.** `TIERS-JSON` has no tier0, while `MODELS-JSON:71-77` and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40` do. So whether `gpt-6-astra` counts as "maintained" depends on the source. Nothing in `PLAN`, `SRC` or `STORY` names Astra, so no named item rests on that choice. This is a real defect in substance that nothing named rests on: Medium (`ADV/debate-rules.md:48`).

*What would flip me.* A line in `PLAN`, `SRC` or `STORY` that names an ID whose acceptance differs between the two plausible static sources (`TIERS-JSON` tiers, or `picker.show` plus `one_million_context`). Terra is accepted under the first source and rejected under `picker.show` alone. That is Advocate 3's best case, so I hold Medium at only 60%.

**P2. C-003 / X-003: I CHANGE from Medium to Blocking-Decision. Confidence 60%.**

*Why I changed.* In Round 1 I tested only whether a consumer fails ("No consumer fails", `ADV/transcripts/round1-advocate-2.md:101`). That applies just the first branch of the Decision clause. The second branch, "the stated reason for such an item is false or unsupported" (`ADV/debate-rules.md:45`), needs no failing consumer, and it fits the plan's text:
1. **There is a stated reason.** `PLAN:42` reads "src/superclaude/cli/eval/slots/ (the reserved shipped location for eval slot-map data, since no slot map ships today)".
2. **It is unsupported.** `STORY:41` makes a `src` entry conditional ("if the 487 and 489 slot-policy data ever ships under `src/`"), marks the location "UNVERIFIED", and names a check: "the 487 spec's `slots/live.yaml` path".
   - That spec is `SPEC`: `.dev/issuecleanup/b/7/scratch/i489.txt:4` names "a spec for a re-useable eval framework (#487)", `:22` names `SPEC`, and `:24` names its policy file `slots/live.yaml`.
   - `SPEC:361-363` stores slot maps under `.dev/evals/<campaign>/`.
   - The plan never ran the check (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21` searched current files only).
   - Only the trailing clause "since no slot map ships today" is supported.
3. **Named items rest on it.**
   - The Decided block requires the rule to name the folder for "the eval slot-map data" (`STORY:23`; `SRC:17`).
   - `PLAN:46` makes "reserved eval slots" an acceptance check.
   - `PLAN:55` requires documentation that "eval slots are reserved, not built".
   - Through that documentation the reserve reaches #487/#489, which follow "one rule" (`SRC:17`).
4. **The correction stays inside lead rules 2 and 3.** Apply Variant 1's remedy (`ADV/variant-1-original.md:19`):
   - state the reserve as an unverified assumption in the plan, the docs and the PR;
   - do not require the path to exist (no copy of `POLICY:246-249`);
   - name no replacement package and build no framework.

   That correction changes the `PLAN:55` documentation, so the grade is Decision.
5. **Consequence statements.** Variant 3's "could fail future lab slot maps" (`ADV/variant-3-original.md:15`) remains SPECULATIVE, because the scan reaches only `src/superclaude` (`POLICY:50`, `POLICY:107-111`). Variant 3's cell does carry the right basis: "Grounding searched current files but not spec". C-003 therefore goes to V3, Blocking-Decision. X-003 is NONE / Blocking-Decision, because neither card states the consequence correctly.

*Consistency with P1.* C-003 has a stated reason that is unsupported; C-002 has only an unnamed input. That is the line the Decision clause draws.

**P3. A-011: QUALIFY. Winner V1+V2+V3 (unchanged).** `SRC` is the declared source (`PLAN:3`), and its work assignments carry weight. `SRC:24` assigns three probe questions. `STORY` governs on conflict (`STORY:29`), and there is none: `STORY:33`'s access override matches local forwarding (`PROXY:706-711`), not gateway acceptance. `STORY:33` also hands that override to #917 (New Evidence 1). The weight is below a Decided-block line (`STORY:23`) but enough for Missing. C-004 stays Blocking-Missing at 70%.

**P4. A-010: QUALIFY. Drift for every upheld finding; winner V1+V2+V3 (unchanged).**
- C-003 is not a Necessary deviation, because the check `STORY:41` names was possible (`.dev/issuecleanup/b/7/scratch/i489.txt:22`, `:24`; `SPEC:361-363`).
- C-008 is not an Authorized expansion. `docs/reference/model-aliases.md:48` documents fable only for the Agent-call parameter, and `tests/skills/test_implement_launch_alias.py:29-31` keeps that set apart from `ALIASES` on purpose. Grep finds 0 "fable" hits in `SRC` and `STORY`.
- Advocate 1 has withdrawn its alternatives, so this point should now converge.

**P5. C-011 blocking set: C-001 (Decision), C-003 (Decision), C-004 (Missing), C-005 (Missing). Winner NONE. Changed: C-003 added.**
- C-002 stays Medium (P1).
- No card's FAIL rests on this set (`ADV/variant-1-original.md:15`; `ADV/variant-2-original.md:15`; `ADV/variant-3-original.md:15-18`).
- FAIL holds even on C-001 and C-005 alone, which all three advocates graded the same way (`ADV/scoring/convergence-round1.md:15`, `:19`).

## Updated Assessment of Other Variants
- **Variant 1. Still the right base for C-001, C-002, C-010 and the C-003 remedy. It now agrees with my grade set apart from C-002 confidence.**
  - Advocate 1 conceded C-004, C-006, C-007 and X-008 (`ADV/transcripts/round2-advocate-1.md:6-11`).
  - It moved C-003 to Blocking-Decision on the same "stated reason unsupported" ground I now use (`ADV/transcripts/round2-advocate-1.md:39-52`).
  - It added the repository's own meaning of "picker ids" (`src/superclaude/skills/ccsession-tag/models.py:880-882`), which I read and accept for P1.
  - One correction to its Round 1 record: it claimed `RP/reuse-audit.yaml:37` "already steers the implementer", and it has since withdrawn the positive half of that claim (`ADV/transcripts/round2-advocate-1.md:14`). I relied on the same line in Round 1. I keep only the negative half: the audit excludes the tier5 review seats.
- **Variant 3. Right on C-005, C-008 and the corrected C-003 basis. Still over-graded on C-002.**
  - Its defence settled C-001's criterion (`ADV/transcripts/round1-advocate-3.md:86`), C-005's scope to D6 only (`:91`) and C-003's overstated "contradicted" claim (`:87-90`).
  - Its point that the ccsession tier blocks hold only slot names (`ADV/transcripts/round1-advocate-3.md:18`) is correct; I verified it at `MODELS-JSON:70-89`.
  - That point does not lift C-002 to Blocking. The static policy test must read repository data, and `TIERS-JSON:5-10` is the repository's tier-member list. No stated reason in `PLAN:42` is false (P1).
  - Its C-011 set (`ADV/transcripts/round1-advocate-3.md:134`) includes C-002 and stands or falls with P1.
- **Variant 2 (self).** After the concessions, Variant 2 contributes three things to the merged card:
  - one Blocking finding (C-004);
  - two correct rejections (C-006, C-007);
  - the merged card's skeleton (S-003 to S-007).

  Its coverage count must not be carried into the merge.

## New Evidence
1. **`STORY:33` hands the access override from #915 to #917 (bears on C-004 and P3).** The 917 row lists, under "From 915 to 917", "the access override (a request for a model in no allowed tier is forwarded as sent)". `STORY:31` says #917's eval layer "waits on them". So the no-tier behaviour is a #915 deliverable to a named later issue, not only a constraint the plan preserves (`PLAN:21`). The proxy half of that behaviour is in code (`PROXY:706-711`). The gateway half is what `SRC:24` leaves to the probe. Whether #917 will actually send no-tier requests is SPECULATIVE. Its route uses native IDs in eval code (D8, `STORY:33`), which makes it plausible but not shown.
2. **The policy test is static by declaration (bears on P1).** `POLICY:11` reads "Enforcement type: STATIC (file text and ast)". A static test cannot read the environment tier lists that the runtime picker uses (`PROXY:340-346`; `src/superclaude/skills/ccsession-tag/models.py:879-890`). It must derive "maintained" IDs from repository files, and the only file that lists gateway tier members by ID is `TIERS-JSON:5-10` (Terra at `:8`). `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:44` agrees on Terra.
3. **The two plausible static sources differ at Tier 0 (bears on P1).** `MODELS-JSON:71-77` defines tier0, and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40` lists Fable and Astra in it. `TIERS-JSON:4-14` has no tier0. No `PLAN`, `SRC` or `STORY` line names Astra, so no named item rests on the difference.
4. **The "487 spec" link, verified by me (bears on P2).** `.dev/issuecleanup/b/7/scratch/i489.txt:4` ("a spec for a re-useable eval framework (#487)"), `:22` (names `SPEC`) and `:24` ("Policy file for the framework (`slots/live.yaml` ...)"). Advocate 1 cited these first (`ADV/transcripts/round2-advocate-1.md:46`). I list them because I read them myself this round.

## Shared Assumption Responses
| A-NNN | Response | Conditions or counter-evidence (full path:line) |
|---|---|---|
| A-009 | QUALIFY | Unchanged. It holds on current files: the scan is `POLICY:85-89`, and the only skill frontmatter `model:` line is `src/superclaude/skills/sc-bare-review/SKILL.md:5`. Condition: `Makefile:115` also treats a lowercase `skill.md` as a skill, but the `POLICY:87` glob matches only `SKILL.md`, and none exists today (Glob). Record it as a precondition, not a finding. |
| A-010 | QUALIFY | Unchanged: Drift fits every upheld finding (C-001 to C-005, C-008, C-010; C-009 nominally). C-003 is not a Necessary deviation, because the check named at `STORY:41` was possible (`.dev/issuecleanup/b/7/scratch/i489.txt:22`, `:24`; `SPEC:361-363`). C-008 is not an Authorized expansion (`docs/reference/model-aliases.md:48`; `tests/skills/test_implement_launch_alias.py:29-31`; 0 "fable" hits in `SRC` and `STORY`). C-006 and C-007 take no category. |
| A-011 | QUALIFY | `SRC` is the declared source (`PLAN:3`, `PLAN:14`), and `SRC:24` assigns three questions "to the probe". `STORY` governs on conflict (`STORY:29`), and there is none: `STORY:33` records local forward-as-sent (`PROXY:706-711`) and hands it to #917 (`STORY:31`, `STORY:33`). The weight is below a Decided-block line (`STORY:23`) but enough for Missing. |
| A-012 | ACCEPT | Unchanged. `POLICY:95-98` (exact pin-first branch); `PLAN:42`, `PLAN:45`; `RP/reuse-audit.yaml:40` (no context suffix on pins). |
| A-013 | ACCEPT | Unchanged. `POLICY:43`; `STORY:42` (the allow-list moves with the file under #520/#549, outside #915). |
| A-014 | QUALIFY | Unchanged. `SRC:31` and `PLAN:55` allow route, failover and allow-list facts. `STORY:32` says #915 builds on #922's failover and Agent-call-limit facts and does not restate them. `STORY:15` orders only the two shared files. |
| A-015 | ACCEPT | Unchanged. `PLAN:21`, `PLAN:55`, `PLAN:58`; `SPEC:590` (null-stub executor); no `src/superclaude/cli/lab/` (Glob). |

## Per-Point Positions
Changes from Round 1:
- Winner or grade: C-003 (V1 Medium becomes V3 Blocking-Decision), X-003 (V1 Medium becomes NONE Blocking-Decision) and X-010 (grade token Medium becomes n/a).
- Basis: C-011 and S-010 (C-003 added to the blocking set).
- Confidence only: C-001, C-002, C-004, C-008, X-001, X-002, A-010 and A-011.

| Point | Winner | Grade or response | Grounded evidence (full path:line) | Confidence |
|---|---|---|---|---|
| S-001 | V3 | n/a | Only V3's header gives a grade breakdown (`ADV/variant-3-original.md:9`). Keep V2's "time unavailable" (`ADV/variant-2-original.md:7`). | 60% |
| S-002 | V1+V3 | n/a | A consequence column (`ADV/variant-1-original.md:13`, `ADV/variant-3-original.md:13`) forces the affected action that grading needs (`ADV/debate-rules.md:44-48`). | 70% |
| S-003 | V2 | n/a | Required correction with a success condition (`ADV/variant-2-original.md:27-29`). V3 has none (`RP/reviewer-cards/reviewer-3-calibration.md:15`). | 75% |
| S-004 | V2 | n/a | Full-path location (`ADV/variant-2-original.md:15`); shorthand must be resolved (`ADV/debate-rules.md:27`). | 75% |
| S-005 | V2 | n/a | Every V2 citation resolves. V1's never-stage rule has no line (it is `CLAUDE.md:16-18`). V3's "story572" means `STORY:38`. | 70% |
| S-006 | V2+V3 | n/a | Their headers match their rows. V1's `:24` refers to a count its `:9` does not hold (`ADV/variant-1-original.md`). | 75% |
| S-007 | V2 | n/a | Unit list including `SRC:24` (`ADV/variant-2-original.md:19`). The merged card must extend it to `STORY:29-42` and to step-to-step conflicts, and add a row map (`RP/reviewer-cards/reviewer-2-calibration.md:13`). | 60% |
| S-008 | V1+V2+V3 | n/a | All three use "LABEL; Grade". `ADV/debate-rules.md:50` keeps the label as information only, so the merged card should show label and grade as separate fields. | 60% |
| S-009 | V2 | n/a | One bullet per disposition (`ADV/variant-2-original.md:23-25`). | 55% |
| S-010 | NONE | n/a | Merged mix: 4 Blocking (C-001 and C-003 Decision; C-004 and C-005 Missing), 2 Medium (C-002, C-008), 2 Note (C-009, C-010), with C-006 and C-007 rejected. V3's 4/1/1 (`ADV/variant-3-original.md:9`) has C-002 where C-004 belongs; V1 and V2 are further off. | 60% |
| C-001 | V1 | Blocking-Decision | `Makefile:126-130` (copy only), `Makefile:218-226` (drift on a `.claude/agents/*.md` with no `src` twin), `Makefile:348-353` (exit 1). `PLAN:29` preserves scratch; `PLAN:60` requires verify-sync. `.gitignore:127-128` and `CLAUDE.md:16-18` mean the evidence must go to the staged artifacts (`PLAN:22`). Add V3's discovery risk (`RP/t1-card.md:13`). Deduplicated (rule 7). | 75% |
| C-002 | V1 | Medium | `PLAN:42` names an input without a source. It is not a false stated reason. The static test (`POLICY:11`) can resolve it from `TIERS-JSON:5-10` (Terra at `:8`), excluding the tier5 seats (`RP/reuse-audit.yaml:37`), and `PLAN:55` names Terra maintained. Fold in V3's hazards: `MODELS-JSON:70-89` (slot names only), `MODELS-JSON:143-146`, `MODELS-JSON:167-168`, `TIERS-JSON:11-13`. No named item flips (P1). | 60% |
| C-003 | V3 | Blocking-Decision | Changed. `PLAN:42`'s stated reason ("the reserved shipped location for eval slot-map data") is unsupported. `STORY:41` makes the location conditional and UNVERIFIED and names a check that resolves to `SPEC:361-363` (via `.dev/issuecleanup/b/7/scratch/i489.txt:4`, `:22`, `:24`); the check was not run (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md:21`). The rule is required by `STORY:23` and `SRC:17`, tested at `PLAN:46` and documented at `PLAN:55`. V3's cell has the right basis ("Grounding searched current files but not spec", `ADV/variant-3-original.md:15`); its "contradicted" and "fail future lab slot maps" claims are rejected. Fix: V1's remedy (`ADV/variant-1-original.md:19`), with no replacement location (rules 2 and 3). | 60% |
| C-004 | V2 | Blocking-Missing | Affected action: the Task 1 probe record (`PLAN:29-34`). Named by `SRC:24`. `PROXY:687-699` and `PROXY:706-711` forward unknown and no-tier models unchanged, so the `PLAN:55` smoke calls cannot answer it. #917 receives the override (`STORY:31`, `STORY:33`). An observed result or evidence-backed inability satisfies it; the headless hold stays (rule 5). | 70% |
| C-005 | V3 | Blocking-Missing | Affected action: the Task 2 policy test (`PLAN:42-47`). `STORY:38` names the line, and `STORY:29` says the story must honor it. `POLICY:24` accepts `opus`, so `src/superclaude/agents/auggie-reviewer.md:6` and `src/superclaude/agents/eval-suite-author.md:6` are unprotected. D6 only; the D7 extension is dropped (`SRC:20`). No #916 migration (rule 6). | 70% |
| C-006 | V2 | Not-a-defect | `SRC:21` ("when it starts"); `STORY:15`, `STORY:50`; V1's own cell `ADV/variant-1-original.md:17`. | 75% |
| C-007 | V2 | Not-a-defect | `PLAN:22`, `PLAN:29`, `PLAN:55`; `STORY:59`; V1's own cell `ADV/variant-1-original.md:16`. | 65% |
| C-008 | V3 | Medium | 0 "fable" hits in `SRC` and `STORY` (Grep). Adding it widens `POLICY:99` and `POLICY:180`. `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:40` (Tier 0, never by default); `tests/review/test_review_panel_reflect_profile.py:121-129`; `docs/reference/model-aliases.md:48` covers the Agent call only. Keep V1's sub-note: the comment at `tests/skills/test_implement_launch_alias.py:29-30` goes stale. | 65% |
| C-009 | V3 | Note | 3 `tiers_sha256` occurrences in `tests/review/fixtures/panel-golden-packaged-tiers.json` (Grep); `tests/review/test_review_panel_reflect_profile.py:77`, `:89`; `src/superclaude/cli/review/panel.py:714`; `PLAN:55` "update only that hash". | 70% |
| C-010 | V1 | Note | `PLAN:29` names no probe prompt. `src/superclaude/agents/issue-worker-t2.md:5` grants Write and Bash, but `:28-30` keeps gh read-only and writes inside `.dev/issues/`. | 65% |
| C-011 | NONE | n/a | Changed basis: FAIL on C-001 (Decision), C-003 (Decision), C-004 (Missing) and C-005 (Missing). No card's set matches (`ADV/variant-1-original.md:15`; `ADV/variant-2-original.md:15`; `ADV/variant-3-original.md:15-18`). FAIL is robust on C-001 and C-005 alone (`ADV/scoring/convergence-round1.md:15`, `:19`). | 65% |
| X-001 | V1 | Blocking-Decision | No line names a cleanup step (`ADV/debate-rules.md:46`). The fix changes the outcome of the `PLAN:60` check (`ADV/debate-rules.md:45`). V3 conceded (`ADV/transcripts/round1-advocate-3.md:86`). | 75% |
| X-002 | V1 | Medium | As in C-002: an unnamed input with no false or unsupported stated reason. Resolvable from `TIERS-JSON:5-10` by a static test (`POLICY:11`). | 60% |
| X-003 | NONE | Blocking-Decision | Changed. V1's "harmless" (`ADV/variant-1-original.md:19`) ignores the unsupported stated reason that `PLAN:46` and `PLAN:55` rest on. V3's "could fail future lab slot maps" (`ADV/variant-3-original.md:15`) is SPECULATIVE (`POLICY:50`, `POLICY:107-111`; `SPEC:361-363`). The correct ground is the second Decision branch (`ADV/debate-rules.md:45`). | 60% |
| X-004 | V3 | Blocking-Missing | `STORY:38` against `PLAN:42-47`. V2's implicit coverage read INF-011 (the `SRC:19` values), not the named line. D6 only. | 70% |
| X-005 | V2 | Not-a-defect | `STORY:15`, `STORY:50`; `SRC:21`. | 75% |
| X-006 | V2 | Not-a-defect | `STORY:59`; `PLAN:22`, `PLAN:55`. | 65% |
| X-007 | V3 | Note | As in C-009. | 70% |
| X-008 | V2+V3 | n/a | Their headers match their rows (`ADV/variant-2-original.md:9`, `ADV/variant-3-original.md:9`). V1's "three Medium" sentence (`ADV/variant-1-original.md:24`) is dropped. | 75% |
| X-009 | V2 | Not-a-defect | V1 F3 claims more than its cited requirement (`ADV/variant-1-original.md:17` against `STORY:15`, `STORY:50`). V1 withdrew it (`ADV/transcripts/round2-advocate-1.md:6-9`). | 75% |
| X-010 | V1 | n/a | Changed grade token. This is an intra-V3 consistency point; the finding's grade is settled at C-003 and X-003. V3's caveat (`ADV/variant-3-original.md:28`) is right, and the layout it asked for is `SPEC:361-363`, which V1 cited (`ADV/variant-1-original.md:19`). | 60% |
| A-009 | V1+V2+V3 | QUALIFY | `POLICY:85-89`; `src/superclaude/skills/sc-bare-review/SKILL.md:5`; `Makefile:115` (lowercase `skill.md` is not scanned by `POLICY:87`; none exists). | 70% |
| A-010 | V1+V2+V3 | QUALIFY | Drift for all upheld findings. `STORY:41` (the check was possible); `docs/reference/model-aliases.md:48` and `tests/skills/test_implement_launch_alias.py:29-31` (fable is Agent-call only). | 70% |
| A-011 | V1+V2+V3 | QUALIFY | `PLAN:3`; `SRC:24`; `STORY:29`, `STORY:23`, `STORY:31`, `STORY:33`; `PROXY:706-711`. | 70% |
| A-012 | V1+V2+V3 | ACCEPT | `POLICY:95-98`; `PLAN:42`, `PLAN:45`; `RP/reuse-audit.yaml:40`. | 75% |
| A-013 | V1+V2+V3 | ACCEPT | `POLICY:43`; `STORY:42`. | 80% |
| A-014 | V1+V2+V3 | QUALIFY | `SRC:31`; `PLAN:55`; `STORY:32`; `STORY:15`. | 60% |
| A-015 | V1+V2+V3 | ACCEPT | `PLAN:21`, `PLAN:55`, `PLAN:58`; `SPEC:590`; no `src/superclaude/cli/lab/` (Glob). | 75% |
