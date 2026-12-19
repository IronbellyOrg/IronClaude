## Accuracy check for #1108

**Verdict:** current

Checked against `origin/integration` at 6edf3355e, and the pull requests merged since the issue was opened (60 merged after creation, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`stage_of_prompt` in `src/superclaude/cli/issue_pipeline/route_floor.py:205-214` treats a `Stage: <stage>. ` line in `launch-prompt.md` as proof of a `--stage` claim" | still true (function now at lines 206-215, regex `_STAGE_BLOCK` at line 94, used in `decide` at line 297 to return `not-applicable (stage)`) | `src/superclaude/cli/issue_pipeline/route_floor.py:94,206,297`; no rendered-marker check exists |
| 2 | M-01: one pytest run of eight files is not run as one command by any task | Not known yet (it concerns the plan package, not code on integration) | Not checked: the plan package is not in the code |
| 3 | M-02: "step 2a names the Feature complex row when type or complexity cannot be read" is not pinned by a wiring test | still true | Step 2a text is in `src/superclaude/skills/sc-issue-protocol/refs/claim.md:104`; `tests/skills/test_issue_protocol.py` has step 2a tests (lines 2593-2617) but no assertion on that clause (the only "cannot be read" hit is line 1073, a different rule) |
| 4 | M-03: a plan order sentence says `handoff-create` runs the check after every refusal, but most refusals are inside `handoff.create` | Not known yet (plan text, not code) | `handoff.py` has no `route_floor` reference found by grep; not checked further |
| 5 | M-04: step 4a of `refs/claim.md` keeps a "result line" that `route-floor check --json` does not print | still true | `refs/claim.md:109` still says "keep its `next_steps_sha256` and its result line"; #1181 touched claim.md but not this sentence |
| 6 | Minor: `test_handoff_create_makes_no_network_call` asserts only exit code 1 on the refusing call | still true | `tests/issue_pipeline/test_handoff_cli.py:443-455` ends at `assert ... .exit_code == 1` |
| 7 | "the route floor check runs in `launch` only (`orca_worktree.py:2013`)" and `cmd_enforce` checks only the stale prompt and the enforcement layers | still true (the call moved to line 2081) | `scripts/orca_worktree.py:2081` calls `route_floor_refusal` in `cmd_launch`; `cmd_enforce` at 2006-2044 calls only `stale_prompt` and `check_enforcement`; `WORKER-CONTRACT.md` H6 still runs `enforce` then `worker-start` |
| 8 | "Pull request ... 1107 (branch `clayphi/issue-1083`)" merged | still true | #1107 merged 2026-12-03T15:30:10Z |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1107 | Refuse a feature claim whose steps skip brainstorm and design | route floor code, claim.md, tests | The source of these follow-ups; merged without fixing the listed findings |
| #1125 | Approve amendment A5, open level full-submit | `cli/issue_pipeline/handoff.py`, `refs/claim.md`, `tests/issue_pipeline/test_handoff_cli.py` | Touches the same files; no listed finding fixed |
| #1130 | Stage-claim check, one Full meaning and corrected relaunch rule | `refs/claim.md`, `refs/chains.md`, `launch-prompt.md`, `tests/skills/test_issue_protocol.py` | Same files; the stage text of claim.md changed, so item 1 must re-check that text |
| #1149 | Correct stale A5 sentences | `refs/claim.md`, `WORKER-CONTRACT.md`, `tests/skills/test_issue_protocol.py` | Same files; no listed finding fixed |
| #1161 | Bind full-submit pushes to issue branch | `scripts/orca_worktree.py`, hooks, `tests/skills/test_issue_orca_worktree.py` | Edits the file of item 7 (line numbers moved); `cmd_enforce` unchanged in effect |
| #952 | Require fresh integration-protecting guard | `scripts/orca_worktree.py`, `launch-level-guard.sh` | Same file as item 7; line numbers moved |
| #1181 | Evidence-based claim estimate | `refs/claim.md`, `cli/estimate/` | Adds step 4b to claim.md; step 4a wording unchanged |

<!-- sc:issue:accuracy-check -->
