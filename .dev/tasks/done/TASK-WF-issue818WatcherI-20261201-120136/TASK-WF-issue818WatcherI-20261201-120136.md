---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue818WatcherI-20261201-120136
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Issue 818 (watcher W10): permission-mode record and second-approver rule, documentation edits

Source: ./source.md
Goal: The three watcher design documents say how the permission mode of each launched session kind is recorded in the live-test record, and the second-approver rule is dropped (owner decision of 2026-12-01), settled as the merged brainstorm recommends, with no code or test change.

## Constraints

- Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.

## Phase 1: Define the permission-mode record

## Task 1: Add section 14.1.2 "Permission-mode record" to the runbook

Edit `docs/designs/issue-watcher-setup.md`: insert a new `#### 14.1.2 Permission-mode record` after the paragraph that starts `You commit the record as` and before `### 14.2 Permissions of the launched session`, with the text of edit E4 in the design (spec R-1 to R-6). It defines the session kinds `claim`, `worker` and `coordinator`; the row fields (session kind, session id or "unavailable", timestamp with timezone, launch method `hand` or `poll`, evidence reference, acceptance reference, verdict); the five verdicts `bypass (at launch)`, `default`, `other: <mode>`, `conflict`, `unobserved`; what is never evidence (missing flag, missing `mode=` item, the hook fallback, environment values, source code, launch receipt, absence of prompts); the exact-token rule that names `--allow-dangerously-skip-permissions` as not bypass; the ban on reading the process environment; the rule that the `claim` row with launch method `poll` stays `unobserved` until the first real cycle after `enabled` is `true`; and the existing worker row (2026-11-17, `docs/designs/issue-pipeline-fu1.md` section 6, line a, Orca 1.4.245, throwaway issue 452).

Acceptance criteria:
- Run before the edit: `grep -n "^#### 14" docs/designs/issue-watcher-setup.md` shows only 14.1.1, so the number 14.1.2 is free.
- `grep -c` over `docs/designs/issue-watcher-setup.md` returns at least 1 for each of: `session id`, `timezone`, `launch method`, `evidence reference`, `acceptance reference`, `bypass (at launch)`, `other: `, `conflict`, `unobserved`, `allow-dangerously-skip-permissions`; the table text names `claim`, `worker` and `coordinator` (spec AC-6).
- The new section states that the `poll` row stays `unobserved` until the first real cycle after enabling (spec AC-8) and cites `2026-11-17` for the worker row (spec AC-9).
- `grep -n "/proc/" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-5, runbook half).
- `docs/designs/issue-watcher-live-test.md` still does not exist (spec AC-17).

## Phase 2: Align the runbook around the record and settle the approver rule

## Task 2: Move who writes the record to the agent, in the runbook

Depends on: Task 1

Edit `docs/designs/issue-watcher-setup.md` with edits E1, E2 and E3 of the design: in section 8.5 replace `You write that file; the implementation does not.` with the wording that the agent that runs the live test writes the file and the owner gives the go and any acceptance in chat; in section 14.1 replace `record the permission mode the session ran in (section 14.2);` with `record the permission mode of each session kind the test starts (section 14.1.2);`; in section 14.1 replace the first two sentences of the paragraph that starts `You commit the record as` with the agent-writes wording that cites section 6 of `docs/designs/issue-pipeline-fu1.md`, leaving the rest of that paragraph unchanged. Also reword the other sentences that make the owner write or commit the record: in section 8.5 `must be committed`, in section 14.1 `committed its record`, and in section 14.1.1 any `owner-run` wording, so each says the agent writes the record and the owner gives the go in chat.

Acceptance criteria:
- `grep -n "You commit the record\|You write that file" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-7, runbook half).
- `grep -n "committed its record" docs/designs/issue-watcher-setup.md` prints nothing.
- `grep -n "the permission mode the session ran in" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-12, runbook half).
- The paragraph that tells the reader to launch the test by hand with the Orca CLI while `enabled` is `false` is still present.

## Task 3: Rewrite the 14.2 mode paragraph, acceptance bullet and record bullet

Depends on: Task 2

Edit `docs/designs/issue-watcher-setup.md` section 14.2 with edits E5, E6 and E7 of the design (spec R-7, R-8, R-11): replace the paragraph that says the session `runs in its default, interactive mode, which keeps a human between the session and any write` with the text that the argv pin does not fix the mode, names what decides the mode (Orca's Claude command and its environment, `CC_CLAUDE_FLAGS`, Claude Code settings, and ccsession's default of `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default`), cites the worker observed with bypass on 2026-11-17, and says the claim session's mode is unread; replace the acceptance bullet so the agent records the owner's chat acceptance in `docs/designs/issue-pipeline-fu1.md` as the one home; replace the `Record the mode you saw` bullet so it points at section 14.1.2 and moves the trace of Orca's default agent arguments to FU-1. Leave the `Default: no override.` bullet and the 2026-11-14 acceptance bullet unchanged. Also edit section 15.3 of the same file (the FU-1 half of edit E10): the FU-1 row gains `; trace whether Orca applies default agent arguments to a launched agent`, with its "When" cell unchanged. This half is not DROP-dependent, so the line 628 pointer to FU-1 is never left dangling.

Acceptance criteria:
- `grep -n "^| FU-1 |" docs/designs/issue-watcher-setup.md` prints a line that contains `default agent arguments` (spec AC-4, FU-1 half).
- `grep -n "default, interactive mode" docs/designs/issue-watcher-setup.md` and `grep -n "keeps a human between" docs/designs/issue-watcher-setup.md` print nothing (spec AC-1 and AC-2).
- `grep -n "recording that acceptance in the live-test record" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-10).
- The 14.2 paragraph cites `docs/designs/issue-pipeline-fu1.md` with the date `2026-11-17` for the worker observation.

