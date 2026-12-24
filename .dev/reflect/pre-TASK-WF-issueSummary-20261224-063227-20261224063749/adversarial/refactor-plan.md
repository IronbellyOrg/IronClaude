# Refactor plan

## Overview

Base: variant 2 (opus:qa). Incorporated: variant 1 and debate results. Output: ../adversarial/merged-verdict.yaml. Risk: low (a findings list; the plan under review is not edited). "plan:" lines are in TASK-WF-issueSummary-20261224-063227.md.

## Planned Changes (each entry below is one merged finding: id | grade | claim | plan line | evidence | fix)

1. F1 | Blocking | The planner test fixture has a column-0 "@@ raw " line under an artifacts folder and no header, so the new rule refuses it and Task 1's own check fails. | plan:46 | tests/vcs/test_stage_plan_bulky_evidence.py:97 (TASK is an artifacts folder, :23) | Task 1 replaces the fixture with a complete valid summary and keeps its assertion.
2. F2 | Blocking | Token payloads also start with eyJ, so cutting before "an eyJ start" can split header from payload and save payload and signature. | plan:83 | src/superclaude/cli/evidence/secrets.py:50, :85-104 | Cut before the earliest eyJ start that no jwt match covers (jwt only: another pattern running into the header must not count); Task 4 tests an eyJ payload cut before its second dot at the piece edge.
3. F3 | Blocking | With the summary's raw: line intact, a named rerun is reused and never rewrites the file, so "run the capture again" does not repair it. | plan:55 | src/superclaude/cli/evidence/cli.py:288-290; spool.py:249, :320-327 | Repair says: capture the original command again without --task-start/--attempt; a summary made with --from whose source is gone needs its own route (report it, do not wrap it). Same wording in the refusal line at plan:37.
4. Q1 | Blocking | The unchanged repair instructions send any refused file to capture --from or copy, which writes a valid header around a damaged summary, so the check passes and the file cited carries no real run result (the old bytes are still kept). | plan:55 | src/superclaude/skills/sc-implement-protocol/refs/evidence.md:23, :39; SKILL.md:145, :158; refs/retry.md:83; refs/commit-step.md:150; src/superclaude/cli/evidence/cli.py:270-290 | Task 2 also adds to the Repair section that an EVIDENCE-H1 refusal is never repaired by move or copy, only by capturing the original command again, adds the same clause at SKILL.md:145, keeps the wording pinned at tests/skills/test_implement_evidence.py:135-144, and updates the plugin copies.
5. F5 | Medium | Task 3 gives no position for the new options and does not run the test that pins the start of the command string. | plan:67 (checks plan:74-76) | tests/skills/test_task_workspace_lifecycle.py:573; refs/retry.md:78 | Put the options after --owner and list that test in Task 3.
6. F6 | Medium | After the retry without the two options, reuse is lost, and the next named run first overwrites the good summary with an "interrupted" one and fails. | plan:69 | src/superclaude/cli/evidence/cli.py:255-268; spool.py:329-351 | State it, and require the fallback at once.
7. Q2 | Medium | Task 1's listed tests do not check each header sign alone, nor attempt-<k>.md and extras-<k>-<j>.md without a header. | plan:42 | tests/vcs/test_evidence_policy.py:155-166; plan:34-35 | One refused row per sign and per always-checked name.
8. F4 | Note | "can also redact a longer base64 value" is a true example, not a full list; no change needed. | plan:83 | src/superclaude/cli/evidence/secrets.py:64 | None.
9. F7 | Note | The plan calls sanitize and redact the callers of _pieces; only sanitize calls it, and redact calls sanitize. | plan:85 | src/superclaude/cli/evidence/secrets.py:187, :207 | Correct the sentence.
10. F8 | Note | The stated limit omits that a file with a planning-document name is never checked. | plan:55 | src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:27-39, :89 | Add it to the limit text.

## Changes NOT Being Made

- F4 as Medium with "only URL-safe base64" (variant 2): conceded in debate; it would put a false comment in code.
- F5 as Note (variant 1): the unrun pinning test is a real weakness.

## Risk Summary

Low. Nothing outside the output directory changes.

## Review Status

Auto-approved (non-interactive).
