# Refactoring Plan: merged verdict for the plan review of sub-issue 1800

## Overview

- Base variant: reviewer-1-card (persona analyzer), file `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), file `variant-2-original.md`
- Planned changes: 6. Rejected alternatives: 3. Overall risk: Low (the merge adds a disposition to each card finding and a list of follow-ups from the fault-finder; it rewrites no claim).
- Merged output: `merged-verdict.yaml` in this folder, YAML, in the shape given under "Output shape".
- Verdict of the merged output: FAIL (one blocking finding).
- Paths: `PLAN` = `.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/TASK-WF-plan02SafeSettin-20261225-140426.md`, `SRC` = `.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md`, card paths `CARD1` = `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/artifacts/reflect-1/reviewer-cards/reviewer-1-card.yaml`, `CARD2` = the same with `reviewer-2-card.yaml`.

## Planned Changes

### Change 1: carry the four base findings with a disposition each

- Source: base, findings block F1 to F4. Target: `merged_findings`, first four entries. Approach: append. Risk: Low.
- Every entry copies `id`, `severity`, `blocking`, `claim` and `citations` from the card's findings block word for word and adds `source_card` and a `disposition`.
- Dispositions:
  - **F1**: status `kept`, `blocking_flag_correct: true`, `grade_after_debate: "Blocking (Decision)"`. Reason: "Confirmed by running the command in the executor's shell: grep is /usr/bin/grep, and today the search prints five 'binary file matches' lines for compiled files under __pycache__ on standard error, exit code 0. After a correct Task 2 the plain compiled files of install_hooks and install_user_setup still hold the old name, because the plan runs only pytest before plan line 88 and pytest writes its own compiled files. So acceptance check 3 gives a wrong answer for correct work at Task 2; at Task 6 it probably passes, because make verify-sync in Task 3 imports the package (Makefile:361). The reviewer-1-card advocate lowered the grade in Round 1 on the belief that grep was a wrapper that skips binary files; the run disproved that and both advocates graded it Blocking (Decision) in Round 2. The source has the same command (source line 148), so the fix is a deliberate one-option change to the source's check. INV-004: plan line 165 still points at the source's unfixed command. INV-002: a new name that contains the searched text would also match." `recommended_fix`: "At plan lines 88 and 169 replace the command with grep -rnI \"_backup_path\" src/ tests/ and add at line 88: '-I skips compiled files; this is the source's check 3 with that one option added, because the source's command also reports stale compiled files under __pycache__'. At plan line 165 say the checks are run as restated below. At plan line 76 say that no new name in src/ or tests/ contains the text _backup_path."
  - **F2**: status `kept`, `blocking_flag_correct: true`, `grade_after_debate: "Medium"`. Reason: "Confirmed by both advocates and the fault-finder (INV-015): the fixture creates only home/.claude (tests/cli/test_install_hooks.py:146-147), the test makes it read-only (:468-469), and creating the hooks folder fails first (install_hooks.py:195-198). The test still passes and nothing rests on the sentence, so it is a false statement in the plan, not a blocker." `recommended_fix`: "At plan line 84 replace 'whose read-only folder now fails at the backup with a message that still contains \"could not\"' with 'which keeps passing but does not reach the backup: its read-only folder makes creating the hooks folder fail first (install_hooks.py:195-198), with a message that contains \"could not\"'."
  - **F3**: status `kept`, `blocking_flag_correct: true`, `grade_after_debate: "Medium"`. Reason: "Real, and larger than the card said: plan line 30 names 2 unedited places that still say hook scripts get no copy; both Round 2 advocates found the same 16 more by reading each line, and the fault-finder's wider search found no further one (INV-016). The list is the content of a statement the pull request makes, so it is a defect of substance; no required deliverable rests on it (the source's file list names only upgrading.md line 69). The stale text errs on the safe side." `recommended_fix`: "At plan line 30 replace the two-item list after 'were not edited:' with: README.md:68; docs/reference/troubleshooting.md:163; docs/user-guide/flags.md:358; docs/user-guide/how-we-work.md:3; docs/getting-started/installation.md:746; docs/developer-guide/technical-architecture.md:114; docs/onboarding/ironclaude-onboarding.html:510; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:368, 1282, 1335, 1624, 1667, 1883, 1884, 1887, 1890; src/superclaude/core/HOW-WE-WORK.md:3; plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3. Say that the line numbers were read at head 445f042ad. None of them is edited, so Task 7 does not change."
  - **F4**: status `kept`, `blocking_flag_correct: true`, `grade_after_debate: "Medium"`, `merged_with: "reviewer-2-card F2"`. Reason: "The same gap as reviewer-2-card F2; counted once. Not blocking, as this card graded it: plan line 158 states the safe behaviour, the copy sits in one try that catches the error (install_hooks.py:292-297) and the save helper raises before it returns (install_keep.py:50-52), and the source's own list of sixteen tests (source lines 154-171) holds no test for source line 94. Still a real gap on a path that can overwrite a user's own file: no planned check would notice a build that catches the save error and overwrites anyway. The test of Round 2 was probed by the fault-finder: it fails on today's code and on that wrong build (INV-007), its wrapper hits only the save (INV-006), and the stand-in for the shipped hooks holds the second script it checks (INV-008)." `recommended_fix`: "Add a seventeenth test to Task 1 after plan line 63: test_linked_hook_script_whose_save_fails_is_not_written: hooks/freshness-pre-edit.sh is a live link to a file under tmp_path whose content differs from the shipped one and whose mode is 644; shutil.copy2 as seen by superclaude.cli.install_keep is wrapped: when the source argument is the link path it records the call and raises OSError('disk full'), every other call goes to the real function; then install_hooks(<tmp settings path>, force=True). Assert: the wrapper raised exactly once; the linked file's bytes are unchanged; its mode is still 644; the link is still a link to the same path; the result is False; the message contains 'freshness-pre-edit.sh: disk full'; hooks/freshness-post-read.sh is installed with the shipped content. At plan line 36 say 'the sixteen tests of the source's table and one more for source line 94'; at plan line 66 say seventeen; at plan line 168 name the new test with the two hook tests already there."

### Change 2: add reviewer-2-card F1, downgraded

- Source: reviewer-2-card F1. Target: fifth entry. Approach: append. Risk: Low.
- Disposition: status `downgraded`, `blocking_flag_correct: false`, `blocking_after_debate: false`, `grade_after_debate: "Medium"`. Reason: "The omission is real: plan line 24 names issues 1773 and 1775 only and drops the rule of source lines 198-202. It is not blocking: the rule binds whoever schedules deliverables 3, 10 and 11, changes nothing this plan builds, tests or delivers, and is also written in those deliverables' own texts (03-pinned-plugin-and-browser.md:94, 10-remove-unused-code.md:73, 11-one-copy-loop.md:103-104). The card's own advocate withdrew the blocking flag in Round 1. The 'Drift' label is withdrawn too: this is an omission in a plan, not a departure in finished work." `recommended_fix`: "Add to Constraints: 'This work goes before deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) and 11 (one copy loop) of issue 1766 and never runs alongside them, because they share files (source lines 198-202).'"

### Change 3: add reviewer-2-card F2 as the twin of base F4, downgraded

- Source: reviewer-2-card F2. Target: sixth entry. Approach: append. Risk: Low.
- Disposition: status `downgraded`, `blocking_flag_correct: false`, `blocking_after_debate: false`, `grade_after_debate: "Medium"`, `merged_with: "reviewer-1-card F4"`. Reason: "One defect with reviewer-1-card F4; counted once. The blocking flag was withdrawn by the card's own advocate in Round 1: following the plan's text gives safe code and no named check changes. The card's test is the agreed fix, made exact in Round 2 (see reviewer-1-card F4)."

### Change 4: add reviewer-2-card F3, split

- Source: reviewer-2-card F3. Target: seventh entry. Approach: append. Risk: Low.
- Disposition: status `kept`, `blocking_flag_correct: true`, `grade_after_debate: "Note"`, `plan_point_grade: "Medium"`. Reason: "Most of the finding is about the review's own coverage table (artifacts/inferred-requirements.md), which is not part of the plan; the card itself says the absence 'is not itself evidence of missing implementation work'. That part is a Note. One clause in it is a real gap of the plan, graded Medium by both advocates: source line 175 says superclaude install, update and doctor are never run by hand on this machine; plan line 22 copies the first sentence of that source line and drops the second, and plan line 21 bans update and doctor --fix only against the real home. No task runs either command (the by-hand check at plan line 170 calls Python functions), so following the plan does nothing outside the source's limits (INV-012)." `recommended_fix`: "Add at the end of plan line 22: 'superclaude install, update and doctor are never run by hand on this machine.'"

### Change 5: follow-ups from the fault-finder that belong to no card finding

- Source: `invariant-probe.md`. Target: a list `probe_followups` after `merged_findings`. Approach: append. Risk: Low.
- Entries (each with `id`, `severity`, `grade`, `summary`, `recommended_fix`):
  - **INV-001**, MEDIUM, grade Medium. Summary: "shutil is one module object, so a wrapper for copy2 set through one module also catches the hook-script copy loop, which runs before the settings step (install_hooks.py:200, then :223). In the hook-step case of test_failed_backup_copy_leaves_no_partial_backup (plan line 52) a wrapper that raises on every call fails every script, so the result is False whatever the settings step does; a build that reports the settings step as successful after a failed backup would pass." Fix: "At plan lines 51 and 52 say that the wrapper acts only when the source argument of the copy is the settings file and passes every other call to the real function."
  - **INV-009**, LOW, grade Medium. Summary: "Plan line 41 says the fixture replaces three source locators; it replaces four (tests/cli/test_install_hooks.py:123-138: _get_hooks_source, _get_hooks_scripts_source, _get_legacy_scripts_source, _get_hooks_source_root). With the fourth left out the hook step would read the real package's seed file and copy it into the temporary home, against 'no test reads or writes outside tmp_path' (plan line 66)." Fix: "At plan line 41 say four source locators and name them."
  - **INV-013**, LOW, grade Note. Summary: "Source line 174 says every run, not only every test, sets the other path overrides; the by-hand run at plan line 170 sets HOME and explicit paths only. No effect on the three functions it calls." Fix: "Optional: at plan line 170 add CLAUDE_CONFIG_DIR pointing under $T."
- INV-002 and INV-004 are carried inside reviewer-1-card F1's fix; the other eleven items are ADDRESSED.

### Change 6: header fields

- `merge_method: "adversarial"`, `verdict: "FAIL"`, `convergence_score: 1.0`, `base_variant: "reviewer-1-card"`, `source_cards: [CARD1, CARD2]`, written before `merged_findings`. Provenance comment lines at the top, as YAML comments: produced by /sc:adversarial, base reviewer-1-card (persona analyzer), merge date 2026-12-25.

## Output shape

```yaml
# Provenance: This document was produced by /sc:adversarial
# Base: reviewer-1-card (persona analyzer)
# Merge date: 2026-12-25
merge_method: "adversarial"
verdict: "FAIL"
convergence_score: 1.0
base_variant: "reviewer-1-card"
source_cards:
  - "<CARD1>"
  - "<CARD2>"
