# Troubleshoot Report

**Target**: Release prep repeats the pull request merge guard's ready command to the person when submission holds the draft (issue 1448), scope `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.67
**Status**: success
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/doc-context.md
**Duration**: 2507
**Date**: 2026-12-18T08:24:15Z

---

## Summary

In a model run on a scratch repository, release prep ended with a sentence that told the person to mark the pull request ready with a command that the submission tool prints for a held draft, although prep's own text already says it prints no command for a person to run. The cause is a gap in the instruction text, not in the submission tool: Wave 3 says nothing about what to take from the submission result, the Return contract leaves "what the owner does next" open for a held draft, and the existing bans name other cases. Calibrated confidence is 0.67, because no one has yet observed a model follow any new wording; the proposed fix adds a Wave 3 read-back with two fixed sentences, a Return contract pointer, a Will Not bullet in both files and four text-test cases.

## Documentation Context

- **Relevant refs**: docs/developer-guide/release-pipeline.md, docs/user-guide/commands.md, docs/developer-guide/pr-submit-merge-guard.md, docs/developer-guide/release-procedure.md, docs/testing/v6.4.0/sysop/E15-release-prep.md; no release artifact under .dev/releases/
- **Documented behavior**: prep ends at its open pull request and prints no command for a person to run; the merge guard prints the ready command in every held report; no document covers a held draft in prep
- **Restrictions honored**: the Will Not sentence at `SKILL.md:118` and `release-prep.md:66` stays word for word (pinned by a test); the Wave 3 stop sentence stays; the skill and command Will Not bullets stay equal; no `gh pr`, `integration` or `master` in the skill
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: trivial
**Captured-bytes (failing run)**: 3137500

The captured run stream holds the closing sentences and the submission outcome word `terminal_augment_no_response`. Nothing records why the model chose to copy the command, so the motive is inferred from the text. A claim about the fix's effect on model behaviour stays unobserved until a live re-run.

