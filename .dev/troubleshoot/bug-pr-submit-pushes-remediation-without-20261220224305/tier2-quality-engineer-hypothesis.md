# Hypothesis: the missing OPEN and branch-exists check should be one pure helper over the PR `state` and the exact `ls-remote` output line, run from one new SKILL.md bullet and one new conflict step, which leaves every pinned sentence untouched

**Agent**: troubleshoot-analyst, lens quality-engineer (edge cases and test design), run read-only.
**Tier**: 2
**Timestamp**: 2026-12-20T23:06:36Z (set by the parent on receipt; the worker had no clock reading)
**Cause class**: Other (a missing precondition check in prose plus its pure helper)
**Claim class**: `mixed`. The absence of the check is `static_defect`. The `ls-remote` matching behaviour is `runtime_behavior`.
**Evidence class**: `source_static`. The worker ran no test. The parent then measured the `ls-remote` tail match locally (behaviour-definition: row 4, `runtime_repro` for that one sub-claim).
**Verdict direction**: `AFFIRM` the Tier 1 root cause. The helper signature and the place of the text change.
**Consistency with docs**: conflicts, the same conflict Tier 1 found: `refs/merge-guard.md:157` promises a universal OPEN read, while SKILL.md:339 limits it to draft mode.
runs-in=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338 (Wave 6 pre-push head guard step, in prose) @ the agent session at monitor level 3
producer-citation-check: skipped, menu absent or empty

## Claim

The root cause is as Tier 1 says. The head guard reads fields that GitHub still returns for a merged PR whose branch is gone (behaviour-definition: row 1), and the only OPEN read is gated on draft mode (SKILL.md:339). Two design points change.

- Edit nothing that tests pin. Add one new SKILL.md bullet, one new conflict step 10(d) and one new helper.
- Make the helper take the PR `state`, the branch name and the printed `ls-remote` output, not an exit status. An exit status is the easier input to fool: behaviour-definition: row 4, measured by the parent, shows that a decoy ref `refs/heads/refs/heads/<branch>` makes the exit-code form report the deleted branch as present.

## Evidence

