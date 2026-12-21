# Hypothesis: the remediation push has no PR-state or remote-branch check outside `--merge-guard draft`, and the head guard cannot see a merged PR

**Agent**: root-cause-analyst (run as troubleshoot-analyst, read-only)
**Tier**: 1
**Timestamp**: 2026-12-20T22:55:53Z (set by the parent from `date -u`; the worker supplied only the date)
**Cause class**: Other (a missing precondition check in the protocol text and its pure helpers, not a coding slip)
**Claim class**: `static_defect` — the absence of any OPEN or branch-exists check on the off-mode path is visible by reading the source. The behaviour of live GitHub is not part of this claim.
**Evidence class**: `source_static` — the source lines below were re-Read by the worker. The executed model-driver output is cited as supporting evidence only.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts — `refs/merge-guard.md:157` promises the OPEN read "applies whatever the guard phase is ... and at every ordinal that reaches the push". `SKILL.md:339` limits it to "L3 with `--merge-guard draft` only", and `merge_guard.py:488-490` makes the guard inert in off mode.

## Claim

The only check that a pull request is OPEN before a remediation push lives in the merge guard, and that guard does nothing with `--merge-guard off` (`mode_off`). The pre-push head guard reads only `headRefName,headRefOid,isCrossRepository`. GitHub still returns those fields for a merged PR whose branch was deleted, so `pr_head_ok` passes and the push reaches an obsolete branch. Nothing checks that the head branch still exists on the remote. The same gap is in the CI repair push and in the Tier 1 sync and Tier 2 merge push in `conflict-mechanical.md`.

## Evidence

- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338` — the pre-push head guard re-reads `--json headRefName,headRefOid,isCrossRepository` and requires `pr_head_ok(...)` and `headRefName == HEAD_BRANCH`. There is no `state` field and no remote-branch read.
- `SKILL.md:339` — the heading is "Wave 6 merge guard (L3 with `--merge-guard draft` only)". Only here must the read "show the PR `OPEN`, otherwise append `terminal_halted` with reason `pr_not_open`".
- `SKILL.md:342` — "An L3 CI push runs the Wave 6 pre-push head guard and push triad". It inherits the same gap.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:153-159` — section 3 says the OPEN read applies "whatever the guard phase is, including `disabled`". This disagrees with `SKILL.md:339` and with the ref being loaded only in draft mode.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156-164` — step 10(a) repeats the same three-field read. It has no `state` and no remote-branch check, and failure maps only to `sync_head_mismatch`.
- `src/superclaude/pr_submit/fsm.py:638-689` — `pr_branch_ok` and `pr_head_ok` are pure string checks over names, commit ids and the cross-repo flag. They take no PR state and no remote-branch evidence.
- `src/superclaude/pr_submit/merge_guard.py:488-495` and `515-516` — `_inert` returns `"mode_off"` for OFF, and `engage_decision` returns NOOP at row 1 (lines 507-509) before it reaches the `read.state != "OPEN"` row that yields `pr_not_open`.
- `tests/pr_submit/test_merge_guard_scenarios.py:290-298` — the driver's `pre_push` returns True at once when `not self.active`. This mirrors the written protocol for off mode.
- behaviour-definition: row 1 — GraphQL `PullRequest`: `headRefName` and `headRefOid` are returned "even if the ref has been deleted". The head fields therefore cannot reveal a merged PR or a deleted branch.
- behaviour-definition: row 3 — `git ls-remote --exit-code` exits 2 when no matching ref is found. This is what the new branch check keys on.
- Executed output, recorded in `tier1-observation.md` ("Executed observation"): `uv run pytest .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/test_repro_unchecked_state.py -q -p no:cacheprovider -o pythonpath=.` gave `3 passed in 0.65s`.
  - `pr_head_ok("fix/x", "a"*40, "fix/x", "a"*40, False)` is `True`.
  - `Guarded(mode=OFF, ordinal=3, state="MERGED").pre_push()` is `True`, with no `terminal_halted` event and `script_calls == []`.
  - In draft mode the same driver writes `terminal_halted` with reason `pr_not_open`.
  - This output comes from a model of the written protocol, not from the agent or a live PR.

## Proposed Fix

Add one pure helper `pr_open_ok(state, branch_exit_status) -> bool` next to `pr_head_ok` in `fsm.py`. It returns True only when `state == "OPEN"` and the branch exit status is the int `0`. It fails closed on `None`, `"null"`, bools, exit 2 (branch gone) and any other value (read failed). Its text must contain no `gh` or `git` word, including the docstring (restriction 1).

Then change the protocol text so every remediation push runs it, whatever `--merge-guard` says:

- In the Wave 6 pre-push head guard, add `state` to the existing read: `--json headRefName,headRefOid,isCrossRepository,state`.
- Also read the remote branch with `git ls-remote --exit-code origin "refs/heads/$HEAD_BRANCH"`, with no `--heads`.
- Require `pr_open_ok(state, <exit status>)`. On False or an unreadable read, append `terminal_halted` with reason `pr_not_open`. Push nothing, write no push record, and report the local commit `<target_sha>`.
- Place the check after the `pr_head_ok` requirement and before the `push_parent_ok` step, so the existing ordering test keeps passing.
- Apply the same step in `conflict-mechanical.md` step 10(a), reusing `pr_not_open` there too (no second code).
- Keep the `--repo "$REPO"` flag on every `gh` call.
- Reword `refs/merge-guard.md` section 3 so it points at this universal check rather than promising it for a guard that is off.
- Leave the draft-mode read at `SKILL.md:339` in place. It is a harmless duplicate, and removing it is out of scope.

Files to change:

- `src/superclaude/pr_submit/fsm.py`
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` (only if it lists the helpers, and it must also avoid the `gh` and `git` words)
- After the edits, run `make sync-dev`, plus the plugin mirror if one exists.