(Full card: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: Wave 3 of the prep skill has no rule about what to take from the pr-submit result, and the Return contract has no sentence for a held draft, so the model filled "what the owner does next" with the nearest concrete text, pr-submit's clear command.

**Cause class**: Other: instruction gap (no read-back rule where the called skill's result arrives; bans that name other cases)

**Detailed explanation**: The unqualified ban at `SKILL.md:75` ("it prints no command for a person to run") is the last clause of a sentence about the clean state, and a held draft is not that state. The docs update, by contrast, declares what prep reads back from it and says "nothing is printed for the owner to run in its place" (`SKILL.md:66`). The script cannot supply a true draft sentence: it never reads draft state and its last line says to merge. The captured stream shows the filled-in command only in the final message; earlier hits are the template form, so the model built the command from loaded pr-submit text.

The reason the model chose to copy is inferred (nothing observed it). The same message also ran over the three-sentence limit, which shows that written limits in this skill are not always followed; this is why the fix gives the model fixed wording and a read-back limit and not only another prohibition.

## Evidence

1. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:75`: "Prep ends when its one pull request is open, green and clean; it is never run again after the merge, and it prints no command for a person to run."
2. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:80`: "Above it at most three plain sentences: what was done, which pull request, what the owner does next."
3. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:66`: "Read back only `status` and `report_path` from its result block" (the docs update has a read-back rule; the pr-submit call at line 75 has none).
4. `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118`: "or print a command for a person to run (for the docs or for anything after the merge)." The same bullet is at `src/superclaude/commands/release-prep.md:66`.
5. `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:135`: "**The clear command.** Print it once, when the engage settles `confirmed`, and again in every held" (the command itself is at `merge-guard.md:139`: `gh pr ready <N> --repo "$REPO"`; also `src/superclaude/commands/pr-submit.md:94`).
6. `scripts/release_prep.py:439`: `f"merge PR {num} in GitHub (the Merge commit button); prep ends here and "` (the `PREP_PR_OPEN` line is printed for any open pull request, with no draft test).
7. `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:295`: "| `off` | The guard did not act: ordinal below 3, `--merge-guard off`, or the PR was already a draft. |"
8. `/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/issues/1374/stage6-record.md:26`: "The closing sentences of the run told the person `gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test`."
9. Command: `grep -c "gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test" /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/issues/1374/stage6/run.jsonl` → `2` (one final message seen as the assistant message and again as the result record).
10. `tests/skills/test_release_prep_protocol.py:166`: `assert not re.search(r"\bgit\s+(push|merge|tag)\b|\bgh\s+(pr|api)\b", TEXT)` (the skill text may not contain `gh pr`).
11. `tests/commands/test_release_prep_command.py:91-92`: `assert bullets(will) == bullets(section(SKILL_TEXT, "Will Do"))` and `assert bullets(will_not) == bullets(section(SKILL_TEXT, "Will Not Do"))` (the command's Boundaries bullets must equal the skill's, so a new Will Not bullet goes into both files, in the same position).
12. `tests/skills/test_release_prep_recovery.py::test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code` pins the Return contract (the first backticked `RELEASE_PREP STOPPED ...` template, the Return contract names either no `E-` code or every code of the table, and the word "table"); a new paragraph there must keep all three, so it names no single `E-` code.

## Proposed Fix

Merged from the debate of three fix proposals (variant 3 selected as base; Wave 3 read-back and fixed sentences taken from variant 2; the unconditional ban taken from variant 1). Full text: `adversarial/merged-output.md`.

**Files to change**:
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: a new Wave 3 sub-bullet after the Wave 3 line (read back only `status`, `merge_guard` and `merge_guard_live`; repeat or rebuild no command, flag or snippet; two fixed sentences, one for `held` and one for any other value except `released`, or none; `merge_guard_live` wins when it disagrees); a new Return contract paragraph pointing at that sentence; a new last bullet in Will Not Do.
- `src/superclaude/commands/release-prep.md`: the same Will Not bullet, as the last bullet, and one sentence in the Outputs paragraph.
- `tests/skills/test_release_prep_ends_at_open_pr.py`: four new cases (three fail on today's text, one regression pin passes today and is labelled so).

**Test to verify**:
- The three failing-first cases plus the regression pin, then `tests/skills/test_release_prep_protocol.py`, `test_release_prep_ends_at_open_pr.py`, `test_release_prep_runs_post_release.py`, `test_release_prep_recovery.py` and `tests/commands/test_release_prep_command.py`, then `make sync-dev` and `make verify-sync`.

**Apply with**: the remediation chain below (`sc:workflow` plan, then `/sc:implement`), or apply by hand.

## Alternative Fixes Considered

- **Fix T1, Return contract paragraph plus Will Not bullets only** (from root-cause-analyst, Tier 1)
  - Rejected because: output-end prohibitions of the kind that already failed twice in the captured run; no Wave 3 coverage.
- **Fix 1, one Wave 3 read-back bullet in the skill only** (from root-cause-analyst, Tier 2)
  - Rejected because: leaves the Will Not boundary in the command unchanged (REQ-1448003), gives no reason for the hold, and has no Return contract text; its read-back idea is kept in the merged fix.
- **Fix 2, Wave 3 read-back with one fixed sentence plus a Return contract clause** (from system-architect)
  - Rejected because: no Will Not bullet in either file and no reason for the hold; its fixed sentence and pointer are kept in the merged fix.
- **Fix 3, Return contract paragraph with per-value wording, mirrored bullet and three-part test** (from quality-engineer)
  - Selected as the base. Its blanket clause and its claim that all three test cases fail today were repaired in the merge.
- **A draft word on the script's `PREP_PR_OPEN` line**
  - Not part of this fix: needs a new fetch field and breaks the pinned last-line shape (`tests/release_prep/test_script_rules.py:24-28`); listed under Follow-up tasks.
- **Change pr-submit's held report**
  - Rejected because: the clear command is documented and required for people who run pr-submit directly (`merge-guard.md:135-139`).

## Risk + Rollback

- **Likelihood of regression**: low in the pinned tests (every pinned assertion was walked through by the Wave 4 review); medium that a model still ignores the wording.
- **Test coverage of the changed code**: partial. Text tests pin the written boundary; only a live re-run on a scratch repository, where submission ends with a held draft, can show model behaviour (about 18 US dollars, not performed).
- **Rollback**: revert the commit; no data or state is touched.

## Follow-up tasks

- `docs/user-guide/commands.md` lines 467, 484 and 486 describe `PREP_PR_OPEN` and "open, green and clean" with no held-draft case, and lines 467 and 484 still say prep is run again after the merge. (Suggested type: docs)
- A draft word on the script's `PREP_PR_OPEN` line, so the printed `next:` text is true for a draft (`scripts/release_prep.py:437-444`). (Suggested type: bug)
- Other skills that call pr-submit (`sc-release-testing-protocol`, `sc-release-protocol`, `sc-coordinator-protocol`) may relay its text in the same way; not checked. (Suggested type: bug)

## Grounding Gaps

- No live re-run: the effect of the new wording on model behaviour is unobserved. A text test proves the boundary is written, not that a model follows it.
- Nobody verified that a Skill-tool result of `/sc:pr-submit` exposes `merge_guard`, `merge_guard_live` and `status` to the calling model under those names; the fix keeps an unconditional ban and an "or none" branch for that case.
- The captured stream was read by pattern search and narrow reads, not in full; the calibrators and analysts could not count the grep hits themselves.
- Tests were read, not run (Tier 2 workers are read-only and no code changed in this run).
- The model's motive for copying the command is inferred. The diagnosability verdict is partial.
- Pipeline hardening was not run (see that section); the one boundary that is not replayable, instruction text to a model session, is reported here as unproven.

## Next Steps

- Pending observation (tasklist Task 1, informational): after the fix, one live run on a scratch repository where no reviewer answers; look only at the final assistant message and the result record for `gh pr ready` or any other command. It needs the owner's go because it opens a pull request and costs about 18 US dollars.
- Tier 2 with `--fix`: the run's brief asks for the plan route (`/sc:workflow`, then `/sc:implement`) and not for a question, so the remediation offer is treated as accepted and recorded in the audit log; the plan route proceeds without asking.
- After `/sc:implement`: `/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` before committing.

## Audit

- **Hypothesis cards**: tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-system-architect-hypothesis.md, tier2-quality-engineer-hypothesis.md (with their `-calibration.md` reports, all calibrated 0.67)
- **Adversarial artifacts** (Tier 2 only): .dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/adversarial/ (merged output) and adversarial/adversarial/ (diff analysis, debate transcript, base selection, refactor plan, merge log, return contract)
- **Self-review** (Tier 2 only): PASS, no blocker (self-review.md)
- **Task file** (Tier 3 only): not yet written
- **Audit log**: .dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: the fix adds no call, parser, gate, enum, persisted state or selector; it limits what prep says about an existing call's result. The one boundary it touches, instruction text delivered to a model session, cannot be replayed deterministically at reasonable cost and is reported as unproven under Grounding Gaps, not as closed. Boundary scan: .dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/hc0-boundary-scan.md (nine typed rows, all `not_applicable` with a stated rationale).