- `tests/pr_submit/test_merge_guard_protocol.py:682-687` pins `PREPUSH_SENTENCE`, which contains `--json headRefName,headRefOid,isCrossRepository`. Lines 849-857 require it to appear exactly once, inside the `- **Wave 6 (L3 only):**` line. Appending `,state` there breaks it. Inserting a separate bullet does not.
- `tests/skills/test_worker_contract.py:3299-3306` fails on any unclassified `gh pr` or `git add|commit|push|merge` line. Lines 5229-5233 fail on stale keys. The keys are whole stripped lines. The SKILL.md Wave 6 line is keyed at 3472-3475. The conflict-mechanical line `gh pr view <N> --repo "$REPO" --json headRefName,headRefOid,isCrossRepository` is keyed at 3536-3543. Tier 1 missed this file. Editing either line means rewriting a key. Adding new lines means two new keys.
- `tests/pr_submit/test_merge_guard_protocol.py:652-666` forbids `gh pr` and `gh api` on any SKILL.md line that contains `merge-guard` or `merge_guard`. The new bullet must not contain either string, so its title cannot say `--merge-guard`.
- `tests/pr_submit/test_static_grep.py:636-715` pins Wave 0 binding (641, unchanged) and slices Wave 6 up to `\n- **Wave 6b` (670-671), which would include a new bullet. Line 750 forbids the phrase "the fixes are still in your working tree" in that slice.
- `tests/pr_submit/test_conflict_sync_protocol.py:165-170` orders step 10(a), `merge_parent_ok`, `--is-ancestor`, "The deterministic core DECIDES" and `PUSH_LINE`. A step 10(d) between `--is-ancestor` and DECIDES keeps that order. Line 780 pins only `pr_head_ok(<local branch>, pre_push_sha,` inside the Wave 6 slice, which stays. Lines 629-645 ban `git config`, `git worktree`, `git rebase` and `git stash` in the refs, so the new text must avoid them.
- `tests/pr_submit/test_conflict_e2e.py:207` and `:314` call `pr_head_ok` on a view stub. They are unaffected.
- `tests/pr_submit/test_worktree_protocol.py:34` and `:93` check `pr_head_ok` in the binding section and the Wave 0 bullet. They are unaffected.
- `tests/pr_submit/test_merge_guard_scenarios.py:290-298`: `pre_push` returns True at once when `not self.active`. `test_merge_guard_scenarios.py:2474,2477` assert zero `set-draft-state.sh` calls in off mode, so `pre_push` must not change. `FakeGh` (`test_set_draft_state.py:37-83`) answers `pr view` with `view.json`, which holds `state`, and `fail_view` makes it exit 1 (line 42).
- `tests/skills/test_post_release_resolve.py:117-126` shows real `ls-remote` printing a branch named `refs/heads/refs/tags/v1.4.1`: in-repo evidence of tail matching.
- behaviour-definition: row 4 — measured by the parent in a temporary bare repository (git 2.47.3): with `refs/heads/fix/x` deleted and `refs/heads/refs/heads/fix/x` present, `ls-remote --exit-code origin refs/heads/fix/x` printed the decoy line and exited 0. The exit-code form is therefore fooled; the output-line form is not.
- `src/superclaude/pr_submit/conflicts.py:151-178`: `HALT_REASONS` has no `pr_not_open`. The only test touching it is the overlap pin at `tests/pr_submit/test_conflicts_core.py:1304-1314`, which a halt-only reason does not break.
- `src/superclaude/pr_submit/fsm.py:634-689` has `_SHA40`, `_BAD_BRANCH_NAMES` and the fail-closed style the helper reuses.
- behaviour-definition: row 1 (head fields are returned even for a deleted ref); row 3 (`--exit-code` exits 2 when no ref matches).

## Proposed Fix

One change in six parts. No pinned sentence is edited.

1. `fsm.py`, after `pr_head_ok`: `pr_open_ok(state, head_branch, remote_refs) -> bool`. It is True only when:
   - `state.strip() == "OPEN"`, and
   - `head_branch` is a str not in `_BAD_BRANCH_NAMES`, and
   - some line of `remote_refs` splits on the tab into a `_SHA40` full match and a ref equal to `"refs/heads/" + head_branch`.

   It compares by equality, never by regex, so branch characters cannot matter. Anything else is False. The text must avoid the whole words `gh` and `git`, in the docstring too (`test_static_grep.py:136-147`).
2. `conflicts.py`: add `"pr_not_open"` to `HALT_REASONS` (one line).
3. SKILL.md: one new bullet directly after the Wave 6 line (line 338). Its title is `- **Wave 6 open check (L3 only; runs with the draft guard on or off):**`. It must not contain `merge-guard` or `merge_guard`. It says, in order:
   - Run it immediately before `push_decision`, after the head and parent checks, for the Wave 6 fix push, a Branch B re-drive and the Wave 8 CI-fix push. The Tier 1 sync and Tier 2 merge pushes run step 10(d) of `refs/conflict-mechanical.md`.
   - Read `gh pr view <N> --repo "$REPO" --json state -q .state`.
   - Read `git ls-remote origin "refs/heads/$HEAD_BRANCH"`, as `git -C "$WT" ls-remote ...` under `--worktree`, with no `--heads` and no `--exit-code`.
   - Require `superclaude.pr_submit.fsm.pr_open_ok(<state>, HEAD_BRANCH, <output>)`. A failed or empty read counts as False.
   - On False, append `terminal_halted` with reason `pr_not_open` plus `pr_state` and `remote_branch` (a bool). Push nothing and write no push record. Tell the operator: "PR #<N> is <state> or its branch `<HEAD_BRANCH>` is no longer on origin. Nothing was pushed. This cycle's fixes are in local commit <target_sha>: open a new PR from it if you still want them."
   - A zero-edit cycle pushes nothing and skips the check, like the parent check.
