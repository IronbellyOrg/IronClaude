```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 67
citations_revalidated: 67
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report: plan for issue 1549 (pre-execution review)

## In plain words

Background: The plan `TASK-WF-issue1549ScPrSub-20261219-211455` (9 tasks) turns issue 1549 (stop `/sc:pr-submit` from leaving a pull request as a draft forever) into code, tests, skill text and docs. Two reviewers of different model classes read it, debated, and an independent checker re-read every citation.
What each answer does: Run `/sc:implement` on the plan as it is: it would build a change that still leaves a draft in two cases (the later review window can re-draft the pull request, and a round-cap run with an unfixed finding on the pull request's own lines still holds). Have the plan repaired first (the workflow's repair step does this for the blocking findings): the plan is edited on a copy and then built.
Risks: Three blocking findings (F1, F2, F6) mean the plan, built as written, would not meet acceptance criteria 1 and 3 of the issue. The reviewers could not run any code; all findings come from reading the plan and the current code.

Tier 2 ran (reviewers: opus analyzer, haiku qa; calibrators on sonnet; adversarial merge with an opus and a haiku advocate). Merged verdict: **needs-revision**, blocking 3, medium 5, note 1. Convergence on diff points was 13 of 13, but the invariant gate blocked it (two HIGH items, INV-001 and INV-002, which became finding F6 and part of F1), so the adversarial status is partial.

## Blocking findings

### Finding F1 (Blocking, Missing)

- **Claim:** Task 6 edits only the places it lists, so the Post-ready window (the wait after the pull request is marked ready) stays as is. It waits for every stream in scope, and Augment is in scope because its "does marking ready start a review" cell is unknown, counted as yes. If an in-scope reviewer (not marked absent, for example after a re-trigger) that the final decision named as missing stays silent, the window ends pending and re-drafts the pull request (terminal_timeout). At the round cap, a new verified Medium-or-higher finding, even one outside the changed lines, gives findings_capped and a re-draft. The window also sends clean (terminal_clean), which contradicts Task 6's kept terminal_max_rounds. Codex is unaffected.
- **Consequence:** Task 6 must also change the Post-ready window steps and exit rows. A stream the final decision already named as missing should not be waited for, and a window that ends clean should keep terminal_max_rounds or terminal_augment_no_response instead of sending clean. A re-draft at the cap is final: a second release needs a non-sync push, so the next decision holds redraft_without_progress. Without this, Task 3's first test passes while a real run still ends as a draft. This finding also covers the second reviewer's window re-draft finding.
- **Evidence:** 13 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Task 6 of the plan names the Post-ready window steps and exit rows; grep refs/merge-guard.md after the edit for the rule that a stream named missing is not waited for and for the kept status.

### Finding F2 (Blocking, Decision)

- **Claim:** Task 6 says a finding is outside the changed lines when "Wave 3 found its cited line outside the diff hunks, in_diff false". Nothing in the threaded-finding flow sets in_diff to false (only the Wave 6b auggie fallback output carries it). Roots built from GitHub threads have no in_diff key, finding_from_comment defaults it to True, and finding-verify.md only says to confirm the line is inside the hunks, with no recorded result. The auggie-review rule it reuses drops or downgrades such a finding instead of marking it. Also, "outside the diff hunks" is not "lines the pull request did not change", because hunks include unchanged context lines. So item 3's release has no trigger and the draft stays held.
- **Consequence:** Task 6 must say how the session decides, at the final disposition step, that a finding is outside the changed lines, for example by comparing the thread's path, line and the code its body points at with the added or changed lines of the diff. The in_diff reference should go. It should also say how a finding the router lowered because it is out of lines is counted: one tier down, or straight to Low for architecture, layering and coupling findings (severity_router.py:178-187), and a Low finding is report-only. finding-verify.md line 31 only says to confirm the line is within the diff hunks and lines 47-52 set no hunk condition, so that step records no outside-lines result and does not exclude such a finding. Otherwise item 3 and source.md:35 are not delivered.
- **Evidence:** 13 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Task 6 states the changed-lines test by comparing path and line with the diff; grep the edited Step 1 for 'diff' and confirm no 'in_diff' remains.

### Finding F6 (Blocking, Decision)

- **Claim:** The plan keeps the rule that a verified Medium-or-higher own-line finding left unfixed stays open and counts in threads_blocking (merge-guard.md:191 and 201, plan line 83, merge_guard.py:663-664). A round cap reached because a push was blocked (fsm.py:262-263) can leave such a thread. So the issue's first acceptance line, every finding replied to leaves the pull request ready (source.md:33), is not met for the common cap. The plan also never says what makes an unfixed own-line finding answered: the three reply kinds at merge-guard.md:188-190 fit none.
- **Consequence:** Task 6 must define the reply for such a finding and say whether it releases, or the plan must state that a cap releases only when the remaining findings are Low, unverified or out of lines. Task 3's first test must then match.
- **Evidence:** 7 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Task 6 defines the reply for an unfixed own-line finding (or limits the cap release); check Task 3's first test uses evidence that matches that rule.

## Medium findings

### Finding F3 (Medium)

- **Claim:** Task 3's acceptance says each of the four new tests fails if the behaviour it names is undone. The third test (threads_blocking=0, threads_unanswered=0) uses the same evidence as clean_evidence and the existing row_16_release case. It releases on today's code and under any undoing of the prose rule, so it can never fail. The plan's own failure targets (line 55) name tests 1, 2 and 4 only.
- **Consequence:** Correct Task 3's acceptance so it claims a failure on undo only for tests 1, 2 and 4, and says test 3 only checks that evidence after a reply and resolve releases, because the out-of-lines rule lives in Task 6's prose, which no test may check word for word. A test that observes the reply and issue link is not possible, because the decision sees counts only. So item 3 has no automatic regression test and rests on Task 6's text and the /sc:implement compliance check.
- **Evidence:** 6 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Reword the Task 3 acceptance line (plan line 55); check that it names failure targets for tests 1, 2 and 4 only.

### Finding F4 (Medium)

- **Claim:** The issue requires the pull request to name what was reused. Task 9 prepares only the added and removed line counts for the pull request body (in artifacts/size.md), and no task records the reuse list. The second reviewer graded this Blocking, but both debate advocates lowered it to Medium: the pull request body is written in the later /sc:pr-submit step, and the fix is one line in Task 9.
- **Consequence:** Task 9 should also record the reused pieces in artifacts/size.md for the pull request body: final_release_decision and FinalEvidence, the --timeout deadline and --poll-interval, scripts/set-draft-state.sh, the marker loop of codex_security_review, and /sc:issue --create.
- **Evidence:** 3 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Add the reuse list to Task 9's size.md bullet; check the bullet names the five reused pieces.

### Finding F5 (Medium)

- **Claim:** Task 9 rewrites docs/user-guide/flags.md line 235 to say the pull request is left a draft only when the run never reaches a clean CI, or when a finding on its own lines is neither fixed nor answered. That "only" is false under the plan's own Task 1, which keeps the holds for unconfirmed pushes, redraft_without_progress, threads_unanswered, head_mismatch, auto_merge_armed and unknown facts. The post-ready window can also still turn the pull request back into a draft. Task 9's own acceptance requires the doc to say the same as merge-guard.md.
- **Consequence:** Rewrite the flags.md sentence so it does not claim those two are the only draft outcomes: say the round cap, a missing review and an out-of-lines finding no longer hold the draft, and the other holds stay.
- **Evidence:** 4 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Reword the Task 9 flags.md sentence; check it does not say 'only'.

### Finding F7 (Medium)

- **Claim:** Task 6 calls the security wait "the review deadline of the attended poll loop", but it counts --timeout from the evidence step, as SKILL.md:237 ("Wall-clock since entering wait") and merge-guard.md:54 (the post-ready window) do. The label is wrong, and a repeated fresh poll could be read as the new wait loop that source.md:29 forbids. Also, threads_unanswered comes from the same poll, so an incomplete poll at the deadline gives threads_unanswered_unknown, and a thread Codex posts during the wait has no reply, with no loop back to step 1.
- **Consequence:** Reword to "a fresh --timeout from the evidence step, as the post-ready window does", retry an incomplete poll until the deadline, and repeat step 1 for threads that arrive.
- **Evidence:** 7 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Reword the Task 6 wait sentence and add the retry and loop-back; check the edited security_review row names a fresh --timeout and the repeat of step 1.

### Finding F8 (Medium)

- **Claim:** A stream marked reviewer_absent counts 0 in reviews_unanswered (merge-guard.md:199), so after terminal_augment_no_response the notes can be empty and Task 6 prints and posts nothing, though the issue requires naming the missing review. The notes also live only in memory (merge_guard.py:124-130), so a crash after the ready call loses them, resume enters the window with finalized_resume and makes no ready call (a re-run of the decision would answer NOOP finalized), and the comment is never posted. The comment is not idempotent either.
- **Consequence:** Name absent streams from the run log in the note source, post the comment before or with the ready call, and check for an existing comment.
- **Evidence:** 7 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Task 6 names absent streams from the run log and posts the comment with the ready call; check the Decide table row.

## Notes

### Finding F9 (Note)

- **Claim:** The coverage matrix skips source.md:41, :45, the second sentence of :47 and of :56, which are mostly duties of the parent workflow. [INFERRED] Separately, last_codex_reviewed_head, which Task 2 adds, may return None, or a commit no longer on the branch, when the snapshot is truncated or the branch was force-pushed (it reads comments only).
- **Consequence:** Add the skipped spans to the coverage matrix and mark which belong to the parent workflow. Do not read a None from last_codex_reviewed_head as proof that Codex never reviewed.
- **Evidence:** 7 citations, all re-read by the evidence validator (see `artifacts/evidence-validation.md`)
- **How to check the fix:** Optional: add the spans to the coverage matrix; no plan edit needed.

## Coverage (UC-1)

Parsed requirement rows 0 (the source has no `R-`, `REQ-`, `SPEC-` or `T-` ids), inferred rows 25, matched to a task by containment 14, `coverage_pct` null, `coverage_pct_union` 0.5600. `coverage_degraded: parsed-sparse` forbade the Tier 1 stop; rules 4 (three domains) and 5 (unmapped density 0.44) also fire. Eleven rows have no task: eight are process rules held in the plan's `## Constraints` (the matcher searches tasks only), one is borderline (INF-004, ratio 0.54), two are not in the plan (naming what was reused: finding F4; one issue, one pull request: a step of the worker brief).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Matched task |
|---|---|---|---|
| INF-001 | A run that ends with CI green on the newest commit, no conflict, and every bot finding replied to marks the pull request ready, also at the round cap and when a reviewer never answered. | source.md:22 | [6] |
| INF-002 | The result block and one pull request comment say which review is missing, if any. | source.md:22 | [6] |
| INF-003 | The security review waits for Codex on the newest commit up to the skill's existing review deadline (no new timer or option). | source.md:23 | [6] |
| INF-004 | When none comes, the run goes on as in item 1 and the comment names the last commit Codex did review. | source.md:23 | none |
| INF-005 | A verified finding about lines the pull request did not change gets a reply naming where it is and an issue (an existing one, or one filed with `/sc:issue --create`), and does not hold the draft. | source.md:24 | [6] |
| INF-006 | Kept: a verified Medium-or-higher finding on the pull request's own changed lines that was neither fixed nor answered still holds the draft, and the run says so in one plain line. | source.md:25 | [6] |
| INF-007 | No new wait loop, timer or flag. | source.md:29 | [6] |
| INF-008 | A run that ends at the round cap with CI green, no conflict and every finding replied to leaves the pull request ready. | source.md:33 | [6] |
| INF-009 | A missing Codex security review of the newest commit no longer holds the pull request after the existing deadline; the comment names the last commit Codex reviewed. | source.md:34 | [6] |
| INF-010 | A verified finding outside the pull request's changed lines gets a reply and an issue link and does not hold the pull request. | source.md:35 | [6] |
| INF-011 | A verified Medium-or-higher finding on the pull request's own changed lines that is neither fixed nor answered still holds it. | source.md:36 | [6] |
| INF-012 | Each of the four has one small test of `final_release_decision` with fake evidence, in the existing test file for it. | source.md:37 | [3] |
| INF-013 | Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way: not their file layout, their reference pages, their tests or their designs. | source.md:47 | none |
| INF-014 | The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic. | source.md:51 | none |
| INF-015 | Most of this work removes things. A pull request that removes a section also removes that section's tests. | source.md:52 | none |
| INF-016 | Each new script does the one job its requirement names, with no framework, plugin layer, configuration file or option nobody asked for. | source.md:53 | none |
| INF-017 | Each behaviour the issue names gets one small test that fails if that behaviour breaks, added to an existing test file where one fits. Tests cover script behaviour only. | source.md:54 | [3] |
| INF-018 | No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one. | source.md:54 | none |
| INF-019 | Skill text says the steps and what to tell the person; it never restates a script verb by verb (no per-verb exit-code tables, no row-by-row error tables copied from code). | source.md:55 | none |
| INF-020 | No design or plan may add a requirement, a module or a test that this issue does not ask for, or build for a feature that is not built yet. | source.md:56 | none |
| INF-021 | The pull request states the lines it added and removed, code and tests apart. | source.md:57 | [9] |
| INF-022 | No new rules, and no new rules file, about how skills are designed. | source.md:60 | none |
| INF-023 | Before writing any code, search the repository (codegraph, Grep, the skill folders, `scripts/`) for anything that already does the job, and use it. The pull request names what was reused. | source.md:61 | none |
| INF-024 | One issue, one worktree, one pull request, opened with `/sc:pr-submit --monitor 3`. Never split the work into several pull requests. | source.md:62 | none |
| INF-025 | Plain English in every changed text; no em or en dashes. | source.md:63 | [6] |

## Calibration and degradation

- Tier 1 card: blind calibration C = 0.56 (haiku). Tier 2 cards: C = 0.76 (card 1), 0.74 (card 2), both by sonnet, the one class disjoint from the reviewers (opus, haiku); it collides with the executor class (sonnet), so the executor, reviewer, calibrator partition is degraded.
- `t2_engine`: panel requested (default), legacy rotation used: the aliases are gateway names (`claude-gw-*`), an unsupported cell (rule D4). `t2_model_class_diversity: degraded`, `t2_vendor_diversity: single`, `calibrator_diversity: degraded`, `executor_class_source: log-heuristic` (the session model is the sonnet alias).
- Evidence validator: 67 citations, 62 verified, 5 weak, 0 unfounded, so 0 dropped. A zero-drop pass is an audit flag (`zero-drop-flag: true`); the validator did find 7 imprecise statements, and 6 were corrected in the merged card before this report (the seventh is process history).
- Not done: no code or test was run (read-only review); the tracked memory file `docs/memory/reflect/deviation-patterns-*.md` was not written, because it would add a file to the issue's pull request.

## Grounding gaps

None.
