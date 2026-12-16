```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.68
citations_total: 150
citations_revalidated: 150
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
coverage_pct: null
coverage_pct_union: 0.8571
```

# Reflect report (pre-execution): plan TASK-WF-reviewRev1-20261215-065846 against its spec

Plan: `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (18 tasks, 6 phases; the regenerated plan that replaces TASK-WF-review-20261215-055612). Spec: `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/source.md` (the conformance review of the `--frozen-head` option and the branch-names and staging set-up, plus a Revision 1 section that lists the first plan's defects). Run folder: `.dev/reflect/pre-TASK-WF-reviewRev1-20261215-065846-20261215070253/`.

**Verdict on the plan: FAIL.** The Tier 2 debate confirmed 2 Blocking defects, 4 Medium and 8 Note findings, and rejected 1 finding with evidence. The first plan's four Blocking defects (B1 to B4) and three Medium defects (M5 to M7) are repaired in the tasks that carry them; both reviewers confirmed that. The two remaining Blocking defects are acceptance checks that cannot pass as written: Task 5 lists a case as "pass before and after the fix" whose assertion names text the unfixed script does not print, and Task 12 asks for a check that needs Task 17's output and a pull request body that no task writes. This review is advisory: it changes no plan file.

## Coverage and tier decision

- Parsed requirement ids: 0. The spec labels its findings CR-01 to CR-16 and OI-1, which the fixed id pattern does not match, so `coverage_pct` is `null` and `coverage_degraded` is `parsed-sparse`.
- Inferred rows (Pass 2): 28 (17 graded-finding rows and 11 recommended-change items of the review, `source.md:193-232`). Union coverage by the containment rule: 24 of 28 = 0.8571; `S_dev_density` = 0.1429. The Revision 1 section of the spec (`source.md:278-302`) is not a row source of this tool; it was checked by hand and by both reviewers, and every repair has a task (merged finding M8, Rejected as a tooling note).
- The four rows below the 0.6 containment threshold (INF-002, INF-009, INF-010, INF-028) are containment misses, not gaps. For the three finding rows (INF-002, INF-009, INF-010) a literal check finds every finding id in at least one task body (`findings_without_id_token_task` is empty in `artifacts/coverage-matrix.yaml`, which covers the 17 finding rows only). INF-028 is a change item (the open item OI-1); Task 16 (`plan:303`) and Task 18 (`plan:335`) name OI-1, and its finding row INF-017 has id tokens in Tasks 16 and 18 (the Pass 2 row below shows `[]` because that field is empty for change items).
- Tier decision (`artifacts/tier_decision.yaml`): Tier 2. Rule 4 fired (three domains: code, docs, tests); rule 6 (calibrated C 0.68 below 0.85) and the parsed-sparse pre-filter agree.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 (CR-01) | The staging runbook's proof opens with plain `/sc:pr-submit --monitor 3`. Its only guard ("If `--monitor 3` proposes a fix ... stop the run") keys on a level 1 state: level 1 proposes, but level 3 applies, commits and pushes with no operator step. | source.md:193 | matched task 2 (containment 0.8636) |
| INF-002 (CR-02) | `--resume` loses the flag (nothing records it) and the result block has no frozen field. A lost flag fails open to the default level 3, unlike `--worktree`, which fails closed. | source.md:194 | unmapped by containment (best task 2, ratio 0.4118); id token in tasks [11, 12, 13, 16, 18] |
| INF-003 (CR-03) | The fallback review's level is stated three ways: wave map "(L3)", bullet "L2+", frozen bullet "may still run at the clamped level" (level 1); the reference model runs it at any armed level. The first two disagreed before the unit; the unit added the third. | source.md:195 | matched task 9 (containment 0.6923) |
| INF-004 (CR-04) | The frozen rule is one Wave 0 bullet placed after the plan gate bullet it overrides, which still says "every ordinal"; the Wave 4 bullet still says "fix these? y/n" with no frozen exception; a test pins the late order. | source.md:196 | matched task 9 (containment 0.6842) |
| INF-005 (CR-05) | Parity item `ci-checks` checks only that the reference names are present (`want - got`), a weaker rule than the equality of the `Tests` workflow's names that proof item P2 asks for. Its PASS text "the same names" is false for a typical correct proof (8 names against 6), and an empty reference list passes with nothing compared. | source.md:197 | matched task 5 (containment 0.6786) |
| INF-006 (CR-06) | `gh_read` ignores gh's exit code, so a 200 status line with a cut body gives `(200, None)`. The organization-secret item discards the body and passes on the status; two items decide from the body (`required_checks`, `classic_protection`). | source.md:198 | matched task 4 (containment 0.6818) |
| INF-007 (CR-07) | Design slice 2 (typed branch names out of installed text, test T1, hole 5) has no issue, while issue 1268's summary says "a rename is one edit". | source.md:199 | matched task 14 (containment 0.8235) |
| INF-008 (CR-08) | No test makes the installed hooks stale or missing: the fixture always copies the current source. | source.md:200 | matched task 6 (containment 0.9091) |
| INF-009 (CR-09) | The branch-name regex is copied from the hook with only a comment as the link; the `apply_org_rulesets` loader exists three times (low stakes). | source.md:201 | unmapped by containment (best task 18, ratio 0.4286); id token in tasks [7, 18] |
| INF-010 (CR-10) | Issue 1276 ("Keep ... CI waiting") and release-testing design D19.2 ("waits for CI") describe level 1 without its arming condition. Level 1 never waited after `proposed`, before or after the unit, so "Keep" is met. | source.md:202 | unmapped by containment (best task 16, ratio 0.5714); id token in tasks [8, 9, 16, 18] |
| INF-011 (CR-11) | At `--monitor 0` the create path rebases a behind branch locally, while the Will Not lines say "at any `--monitor` value". The pull request head is not changed, because `gh pr create --head` never pushes. | source.md:203 | matched task 9 (containment 0.7895) |
| INF-012 (CR-12) | The parity item `installed-hooks` reads the hooks of the machine that runs the script; runbook steps R5 and R6 do not name that machine. | source.md:204 | matched task 3 (containment 0.9231) |
| INF-013 (CR-13) | The command's Will Not line lacks "merge the base into the PR head", which the skill's line has. | source.md:205 | matched task 2 (containment 0.875) |
| INF-014 (CR-14) | The installed skill names "item PS-1b of the design", a design not installed anywhere else; about ten exact doc phrases are pinned by one test. | source.md:206 | matched task 9 (containment 0.7059) |
| INF-015 (CR-15) | The identity design still carries its size words ("about 12", "about 160", "about 50", "Nothing here comes near that ceiling"). | source.md:207 | matched task 15 (containment 1.0) |
| INF-016 (CR-16) | The runbook never says to push the proof head before `/sc:pr-submit` opens the pull request with `gh pr create --head`, which does not push; an unpushed head fails closed. | source.md:208 | matched task 2 (containment 0.7778) |
| INF-017 (OI-1) | Issue 1268's five live items are not done: install on the agents' machines, create `staging`, apply its ruleset, parity run to `PARITY_OK items=21`, the proof pull request. | source.md:209 | matched task 16 (containment 0.7895) |
| INF-018 (change-1 (CR-01)) | in `docs/developer-guide/branch-protection.md:129` (and the design copy at identity design `:337`, and the proof command in issue 1268 item 9 when it is next edited), open the proof with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 ...` and remove the "proposes ... stop the run" sentence. Rewrite R3 (`:93`) so a repeat after a vendor fix closes the first proof pull request and opens a | source.md:222 | matched task 2 (containment 0.75) |
| INF-019 (change-2 (CR-06)) | in `gh_read` (`scripts/staging_parity.py:73-76`), treat a non-zero exit or a body that does not parse as a failed read only when the reported status is 2xx or missing; 4xx and 5xx keep their status; keep the `isinstance` test at `:542`; add a `(200, None)` regression case. | source.md:223 | matched task 4 (containment 0.7667) |
| INF-020 (change-3 (CR-05)) | make `ci-checks` compare the `Tests` job names of both heads for equality as sets, reword its PASS line to what is checked, and reject an empty reference (or pick the newest merged pull request whose `Tests` ran: the owner's call). Add cases for an extra `Tests` job and an empty reference. | source.md:224 | matched task 5 (containment 0.7241) |
| INF-021 (change-4 (CR-08)) | add missing-hook, old-stamp and missing-staging-floor cases to T5. | source.md:225 | matched task 6 (containment 0.7778) |
| INF-022 (change-5 (CR-04)) | append one frozen clause to the Wave 4 bullet (`SKILL.md:334`). The larger option, a before-Wave-0 step or a `## Frozen head` section, needs the order pin (`test_static_grep.py:919-922`) and the registry key (`tests/skills/test_worker_contract.py:3329`) changed. | source.md:226 | matched task 9 (containment 0.6552) |
| INF-023 (change-6 (CR-03)) | give Wave 6b one level in both the wave map (`SKILL.md:315`) and its bullet (`:338`), matching the reference model, and state what a level 1 run reports after a decline. | source.md:227 | matched task 9 (containment 0.85) |
| INF-024 (change-7 (CR-02 (the owner's call))) | either keep the documented limit, or record `--frozen-head` by reusing `run_started`, fold it one way in `rebuild_state`, let either source freeze the run, read it before Wave 0, add `frozen_head` to the Output Contract, and then drop "Type it again with `--resume`" from `SKILL.md:242`, `commands/pr-submit.md:58` and `docs/user-guide/commands.md:635`. | source.md:228 | matched task 13 (containment 0.7368) |
| INF-025 (change-8 (CR-07)) | file the slice 2 issue from identity design `:180-184` (hole 5, the merge-gate text, the installed-text names, test T1) before `staging` is created, and link it from `branch-protection.md:71-80`. | source.md:229 | matched task 14 (containment 0.7917) |
| INF-026 (change-9 (CR-09)) | add a three-line test that the Python branch-name pattern equals the hook's `L2_RE_BR`; optionally one shared loader in `tests/identity/conftest.py`. | source.md:230 | matched task 7 (containment 0.7368) |
| INF-027 (change-10 (Notes)) | CR-10 correct design D19.2's CI sentence when that design is next edited, and add the `pr_conflicting` skip to the frozen bullet's CI sentence; CR-11 add "the local checkout may be rebased at level 0; the pull request head is not" to `SKILL.md:376` and `commands/pr-submit.md:127`; CR-12 name the agents' machine in R5 and R6, or pass `--hooks-dir`; CR-13 add "merge the base into the PR head" to | source.md:231 | matched task 9 (containment 0.6341) |
| INF-028 (change-11 (OI-1)) | keep issue 1268 open, do not call staging ready, and run the runbook (with CR-01's fix) after the guards are installed on the agents' machines. | source.md:232 | unmapped by containment (best task 16, ratio 0.5882); id token in tasks [] |

Postscript: the evidence validator dropped no inferred row.


## Merged findings

Grading rule: Blocking only when correcting the plan text changes a named decision, a required behaviour, an acceptance check or a number the plan rests on, or a required deliverable is absent, or following the plan would lose data or act outside scope; a real weakness nothing named rests on is Medium; a defect of form only is a Note. Source of the grades: the adversarial debate (`adversarial/merged-verdict.md`, convergence 0.71 after two rounds, not converged; the judge decided every unresolved point on the real files; base variant reviewer 1). Rows M1 to M8 come from the two reviewer cards; rows P1 to P7 come from the invariant probe of the debate and were verified by the judge.

Id clash: the merged ids M1 to M8 of this table are this review's own. The names B1 to B4 and M5 to M9 that appear inside table cells and in the verdict paragraph above ("M5 to M7") are the spec's Revision 1 defect ids, not rows of this table.

Citation shorthand in the table: "plan" is the plan file named above, "source.md" is the spec named above; every other path is relative to the repository root `/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names`, except `sc-implement-protocol/...`, which is under `/home/coder/.claude/skills/`.

| merged id | source ids (calibrated confidence) | final grade | grade basis (rule; affected task; evidence re-read) | repair |
|---|---|---|---|---|
| M1 | reviewer-1:F1 (0.80); reviewer-2:F1 (0.88) | Blocking | Decision: Task 5's own acceptance check cannot pass as written. plan:116 lists as a preservation case (must pass before and after, plan:26, plan:123) "equal sets (expected `PASS`, and the PASS text says how many job names of the `Tests` workflow were equal on both heads ...)"; the unchanged `ci_checks` prints `f"{len(got)} checks, the same names as the latest merged pull request; every workflow ran"` (`scripts/staging_parity.py:652-655`), so this case fails in the saved before-run under any fixture. Conditional extras: the missing-job preservation case fails before if its test drives only the new jobs answer (the old code reads only check-runs, `scripts/staging_parity.py:576-581, 611, 636`; the fake gives one check-runs answer for every sha, `tests/identity/conftest.py:155-156`); the moved cut-from case (`tests/identity/test_staging_parity.py:216-217`) fails before only if its override is moved before the saved run (plan:118 puts the move after "Save the run", plan:116); if both answers are driven, the empty-proof and unreadable-jobs defect cases pass before (`scripts/staging_parity.py:612-613, 639, 650-651`; probe INV-001). Card errors (Notes): reviewer-1 cites `test_staging_parity.py:589-590` (the file has 217 lines; real place :216-217) and its findings-v2 claim calls the extra-name case a preservation case (plan:116 lists it as a defect case). | In Task 5, move the new-PASS-text assertion to a defect case, state one rule for driving the fake (jobs answer only, or both answers) and relabel every case whose before-run result that rule flips, keep each moved case in its old check-runs form until the before-run is saved, and write and run the P2 pin before the runbook edit. |
| M2 | reviewer-1:F2 (0.60) | Note | Form (wording ambiguity); Task 9. The mechanism is real: `WRITE_VERB_RE` matches `gh pr` (`tests/skills/test_worker_contract.py:3137-3140`) and an unregistered hit fails (`:3194-3201`); `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:376` has no token and no registry entry today. But the fixed words of plan:187 ("use the words `the local checkout may be rebased at level 0; the pull request head is not`"), the Task 8 pin (plan:165) and the spec (source.md:203) name only the command-free clause, so Task 9's acceptance (plan:191) can pass as written; copying the parenthetical "(`gh pr create --head` pushes nothing)" would fail loudly. Rejected parts: "acceptance fails as written", and the Task 10 risk (plan:201-203 carries no such parenthetical). | — |
| M3 | reviewer-1:F3 (0.90) | Note | Form (wrong locator on a true instruction); Task 13. plan:264 names "the Options row for `--resume` and the Activation line for `--frozen-head`"; the retype text is in the `--frozen-head` Options row (`src/superclaude/commands/pr-submit.md:58`), the `--resume` row (`:62`) and the Activation line (`:117`) hold none, and `docs/user-guide/commands.md:635` is a paragraph, not a row; plan:256 and plan:270 still force the right removal. | — |
| M4 | reviewer-1:F4 (0.75) | Medium | Real defect in substance that nothing named rests on; Tasks 16 and 18 (CR-10 design half). `docs/designs/sc-release-testing.md` is tracked (`git ls-files`; commit 711fdeb0c) and holds D19.2 at `:540` ("waits for CI and reports ... No rebase clamp is needed"), the same text as line 540 of `origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md`; the plan never names `docs/designs/` (Task 16, plan:307, checks old text only against the other branch) while Task 18's OWNER-GATED status needs "why code cannot" (plan:335). Not Blocking: the spec defers the edit "when the design is next edited" (source.md:202, :231). | In Task 16 and the CR-10 ledger row of Task 18, name `docs/designs/sc-release-testing.md:540` as a second copy of D19.2 and either patch it with the same new text or state why it is left (for example, that the published copy follows the source design). |
| M5 | reviewer-1:F5 (0.70); reviewer-2:F2 (0.45) | Note | Form (clarity of a row the task edits); Task 5. P2's read (`docs/developer-guide/branch-protection.md:136`) prints every check-run and P3 (`:137`) shares "the same read"; this pre-exists, the spec's CR-05 fix (source.md:197, :224) does not ask for the command to change, plan:126 can pass on the sentence plan:120 writes, and P2 still lists the six `Tests` names to look for. Rejected parts: reviewer-2's Blocking grade (no named decision or check rests on it) and reviewer-1's word "contradicts" (the read is a superset, not a contradiction). | — |
| M6 | reviewer-1:F6 (0.85) | Note | Form (incomplete label); Task 18. "Depends on: Task 17" (plan:331), whose chain (plan:319, :245, :301) never reaches Tasks 1-7 or 14; the declared executor ignores `depends-on` fields and runs tasks in source order (`sc-implement-protocol/SKILL.md:89, 97, 115`), so Task 18 runs last and its acceptance (plan:340) is unaffected. Rejected part: "breaks any scheduler that follows the Depends on lines" (no such scheduler is declared). | — |
| M7 | reviewer-1:F7 (0.80) | Note | Form; Task 13. `test_tn50_core_pure_no_gh_git_tokens` covers state-machine.md, loop-guard.md, auggie-fallback.md, fsm.py, ci.py and more (`tests/pr_submit/test_static_grep.py:37-51, 136-147`), and nothing the plan tells the executor to write carries a `gh` or `git` token; plan:262 asks the state-machine paragraph to say "adds no state or event type" while `test_static_grep.py:958` pins "adds no new state" (today's text at `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:95`); plan:269 catches a miss. | — |
| M8 | reviewer-2:F3 (0.85) | Rejected | Not a defect of the plan. The fact is true (`.dev/reflect/pre-TASK-WF-reviewRev1-20261215-065846-20261215070253/artifacts/coverage-matrix.yaml:1-17`: 28 inferred rows; none for B1-B4, M5-M9 or "Revision"), but the matrix is the review tool's artifact, not part of the plan, and the plan carries every Revision 1 repair: B1 plan:216-220, B2 plan:187, B3 plan:158 and :201, B4 plan:26 and each task's preservation list, M5 plan:234, M6 plan:253-254, M7 plan:114, M8 plan:183, M9 plan:270, constraints wording plan:19, retained decisions plan:19 and :25. Recorded as a tooling note. | — |
| P1 | invariant-probe:INV-002 (probe severity HIGH; no reviewer confidence) | Blocking | Decision: Task 12's own acceptance check cannot pass as written. plan:241 requires, at Task 12, that "Task 17 states in its comparison that no live run of a frozen pull request exists, and `grep` of `./artifacts/` and the pull request body text finds no sentence that calls the reference-model tests a live run"; Task 17 writes its comparison later (plan:317-327) and no task writes a pull request body (plan:23). The declared executor checks each criterion at its task (`sc-implement-protocol/SKILL.md:146-147`), an unobservable criterion is `cannot-verify`, "not a pass" (`sc-implement-protocol/refs/qa.md:121`), and the next task starts only when the task is complete or an operator rules (`SKILL.md:156`). | Move that criterion to Task 17 (for the comparison) and to the executor's final checks or the pull request step (for the body text), or drop "the pull request body text". |
| P2 | invariant-probe:INV-003 (probe severity MEDIUM) | Medium (safety-conditional) | Real defect in substance that nothing named rests on; Task 6. plan:137 says to weaken a check in `installed_hooks` temporarily and leave the script unchanged but names no restore method, while Tasks 4 and 5 leave uncommitted edits in the same `scripts/staging_parity.py` (plan:99, :118; the executor commits only with `--commit-tasks`, `sc-implement-protocol/SKILL.md:18`); a whole-file restore such as `git checkout` would discard them and Task 6's own checks would still pass. Not Blocking: the text does not direct a whole-file restore, and the final full-suite run (plan:27) would expose lost edits. | In Task 6, run the mutation on a copy of the script (as Task 7 does with a changed copy of the hook text, plan:146) or revert only the hunk the mutation added. |
| P3 | invariant-probe:INV-004 (probe severity MEDIUM) | Medium (spec-scoped) | Real defect in substance that nothing named rests on; Task 12. The typed flag also forces the conflict tier to 0 in `parse_args` (`src/superclaude/pr_submit/fsm.py:160-163`), but `RunConfig` holds no conflict tier or draft guard (`fsm.py:975-1020`) and Task 12 changes only `_effective_ordinal` and `_proposal` (plan:234; `fsm.py:1023-1032`), so the model of a resumed run with a recorded freeze clamps only the ordinal; Task 12's defect case still asks for zero "draft calls" (plan:236) though `RunConfig` has no draft seam (`tests/pr_submit/test_autonomy_gates.py:226-228`). Not Blocking: the spec's M5 (source.md:289) scopes the model change to those two functions, and Task 13's skill text carries the full freeze. | In Task 12, drop "draft calls" from the defect case (or name the merge-guard test that covers it), and record the conflict-tier and guard clamps on resume as a stated gap in Task 17's comparison. |
| P4 | invariant-probe:INV-007 (probe severity MEDIUM) | Medium (safety-conditional) | Real defect in substance that nothing named rests on; Constraint 23 and Task 14. plan:23 says the only GitHub writes the tasks make are the Task 14 issue and the Task 15 comment, but the `/sc:issue --create` path Task 14 runs (plan:280) can also POST the Complexity field and dependency links (`src/superclaude/skills/sc-issue-protocol/refs/create.md:115-116`), post a create-review comment when all flags are given at standard depth and Wave 2 disagrees (`:118`), or, on a Duplicate stop or a "comment on #M instead" outcome, create no issue and comment elsewhere (`:109`), which also fails Task 14's "The issue exists" (plan:285). Not Blocking: the extra writes are branch-dependent and attach to the issue being filed or to a linked project issue. | In Constraint 23 and Task 14, name the writes `/sc:issue --create` may add while filing, and say that a Duplicate or "comment instead" outcome stops Task 14 for the owner instead of posting elsewhere. |
| P5 | invariant-probe:INV-005 (probe severity MEDIUM) | Note | Form (placement ambiguity); Task 13. The preservation case of plan:258 is today one assertion (`tests/pr_submit/test_merge_guard_protocol.py:1087`) in the same function whose commands.md pin (`:1081`) Task 13 replaces first (plan:249, :269); kept inside that function it shows failing in `t13-before.log`, but plan:249 says "add checks", so a separate test passes before and after. | — |
| P6 | invariant-probe:INV-006 (probe severity MEDIUM) | Note | Form (wording); Task 12. A preservation test of plan:236 that passes `recorded_frozen_head=False` explicitly raises `TypeError` before the fix (`RunConfig` has no such field, `src/superclaude/pr_submit/fsm.py:975-1020`); relying on the default satisfies "whose recorded input is false", so the case can pass before and after. | — |
| P7 | invariant-probe:INV-017 (probe severity MEDIUM) | Note | Form (missing caution); Task 5. plan:114's option of overriding the runs answer keyed on the head sha also feeds "every workflow ran" (`scripts/staging_parity.py:643-651`); a proof-sha override that lists only the `Tests` run makes the case FAIL for an unrelated reason, so the override must keep all three workflow runs (`tests/identity/conftest.py:157-158`); the failure is loud. | — |

Seven LOW invariant-probe items (INV-008, INV-009, INV-010, INV-013, INV-014, INV-019, INV-020) are recorded in `adversarial/adversarial/invariant-probe.md` and were not graded.

Tooling note (outside the plan grade): the coverage matrix holds no row for the Revision 1 section, so its coverage figure does not measure those requirements. This is a follow-up candidate for the reflect tool.

## Reviewers, calibration and identity

- Panel (engine `panel`, template `@wonsol`, environment `anthropic-only`): 2 reviewers resolved of 3 requested (the third seat has no model left after exclusion; the floor of 2 is met). Reviewer 1: persona analyzer, class sonnet, pin `claude-sonnet-5-5`. Reviewer 2: persona qa, class haiku, pin `claude-haiku-5-5`.
- Blind calibration by independent opus-class calibrators (disjoint from both reviewer classes): reviewer 1 C = 0.80, reviewer 2 C = 0.73. The Tier 1 card was calibrated at C = 0.68 against a self-reported 0.85 (`artifacts/t1-calibration.md`); the Tier 1 calibrator ran on the sonnet class, so `calibrator_diversity` for that card is degraded.
- Findings-block compliance on first parse: 1 of 2 (reviewer 2's block listed 9 refs where the limit is 8; it was re-sent once, then parsed).
- Identity is unverified: each reviewer's own report names the gateway alias of its class, which is not the pinned model id; `identity_source` is `requested-pinned` and `identity_mismatch_suspected` is true. The executor class is unresolved (no flag, no environment value), so the anti-self-confirmation guarantee is weaker than designed. All three aliases are one vendor (`t2_vendor_diversity: single`, warn only).
- Judge: the debate-orchestrator ran on the opus alias; the adversarial return contract names no judge model, so `judge_identity` and `judge_class_collision` are `unknown`.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 150 = 0.00

## Recommendations

### Recommendation R-001: Make Task 5's before-run passable and its fake-driving rule single (M1)

- **File:** `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (Task 5)
- **Change:** Move the new PASS-text assertion to a defect case; state one rule for driving the fake world (the jobs answer only, or both the old check-runs answer and the jobs answer) and relabel every case whose before-run result that rule flips; keep each moved case in its old check-runs form until the before-run is saved; write and run the P2 pin before the runbook edit.
- **Verifier:** Walk Task 5's cases against the unfixed `ci_checks` (`scripts/staging_parity.py:576-581, 611, 636, 650-655`): every case listed as preservation passes, every defect case fails.
- **Linked deviation(s):** none (UC-1 finding M1)
- **Priority:** P0

### Recommendation R-002: Move Task 12's cross-task criterion to the task that can observe it (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (Task 12, Task 17)
- **Change:** Move the criterion that no text calls the reference-model tests a live run to Task 17 (for the comparison) and to the executor's final checks or the pull request step (for the body text), or drop "the pull request body text".
- **Verifier:** No task's acceptance check names an artifact that a later task writes.
- **Linked deviation(s):** none (P1)
- **Priority:** P0

### Recommendation R-003: Name the second copy of decision D19.2 (M4)

- **File:** `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (Tasks 16 and 18)
- **Change:** Name `docs/designs/sc-release-testing.md:540` as a tracked copy of D19.2 and either patch it with the same new text or state why it is left.
- **Verifier:** The CR-10 ledger row no longer calls the design half OWNER-GATED for a file that is tracked.
- **Linked deviation(s):** none (M4)
- **Priority:** P1

### Recommendation R-004: Use a copy for Task 6's mutation proof (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (Task 6)
- **Change:** Run the mutation on a copy of the script (as Task 7 does with a changed copy of the hook text), or revert only the hunk the mutation added.
- **Verifier:** Task 6 names no whole-file restore.
- **Linked deviation(s):** none (P2)
- **Priority:** P1

### Recommendation R-005: Narrow Task 12's defect case and record the clamp gap (P3)

- **File:** `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (Tasks 12 and 17)
- **Change:** Drop "draft calls" from Task 12's defect case, or name the merge-guard test that covers it; record that a resumed run clamps only the ordinal in the model, as a stated gap in Task 17's comparison.
- **Verifier:** Task 12's defect case asserts only what `RunConfig` can carry.
- **Linked deviation(s):** none (P3)
- **Priority:** P1

### Recommendation R-006: Name the extra writes `/sc:issue --create` may make (P4)

- **File:** `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` (Constraints, Task 14)
- **Change:** Name the writes `/sc:issue --create` may add while filing (the Complexity field, dependency links, a create-review comment), and say that a Duplicate or "comment instead" outcome stops Task 14 for the owner instead of posting elsewhere.
- **Verifier:** The Constraints sentence about GitHub writes matches the create flow of `sc-issue-protocol`.
- **Linked deviation(s):** none (P4)
- **Priority:** P1