4. `conflict-mechanical.md`: add `**Step 10(d). Open check.**` after step 10(c) and before the paragraph that starts "Every step 10 failure". Put the two reads in a fenced block: `gh pr view <N> --repo "$REPO" --json state -q .state` and `git ls-remote origin "refs/heads/<HEAD_BRANCH>"`. Require `pr_open_ok(...)`. The failure is `pr_not_open`, preceded by `sync_concluded{halted, reason: pr_not_open}` (as line 284 requires). Name the local merge commit. Add a row for `pr_not_open` to the reason table next to `sync_base_moved` (line 304). Change "three deltas ... head, parent, base ancestry" at line 156 to name the fourth.
5. `merge-guard.md` section 3: add one sentence saying the same check runs without the guard (see the Wave 6 open check). Keep `OPEN`, `pr_not_open`, "before `push_decision`" and `disabled`, which `test_merge_guard_protocol.py:172-177` pins.
6. Run `make sync-dev` and `make verify-sync`. A Glob found no plugin copy of this skill, only `src/` and `.venv`.

Tests, each by name:

- `tests/skills/test_worker_contract.py`: add two keys to `WRITE_VERB_CLASSIFICATION`. Both use `"gh pr"` and `"never-worker"`, with the standard pr-submit reason. One is for the new SKILL.md bullet's whole stripped line. The other is for `gh pr view <N> --repo "$REPO" --json state -q .state` in `conflict-mechanical.md`.
- `tests/pr_submit/test_pre_pr_checks.py` (pure):
  - `test_pr_open_ok_true_only_for_open_and_the_exact_branch_line`: `pr_open_ok("OPEN", B, f"{SHA}\trefs/heads/{B}\n")` is True, and `"OPEN\n"` is True.
  - `test_pr_open_ok_rejects_other_states`: parametrize `MERGED`, `CLOSED`, `open`, `""`, `None`, `"null"`, `True`, `1`, each False.
  - `test_pr_open_ok_rejects_unusable_ref_output`: parametrize `""`, `None`, `"\n"`, a `{B}-2` line, a `refs/heads/refs/heads/{B}` decoy, a `refs/tags/{B}` line, a bare `{B}` line, a 7-character sha, a space instead of a tab, and `"fatal: ..."`, each False.
  - `test_pr_open_ok_finds_the_exact_line_among_decoys`: a decoy line plus the real line is True.
  - `test_pr_open_ok_branch_names_are_compared_by_equality`: for `fix/a+b`, `fix/(x)`, `fix/a.b`, `a$b`, `a{b}`, `a|b`, the matching line is True and a line for `fix/a` is False. For `""`, `"null"`, `"HEAD"` and `None`, even a matching line is False.
  - `test_merged_pr_with_deleted_branch_passes_head_guard_but_not_open_check`: `pr_head_ok(BRANCH, SHA, BRANCH, SHA, False) is True` and `pr_open_ok("MERGED", BRANCH, "") is False`.