## Task 4: Delete the second-approver rule and add the enable-condition pointer paragraph

Depends on: Task 3

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37 (see Constraints).

Edit `docs/designs/issue-watcher-setup.md` section 14.2 with edit E8 of the design (spec R-9, R-12): delete the bullet `Do not add a second approver before FU-6.`; add after the bullet list the pointer paragraph that says that before `enabled` becomes `true` (section 8.6) each session kind needs a `hand` row with verdict `default`, or with `bypass (at launch)` or `other: <mode>` plus an owner acceptance covering that kind; that `conflict` and `unobserved` give no mode pass; that the `poll` row of the `claim` kind is not part of the condition; that the automatic path in section 17 (`src/superclaude/cli/issue_watch/first_run.py`) enables without reading the record so the condition binds only the hand path and sections 14.1 and 17 disagree; and that the owner decided on 2026-11-18 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, lines 106 and 107) that switching on is automatic while the record stays an owner check, left as an open owner decision that this runbook neither accepts nor fixes.

Acceptance criteria:
- `grep -n "Do not add a second approver" docs/designs/issue-watcher-setup.md` prints nothing. The full-file `second approver` grep is checked in Task 6, because the FU-6 row (`Before a second approver`) is only re-keyed there.
- The new paragraph names section 8.6, `conflict`, `unobserved`, `first_run` and the 2026-11-18 decision (spec AC-11).
- No sentence in the runbook states that the automatic path reads the live-test record.

## Task 5: Update residual risks in section 15.1

Depends on: Task 1

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37; the heading change, the `The design accepts these.` change and the new R19 row are part of DROP. The R13 and R18 mitigation rewrites were never gated and may be made at any time after Task 1.

