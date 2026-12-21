# Candidate fixes (Wave 3 step 4 index)

Written 2026-12-20T23:08Z. Cards: `tier1-hypothesis.md`, `tier2-root-cause-analyst-hypothesis.md`, `tier2-system-architect-hypothesis.md`, `tier2-quality-engineer-hypothesis.md`.

| # | Fix | Supporting agents | Verdict |
|---|---|---|---|
| F1 | Append `,state` to the existing Wave 6 and step 10(a) `gh pr view` reads; add a remote-branch read; helper `pr_open_ok(state, exit_status)` | Tier 1 | outlier: rewrites two pinned strings and two classification keys (`test_merge_guard_protocol.py:682-687,849-857`, `test_worker_contract.py:3472-3475,3536-3543`); the exit-status helper is fooled by a decoy ref (row 4) |
| F2 | New always-loaded SKILL.md bullet after the Wave 6 line; one new read of `state` and one `ls-remote` read; helper `pr_open_ok(state, exit_status)`; pointer step 10(d) in `conflict-mechanical.md`; `pr_not_open` into `HALT_REASONS`; docs rows | root-cause-analyst, system-architect | superseded: agrees with F3 on placement and scope, but its helper input (an exit status) is refuted by an observation (below) |
| F3 | Same placement as F2; helper `pr_open_ok(state, head_branch, remote_refs)` over the printed `ls-remote` lines, equality on `refs/heads/<branch>`; step 10(d) with its own reads; `HALT_REASONS`; run-log fields `pr_state` and `remote_branch` | quality-engineer | selected by measurement: one supporting card (revised after the live observation, `tier2-quality-engineer-revised-hypothesis.md`); same placement as F2, helper contract not fooled by the decoy |

## Resolution (an observation, not a debate)

The only disagreement that changes behaviour is the helper input. A local measurement in this run (`behaviour-definitions.md` row 4, git 2.47.3, `repro/test_repro_ls_remote_tail.py`) shows that with `refs/heads/fix/x` deleted and a decoy `refs/heads/refs/heads/fix/x` present, `ls-remote --exit-code origin refs/heads/fix/x` prints the decoy and exits 0. An exit-status helper (F1, F2) would call the deleted branch present. F3 compares the printed ref by equality and is not fooled. The converged variable was observed in this run, so Wave 4 (the adversarial debate) is skipped: there is one viable fix proposal, F3 plus the documentation rows of F2 (Error Handling row, `state-machine.md` sentence, `merge-guard.md` section 3 sentence, developer-guide sentence).

Cluster status for the proposal: one selected proposal (F3), not a consensus of the cards: F1 and F2 are superseded by the measurement. There is no `split-pending` cluster: the mechanism, a missing check, is read from source, and the two disputed primitive behaviours were observed in this run (row 4 and, for the head fields of a merged pull request whose branch is gone, `repro/live-merged-pr-observation.txt`, 2026-12-20T23:21:06Z). `adversarial_invoked` is false.

Carried to the report as design choices the plan must decide, with the evidence:

1. Placement: a new bullet after the Wave 6 line rather than an in-place edit (pins and keys listed under F1). The cost is that the check is prose that sits next to the pinned line; a pin test (the QE card) keeps it from being dropped.
2. Reads: `gh pr view <N> --repo "$REPO" --json state -q .state` and `git ls-remote origin "refs/heads/$HEAD_BRANCH"` with neither `--heads` (deprecated, row 3) nor `--exit-code` (fooled, row 4).
3. Stop code: the existing `pr_not_open`, no second code (story line 23); the halt event carries `pr_state` and `remote_branch` so a reader can tell the two causes apart.