- New file `tests/pr_submit/test_pr_open_check.py`. It uses `make_repos` from `test_conflict_scripts.py:161-200`, with git called via `subprocess` and `repos.env`:
  - `test_real_origin_present_then_deleted`: push `pr:fix/x`. Then `ls-remote origin refs/heads/fix/x` has returncode 0 and `pr_open_ok("OPEN","fix/x",out)` is True. After deleting the branch on origin, the output is empty, returncode is 0 and the helper is False.
  - `test_tail_match_decoy_is_not_the_branch`: push a decoy `HEAD:refs/heads/refs/heads/fix/x` and delete the real branch. Assert `"refs/heads/refs/heads/fix/x" in out` and that the helper is False. (Measured by the parent: the decoy line is printed and the exit-code form returns 0.)
  - `test_unreachable_origin_gives_empty_output`: remove the origin directory; the return is nonzero, stdout empty and the helper False.
  - `test_pr_not_open_is_a_conflict_halt_reason_not_a_report_reason` (checks `conflicts.HALT_REASONS`).
  - Static pins on the new SKILL.md bullet, which must:
    - be the only line starting `- **Wave 6 open check`;
    - sit after the `- **Wave 6 (L3 only):**` line and before `\n- **Wave 6b`;
    - contain `pr_open_ok(`, `--json state`, `--repo "$REPO"`, `git ls-remote origin "refs/heads/$HEAD_BRANCH"`, ``reason `pr_not_open` ``, ``before `push_decision` ``, `Wave 8`, `Branch B`, `zero-edit`, `git -C "$WT"` and `local commit <target_sha>`;
    - not contain `--heads`, `--exit-code`, `merge-guard`, `merge_guard` or `the fixes are still in your working tree`.
  - Static pins on `conflict-mechanical.md`:
    - `**Step 10(d). Open check.**` lies between `--is-ancestor` and "The deterministic core DECIDES", which comes before `PUSH_LINE`.
    - It has a fenced `git ls-remote origin "refs/heads/<HEAD_BRANCH>"` and the `| `pr_not_open` |` row.
- `tests/pr_submit/test_merge_guard_scenarios.py`, smallest driver change:
  - Add the kwarg `branch_present=True` to `Guarded.__init__`, stored as an attribute.
  - Add a method `open_check(self)`. It does not read `self.active`.
    - It calls the fake `gh` with `pr view <PR> --repo <REPO> --json state`, parses the `state` on returncode 0 and otherwise uses None.
    - It builds `refs = f"{HEAD}\trefs/heads/{BRANCH}\n" if self.branch_present else ""`.
    - If `pr_open_ok(state, BRANCH, refs)` is False, it appends `terminal_halted` with `reason="pr_not_open"`, `pr_state=state` and `remote_branch=bool(refs)`, and returns False. Otherwise it returns True.
  - `test_open_check_halts_a_merged_pr_with_a_deleted_branch_in_every_guard_mode`, parametrized over `(mg.GuardMode.DRAFT, 3)` and `(mg.GuardMode.OFF, 3)` with `state="MERGED"` and `branch_present=False`:
    - `pr_head_ok(BRANCH, HEAD, BRANCH, HEAD, False)` is True.
    - `open_check()` is False.
    - The only `terminal_halted` has reason `pr_not_open`, `pr_state == "MERGED"` and `remote_branch is False`.
    - `push_decision`, `push_initiated` and `push_completed` are not in `run.types()`.
    - In off mode `run.script_calls == []`.
  - `test_open_check_matrix`: `(OPEN, present)` passes. `(OPEN, absent)`, `(CLOSED, present)`, `(MERGED, present)` and `(CLOSED, absent)` halt. Run it for both modes.
  - `test_open_check_fails_closed_when_the_state_read_fails`: `fake_gh.flag("fail_view")` makes the check False and `pr_state is None`.
  - `test_open_check_stops_a_crash_redrive`: call `push_start("fix-1")`, then set `state="MERGED"` and `sync()`. `open_check()` is False and there is no `push_completed`.

Existing tests that need an update with this design: none in `tests/pr_submit`, and two new keys in `test_worker_contract.py`. If a later author chose to edit the pinned sentences instead, the pins to rewrite would be `test_merge_guard_protocol.py:682-687`, the key at `test_worker_contract.py:3472-3475`, the key at 3536-3543 and the Wave 8a key at 3464-3467.

## Confidence

