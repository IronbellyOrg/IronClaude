# Owner questions for issue 917 (Decide skill): five questions for Clay (three rules the plan decided, two blockers it still carries)

Written 2026-12-01 by the worker session of issue 917. The plan `TASK-WF-planTheDecideFir-*` for the Decide first slice and the model-team eval layer had to settle three conflicts that the review of the first plan version found (Questions 1 to 3). The plan writes each one down as a "Decided in this plan" rule and marks it for owner confirmation. Questions 4 and 5 are two blockers that the third review of the repaired plan (`.dev/tasks/to-do/TASK-WF-planTheDecideFir-20261201-211351/artifacts/re-review-2.md`) found still open and that need an owner choice before they can be repaired. Nothing is built yet. If you disagree with a rule, the plan text for the tasks named below changes before anyone runs `/sc:implement`; the plan package is marked FAIL until Questions 4 and 5 are settled and repaired.

Where these live: the rules sit in the Constraints section of the plan and in the tasks named under each question. The review that found the conflicts is `.dev/reflect/pre-TASK-WF-planTheDecideFir-20261201-200523-20261201201439/REPORT.md` (finding ids M-01, M-05 and M-15 in its merged list). The spec is `.dev/issues/917/decide-spec.md`.

Background in one paragraph: the eval layer compares models in fixed roles (collector, advocate, judge, reader, grader). Stage one of that eval changes only the judge and keeps every other role fixed, so any score difference is the judge's. To trust a score, each call must be traceable to the model that really answered it (the gateway proxy log shows this, but only if calls do not overlap in the log).

## Question 1: Two baselines, not one

**What the rule means.** The role map has two different starting configurations. The production baseline `baseline` uses tier ids (the same models as the five `decide-*` agent files: Tier 2 for collector and reader, Tier 1b for advocate, judge and grader). The stage-one eval baseline is a separate frozen configuration with all five roles on `claude-sonnet-5-5`. The stage-one grid (eight single-judge configurations and three judge panels) differs from that frozen baseline only in the judge. The Sonnet single-judge configuration is the frozen baseline itself.

**Why it was needed.** The spec contradicts itself: line 369 says the role map's `baseline` "holds aliases only", and line 375 says "every other role stays on Claude Sonnet 5.5" in stage one. The first plan used the production baseline for both, so the eval would have varied the judge against a Tier 2 and Tier 1b ladder (several models) instead of one fixed model. Three reviewers and three advocates all agreed that was wrong.

**The alternative.** Use one baseline for both. Either the production tier ids everywhere (the eval then compares judges against a moving ladder, and Tier 2 can fail over to another model during a run) or Sonnet 5.5 everywhere (production agents would then need to name Sonnet 5.5 directly, which changes the five agent files and drops tier failover in production).

**My reason for the rule.** Production keeps tier failover (the owner accepted silent failover in production, decision D4 of issue 915), while the eval gets a pinned yardstick. Two baselines cost one extra configuration entry and one test.

**Answer lines.**
- Yes, two baselines: the plan stays as written.
- No, one baseline: say which one; Tasks 21 and 25 and the role map change, and so does the spec line you want to win.

## Question 2: Ranked eval calls run one at a time

**What the rule means.** In an eval run whose scores are ranked, every model call runs alone, so each call's time window in the gateway proxy log holds exactly one request line. A judge panel's two judges therefore run one after the other in ranked mode. Production runs and unranked dry runs still run independent calls in parallel (default 3 at a time, your decision 14).

**Why it was needed.** The proxy log has no request id, and `docs/reference/model-aliases.md` says not to match concurrent lines by proximity. The first plan ran both panel judges in parallel and required exactly one request line per call, which cannot both hold: parallel calls would be marked "unknown" and dropped from the ranking, so no panel could ever be ranked.

**The alternative.** Keep the parallel panel and mark its calls "served model unknown", out of the ranking (panels would be tested only for agreement, not scored). Or build a request id into the gateway proxy (out of scope here, and an edit to the ccsession proxy).

**My reason for the rule.** It is the only option that keeps every ranked row verifiable with no change to the proxy. It costs time: 11 configurations at about 30 calls each, one at a time, is slow (the estimate in spec section 11 item 9 is about 343 calls for round one). The release gate document (Task 26) says so.

**Answer lines.**
- Yes, serial ranked calls: the plan stays as written.
- No, keep panels parallel and unranked: the panel configurations are measured for agreement only, and Tasks 22 to 25 change.
- No, add a request id to the proxy: a separate issue for the ccsession proxy comes first and this plan waits for it.

## Question 3: Evidence quotes are checked strictly verbatim

**What the rule means.** When Decide's `evidence` step checks that a quotation really appears in its source snapshot, the match must be exact (a plain substring of the cited lines). The engine's existing `verify-citations` command keeps its current looser check, which ignores differences in spacing. The shared quote function (Task 2) gets a `strict` option; Decide uses it, the engine does not.

**Why it was needed.** Spec line 201 says a quotation must appear "verbatim inside the cited lines", but spec line 401 says to lift the engine's `_check` function, and that function normalises whitespace. The reviewers split: two said the difference is cosmetic (same result for any changed word), one said it breaks the spec's own wording. The plan follows line 201 for Decide so a quotation with altered spacing cannot pass as exact evidence.

