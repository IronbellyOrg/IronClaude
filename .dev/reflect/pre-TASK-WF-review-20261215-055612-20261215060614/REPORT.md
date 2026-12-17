```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 119
citations_revalidated: 119
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
coverage_pct: null
coverage_pct_union: 0.7857
```

# Reflect report (pre-execution): plan TASK-WF-review-20261215-055612 against its spec

Plan: `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (18 tasks, 6 phases). Spec: `.dev/tasks/to-do/TASK-WF-review-20261215-055612/source.md` (the conformance review of the `--frozen-head` option and the branch-names and staging set-up, the requirement list of issue 1388). Run folder: `.dev/reflect/pre-TASK-WF-review-20261215-055612-20261215060614/`.

**Verdict on the plan: FAIL.** The Tier 2 debate confirmed 4 Blocking defects, 3 Medium and 2 Note findings, and rejected 2 reviewer findings with evidence. Every one of the 16 graded findings and the open item of the spec has a task by exact id, so no requirement is missing; the four Blocking defects are acceptance checks and task orderings that cannot pass as written. This review is advisory: it changes no plan file.

## Coverage and tier decision

- Parsed requirement ids: 0. The spec labels its findings CR-01 to CR-16 and OI-1, which the fixed id pattern (R-, REQ-, SPEC-, T-) does not match, so `coverage_pct` is `null` and `coverage_degraded` is `parsed-sparse`.
- Inferred rows (Pass 2): 28 (17 graded-finding rows at `source.md:193-209`, 11 recommended-change items at `source.md:222-232`). Union coverage by the containment rule: 22 of 28 = 0.7857; `S_dev_density` = 0.2143.
- The six rows below the 0.6 containment threshold (INF-002, INF-004, INF-009, INF-010, INF-014, INF-028) are containment misses (word overlap with the best task below 0.6), not gaps: a literal check finds every finding id in at least one task body (`findings_without_id_token_task` is empty in `artifacts/coverage-matrix.yaml`).
- Tier decision (`artifacts/tier_decision.yaml`): Tier 2. Rule 4 fired (three domains: code, docs, tests); rule 5 (density above 0.20), rule 6 (calibrated C 0.81 below 0.85) and the parsed-sparse pre-filter agree.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 (CR-01) | The staging runbook's proof opens with plain `/sc:pr-submit --monitor 3`. Its only guard ("If `--monitor 3` proposes a fix ... stop the run") keys on a level 1 state: level 1 proposes, but level 3 applies, commits and pushes with no operator step. | source.md:193 | matched task 2 (containment 0.8636) |
| INF-002 (CR-02) | `--resume` loses the flag (nothing records it) and the result block has no frozen field. A lost flag fails open to the default level 3, unlike `--worktree`, which fails closed. | source.md:194 | unmapped by containment (best task 12, ratio 0.4706); id token in tasks [11, 12, 13, 16, 18] |
| INF-003 (CR-03) | The fallback review's level is stated three ways: wave map "(L3)", bullet "L2+", frozen bullet "may still run at the clamped level" (level 1); the reference model runs it at any armed level. The first two disagreed before the unit; the unit added the third. | source.md:195 | matched task 9 (containment 0.6923) |
| INF-004 (CR-04) | The frozen rule is one Wave 0 bullet placed after the plan gate bullet it overrides, which still says "every ordinal"; the Wave 4 bullet still says "fix these? y/n" with no frozen exception; a test pins the late order. | source.md:196 | unmapped by containment (best task 9, ratio 0.5789); id token in tasks [8, 9, 18] |
| INF-005 (CR-05) | Parity item `ci-checks` checks only that the reference names are present (`want - got`), a weaker rule than the equality of the `Tests` workflow's names that proof item P2 asks for. Its PASS text "the same names" is false for a typical correct proof (8 names against 6), and an empty reference list passes with nothing compared. | source.md:197 | matched task 5 (containment 0.6786) |
| INF-006 (CR-06) | `gh_read` ignores gh's exit code, so a 200 status line with a cut body gives `(200, None)`. The organization-secret item discards the body and passes on the status; two items decide from the body (`required_checks`, `classic_protection`). | source.md:198 | matched task 4 (containment 0.6818) |
| INF-007 (CR-07) | Design slice 2 (typed branch names out of installed text, test T1, hole 5) has no issue, while issue 1268's summary says "a rename is one edit". | source.md:199 | matched task 14 (containment 0.8235) |
| INF-008 (CR-08) | No test makes the installed hooks stale or missing: the fixture always copies the current source. | source.md:200 | matched task 6 (containment 0.9091) |
| INF-009 (CR-09) | The branch-name regex is copied from the hook with only a comment as the link; the `apply_org_rulesets` loader exists three times (low stakes). | source.md:201 | unmapped by containment (best task 18, ratio 0.4286); id token in tasks [7, 18] |
| INF-010 (CR-10) | Issue 1276 ("Keep ... CI waiting") and release-testing design D19.2 ("waits for CI") describe level 1 without its arming condition. Level 1 never waited after `proposed`, before or after the unit, so "Keep" is met. | source.md:202 | unmapped by containment (best task 16, ratio 0.5714); id token in tasks [8, 9, 16, 18] |
| INF-011 (CR-11) | At `--monitor 0` the create path rebases a behind branch locally, while the Will Not lines say "at any `--monitor` value". The pull request head is not changed, because `gh pr create --head` never pushes. | source.md:203 | matched task 9 (containment 0.7895) |
| INF-012 (CR-12) | The parity item `installed-hooks` reads the hooks of the machine that runs the script; runbook steps R5 and R6 do not name that machine. | source.md:204 | matched task 3 (containment 0.9231) |
| INF-013 (CR-13) | The command's Will Not line lacks "merge the base into the PR head", which the skill's line has. | source.md:205 | matched task 2 (containment 0.875) |
| INF-014 (CR-14) | The installed skill names "item PS-1b of the design", a design not installed anywhere else; about ten exact doc phrases are pinned by one test. | source.md:206 | unmapped by containment (best task 9, ratio 0.5882); id token in tasks [8, 9, 18] |
| INF-015 (CR-15) | The identity design still carries its size words ("about 12", "about 160", "about 50", "Nothing here comes near that ceiling"). | source.md:207 | matched task 15 (containment 1.0) |
| INF-016 (CR-16) | The runbook never says to push the proof head before `/sc:pr-submit` opens the pull request with `gh pr create --head`, which does not push; an unpushed head fails closed. | source.md:208 | matched task 2 (containment 0.7778) |
| INF-017 (OI-1) | Issue 1268's five live items are not done: install on the agents' machines, create `staging`, apply its ruleset, parity run to `PARITY_OK items=21`, the proof pull request. | source.md:209 | matched task 16 (containment 0.8421) |
| INF-018 (change-1 (CR-01)) | in `docs/developer-guide/branch-protection.md:129` (and the design copy at identity design `:337`, and the proof command in issue 1268 item 9 when it is next edited), open the proof with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 ...` and remove the "proposes ... stop the run" sentence. Rewrite R3 (`:93`) so a repeat after a vendor fix closes the first proof pull request and opens a | source.md:222 | matched task 2 (containment 0.75) |
| INF-019 (change-2 (CR-06)) | in `gh_read` (`scripts/staging_parity.py:73-76`), treat a non-zero exit or a body that does not parse as a failed read only when the reported status is 2xx or missing; 4xx and 5xx keep their status; keep the `isinstance` test at `:542`; add a `(200, None)` regression case. | source.md:223 | matched task 4 (containment 0.8) |
| INF-020 (change-3 (CR-05)) | make `ci-checks` compare the `Tests` job names of both heads for equality as sets, reword its PASS line to what is checked, and reject an empty reference (or pick the newest merged pull request whose `Tests` ran: the owner's call). Add cases for an extra `Tests` job and an empty reference. | source.md:224 | matched task 5 (containment 0.7241) |
| INF-021 (change-4 (CR-08)) | add missing-hook, old-stamp and missing-staging-floor cases to T5. | source.md:225 | matched task 6 (containment 0.7778) |
| INF-022 (change-5 (CR-04)) | append one frozen clause to the Wave 4 bullet (`SKILL.md:334`). The larger option, a before-Wave-0 step or a `## Frozen head` section, needs the order pin (`test_static_grep.py:919-922`) and the registry key (`tests/skills/test_worker_contract.py:3329`) changed. | source.md:226 | matched task 9 (containment 0.6552) |
| INF-023 (change-6 (CR-03)) | give Wave 6b one level in both the wave map (`SKILL.md:315`) and its bullet (`:338`), matching the reference model, and state what a level 1 run reports after a decline. | source.md:227 | matched task 9 (containment 0.85) |
| INF-024 (change-7 (CR-02 (the owner's call))) | either keep the documented limit, or record `--frozen-head` by reusing `run_started`, fold it one way in `rebuild_state`, let either source freeze the run, read it before Wave 0, add `frozen_head` to the Output Contract, and then drop "Type it again with `--resume`" from `SKILL.md:242`, `commands/pr-submit.md:58` and `docs/user-guide/commands.md:635`. | source.md:228 | matched task 13 (containment 0.7368) |
| INF-025 (change-8 (CR-07)) | file the slice 2 issue from identity design `:180-184` (hole 5, the merge-gate text, the installed-text names, test T1) before `staging` is created, and link it from `branch-protection.md:71-80`. | source.md:229 | matched task 14 (containment 0.75) |
| INF-026 (change-9 (CR-09)) | add a three-line test that the Python branch-name pattern equals the hook's `L2_RE_BR`; optionally one shared loader in `tests/identity/conftest.py`. | source.md:230 | matched task 7 (containment 0.7368) |
| INF-027 (change-10 (Notes)) | CR-10 correct design D19.2's CI sentence when that design is next edited, and add the `pr_conflicting` skip to the frozen bullet's CI sentence; CR-11 add "the local checkout may be rebased at level 0; the pull request head is not" to `SKILL.md:376` and `commands/pr-submit.md:127`; CR-12 name the agents' machine in R5 and R6, or pass `--hooks-dir`; CR-13 add "merge the base into the PR head" to | source.md:231 | matched task 9 (containment 0.6341) |
| INF-028 (change-11 (OI-1)) | keep issue 1268 open, do not call staging ready, and run the runbook (with CR-01's fix) after the guards are installed on the agents' machines. | source.md:232 | unmapped by containment (best task 16, ratio 0.5882); id token in tasks [] |

Postscript: the evidence validator dropped no inferred row.


## Merged findings

Grading rule: Blocking only when correcting the plan text changes a named decision, a required behaviour, an acceptance check or a number the plan rests on, or a required deliverable is absent, or following the plan would lose data or act outside scope; a real weakness nothing named rests on is Medium; a defect of form only is a Note. Source of the grades: the adversarial debate (`adversarial/merged-verdict.md`, convergence 1.0 after two rounds, base variant reviewer 1).

Citation shorthand in the table and the lists below: `plan:N` is line N of the plan file named above, `source.md:N` is line N of the spec named above, `brief:N` is line N of the brief of this work (`/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/10-fix-all-findings-common.md`); every other path is relative to the repository root `/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names`.

| Merged ID | Source ids (card severity, blocking, calibration) | Final grade | Grade basis and affected task | Claim | Evidence re-read (file:line) | Repair the plan needs |
|---|---|---|---|---|---|---|
| M1 | reviewer-1:F1 (MAJOR, blocking, 0.88) | Blocking | an acceptance check (plan:211) fails as written and a required behaviour pinned for legacy logs (NFR-12, `tests/pr_submit/test_run_log.py:442-443`) changes; Task 11 | Task 11 adds a `frozen_head` key to `rebuild_state` but never says to update the exact key-set pin for legacy logs, so its check that all of `tests/pr_submit/test_run_log.py` passes fails as written. | plan:205, plan:207, plan:211; `tests/pr_submit/test_run_log.py:350-356`, `:438-439`, `:442-443`; `src/superclaude/pr_submit/run_log.py:214-217`, `:219-240` | add to Task 11's edit list (plan:205-207): in `tests/pr_submit/test_run_log.py` add `"frozen_head": False` to `_NEW_KEY_DEFAULTS` (lines 350-356) and reword the docstring of `test_fold_old_log_without_kind_rebuilds_identically` (lines 438-439) so it says a legacy log also rebuilds `frozen_head` as `False`; in the method docstring's legacy-log sentence (`run_log.py:214-217`) name `frozen_head` `False` among the defaults. Add to plan:211 that this is the only edit to an existing test of that file. |
| M2 | reviewer-1:F2 (MAJOR, blocking, 0.87) | Blocking | an acceptance check (plan:183) cannot pass, and Task 9's own file list (plan:172) forbids the pin update that would let it pass; Task 9 | Task 9 also writes the level 0 rebase sentence into the Error Handling row that starts `\| Behind base branch`, which pin E12 holds whole and which Task 9 may not update, so its check that the whole `tests/pr_submit` folder passes fails. | plan:172, plan:179, plan:183; source.md:203, source.md:231; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:376`, `:387`; `tests/pr_submit/test_conflict_sync_protocol.py:444-445`, `:509-513` | in plan:179 delete the words that add the sentence to the Error Handling row that starts `\| Behind base branch`, so the sentence goes only into the Will Not line (`SKILL.md:376`), the line the spec names (source.md:231). Only if the row must change: add `tests/pr_submit/test_conflict_sync_protocol.py` to Task 9's file list (plan:172) and update fragment E12 (lines 444-445) to the new row text. |
| M3 | reviewer-2:F1 (MAJOR, blocking, 0.90) | Blocking | an acceptance check (plan:183) cannot hold at the end of Task 9 under the stated task order; Tasks 9 and 10 | Task 9 requires the whole `tests/pr_submit` folder to pass, but Task 8's pins on the command's Will Not line stay failing until Task 10 writes that text, and Task 10 depends on Task 9. | plan:157, plan:172, plan:183, plan:189, plan:193, plan:196 | (either one): (a) in plan:183 require every test of `tests/pr_submit` that existed before Task 8, `tests/skills/test_worker_contract.py` and every Task 8 pin for the skill and `refs/auggie-fallback.md` to pass, say that Task 8's pins on the command's Will Not line stay failing until Task 10, and add "the whole `tests/pr_submit` folder passes" to Task 10's check (plan:196); or (b) run Task 10 before Task 9: Task 10 depends on Task 8 (replace plan:189) and Task 9 depends on Task 10. |
| M4 | reviewer-2:F2 (MAJOR, blocking, 0.85) | Blocking | acceptance checks plan:95 (Task 4), plan:210 (Task 11) and plan:224 (Task 12) cannot be met for their preservation cases; Tasks 4, 11 and 12 | The plan requires every new test to fail before its change (plan:26) and repeats that in the checks of Tasks 4, 11 and 12, but some of those tests cover behaviour that already works and pass today, so those checks are false as written. | plan:26, plan:90, plan:95, plan:205, plan:207, plan:210, plan:221, plan:224, plan:128, plan:137-141; `scripts/staging_parity.py:65-89`; `src/superclaude/pr_submit/run_log.py:128-135`, `:161-166`, `:219-240`; `src/superclaude/pr_submit/fsm.py:1023-1027` | rewrite plan:26 so it covers tasks that change behaviour and splits their new tests into defect cases (fail before the change, pass after) and preservation cases (pass before and after; the saved before-run shows them passing); name the preservation cases in each check: Task 4 (plan:95) the 404 with a JSON body, the 500 with an unparsable body, the empty output with exit code 1 and the healthy 200; Task 11 (plan:210) "every key that existed before is rebuilt exactly as before" and the `append` and `read_events` round trip; Task 12 (plan:224) the resumed run whose log records no freeze and the typed flag on a log that records nothing. Tasks 6 and 7 keep their own proof (plan:128, plan:140). |
| M5 | reviewer-1:F3 (MAJOR, non-blocking, 0.80) | Medium | a real gap that the executor would have to fill by invention, but no named check or decision rests on which seam is chosen; Task 12 | Task 12 does not say how the recorded freeze reaches the reference model, which reads no run log, and the example it points to drives `conflict_resume_plan`, not `run_skill`. | plan:219, plan:221; `src/superclaude/pr_submit/fsm.py:28-30`, `:175`, `:976`, `:983`, `:1023-1032`; `tests/pr_submit/test_crash_recovery.py:575-585` | in plan:219 say that the recorded value enters through one `RunConfig` input that the caller fills from `rebuild_state()["frozen_head"]`, and that the run is frozen when that input or `RunConfig.frozen_head` is true; `run_skill` reads no log (`fsm.py:976`, "keeps the core pure/testable"); replace "for example the `_resume` helper in `tests/pr_submit/test_crash_recovery.py`" with "build `RunConfig` directly in the new tests". |
| M6 | reviewer-2:F4 (MAJOR, blocking, 0.75) | Medium | the deliverable is in the edit list (plan:237) and no existing check or decision changes; adding the pins strengthens Task 13's checks; Task 13 | Task 13's pins check the Required Input row, the removed wording and the Output Contract row but not the two instructions it writes (append `run_started` with `frozen_head: true`; read the recorded freeze before Wave 0), so its checks can pass with those instructions missing. | plan:234, plan:237; source.md:49, source.md:194, source.md:228 | add to Task 13's pin list (plan:234) two pins on the Wave 0 frozen head bullet of `SKILL.md`: it says that when the run log is opened the run appends `run_started` with `frozen_head: true` as its first event, and that on `--resume` it reads `rebuild_state()["frozen_head"]` before Wave 0 and treats the run as frozen when that value or the typed flag says so; both pins fail before the edit and pass after. |
| M7 | reviewer-1:F4 (MINOR, non-blocking, 0.70) | Medium | a real gap in the fixture design the plan itself specifies, solvable with the existing override mechanism, and no named check or decision rests on it; Task 5 | Task 5's fake world returns the same workflow runs for every head sha, so the jobs answer keyed by run id that the plan specifies cannot differ between the proof head and the reference head unless the plan also says the ids depend on the sha. | plan:107, plan:109; `tests/identity/conftest.py:54-59`, `:157-158`, `:161-164` | in plan:107 say that the healthy `actions/runs?head_sha=<sha>` answer gives run ids that depend on the sha (or that each case overrides the runs answer keyed on the head sha), so the `actions/runs/<id>/jobs` answer can differ between the two heads. |
| M8 | reviewer-1:F5 (MINOR, non-blocking, 0.85) | Note | form only; the branch cannot run and changes nothing; Task 9 (and Task 18's matching item) | Task 9's branch for the case that `--no-remediation-offer` is not declared can never run, because the flag is declared and plan:178 says so. | plan:175, plan:178, plan:314; `src/superclaude/commands/auggie-review.md:8`, `:53-54` | none required (optional: drop the conditional at plan:175 and the item "whether `--no-remediation-offer` was available" at plan:314) |
| M9 | reviewer-1:F6 (MINOR, non-blocking, 0.75), count half only | Note | form only; the edit list names the files; Task 13 | Task 13's check says "the five edited files" while its edit list names six files. | plan:237-240, plan:246 | none required (optional: "five" becomes "six" at plan:246) |
| M10 | reviewer-2:F3 (MAJOR, blocking, 0.80) | Rejected | shown wrong by the brief and the plan text; no task affected | The plan takes the CR-02 recording decision that the spec reserves for the owner first. | brief:11; plan:25, plan:285, plan:314; source.md:131, source.md:194, source.md:228 | none (rejected) |
| M11 | reviewer-2:F5 (MAJOR, non-blocking, 0.45) | Rejected | aimed at a review-run artifact, not the plan; no task affected | The coverage matrix omits the spec's requirements to keep real repository guidance, operational limits and read bounds. | `.dev/reflect/pre-TASK-WF-review-20261215-055612-20261215060614/artifacts/coverage-matrix.yaml:1-19`; brief:10; plan:19, plan:109, plan:300; source.md:158, source.md:177-185; `scripts/staging_parity.py:615`, `:643` | none (rejected) |

## Rejected Findings


- **reviewer-2:F3 (M10), rejected.** Brief rule 4 (brief:11) tells the builder never to stop to ask, to take the review's recommendation or the safer option when an owner choice is needed, and to record it with what flipping it would change. The plan does exactly that (plan:25), hands the issue 1276 reversal note to the owner (plan:285) and records the choice (plan:314). The spec's CR-02 row offers two options (source.md:194, :228); recording is the safer one, because a lost flag fails open to level 3 (source.md:131). Variant 2's own advocate withdrew it (Round 1 and Round 2).
- **reviewer-2:F5 (M11), rejected.** The coverage matrix is an artifact of the review run, not plan text. No task edits the developer guide (Task 17 only reads it, plan:300), and Task 5 keeps the closed-pull-request read and the runs read (plan:109; `scripts/staging_parity.py:615`, `:643`), so nothing the spec says stays (source.md:158, :185) is removed. Variant 2's own advocate withdrew it in Round 2.
- **Rejected parts of findings that are otherwise kept:**
  - reviewer-1:F6, the claim that the plan:226 criterion has no check that could fail: a read of the plan's outputs can fail it; withdrawn by Variant 1's advocate (Round 2).
  - reviewer-1:F2, the claim that the row edit is out of spec: the spec cites the row as evidence (source.md:203); M2 rests on the pin alone.
  - reviewer-1:F1, the claim that the method docstring at `run_log.py:214-217` states "no other key": those words are in the test docstring (`tests/pr_submit/test_run_log.py:438-439`); found by the orchestrator's scoring pass (base-selection.md, Correctness 1).
  - reviewer-2:F2, the claim that Tasks 6 and 7 cannot pass: plan:26 speaks of the run "taken before the fix" and Tasks 6 and 7 have no fix and state their own proof (plan:128, plan:137-141); at most a wording point, folded into M4's repair.
  - reviewer-2:F4, the "Missing" category: the recording step and the resume rule are in Task 13's edit list (plan:237); only their pins are missing (M6).

Clarification from the evidence validator: in the rejection of M11, "the developer guide" means the checklist file `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, which Task 17 only reads. Tasks 1 to 5 and 14 do edit `docs/developer-guide/branch-protection.md`, a different file. The citation `source.md:49` in M6 is the weakest of the validated citations (it shows the accepted-risk row, not the missing pins); M6 rests on `plan:234`, `plan:237`, `source.md:194` and `source.md:228`.

## Reviewers, calibration and identity

- Panel (engine `panel`, template `@wonsol`, environment `anthropic-only`): 2 reviewers resolved of 3 requested (the third seat has no model left after exclusion; the floor of 2 is met). Reviewer 1: persona analyzer, class sonnet, pin `claude-sonnet-5-5`. Reviewer 2: persona qa, class haiku, pin `claude-haiku-5-5`.
- Blind calibration by independent opus-class calibrators (disjoint from both reviewer classes, so `calibrator_diversity` is `full` for the reviewer cards): reviewer 1 C = 0.87, reviewer 2 C = 0.75. The Tier 1 card was calibrated at C = 0.81 against a self-reported 0.86 (`artifacts/t1-calibration.md`).
- Findings-block compliance on first parse: 1 of 2 (reviewer 1's block failed the 300-character claim limit and was re-sent once, then parsed).
- Identity is unverified: reviewer 2's own report names a different model than its pin ("OpenAI ChatGPT"), reviewer 1's names the gateway alias of its class; `identity_source` is `requested-pinned` and `identity_mismatch_suspected` is true. The executor class is unresolved (no flag, no environment value), so the anti-self-confirmation guarantee is weaker than designed; the reviewers' classes are not the plan author's class only by assumption. All three aliases are one vendor (`t2_vendor_diversity: single`, warn only).
- Judge: the debate-orchestrator ran on the opus alias; the adversarial return contract names no judge model, so `judge_identity` is `unknown` and `judge_class_collision` is `unknown`.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 119 = 0.00

## Recommendations

### Recommendation R-001: Update the exact key-set pin when Task 11 adds the `frozen_head` key (M1)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Task 11)
- **Change:** Add to Task 11's edit list an edit to `tests/pr_submit/test_run_log.py` that adds `"frozen_head": False` to `_NEW_KEY_DEFAULTS` (lines 350-356) and rewords the docstring of `test_fold_old_log_without_kind_rebuilds_identically` (lines 438-439); name `frozen_head` among the defaults in the `rebuild_state` docstring (`src/superclaude/pr_submit/run_log.py:214-217`); say in the acceptance bullet that this is the only edit to an existing test of that file.
- **Verifier:** Re-Read the plan at Task 11 and the cited test lines; the mechanical gate checks of `refs/quality-gates.md` still pass on the edited plan.
- **Linked deviation(s):** none (UC-1 finding M1)
- **Priority:** P0

### Recommendation R-002: Keep Task 9 off the pinned Error Handling row (M2)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Task 9)
- **Change:** Delete the words that add the level 0 rebase sentence to the Error Handling row that starts `| Behind base branch`; the sentence goes only into the Will Not line (`SKILL.md:376`), the line the spec names (`source.md:231`).
- **Verifier:** Re-Read the plan at Task 9; `tests/pr_submit/test_conflict_sync_protocol.py:444-445` (fragment E12) stays true for the row.
- **Linked deviation(s):** none (M2)
- **Priority:** P0

### Recommendation R-003: Make Task 9's whole-folder check consistent with the order of Tasks 8 to 10 (M3)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Tasks 9 and 10)
- **Change:** Either narrow Task 9's check to the tests that existed before Task 8 plus Task 8's skill and fallback-ref pins, state that the command pins stay failing until Task 10, and move "the whole `tests/pr_submit` folder passes" into Task 10; or make Task 10 depend on Task 8 and Task 9 depend on Task 10.
- **Verifier:** Walk the dependency lines top to bottom: no task's check needs text that a later task writes.
- **Linked deviation(s):** none (M3)
- **Priority:** P0

### Recommendation R-004: Scope the fail-first rule to defect tests (M4)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Constraints, Tasks 4, 11 and 12)
- **Change:** Rewrite the fail-first sentence in Constraints so it splits new tests into defect cases (fail before, pass after) and preservation cases (pass before and after, with the before-run saved); name the preservation cases in the checks of Task 4, Task 11 and Task 12 as listed in the merged table.
- **Verifier:** Re-Read the three task checks; none requires a test that already passes to have failed.
- **Linked deviation(s):** none (M4)
- **Priority:** P0

### Recommendation R-005: Name the seam by which the recorded freeze reaches the reference model (M5)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Task 12)
- **Change:** Say that the recorded value enters through one `RunConfig` input the caller fills from `rebuild_state()["frozen_head"]`, that the run is frozen when that input or `RunConfig.frozen_head` is true, that `run_skill` reads no log (`src/superclaude/pr_submit/fsm.py:976`), and that the new tests build `RunConfig` directly instead of using the `_resume` helper.
- **Verifier:** Re-Read Task 12 against `fsm.py:28-30, 175, 976, 983, 1023-1032`.
- **Linked deviation(s):** none (M5)
- **Priority:** P1

### Recommendation R-006: Add two pins for the recording and resume instructions to Task 13 (M6)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Task 13)
- **Change:** Add to the pin list two pins on the Wave 0 frozen head bullet: when the run log is opened the run appends `run_started` with `frozen_head: true` as its first event; on `--resume` it reads `rebuild_state()["frozen_head"]` before Wave 0 and treats the run as frozen when that value or the typed flag says so. Both fail before the edit and pass after.
- **Verifier:** The new pins appear in the task's pin list and in its fail-first log.
- **Linked deviation(s):** none (M6)
- **Priority:** P1

### Recommendation R-007: Make the Task 5 fake world answer per head (M7)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Task 5)
- **Change:** Say that the healthy `actions/runs?head_sha=<sha>` answer gives run ids that depend on the sha (or that each case overrides the runs answer keyed on the head sha), so the `actions/runs/<id>/jobs` answer can differ between the proof head and the reference head (`tests/identity/conftest.py:54-59, 157-158, 161-164`).
- **Verifier:** Re-Read Task 5; the extra-job and missing-job cases are constructible with the stated mechanism.
- **Linked deviation(s):** none (M7)
- **Priority:** P1

### Recommendation R-008: Optional wording fixes (M8, M9)

- **File:** `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (Tasks 9, 13, 18)
- **Change:** Optionally drop the dead conditional about `--no-remediation-offer` in Task 9 and the matching item in Task 18, and change "five edited files" to "six" in Task 13.
- **Verifier:** Re-Read the three places.
- **Linked deviation(s):** none (M8, M9)
- **Priority:** P2