Self-reported confidence: 0.65, capped because the claim is `runtime_behavior` with `source_static` evidence (the parent's later measurement covers the `ls-remote` sub-claim only).

- Evidence grounding: 1.0. Every cited line was Read by the worker.
- Runtime check: 0.5. The worker executed nothing; the parent's local measurement (row 4) covers the tail-match sub-claim only. The proposed real-git tests are not yet run.
- Symptom coverage: 0.5. It covers merged, closed, deleted-branch and unreadable-read cases. No live PR was read.
- Reproducibility fit: 0.5. The driver models the prose, not the agent.
- Fix directness: 1.0. It adds one helper, one bullet, one step and no pinned edits.
- Domain coherence: 1.0. It follows the pure-helper and prose-read pattern.

## Risks

- A fix touching `SKILL.md:338` or `conflict-mechanical.md:161` in place breaks four pins and keys listed above.
- Any new SKILL.md line that contains `merge-guard` and `gh pr` fails `test_merge_guard_protocol.py:660-661`.
- The new bullet sits next to the Wave 6 line, not inside it, so an agent could skip it. The existing draft-mode bullet at SKILL.md:339 already works this way. The static pins make the wording hard to drop.
- `fsm.py` must stay free of the words `gh` and `git`.
- A network blip halts the run. Recovery is `--pr <N>`, and that direction is safe.
- The helper cannot tell "branch gone" from "read failed". Both stop, so this is deliberate.

## If I'm wrong, it's probably because...

git does not tail-match across the `refs/heads/` prefix. (The parent's measurement, row 4, says it does on git 2.47.3; an older or newer git could differ, in which case the exit-status alternative would also be adequate.)

## Falsification standard

Run `uv run pytest tests/pr_submit/test_pr_open_check.py -q`. Expected: all pass, with the decoy `ls-remote` printing the decoy line. If the merged-PR scenario test still sees a `push_initiated` after the change, or the existing suites fail on a pin named above, the design is wrong.

## Evidence classification

- **Claim class**: `mixed`. The missing check is static. The `ls-remote` matching is runtime behaviour, now measured (row 4).
- **Evidence class**: `source_static` for the absence; `runtime_repro` (local, parent-run) for the tail match.
- **Runtime check performed?**: partly — the parent measured `ls-remote` in a temporary bare repository. The proposed tests were not run.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- Exit-status helper `pr_open_ok(state, exit_int)` (Tier 1). Its tests are simplest. It trusts `--exit-code` and an agent-read status, and tail matching defeats it (row 4).
- Edit the pinned head-guard sentence in place, with `,state`. It is more tightly bound to the push but forces rewrites of the pins and keys above.
- Reuse `scripts/set-draft-state.sh --read`. It avoids a new `gh` line, but it makes script calls in off mode, which `test_merge_guard_scenarios.py:2474` says must be zero.
- Also compare the remote tip with `pre_push_sha`. Rejected as extra scope: `pr_head_ok` already compares GitHub's oid, and origin rejects a push that is not a fast-forward.

## Grounding gaps

- The worker executed nothing; the proposed tests are text. Pending: the `test_pr_open_check.py` run and the full `tests/pr_submit` and `tests/skills/test_worker_contract.py` suites.
- The `ls-remote` output format (`<oid><TAB><ref>` per line) and the empty-output-on-no-match behaviour without `--exit-code` were observed by the parent in git 2.47.3 (row 4); only the `--exit-code` status has a fetched page row (row 3).
- That `gh pr view --json state -q .state` prints `OPEN` is supported in-repo by `scripts/set-draft-state.sh:108` and `:156` and by `sc-release-testing-protocol/scripts/promote.sh:233`. It is not separately fetched (row 2 lists only the field name).
- The worker did not check how many `gh` calls the `test_conflict_e2e.py` tests assert, so adding step 10(d) to the e2e helper is left out of this change.
- The codegraph index was stale and was not used. Diagnosability verdict: partial (see Tier 1 card). Adding `pr_state` and `remote_branch` to the halt event closes the "no event records state at push time" gap.
