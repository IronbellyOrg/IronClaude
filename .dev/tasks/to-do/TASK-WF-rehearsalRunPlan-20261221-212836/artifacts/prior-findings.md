review: 3 of 4

# Re-review of the revised rehearsal plan for issue 1476

Reviewer: reflect-reviewer (opus), read-only, brief in brief.md. The report below is the reviewer's own card; the Step 1 evidence block (BEFORE and AFTER lines) is the diff stored next to it as diff-w.txt, and the reviewer checked every AFTER line against the candidate at lines 6, 40, 47-48, 54, 60-61, 69, 72-73, 102, 121, 126, 135, 141 and 144.

**Verdict: FAIL.** All eight prior blocking findings (N-01 to N-08) are resolved. One new blocking finding, F1, is open. It sits in the changed Task 4 sentence; the same wording was already in the baseline plan and the prior review did not catch it.

Candidate: .dev/tasks/to-do/TASK-WF-rehearsalRunPlan-20261221-211531/TASK-WF-rehearsalRunPlan-20261221-211531.md (146 lines). Baseline: .dev/tasks/archive/TASK-WF-rehearsalRunPlan-20261221-203651/TASK-WF-rehearsalRunPlan-20261221-203651.md (143 lines). Prior report: .dev/reflect/pre-rehearsalRunPlan-20261221203841/adversarial/merged-output.md.

## The eight prior blocking findings, checked again

| Prior | Status | Why (checked against the AFTER text) |
|---|---|---|
| N-01 | resolved | Line 40 swaps the real Tests workflow for a one-job stub, line 48 checks only the stub run; the staging ruleset has no required status check (protect-staging.json:9-22); the other workflows run only on specific paths. |
| N-02 | resolved | Line 72 checks only the CODER_REPO default row (sc-release-testing-protocol/SKILL.md:60) and leaves the pin steps alone; build-template.sh:329-330 requires --coder-repo. |
| N-03 | resolved | Line 40 corrects the path in the worktree and the scratch clone, line 47 can pass; the old path appears only at sc-release-pipeline-protocol/SKILL.md:68; no test or plugin mirror names it. |
| N-04 | resolved | Line 54 creates the release only when none exists, line 61 checks it; this meets the entry check at sc-release-pipeline-protocol/SKILL.md:64. |
| N-05 | resolved | Line 69 adds the .claude level; every script lookup goes through $HOME/.claude/skills/<skill>/scripts/ (release.sh:183, :657-658; file-tests.sh:161-162; promote.sh:250-251); line 73 checks record.sh, the gh login and the git user name. A separate defect in the same sentence is F1. |
| N-06 | resolved | Line 60 runs git fetch --force origin tag v6.5.0 before reading the message; matches release.sh:257-275 and tag_message_parent at :970-980. |
| N-07 | resolved | Line 102 says the session approved nothing and merged only through promote.sh; matches promote.sh lines 12-18 and 43-45. |
| N-08 | resolved | Line 121 defines one pull request file list used by lines 126, 135, 141 and 144. See F3 for a small gap. |

## New findings

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|---|---|---|---|---|
| F1 | Drift (origin=changed) | candidate:69 (Task 4) | Blocking (Decision). Affected action: Task 5's first step and Task 5's prep pull request check. The commands folder is copied flat, so /sc:release-pipeline does not exist in the session. | Makefile:132-136; src/superclaude/cli/install_commands.py:27-29; release.sh:613; candidate:84, :88 | HIGH |

**F1 in detail.** An implementer who follows line 69 as written copies src/superclaude/commands to <HOME>/.claude/commands. That source folder is flat: src/superclaude/commands/release-pipeline.md sits directly in it. So the command file lands at <HOME>/.claude/commands/release-pipeline.md. That is wrong because a command gets its /sc: name only from a commands/sc/ folder: the installer writes to ~/.claude/commands/sc "to maintain /sc: namespace" (install_commands.py:27-29), make sync-dev copies each command to .claude/commands/sc/<name>.md (Makefile:132-136), and release.sh:613 itself looks for $HOME/.claude/commands/sc/pr-submit.md. The result is that /sc:release-pipeline --tests fast, typed at Task 5 (line 84), finds no command; the pipeline's own calls to /sc:release-prep, /sc:release-testing and /sc:pr-submit fail the same way; the session never reaches prep, so Task 5's check of exactly one prep pull request (line 88) cannot pass. The Task 4 checks (lines 72-76) do not catch this: they only test the skills folder. The defect is older than this revision: baseline line 67 already said "a copy of src/superclaude skills, commands and agents", and the N-05 repair restated it.