**The alternative.** Use the engine's looser check as it is and record that "verbatim" in the spec means "same words, any spacing". That needs no new option and no extra test, and it matches how the other review tools already behave.

**My reason for the rule.** Decide's whole purpose is that every quoted claim can be trusted, and the cost of the stricter check is one flag. If the loose reading is what you meant, the plan gets simpler.

**Answer lines.**
- Yes, strict for Decide: the plan stays as written.
- No, use the engine check as it is: Task 2 loses the `strict` option, Task 8 uses the normal check, and the spec line 201 wording is amended to say spacing is ignored.

## Question 4: How to attribute eval calls to Claude models (review finding M-02, open blocker)

**What the issue is.** The stage-one eval runs every role on `claude-sonnet-5-5`, and two configurations use `claude-opus-5-5` and `claude-haiku-5-5`. Those Claude models have no `claude-gw-` picker id (the launcher script skips them), so the gateway proxy writes no "REQUEST" line for them. The only trace is the "served model" line in the proxy log. The repaired plan (Task 22) accepts a Claude-named call as "weakly attributed" when exactly one served line in the call's time window names that model. The third reviewer showed this fails in practice: one proxy serves every session on the machine, the issue 915 pilot log held 21 `served model=claude-sonnet-5-5` lines in 26 seconds before any eval call, and a call that uses a tool sends one request per tool turn. So Sonnet, Opus and Haiku rows would end up INVALID and drop out of the ranking, while the plan's canned test would still pass.

**What the plan does today.** Task 22 marks such a row ATTRIBUTED-WEAK on one matching served line and INVALID otherwise. That rule is the part the reviewer says does not work (`docs/reference/model-aliases.md` line 219 already says baseline rows "cannot be told apart from the session's own traffic").

**The alternatives.**
- A. Attribute Claude-named calls from the call's own transcript (the model name and request times the Claude Code child records), as the issue 915 pilot did for its Sonnet baseline rows, which were marked VALID-WEAK ("attributed, not proved"). These rows are ranked but flagged weak.
- B. Run ranked evals against a quiet gateway: a separate proxy instance or log used only by the eval, so the window holds only eval calls. This needs an eval-only ccsession launch that this plan does not build.
- C. Add a request id to the gateway proxy log so every call can be matched exactly. This is an edit to the ccsession proxy and a separate issue; this plan would wait for it.
- D. Leave Claude-named rows out of the ranking (INVALID by rule) and compare only the non-Claude judges. The baseline then cannot be attributed, which defeats the frozen baseline.

**My reason and recommendation.** A. It needs no new infrastructure, it follows what the pilot already documented, and it keeps the rows in the ranking with a visible weak flag. C is the real fix and should be filed as a follow-up. B and D each give up something the stage-one design needs.

**Answer lines.**
- Yes, A: Task 22 defines the transcript-based weak attribution for Claude-named calls and Task 25 ranks those rows with the weak flag; a follow-up issue for C is suggested.
- B: the plan adds an eval-only proxy launch (a new task) and ranked runs wait for it.
- C: this plan waits for a request-id issue on the ccsession proxy and Claude-named rows stay unranked until then.
- D: Task 22 and Task 25 drop the Claude-named rows from the ranking and the frozen baseline is only used for the other roles' inputs.

## Question 5: Is a synthetic five-card pack acceptable for the eval test set? (review finding M-11, open blocker)

**What the issue is.** Spec section 11 item 7 says the eval test set includes "one real five-card pack". The exemplar and counterexample decision packs from the issue 409 work are not on this machine (the accuracy check, row 12, confirms it), so Task 15 rebuilds the exemplar from the spec's description and builds the five-card pack from it, marked `synthetic: true`. The repaired plan says "the owner confirms this", but no recorded confirmation exists in the plan's list of decisions for the owner, and the spec still asks for a real pack.

**The alternatives.**
- A. Accept the synthetic pack for the plan's automatic tests (they cannot call live agents or the network) and require a real five-card pack, produced by the manual replay on the frozen issue 409 inputs, for the first live eval round at release.
- B. Provide the original exemplar and counterexample files (wherever they still exist on your side; I did not find them on this machine) so Task 15 uses the real packs instead of rebuilding them.
- C. Drop the "real" requirement from the spec's eval test set, so the synthetic pack is the test set permanently.

**My reason and recommendation.** A, or B if the original files still exist on your side. A keeps automatic tests runnable in CI and still gets a real pack at the release gate; B is better if the files can be found, because the plan would then test against the owner's accepted pack and not my reconstruction. C weakens the eval's evidence.

**Answer lines.**
- Yes, A: the plan records your confirmation in its Constraints and Task 26, and the release gate requires a real five-card pack for the live eval round.
- B: you send the original files; Task 15 copies them into the fixtures and the `synthetic` marking is removed for them.
- C: the spec line is amended and the plan names the synthetic pack as the permanent test set.

## What happens after you answer

Each answer is recorded in the plan's Constraints as owner-confirmed or changed. Until then the plan carries them as "Decided in this plan, for the owner to confirm", and `/sc:implement` has not run. Questions 4 and 5 are open blockers (review finding ids M-02 and M-11) of the repaired plan; a third open blocker, P-01 (Task 4 may start when the engine pull requests are only accepted, not merged, while Task 8 needs the merged `citation_check.py`), has a plain fix that needs no owner choice: Task 4 waits for both pull requests to be merged. No repair starts until your answers arrive.
