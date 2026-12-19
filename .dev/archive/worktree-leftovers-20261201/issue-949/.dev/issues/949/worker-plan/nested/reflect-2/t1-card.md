# Tier 1 card: UC-1 audit of TASK-WF-designReport-20261130-204955 (issue 949, regenerated plan)

Author: root-cause-analyst agent (sonnet), read-only, given no prior findings.

## Coverage

All 15 unmapped rows are false negatives from the word matcher. No real gap among them.

| INF id | Verdict | Carrier task |
|---|---|---|
| INF-003 | FALSE-NEGATIVE | Constraints line 19, Task 3 (`cleanup.*` keys and the `start-reserved` precondition), Task 15 (closure clause). The "escalate once" wording is thin. |
| INF-008 | FALSE-NEGATIVE | Task 10 |
| INF-022 | FALSE-NEGATIVE | Task 15 (order of authority, Orca first); Constraints line 25 |
| INF-023 | FALSE-NEGATIVE | Task 12 (last sentence: CLI and installed paths only); Constraints line 22 |
| INF-028 | FALSE-NEGATIVE | Task 10 (`status: failed` with `W-ENFORCEMENT-ABSENT`); Task 15 step "enforce". "Handoff unchanged" has no acceptance line. |
| INF-029 | FALSE-NEGATIVE | Task 15, acceptance line 3 |
| INF-031 | FALSE-NEGATIVE | Task 15 ("steps with their refusals", read-back step). No acceptance line, and no settle path (see T1-F8). |
| INF-033 | FALSE-NEGATIVE | Tasks 4 and 6 (exclusive intent file and the two-coordinator race). `WORKER-CONTRACT.md:311` already says nothing starts while the coordinator is down. |
| INF-038 | FALSE-NEGATIVE | Task 10 (shared helper) |
| INF-039 | FALSE-NEGATIVE | Task 12 (ship-gate paragraph); Constraints lines 26 and 28 |
| INF-056 | FALSE-NEGATIVE | Constraints line 21 |
| INF-061 | FALSE-NEGATIVE | Task 7, then Task 8 (`Depends on: Task 7`) |
| INF-065 | FALSE-NEGATIVE | Task 3 (INV-008, INV-019), Task 4 (AC-10, AC-11), Task 6 (INV-011). The INV-015 id-equality check moves to the Task 12 observations. |
| INF-066 | FALSE-NEGATIVE | Constraints line 29; Task 19 acceptance |
| INF-068 | FALSE-NEGATIVE | Constraints line 21, but see T1-F2 |

## Findings