**Fix:** put the commands under <HOME>/.claude/commands/sc/, as make sync-dev and superclaude install do, and add a Task 4 check that <HOME>/.claude/commands/sc/release-pipeline.md exists. Agents (Makefile:127-131) and skills (:113-126) already match the flat copy.

## Follow-up candidates (Medium and Notes, never blocking)

- F2, Medium (origin=changed, line 40). "So the swap breaks no pinned test" is not true: the swap still breaks the pinned tests in the scratch clone and the stub only stops CI from running them, so the safety row C1 passes on a stub; the record (Task 7) and the runbook (Task 8) should say C1 proved only the stub.
- F3, Medium (origin=changed, line 121). The Constraints (line 19) allow a fix to add a test, but "the file of every fix" names one file per fix, so a fix's test file is not plainly in the list; suggested wording: "every file each fix changes, its test included".
- F4, Note (origin=changed, line 54). The gh release create command passes no title and no notes, unlike release.sh's own writer (release.sh:995-996); whether gh accepts it without a terminal is unverified; the line 61 check would catch a failure.
- F5, Note (origin=changed, line 60). The tag message ends with a closing parenthesis, not the issue number; the check would be clearer as "the message ends with (parent issue #<n>)".

## What I covered

Every changed part of the plan (lines 6, 40, 47-48, 54, 60-61, 69, 72-73, 102, 121, 126, 135, 141, 144); the eight prior blocking findings; the files they depend on (the three workflows, the staging ruleset, the pipeline skill, release.sh, promote.sh, file-tests.sh, build-template.sh, the Makefile and install_commands.py). Not covered: the Medium findings and Notes N-09 to N-16; the sha256 digests; /tmp/rehearsal-1476/home (outside the repository root); how gh release create behaves with no notes.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "whose `.claude` folder holds `skills`, `commands` and `agents` folders copied from `src/superclaude` in the scratch clone after Task 2", "refs": ["N-05"], "claim": "Copying the flat src/superclaude/commands folder to <HOME>/.claude/commands drops the sc/ level that gives commands their /sc: names, so /sc:release-pipeline typed in Task 5 finds no command and the run never reaches prep."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "so the swap breaks no pinned test and no test file is edited", "refs": ["N-01"], "claim": "The swap still breaks the pinned tests and the stub only stops CI from running them, so the safety row C1 passes on a stub and the record and runbook would overstate what was proven."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and the file of every fix (the Dockerfile path fix of Task 2 and each fix of Task 9)", "refs": ["N-08"], "claim": "A fix that adds or edits a test file, which the Constraints allow, is not plainly in the list, so the no-path-outside checks of Tasks 9 and 10 can fail on it."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "made with `gh release create v6.5.0 --repo IronbellyOrg/rehearsal-release-pipeline-20261221 --verify-tag` only when `gh release view` finds none", "refs": ["N-04"], "claim": "The command passes no title or notes, unlike release.sh's own writer, and whether gh accepts it without a terminal is unverified."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`git tag -l --format='%(contents)' v6.5.0` ends with that issue number", "refs": ["N-06"], "claim": "The tag message ends with a closing parenthesis after the issue number, so the check read literally cannot pass and should name the (parent issue #<n>) text."}
{"prior": "N-01", "status": "resolved"}
{"prior": "N-02", "status": "resolved"}
{"prior": "N-03", "status": "resolved"}
{"prior": "N-04", "status": "resolved"}
{"prior": "N-05", "status": "resolved"}
{"prior": "N-06", "status": "resolved"}
{"prior": "N-07", "status": "resolved"}
{"prior": "N-08", "status": "resolved"}
```