Tests:

- Existing: `tests/pr_submit/test_static_grep.py` (lines 136-147, the no-`gh`/`git` rule; 107-133, the `--repo` rule; 641 and 674-681, the pins).
- Existing, update: `tests/pr_submit/test_merge_guard_protocol.py:684-685` quotes the read with a closing backtick right after `isCrossRepository`. It must be updated to the new field list. `tests/pr_submit/test_conflict_sync_protocol.py:780` needs a check, since the worker did not read its quoted string.
- New in `tests/pr_submit/test_pre_pr_checks.py`: a merged PR with a deleted branch passes `pr_head_ok(BRANCH, SHA, BRANCH, SHA, False)` but `pr_open_ok("MERGED", 2)` is False. Also cover `("CLOSED", 0)`, `("OPEN", 2)`, `("OPEN", 1)`, `("OPEN", None)`, `(None, 0)`, `("OPEN", True)` as False, and `("OPEN", 0)` as True.
- New in `tests/pr_submit/test_merge_guard_scenarios.py`: with `mode=OFF`, `ordinal=3` and a MERGED PR, the driver must halt with `pr_not_open` and push nothing. This is acceptance item 2.
- New static pins: `SKILL.md` Wave 6, the CI-push sentence and `conflict-mechanical.md` step 10(a) each contain `pr_open_ok(`, `state` and `pr_not_open` before the push. Neither is conditioned on `--merge-guard`.

## Confidence

Self-reported confidence: 0.78

