# Hypothesis: the missing OPEN and branch-exists check should be one pure helper over the PR state word and the printed ls-remote lines, run from one new SKILL.md bullet and one new conflict step, with every pinned sentence left untouched

**Agent**: troubleshoot-analyst, lens quality-engineer (edge cases and test design), run read-only. Revision of tier2-quality-engineer-hypothesis.md.
**Tier**: 2
**Timestamp**: 2026-12-20T23:30:46Z (set by the parent on receipt; the worker had no clock; its newest input was 2026-12-20T23:21:06Z)
**Cause class**: Other (a missing precondition check in prose, plus its pure helper)
**Claim class**: `mixed`. The absence of the check is `static_defect`. "GitHub still returns the head fields for a merged PR whose branch is gone" and "ls-remote tail-matches a decoy ref" are `runtime_behavior`.
**Evidence class**: `runtime_repro` for the head-fields claim (observed on pull request 1556, 2026-12-20T23:21:06Z), for the bare state word (observed 2026-12-20T23:30:53Z) and for the tail-match claim (measured, row 4, git 2.47.3); `source_static` for the absence of the check.
**Verdict direction**: `AFFIRM` the Tier 1 root cause, the helper signature and the place of the text change.
**Consistency with docs**: conflicts. `refs/merge-guard.md:157` promises an OPEN read "whatever the guard phase is", while `SKILL.md:339` limits it to draft mode.
runs-in=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338 (Wave 6 pre-push head guard step, in prose) @ the agent session at monitor level 3
producer-citation-check: skipped, menu absent or empty

All files named `repro/...` or `*.md` without a path are under /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/.

## Claim

The head guard reads only fields GitHub keeps returning for a merged pull request whose branch was deleted, so it cannot see either condition, and the only OPEN read is limited to draft mode (SKILL.md:338-339). Pull request 1556 on the fork is the issue's case on real data: MERGED, head fields still returned, branch gone from origin. The fix is one pure helper `pr_open_ok(state, head_branch, remote_refs)`, one new SKILL.md bullet after the Wave 6 line, one new step 10(d) in `refs/conflict-mechanical.md`, and `pr_not_open` added to `HALT_REASONS`. The helper takes the printed ls-remote lines, not an exit status, because a decoy ref makes the exit status say "present" for a deleted branch (row 4).

## Evidence

- E1 `source_citation` (`source_static`): `SKILL.md:338` re-reads `--json headRefName,headRefOid,isCrossRepository`, with no `state` and no remote-branch read. `SKILL.md:339` has the only OPEN read, headed "(L3 with `--merge-guard draft` only)". `refs/conflict-mechanical.md:156-164` is the same read at step 10(a). `fsm.py:665-689` (`pr_head_ok`) compares branch names, the cross-repo flag and two 40-hex ids, nothing else. `conflicts.py:151-178` (`HALT_REASONS`) has no `pr_not_open`.
- E2 `live_observation` (`runtime_repro`, read-only, parent-run, 2026-12-20T23:21:06Z), `repro/live-merged-pr-observation.txt`:
  - Pull request 1556: `"state":"MERGED"`, `headRefName` `clayphi/issue-1472`, `headRefOid` `8337fa9dfd3185eac3330c16965f4744154787b5`. `ls-remote origin refs/heads/clayphi/issue-1472` printed nothing. This is the issue's case.
  - Pull request 1559: MERGED, head fields returned, branch `ironbelly/ember-seat-5c` still on origin at `2e6168b6e4f57fd6d38984107818c1daf8d3d500`. Only the state read catches this one.
  - The ls-remote exit status was not captured at that run (see E7).
- E3 `measurement` (`runtime_repro`, local temporary bare repository, git 2.47.3, no network), `repro/ls-remote-measure.txt`, run between 23:06Z and 23:07Z (no clock reading at the run), 1 passed:
  - Branch present: line `<oid>\trefs/heads/fix/x`, rc 0.
  - Deleted, nothing else: empty output, rc 0 plain and rc 2 with `--exit-code`.
  - Deleted with decoy `refs/heads/refs/heads/fix/x` present: the decoy line is printed, rc 0 even with `--exit-code`.
  - `tests/skills/test_post_release_resolve.py:117-126` asserts the same tail match for a tag pattern.
