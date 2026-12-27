# Issue 716: status of the 27 items

Source: `.dev/issues/716/accuracy-check.md` (checked at 46dd933c7). Paths re-checked in this checkout; listing in `./artifacts/t1-paths.log`.

| Item | Status | Evidence | Handled by |
|---|---|---|---|
| C1 | done | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, PR #1124 | nothing left |
| C2 | done | `tests/skills/test_coordinator_protocol.py`, issue #783 | nothing left |
| C3 | done in a smaller form | `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md`, PR #1139 | nothing left |
| C4 | done | `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh`, PR #1123 | nothing left here; issue #1141 is a follow-up |
| C5 | partly done | `src/superclaude/core/WORKER-CONTRACT.md`, issue #786 | Task 2 of this plan |
| C6 | done in a smaller form | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, PR #1187 | nothing left |
| C7 | done in a smaller form | `tests/issue_pipeline/test_start_fault.py`, PR #968, PR #1179 | nothing left |
| C8 | done in a smaller form | `src/superclaude/core/WORKER-CONTRACT.md`, PR #1177 | nothing left |
| C9 | done | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, PR #1017, PR #1029 | nothing left |
| C10 | dropped | issue #791 | nothing left |
| C11 | done | `src/superclaude/cli/sweep/classify.py`, PR #1135 | nothing left |
| C12 | partly done | `src/superclaude/core/WORKER-CONTRACT.md`, issue #793 | Task 3 of this plan |
| C13 | dropped | issue #794 | nothing left |
| C14 | dropped | issue #795 | Task 4 only removes old mentions |
| C15 | dropped | issue #796 | nothing left |
| C16 | dropped | issue #797 | Task 4 only removes old mentions |
| C17 | dropped | issue #798 | Task 4 only removes old mentions |
| C18 | done in a smaller form | `src/superclaude/core/WORKER-CONTRACT.md`, PR #1133 | nothing left |
| C19 | done | `src/superclaude/core/WORKER-CONTRACT.md`, PR #1219, PR #1307 | nothing left |
| C20 | done in a smaller form | `src/superclaude/core/WORKER-CONTRACT.md`, PR #1134 | nothing left |
| C21 | done in a smaller form | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, PR #1136 | nothing left |
| C22 | dropped | issue #803 | nothing left |
| C23 | dropped | issue #804 | nothing left |
| C24 | dropped | issue #805 | nothing left |
| C25 | done | `tests/skills/test_coordinator_protocol.py`, issue #806 | nothing left |
| C26 | done in a smaller form | `.github/PULL_REQUEST_TEMPLATE.md`, PR #1175 | nothing left |
| C27 | moved | issue #727 (tracked there; issue #808) | another issue (#727) |

Counts: done, in full or in a smaller form, 15 (C1, C2, C3, C4, C6, C7, C8, C9, C11, C18, C19, C20, C21, C25, C26); partly done 2 (C5, C12); dropped 9 (C10, C13, C14, C15, C16, C17, C22, C23, C24); moved 1 (C27).

## The three questions

Messages: msg_eac0be50ce58, msg_b824aa72290e, msg_d21de7200b11; first answer msg_242dfdf8711c.

- Placeholder steps: they move to issues 1158 (first version) and 1159 (full design). Answered by the coordinator's Decide step, not by the owner. Task 5 changes the ownership line.
- `--take` option: dropped by the Decide decision of 2026-12-27 (question q24, message msg_a8cab34d1b23). Nothing is built for it and no follow-up issue is filed.
- Home of the coordinator spec: the worker rules file and the coordinator skill, by the same decision. No follow-up issue is filed.