merged_findings:
  # Source: reviewer-1-card F1 (base), merged per Change 1
  - id: "F1"
    source_card: "<CARD1>"
    severity: "MAJOR"
    blocking: true
    claim: "<the card's claim, word for word>"
    citations:
      - {role: "plan", path: "<path as in the card>", line_start: 88, line_end: 88}
    disposition:
      status: "kept"
      reason: "<as given above>"
      blocking_flag_correct: true
      grade_after_debate: "Blocking (Decision)"
      recommended_fix: "<as given above, when one is given>"
probe_followups:
  # Source: invariant-probe.md INV-001, merged per Change 5
  - id: "INV-001"
    severity: "MEDIUM"
    grade: "Medium"
    summary: "<as given above>"
    recommended_fix: "<as given above>"
```

Optional disposition keys (`blocking_after_debate`, `merged_with`, `plan_point_grade`) appear only where this plan names them. Every string value is one line in double quotes; a double quote inside a value is written as a single quote.

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| X-001 as blocking | reviewer-2-card F2 flagged blocking (Decision) | Both advocates in both rounds: Medium. The plan states the safe behaviour and no named check changes. |
| C-003 as blocking | reviewer-2-card F1 flagged blocking (Missing) | Both advocates: Medium. The rule binds the scheduling of other deliverables, not this plan's tasks. |
| S-001 verdict wording | reviewer-2-card's "Two blocking findings" as the reason for FAIL | The verdict FAIL is kept, but its ground is reviewer-1-card F1 alone. |

## Risk Summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| 1 | Low | A disposition misstates a debate result | Correct the entry from debate-transcript.md |
| 2-4 | Low | A duplicate is counted twice | `merged_with` marks the twin |
| 5 | Low | A follow-up is taken for a card finding | It sits in its own list |
| 6 | Low | Wrong header value | Copy again from this plan |

## Review Status

Approval: auto-approved (non-interactive), 2026-12-25T15:05:00Z.