- E4 `executed_reproducer` (`runtime_repro` of the protocol model, not the agent), `tier1-observation.md` "Executed observation": `test_repro_unchecked_state.py` 3 passed in 0.65s. `pr_head_ok("fix/x","a"*40,"fix/x","a"*40,False)` is True. The off-mode driver `pre_push()` is True with no `terminal_halted` and `script_calls == []`. The draft-mode driver with MERGED writes `pr_not_open`. `pr_head_ok` was executed on same-shape synthetic values, not on the live 1556 values; for those, `fsm.py:674-689` is plain string equality, so True follows from reading.
- E5 behaviour rows (behaviour-definitions.md): row 1 (head fields returned even after deletion; doc text, now also observed live in E2), row 2 (`state` is a `gh pr view --json` field), row 3 (`--exit-code` exits 2 on no match), row 4 (tail match, E3).
- E6 pins that shape the fix (all re-read by the worker):
  - `tests/pr_submit/test_merge_guard_protocol.py:682-687` pins `PREPUSH_SENTENCE`; `:849-857` requires it exactly once inside the `- **Wave 6 (L3 only):**` line and `"merge guard"` absent from that line.
  - `:652-666`: any SKILL.md line with `merge-guard` or `merge_guard` may not contain `gh pr` or `gh api`; the file may not contain `src/superclaude` or a second python fence.
  - `:172-177` pins `OPEN`, `pr_not_open`, "before `push_decision`" and `disabled` in `merge-guard.md` section 3.
  - `tests/skills/test_worker_contract.py:3242-3245` and `:3275-3295` build each key as the whole stripped line plus the verbs found, joined with `+`; `:3299-3306` fail on an unclassified hit and `:5229-5234` on a stale key. The Wave 6 key is at `:3472-3475` (verbs `git add+git commit+gh pr+git push+gh api`), the Wave 8a key at `:3464-3467`, the conflict-mechanical key at `:3536-3543` (verb `gh pr`).
  - `tests/pr_submit/test_static_grep.py:107-133` requires `--repo` on every gh line; `:136-147` bans the whole words `gh` and `git` in core-pure files; `:670-673,750` slice Wave 6 up to `\n- **Wave 6b` and ban "the fixes are still in your working tree".
  - `tests/pr_submit/test_conflict_sync_protocol.py:162-170` orders step 10(a), `merge_parent_ok`, `--is-ancestor`, DECIDES, `PUSH_LINE`; `:629-645` bans `git config`, `git worktree`, `git rebase`, `git stash` in the refs; `:777-783` pins fragments in the Wave 6 slice.
  - `tests/pr_submit/test_conflicts_core.py:1304-1314` pins the overlap of report and halt reasons, which a halt-only reason keeps.
