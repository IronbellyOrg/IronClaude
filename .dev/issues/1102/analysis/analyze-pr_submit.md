# pr-submit analysis for issue #1102

## Scope and method

Followed `/sc:analyze` at standard depth (no `--depth` override), covering `src/superclaude/pr_submit`, the command and protocol, associated tests and the named user guides. Source inspected with `git show origin/integration:<path>` and revision-qualified `git grep`, not the older Coordinator checkout. Revision: `6edf3355ef6b5769af343df9517d9745208374a4`.

Codegraph: index_state=fresh, checked_at=2026-12-04T05:34:30Z; degraded: graph:unlisted

Graph access is CLI only, so the command's floor of source inspection was used; the graph indexes this working tree, not necessarily the inspected remote revision. Auggie and codegraph MCP lookup tools are unavailable in this worker. No source edits, tests, live review runs or GitHub writes were performed.

## Discovery and architecture

The Python FSM is the deterministic decision engine. `fsm.py` declares defaults and the parser boundary, and uses those defaults in `SkillArgs`, `RunConfig`, and context fallback reads. `loop_guard.py` independently declares the same constants and supplies the arithmetic halt gate and `RoundCounter` default. The Markdown command and protocol orchestrate the real review, fix, push and re-review sequence, so changing only Python would leave the agent-facing instructions inconsistent.

Both round defaults remain 2 and both hard-cap declarations remain 5. The parser rejects values above 5, emits an error naming 5, accepts zero and rejects negative values. Monitor levels remain 0–3 with default 3; those levels govern permissions, not the number of repair cycles.

## Findings

| Severity | Finding | Impact and recommendation |
|---|---|---|
| Medium | Duplicated round defaults and caps across the Python FSM, loop guard, command and protocol. | Change the existing declarations together to default 4/cap 6; update the parser error and agent-facing documentation. No new abstraction is necessary for this small change. |
| Medium | The proposed live test calls the clamp a “silent-review fallback.” | This is not the current trigger. The clamp belongs to the Augment oversized-PR decline fallback (`refs/auggie-fallback.md`, sections 1 and 3; protocol Wave 6b). Silence instead marks reviewers absent or ends in `terminal_augment_no_response`. Keep the clamp and arrange an actual present reviewer to prove four repair rounds. |
| Low | Some component line references have drifted. | The flags guide's round option is now at line 182, not 179. Use section names or fresh line references during implementation. The implementation locations themselves still exist. |
| Low | Historical release checks deliberately pin the old behavior. | Assess `docs/testing/v5.0.0/user/D07-pr-submit.md` separately; do not rewrite recorded release evidence as though it tested the new defaults. |

## Fix approach

Update existing constants, parser error, command option/hint, protocol option and loop-guard reference, and current public guides. Preserve monitor permissions, attributed re-review counting, the `>=` gate, zero-budget mode, and the independent one-round decline fallback. Keep explicit smaller-budget tests and fixtures unless they purport to test the default or hard cap. Edit canonical distributable files only; development-copy synchronization remains a separate implementation step.

The related #1047 is an open merge-guard bug, not a duplicate budget request. It shares the same command and may affect a real review run, but its whole-run draft protection is not needed to change round limits and should not be bundled into this issue.

## Test plan

- Pin the no-override parser and configuration defaults to 4 and accept 6; reject 7 and larger with an error naming 6.
- Preserve explicit 0 and lower budgets, monitor 0–3 choices, and decline fallback cap-1 tests.
- Extend loop-guard coverage to prove four default cycles with residual findings and a sixth-cycle cap boundary, including clean exit before exhaustion. The existing 5-round edge case and fence-post matrix are relevant starting points.
- Record a disposable fork PR run with no `--max-rounds` override and sequential distinct verified findings. Verify the fourth fix push and final clean/default-exhausted result; record reviewer unavailability as blocked, not success. Do not confuse missing reviewer activity with an oversized-PR decline.
- Run the issue's stated full regression, lint and synchronization gates during implementation. None ran in this read-only analysis.

## Security, performance and uncertainty

No security defect or performance bottleneck was established by this scoped static pass. Increasing the budget authorizes more existing repair work, not new permissions. Live reviewer timing and the ability to obtain a fourth attributable re-review are not known yet; they are the principal acceptance-test uncertainty. This is one pr-submit subsystem with supporting documentation/tests, estimated at 6 hours including the live evidence work.