Per-dimension self-assessment:
- Evidence grounding: 1.0 — every cited line was re-Read by the worker, and the behaviour rows are fetched.
- Runtime check: 0.5 — for the static part it inherits Evidence grounding. The executed driver run (3 passed) shows only what the written protocol asks for, not live GitHub or the agent, so no more than 0.5.
- Symptom coverage: 0.5 — the mechanism fits "a fix reaches a merged PR's obsolete branch". The PR 368 incident was not checked, and no live PR was read.
- Reproducibility fit: 0.5 — the model driver reproduces the off-mode gap deterministically. No failing run exists to compare against.
- Fix directness: 1.0 — one helper, one extra read per push site, and the existing stop code.
- Domain coherence: 1.0 — it follows the existing pure-helper pattern, with the read in prose and a pure decision in `fsm.py`.

## Risks

- Appending `,state` breaks the pin at `tests/pr_submit/test_merge_guard_protocol.py:684`, and possibly the sync pin at `test_conflict_sync_protocol.py:780`. Both must be edited in the same change.
- A helper that mentions `gh` or `git` fails `test_static_grep.py:136-147`.
- Treating "branch read failed" as a stop could halt on a network blip. The operator's recovery is to re-run with `--pr <N>`, and that is the safe direction.
- Cross-repository PRs (a head on a fork) never reach the push at L3, because `pr_head_ok` rejects them. A `git ls-remote` against `origin` is therefore valid for every push that can happen.
- The two protocol copies, the head guard in `SKILL.md` and the one in `conflict-mechanical.md`, can drift. Both need the same wording.

## If I'm wrong, it's probably because...

The agent already refuses to push a merged PR through some path the worker did not read, for example an earlier Wave 0 or resume gate. That would make the gap narrower than claimed.

## Falsification standard

Two things would prove this wrong. First, a Grep of `pr_not_open` across `SKILL.md` and the refs finding a PR-state read on the off-mode path before the push. Second, a live `gh pr view <N> --repo IronbellyOrg/IronClaude --json headRefName,headRefOid,isCrossRepository,state` on a merged PR with a deleted branch returning null or an error for the head fields. Then `pr_head_ok` would already fail closed. The second probe is proposed text only and has not been run. After the fix, the new off-mode MERGED scenario test must halt with `pr_not_open` and `script_calls` must record no push.

## Evidence classification

- **Claim class**: `static_defect` — the missing check is a source-level absence.
- **Evidence class**: `source_static` — source Read with cited lines. The executed driver output is supporting, not primary.
- **Runtime check performed?**: yes, for the model only — a driver test that mirrors the protocol prose, not a live push or live `gh`.
- **If REFUTE verdict, coverage statement**: Not applicable — the verdict is AFFIRM.

## Alternatives considered

- Put the OPEN check inside `evaluate_push_decision` (`fsm.py:220-251`). Rejected: it takes ordinal, validation, human decision, round counter and edit count only, and adding a state input widens a function with many callers.
- Make the draft-mode guard always load. Rejected: `--merge-guard off` is the documented supported path (`docs/user-guide/flags.md:228-235`), and the guard does more than the OPEN check.
- Add a second stop code for a missing branch. Rejected: restriction 3 says to reuse `pr_not_open`.

## Grounding gaps

- No live PR was read and nothing was pushed. The PR 368 incident in the issue is unverified.
- That `gh pr view --json state` returns the string `OPEN` for an open PR was not separately fetched. Row 2 confirms only that the field exists.
- That `gh`'s `headRefName` is the same field as the GraphQL one is an inference, noted in `behaviour-definitions.md`.
- `producer-citation-check: skipped, menu absent or empty` (`producers.md` has no rows, observation-kind trace).
- Diagnosability verdict: partial — see `/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/diagnosability-context.md`. No event records the PR state or branch presence at push time. This hypothesis therefore rests on source and the model driver, not on a captured failing run.
- Context7 had no quota, so the behaviour rows came from page fetches.
- The worker did not read the full text of `test_conflict_sync_protocol.py:780` or `refs/state-machine.md`.
- The codegraph index was stale and was not used. One grep for `ls-remote` under `src/superclaude` found it only in release and post-release skills and a launch guard script, not in the pr-submit protocol, so no existing branch-exists check was found.