- E7 `live_observation` (`runtime_repro`, read-only, parent-run, 2026-12-20T23:30:53Z and 23:30:58Z), `repro/live-state-word-observation.txt` (added by the parent after the worker returned, in answer to the worker's own falsification probe): `gh pr view 1556 --repo IronbellyOrg/IronClaude --json state -q .state` printed the bare word `MERGED` and a newline; the same read on open pull request 1563 printed `OPEN` and a newline; `ls-remote origin refs/heads/clayphi/issue-1472` exited 0 with no output, and exited 2 with `--exit-code`. So the bare word the helper compares is what live `gh` prints, and the deleted branch of 1556 behaves as row 3 says.

## Proposed Fix

One change in six parts. No pinned sentence is edited.

1. `fsm.py`, after `pr_head_ok` (line 689): `pr_open_ok(state, head_branch, remote_refs) -> bool`. True only when `state` is a str with `state.strip() == "OPEN"`, `head_branch` is a str not in `_BAD_BRANCH_NAMES` (`fsm.py:635`), `remote_refs` is a str, and some line splits on `"\t"` into exactly two parts, the first a `_SHA40` full match (`fsm.py:634`) and the second equal to `"refs/heads/" + head_branch`. It compares by equality, never by regex. Anything else is False. No `gh` or `git` words, docstring included.
2. `conflicts.py`: add `"pr_not_open"` to `HALT_REASONS` (one line).
3. SKILL.md: a new bullet on its own line right after the Wave 6 line (line 338), titled `- **Wave 6 open check (L3 only; runs with the draft guard on or off):**`.
   - The title and body must not contain `merge-guard`, `merge_guard`, `merge guard`, `src/superclaude`, `--heads`, `--exit-code`, or the phrase "the fixes are still in your working tree".
   - Its only write-verb word is `gh pr view`, so its classification key has verb `gh pr`. It must not say `git push`, `git add`, `git commit`, `git merge` or `gh api`.
   - It runs immediately before `push_decision`, after the head and parent checks, for the Wave 6 fix push, a Branch B re-drive and the Wave 8 CI-fix push.
   - It reads `gh pr view <N> --repo "$REPO" --json state -q .state` and `git ls-remote origin "refs/heads/$HEAD_BRANCH"` (as `git -C "$WT" ls-remote ...` under `--worktree`), and requires `superclaude.pr_submit.fsm.pr_open_ok(<state>, HEAD_BRANCH, <output>)`. A failed or empty read is False.
   - On False it appends `terminal_halted` with reason `pr_not_open` plus `pr_state` and `remote_branch` (a bool), pushes nothing and writes no push record. It tells the operator: "PR #<N> is <state> or its branch `<HEAD_BRANCH>` is no longer on origin. Nothing was pushed. This cycle's fixes are in local commit <target_sha>: open a new PR from it if you still want them."
   - A zero-edit cycle pushes nothing and skips the check.
4. `refs/conflict-mechanical.md`: add `**Step 10(d). Open check.**` after step 10(c) (line 177) and before "Every step 10 failure" (line 179), with the two reads in a fenced block. Failure is `pr_not_open`, preceded by `sync_concluded{halted, reason: pr_not_open}` (line 284). Name the local merge commit. Add a `| `pr_not_open` |` row next to `sync_base_moved` (line 304). Change "three deltas ... head, parent, base ancestry" (line 156) to four.
5. `refs/merge-guard.md` section 3: add one sentence that the same check runs without the guard. Keep the four pinned tokens.
6. `make sync-dev`, then `make verify-sync`.

Tests (names as before unless marked):

- `tests/skills/test_worker_contract.py`: two new keys, both verb `gh pr`, `never-worker`, standard reason: the whole stripped new SKILL.md bullet, and `gh pr view <N> --repo "$REPO" --json state -q .state` in `conflict-mechanical.md`.
- `tests/pr_submit/test_pre_pr_checks.py` (pure):
  - `test_pr_open_ok_true_only_for_open_and_the_exact_branch_line`, `..._rejects_other_states` (`MERGED`, `CLOSED`, `open`, `""`, `None`, `"null"`, `True`, `1`), `..._rejects_unusable_ref_output` (`""`, `None`, `"\n"`, a `{B}-2` line, a decoy line, `refs/tags/{B}`, a bare `{B}`, a 7-character sha, a space instead of a tab, `"fatal: ..."`), `..._finds_the_exact_line_among_decoys`, `..._branch_names_are_compared_by_equality`.
  - NEW, replaces the synthetic merged test: `test_live_merged_pr_1556_passes_head_guard_but_not_open_check`. It uses the captured values (branch `clayphi/issue-1472`, oid `8337fa9d...`, empty ls-remote) and asserts `pr_head_ok(...)` is True and `pr_open_ok("MERGED", branch, "")` is False.
  - NEW: `test_live_merged_pr_1559_with_branch_present_still_halts_on_state`. It feeds the captured line `2e6168b6...\trefs/heads/ironbelly/ember-seat-5c` with state MERGED and asserts False.
  - NEW: the measured decoy line `5ad93b4d...\trefs/heads/refs/heads/fix/x` with state OPEN and branch `fix/x` is False.
  - Each fixture cites its capture file and timestamp in a comment.
- NEW file `tests/pr_submit/test_pr_open_check.py`, using `make_repos` (`tests/pr_submit/test_conflict_scripts.py:161-200`) and `repos.env`:
  - `test_real_origin_present_then_deleted`: present gives the exact line (rc 0) and the helper is True; after deleting the branch the output is empty with rc 0 (plain form, measured) and the helper is False.
  - `test_tail_match_decoy_is_not_the_branch`: the decoy line is printed, the helper is False. It asserts the printed decoy as the existing tag test does (`test_post_release_resolve.py:126`).
  - `test_unreachable_origin_gives_empty_output`: expected from design, not measured.
  - `test_pr_not_open_is_a_conflict_halt_reason_not_a_report_reason`.
  - Static pins on the new bullet (single line, after the Wave 6 line, before `\n- **Wave 6b`, required and banned tokens as in step 3) and on step 10(d) (between `--is-ancestor` and DECIDES; fenced ls-remote; table row).
- `tests/pr_submit/test_merge_guard_scenarios.py`, smallest driver change:
  - `Guarded.__init__` (`:58-70`) gains `branch_present=True`.
  - `open_check()` calls `self.gh.gh("pr", "view", ...)` (`FakeGh.gh`, `test_set_draft_state.py:155-165`). That does not touch `script_calls`, which only `script()` appends to (`test_merge_guard_scenarios.py:116`), so the off-mode `script_calls == []` holds.
  - The fake prints the whole `view.json` and ignores `-q` (`test_set_draft_state.py:41-46`), so the driver parses the JSON `state` and cannot prove the bare-word output (the bare word is now live-observed in E7). `calls.log` is written by every fake call (`:39`), so the new tests must not assert `calls() == []`; the existing off-mode test at `test_merge_guard_scenarios.py:2468-2478` does not call `open_check`.
  - `fake_gh.flag("fail_view")` (`FakeGh.flag`, `:167-172`) makes `pr view` exit 1, so state is None and the check is False.
  - The four scenario tests are as in the earlier card: merged plus deleted branch in DRAFT and OFF modes; the state and branch matrix; a failed state read; a crash re-drive stopped by a merged PR.

Existing tests needing an update: none in `tests/pr_submit`; two new keys in `test_worker_contract.py`.

## Confidence

Self-reported confidence: 0.80. The earlier 0.65 cap (runtime claim on static evidence) no longer applies: the runtime claims now rest on `runtime_repro` (E2, E3, E7). The fix itself is not written or run, so no higher.

- Evidence grounding: 1.0. Every file:line cited above was Read by the worker.
- Runtime check: 1.0. Cross-tab: the absence is `source_static` (inherits grounding); head fields survive, the bare state word and the tail match are `runtime_repro` (E2, E3, E7). Not charged here: the proposed tests are not run and no push to a merged PR was made. Those fall under Fix directness and the falsification standard.
- Symptom coverage: 1.0. The merged-plus-deleted-branch state is observed live; the design stops on merged, closed (the rule is "not OPEN", CLOSED itself unobserved), deleted branch and unreadable reads, at every push site (SKILL.md:327, 338, 342; conflict step 10).
- Reproducibility fit: 0.5. The precondition is now reproduced live and read-only, but the push to the obsolete branch is not (outward action not allowed), and the PR 368 incident is unchecked.
- Fix directness: 0.5. Six parts, two keys, a new test file and a driver change, though no pinned text is touched.
- Domain coherence: 1.0. One domain: a missing precondition in pr-submit, split between prose and its pure helper.

## Risks

- Editing `SKILL.md:338` or `conflict-mechanical.md:161` in place breaks four pins and keys (E6).
- If a future `gh` prints the state with quotes or extra text, `pr_open_ok` never returns True and every push stops. That is fail-closed, not unsafe, but it breaks pushing. The live output today is the bare word (E7).
- A SKILL.md line with `merge-guard` and `gh pr`, or a new `git push` word in the bullet, fails the existing pins (E6).
- The bullet sits beside the Wave 6 line, so an agent could skip it. The draft-mode bullet at 339 already works this way, and the static pins make the wording hard to drop.
- `_SHA40` means a SHA-256 repository would halt every push (the same limit as `fsm.py:687`).
- A network blip halts the run; recovery is `--pr <N>`, which is safe.
- The helper cannot tell "branch gone" from "read failed". Both stop on purpose.

## If I'm wrong, it's probably because...

The agent running the protocol does not follow a separate prose bullet the way a code check would be followed.

## Falsification standard

- Run `uv run pytest tests/pr_submit/test_pr_open_check.py tests/pr_submit/test_pre_pr_checks.py tests/pr_submit/test_merge_guard_scenarios.py tests/skills/test_worker_contract.py -q`. Expected: all pass. If the MERGED and branch-absent scenario still records `push_initiated`, or an existing suite fails on a pinned line named in E6, the design is wrong.
- The worker's proposed read-only probe (`gh pr view 1556 ... --json state -q .state` printing the bare word `MERGED`, `OPEN` on an open pull request, and the exit status of the deleted-branch ls-remote) was run by the parent after the worker returned: E7. It did not falsify the wording.
- Still unobserved: a push to a merged or closed PR; git's reaction to such a push; the `--resume` path reaching the new bullet (SKILL.md:327, Branch B); the PR 368 incident; a live CLOSED (not merged) PR; whether an OPEN PR can have a deleted branch.

## Evidence classification

- **Claim class**: `mixed`. The missing check is static; the head-fields, state-word and ls-remote claims are runtime behaviour.
- **Evidence class**: `source_static` for the absence (E1); `runtime_repro` for the head-fields claim (E2, `repro/live-merged-pr-observation.txt`), the bare state word (E7, `repro/live-state-word-observation.txt`) and the tail-match claim (E3, `repro/ls-remote-measure.txt`, git 2.47.3).
- **Runtime check performed?**: yes for those claims, read-only and local; no for the fix (tests not written or run) and no for the push.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- Exit-status helper `pr_open_ok(state, exit_int)` (Tier 1). Rejected: the decoy case in E3 exits 0 for a deleted branch.
- State-only helper (drop the branch read). On the live data a state read alone stops both 1556 and 1559, and the branch read adds a stop only for an OPEN PR whose branch is gone, which was not observed. Kept both reads because the acceptance sentence requires the head branch to exist.
- Add `,state` to the pinned head-guard sentence. Rejected: it breaks the pins and keys in E6.
- Reuse `scripts/set-draft-state.sh --read` (`:105-111`). Rejected: it adds script calls in off mode, and `test_merge_guard_scenarios.py:2474` pins zero.

## Grounding gaps

- The worker executed nothing; the proposed tests are text. Pending: the new test files and the full `tests/pr_submit` and `tests/skills/test_worker_contract.py` suites.
- Row 1's doc text came by search snippet; the live observation is the stronger evidence. Row 2 lists only the field name; the bare word is observed in E7.
- `ls-remote` unreachable-origin output and the SHA-256 format are unmeasured. Only git 2.47.3 was measured.
- The worker did not read `test_worktree_protocol.py:96` (the preamble test) or the first lines of the `AUDIT_ROOTS` definition in `test_worker_contract.py`.
- Diagnosability verdict: partial (diagnosability-context.md). No event records the PR state at push time; the new `pr_state` and `remote_branch` fields on the halt event close that gap for the halt path only.
- Codegraph was stale and not used.

## Revision note

Changed from the earlier card: the header classes; E2 added as the live case; the synthetic merged test replaced by live-data fixtures; the driver design confirmed against `FakeGh`; the self-assessment, the "if wrong" sentence, the falsification standard and the alternatives updated; E7 and its mentions added by the parent after the worker returned. Not changed: the helper design, the six parts, and the pinned-sentence rule.