Edit `docs/designs/issue-watcher-setup.md` section 15.1 with edit E9 of the design (spec R-14, R-15): change the heading `Residual risks R10 to R18` to `Residual risks R10 to R19`; change `The design accepts these.` to say the design accepts R10 to R18 and that R19 (this runbook) is proposed and awaits the owner; rewrite the mitigation cells of R13 and R18 to cite the permission mode recorded per session kind in the live-test record (section 14.1.2) and, for R18, to say that a `default` verdict still runs allow-listed tools without a prompt; append the R19 (this runbook) row about an approval trusted by login only while the owner and AI helpers share one login (#722), whatever the number of approvers (#753), marked proposed.

Acceptance criteria:
- `grep -n "Residual risks R10 to R18" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-13).
- The R19 row cites `#722` and `#753` and says proposed; the section no longer says the design accepts a row that is only proposed.
- The R13 and R18 rows contain `live-test record` and neither contains `interactive` (spec AC-14).
- The id `R19` is used with the suffix `(this runbook)` because `docs/designs/issue-watcher-status-pipelines.md` lines 68 and 70 already use R19.

## Task 6: Re-key FU-6 in the runbook follow-up table

Depends on: Task 3

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37; the FU-6 re-key is part of DROP.

Edit `docs/designs/issue-watcher-setup.md` section 15.3 with the FU-6 half of edit E10 of the design (spec R-10): the FU-6 row becomes `Per-actor permission checks in the launched session` with "When" `After #722 gives agents their own login`. The FU-1 row was edited in Task 3. The FU-9 row stays unchanged.

Acceptance criteria:
- `grep -n "^| FU-6 |" docs/designs/issue-watcher-setup.md` prints one line that contains `#722` and does not contain `default agent arguments` (spec AC-4, runbook half).
- `grep -in "second approver" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-3, runbook half; Tasks 4 and 6 together remove the bullet and the FU-6 trigger).
- The FU-9 row text is byte-identical to its text before the edit.

## Phase 3: Align the watcher design and the fu1 runbook

## Task 7: Update the watcher design document

Depends on: Task 1

Edit `docs/designs/issue-watcher.md` with edits E11 to E14 of the design (spec R-3, R-10, R-13): on the deployment gate line (line 33) replace `records the session's permission mode` with `records the permission mode of each session kind it starts` and replace the sentence that says the owner commits the record with the sentence that the agent that runs the test writes it with the owner's go given in chat; on the T10 row (line 673) extend `Deployment gate; no permission flag in the argv` with `; the mode itself is the recorded verdict per session kind (runbook section 14.1.2)` and leave the test column unchanged; on the FU-1 row (line 860) append `; trace Orca's default agent arguments`. The FU-6 row (edit E14) is Task 8, because it is part of DROP.

Acceptance criteria:
- `grep -n "owner commits that record" docs/designs/issue-watcher.md` and `grep -n "the session's permission mode" docs/designs/issue-watcher.md` print nothing (spec AC-7 and AC-12, design half).
- `grep -n "^| FU-1 |" docs/designs/issue-watcher.md` prints a line containing `default agent arguments`.
- The T10 row no longer gives `no permission flag in the argv` as the whole mitigation and its test column still says `launch argv equality test (12 elements, no extra flag)`.
- The FU-9 row of `docs/designs/issue-watcher.md` is unchanged.

## Task 8: Re-key FU-6 in the watcher design document

Depends on: Task 7

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37; the FU-6 re-key is part of DROP.

Edit `docs/designs/issue-watcher.md` with edit E14 of the design (spec R-10): the FU-6 row (line 865) `| FU-6 | Launched-session permissions | before a second approver |` becomes `| FU-6 | Per-actor permission checks in launched sessions | after #722 gives agents their own login |`.

Acceptance criteria:
- `grep -n "^| FU-6 |" docs/designs/issue-watcher.md` prints one line containing `#722`.
- `grep -in "second approver" docs/designs/issue-watcher.md` prints nothing (spec AC-3, design half).

## Task 9: Note in the fu1 runbook why the environment is no longer read

Depends on: Task 1

Edit `docs/designs/issue-pipeline-fu1.md` with edit E15 of the design (spec R-6): after the `Failure means:` bullet of precondition a (the line that starts `- Failure means: if permission checks are on`), add one note dated 2026-12-01 saying later runs follow section 14.1.2 of `docs/designs/issue-watcher-setup.md`, read the argv only and do not read the process environment because it can carry auth tokens, and that both ccsession knobs end up on the argv. Leave precondition a's step line and the `RECORDED: a` line unchanged, so the 2026-11-17 observation stays as written.

Acceptance criteria:
- The note exists once and cites section 14.1.2; the `RECORDED: a` line is byte-identical to its text before the edit. `grep -n "/proc/<pid>/environ" docs/designs/issue-pipeline-fu1.md` still prints line 83 by design, so spec AC-5 is met through its second arm: the note says why the two runbooks differ.
- Final checks, run after all non-skipped tasks are done: `git diff --stat` for the whole change lists only `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher.md` and `docs/designs/issue-pipeline-fu1.md`, plus files under `.dev/`; nothing under `src/` or `tests/` (spec AC-15).
- `uv run pytest tests/issue_watch/` passes with no test file modified (spec AC-16).
- `docs/designs/issue-watcher-live-test.md` does not exist (spec AC-17).