| id | Claim | Evidence (read) | Grade | Reason |
|---|---|---|---|---|
| T1-F1 | Existing tests pin the wording Tasks 12 and 15 rewrite, and no task edits them. | `tests/skills/test_issue_protocol.py:574` needs Wave 8 to hold `orca_worktree.py" launch --number <N> --source <D> --level <L>`. Line 887 needs `<L>` in Wave 8, lines 891-926 need the `- launched:` bullets, and lines 1362-1367 need Wave 8 to say "reports `already_launched` … launch nothing". `tests/skills/test_worker_contract.py:3710` needs "no brief has a level slot" in the duties, which Task 15 removes from `WORKER-CONTRACT.md:314`. `test_issue_protocol.py:722` needs "launch one agent" in SKILL.md (line 187). | Blocking (Missing) | Task 12 acceptance 1 says no launch instruction. The tests fail at the Task 12 and Task 15 checkpoints. Task 19's `uv run pytest` cannot pass. The plan fixed the same problem for `test_brief` (M-F8) but not here. |
| T1-F2 | Task 17 edits the guard in `src/` only, but two tests require the plugin copy to be byte-identical. | `tests/hooks/test_launch_level_guard.py:4750-4753` and `tests/hooks/test_launch_level_guard_l2_tokens.py:149-151`. `cmp` shows `plugins/superclaude/hooks/scripts/launch-level-guard.sh` identical to `src/` today. Constraints line 21 allows edits only under `src/superclaude/`, `tests/` and `docs/designs/`. | Blocking (Decision) | The fix needs a `plugins/` edit. That changes a named Constraint, and Task 19's whole-suite acceptance rests on it. |
| T1-F3 | Task 4 acceptance 1 cannot pass as written. | After the first successful `mark` the record is `start-reserved` at revision 2. A second `mark` gets `conflict` (Task 3's revision check) or a refused same-state move. `intent-exists` is reachable only when the record stayed `handed-off`, which is the crash case in Task 4 acceptance 3. | Blocking (Decision) | The check is a quoted AC-10. The H7 text in Task 15 and Task 6 acceptance 1 rest on it. |
| T1-F4 | `handoff-create` has no flags for the `worktree` object. | Task 5 lists `--repo --stage --level --outcome --reason --path --branch --match-key --claim-started-at`, the claim flags and the input paths. Task 1 requires `worktree.first_tab`, and Task 12 tells the claim to pass "the `worktree` status, `W-FIRST-TAB-LEFT`". Source 3.2.1 and INV-002 require `first_tab` to be recorded. | Blocking (Missing) | The claim cannot record `status`, `first_tab` or `warnings`, so the INV-002 behaviour is absent for the real caller. |
| T1-F5 | Task 13 acceptance cannot pass with its edit list. | Task 13 edits SKILL.md lines 35, 90, 92 and 136 and keeps "every other line". Lines 3, 17 and 187 ("launch one agent in it") and the output block at lines 131-132 and 162 still say the claim launches. | Blocking (Missing) | "No line of SKILL.md still says the claim launches" is unmet, and the Task 18 text test rests on it. |
| T1-F6 | Task 5 contradicts Tasks 1 and 2 on `claim_started_at`. | Task 5 text makes it required only for `ready`, while its acceptance omits only three flags. `handoff_id` includes it. Task 2 returns `already` for an existing id before rule L. | Medium | Failed records without it share one id. A later failure after a person settles the first is answered `already` and written nowhere (AC-7). |
| T1-F7 | The governed agent has no `Command:` lines, but contract liveness text relies on them. | `WORKER-CONTRACT.md:130` (S9), line 168 ("If all Command: lines are done, send worker_done") and lines 185-197 (resume note). Task 16 adds A4 and amends none of them. | Medium | A liveness nudge to a governed agent is vacuously true and can prompt a premature `worker_done`. |
| T1-F8 | Nothing can settle a record stuck at `start-reserved`. | Task 3 allows `handed-off` to `settled` only for `failed` or `blocked`. Source H9 says "a person decides" when there are zero or several Dispatches. | Medium | Rule L then blocks every later claim of that issue. |
| T1-F9 | The closed reason vocabularies are never listed. | Task 1 calls the outcome `reason` and `error_code` lists closed. Task 5 acceptance uses `--reason <code>`. No values appear in the plan or the spec. | Medium | An implementer must invent them, and the tests cannot pin them. |
| T1-F10 | Form defects. | Task 1 says "mirror" `ApprovalError`, but Task 5 makes `HandoffError` a subclass. Task 15 omits `Depends on: Task 8`, although H8 documents the `level` argument. Task 5 cites `test_launch_level_guard_worker.py:253`, which is the helper `_approvals_without_row`. Task 4 does not define the `start_intent_id` value. Task 1 acceptance 5 speaks of a "created" record before any create exists. | Note | No later step rests on any of these. |

No forward dependencies, no verification-only task, and no checkbox or numbered-line breaks were found. The other `file:line` citations checked out: `orca_worktree.py` (197, 477, 538, 865, 998, 1166-1201, 1779-1807, 1832, 1906, 1936-1950), `brief.py` (19, 49, 52, 79-80), `approval_record.py` (41, 235-298), `cli.py` (20-29, 37, 59, 114, 125), `WORKER-CONTRACT.md` (41, 262, 263, 309-316), the guard (445-459), the `claim.md` lines (99, 101, 122, 139, 143) and the SKILL.md lines (35, 90, 92, 136). A sample of the docs lines of Task 14 matched; not every one was opened.

## Best-practice grade

3 / 5. Met: dependency order, fixes for the Section 10 findings, closed refusals, partition and revision checks, and mostly correct citations. Missed: the plan ignores existing tests and the plugin mirror that pin the rewritten text (T1-F1, T1-F2), has one impossible acceptance check (T1-F3), and leaves two spec behaviours without a carrier (T1-F4, T1-F5).

## Risk surface

- A red suite at the Task 12 and Task 15 checkpoints, and again at Task 19, from the pinned wording in `test_issue_protocol.py` and `test_worker_contract.py` and from the plugin mirror.
- A worktree-facts hole: the claim cannot record `first_tab` or the worktree status through the CLI, so INV-002 stays unobserved.
- Start-burn or stuck records: an intent file with no way to settle, plus rule L, blocks the issue until someone edits files by hand.
- Unresolved coordinator-side assumptions: guard acceptance at stage `implement`, the claim's own terminal handle, and where the H4 count looks. The plan records these and does not decide them.
- Contract drift: the liveness and stall text and the "level `none` only" heading still describe `Command:` agents.

## Self-reported confidence

0.8. The agent opened the cited lines and the pinned tests, ran no test, and its `launch` and `Command:` greps may have missed other pins.
