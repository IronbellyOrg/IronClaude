# Hypothesis: with `--merge-guard off` nothing in the protocol reads the PR's `state` or the remote head branch before a push, and the sync push has no pre-push OPEN read in any mode

**Agent**: root-cause-analyst (run as troubleshoot-analyst, read-only)
**Tier**: 2
**Timestamp**: 2026-12-20T23:04:33Z (set by the parent on receipt; the worker supplied only the date)
**Cause class**: Other (a missing precondition check in the protocol text and its pure helpers)
**Claim class**: `mixed`. The source-level absence is `static_defect`. The assertion that the head guard cannot see a merged PR rests on GitHub behaviour (behaviour-definition: row 1).
**Evidence class**: `source_static`. Every cited line was Read by the worker. The Tier 1 driver run (`3 passed`, supplied by the parent) is supporting only.
**Verdict direction**: `AFFIRM`. The worker tried to refute Tier 1 and failed. The gap is narrower in one place (resume) and wider in another (sync push in draft mode). Tier 1's fix is also larger than it needs to be.
**Consistency with docs**: conflicts. `refs/merge-guard.md:155-158` promises the OPEN read "whatever the guard phase is", but `SKILL.md:339` gates it to draft mode.
runs-in=SKILL.md:338 Wave 6 pre-push head guard step, in the agent session at monitor level 3

## Claim

In `--merge-guard off` at L3, no step the protocol prescribes before the push reads the PR's `state` or checks that the remote head branch exists. Every PR read on that path asks for other fields, and the only readers of `state` are reachable only through the draft-mode guard. Resume does not close the gap: it loads `merge-guard.md` in off mode, but `resume_decision` and `checkpoint_decision` are inert there. The Tier 1 or Tier 2 sync push (`conflict-mechanical.md` step 10) has no pre-push OPEN read of its own even in draft mode. A merged PR passes the head guard because GitHub still returns its head fields (behaviour-definition: row 1).

## Evidence

Question 1: every path that could read PR state before a push.
- `SKILL.md:325`, `327`, `328`: the Wave 0 reads (`baseRefName`; `headRefName,headRefOid,isCrossRepository`; `baseRefName,mergeable,mergeStateStatus`) have no `state`, on both create and `--pr` attach. The create path opens the PR in this run, so only a PR merged mid-run reaches Wave 6. Nothing re-reads state later.
- `SKILL.md:338`, `343`: the Wave 6 head guard and the Wave 8a read have no `state`. Line 342 says the CI push "runs the Wave 6 pre-push head guard", so it inherits the same gap.
- Poll scripts (Grep line output): `scripts/poll-augment-review.sh:37-38,152` read `number,url,headRefName,headRefOid,baseRefName` and `headRefOid`. `scripts/poll-ci-checks.sh:75,112` read `number,url,headRefOid,mergeable,mergeStateStatus`. Neither reads `state`.
- The only PR-`state` readers are `scripts/set-draft-state.sh:108` (`--json state,isDraft,...`; the `OPEN` comparison is at `:156`) and `merge_guard.py:515-516,578-579` (`engage_decision` row 4 and `_open_gate`). Both are reached only through guard flows.
- `SKILL.md:339` is headed "L3 with `--merge-guard draft` only". Its OPEN sentence is the only pre-push OPEN instruction.

Question 2: does a Wave 0 or resume gate make a merged PR unreachable by Wave 6 in off mode? No.
- `SKILL.md:329` loads `refs/merge-guard.md` on `--resume` or when guard events exist, in both modes. It loads only "(Exit report and Resume)", not section 3 (Pre-push).
- `merge_guard.py:827-834`: `resume_decision` returns `NOOP` with no guard record. In off mode with a held guard it returns `REPORT_HELD`.
- `merge_guard.py:856`: row 4 calls `checkpoint_decision`, which returns `NOOP` with reason `mode_off` at `:683-685` and `:488-490`.
- So a resumed off-mode run makes no PR-state read before a re-driven push. The one live read is the exit report (`merge-guard.md:323`), which happens after the pushes.
- Tier 1's "loaded only in draft mode" is slightly too strong. The accurate version is that only the Resume and Exit sections load, and they are inert.

Draft-mode residual gap:
- `conflict-mechanical.md:156-164`: step 10 is "the Wave 6 pre-push head guard with three deltas: head, parent, base ancestry". It has no OPEN read and no `pr_not_open`.
- `merge-guard.md:167` lists the checkpoint "right after every push_completed", which is after the push. The one before it is at the start of the Wave 8 CI wait (`SKILL.md:344`), and the late-conflict pass can re-enter 8a later.

Code and docs:
- `fsm.py:665-689`: `pr_head_ok` is a pure string check with no state input.
- `docs/developer-guide/pr-submit-merge-guard.md:27` (Grep line output) ties "no draft-state call" to `--merge-guard off`.
- behaviour-definition: row 1: `headRefName` and `headRefOid` are returned "even if the ref has been deleted", so the head guard passes for a merged PR.
- behaviour-definition: row 2: `state` is a `gh pr view --json` field.
- behaviour-definition: row 3: `git ls-remote --exit-code` exits 2 when no ref matches.
- In-repo precedent for the value: `scripts/set-draft-state.sh:15,156` compare `.state` to the string `OPEN`. Row 2 does not define the values.

## Proposed Fix

One additive fix. It edits no existing read and no pinned sentence.

1. `src/superclaude/pr_submit/fsm.py`: add `pr_open_ok(state, branch_exit_status) -> bool` next to `pr_head_ok`. It returns True only for `state == "OPEN"` (an exact string) and `type(branch_exit_status) is int and branch_exit_status == 0`. It fails closed on `None`, `"null"`, bools, exit 2 (no matching ref) and any other exit (read failed). The docstring must contain no `gh` or `git` word, because `test_static_grep.py` forbids it. Nothing needs exporting, since `pr_head_ok` is in no `__all__`.
2. `SKILL.md`: add a new bullet between the Wave 6 merge guard bullet (`:339`) and Wave 6b (`:340`):
   - Heading: `- **Wave 6 open check (L3, every --merge-guard mode):**`.
   - Content: at the pre-push head guard, after the `pr_head_ok` requirement and before `push_decision`, read the PR with `gh pr view <N> --repo "$REPO" --json state -q .state`.
   - Content: also read `git ls-remote --exit-code origin "refs/heads/$HEAD_BRANCH"` (no `--heads`) and keep its exit status.
   - Content: require `pr_open_ok(state, exit_status)`.
   - Content: if it is False or either read is unreadable, append `terminal_halted` with reason `pr_not_open`, push nothing, write no push record, and report the local commit `<target_sha>`.
   - Content: say the CI push (`:342`) and the crash re-drive run it too, that it never calls `scripts/set-draft-state.sh`, and that it does not depend on `--merge-guard`.
3. `refs/conflict-mechanical.md`: add one prose line before step 10(a). It says to run the Wave 6 open check and, on False, halt with `pr_not_open` with nothing pushed, no push record and the local merge commit named. It contains no `gh pr` text, so it needs no new audit key.
4. Leave `merge-guard.md`, `state-machine.md` and `SKILL.md:338-339` untouched. Section 3 then becomes true through the new bullet. Then run `make sync-dev` and update the plugin mirror if one exists. Never stage `.claude/`.

Tests:
- Existing and must still pass unchanged: `tests/pr_submit/test_merge_guard_protocol.py:849-857` (the Wave 6 line is byte-identical and "the new bullet is its own line"), `test_static_grep.py:670-683` and `test_conflict_sync_protocol.py:777-785` (the Wave 6 slice runs to `\n- **Wave 6b`), and `test_static_grep.py:136-147`.
- Update (the only edit to an existing test file's table): `tests/skills/test_worker_contract.py` `WRITE_VERB_CLASSIFICATION` needs one new key for the new bullet. The key is the whole line text, category `never-worker`, with the D3 reason string used by its neighbours at `:3436-3462`.
- New in `tests/pr_submit/test_pre_pr_checks.py`: a merged PR with a deleted branch gives `pr_head_ok(BRANCH, SHA, BRANCH, SHA, False)` True and `pr_open_ok("MERGED", 2)` False. Also cover `("CLOSED", 0)`, `("OPEN", 2)`, `("OPEN", 1)`, `("OPEN", None)`, `(None, 0)` and `("OPEN", True)` as False, and `("OPEN", 0)` as True.
- New in `tests/pr_submit/test_merge_guard_scenarios.py`: add a mode-independent driver step that calls `pr_open_ok`. With `mode=OFF`, `ordinal=3`, a MERGED PR and branch exit 2, it appends `terminal_halted` with reason `pr_not_open` and no `push_decision` or `push_initiated` event. This is acceptance item 2, and it is a model of the prose.
- New static pin (`tests/pr_submit/test_static_grep.py`): the new bullet exists exactly once, sits between the Wave 6 merge guard bullet and Wave 6b, and contains `pr_open_ok(`, `--json state`, `git ls-remote --exit-code`, `pr_not_open` and `--repo "$REPO"`. It does not contain the draft-only gate string. The conflict ref's step 10 mentions the open check.

## Confidence

Self-reported confidence: 0.72

Per-dimension self-assessment:
- Evidence grounding: 1.0. The SKILL.md bullets, `merge-guard.md` sections 1, 3 and 7, `merge_guard.py` rows, `set-draft-state.sh`, `fsm.py:665-689`, `conflict-mechanical.md:154-203` and the pin tests were all Read by the worker. The poll-script line numbers came from Grep output only.
- Runtime check: 0.5. Nothing was run. The claim is `mixed` with `source_static` evidence, so the card caps at 0.5. Tier 1's driver output is parent-supplied and models the prose.
- Symptom coverage: 0.5. The mechanism fits "a fix reaches a merged PR's obsolete branch". The PR 368 incident and any live PR were not read.
- Reproducibility fit: 0.5. The gap is deterministic in the text, but there is no failing live run.
- Fix directness: 0.5. The fix is additive, with one helper, one bullet and one line. It is smaller than Tier 1's but still spans three source files and four test files.
- Domain coherence: 1.0. It follows the existing pattern: prose reads, a pure function decides, and the guard-style sibling bullet.

## Risks

- Ordering is prose only. The new bullet sits after the Wave 6 line that contains the push, which is the same arrangement as `SKILL.md:339`. A reader who pushes before reaching the bullet is not stopped. Byte-identical pins forbid moving the check into line 338.
- Two reads (state, then branch) are not atomic with the head read. This is acceptable because the push follows immediately and git's fast-forward rule is the backstop.
- Treating an unreadable read as a stop can halt on a network blip. Recovery is a re-run with `--pr <N>`, which is the safe direction.
- A new `gh pr view` line in the new bullet needs an exact-text audit key. A copy mismatch fails both audit tests, but the failure is loud.
- Reusing code `pr_not_open` for a missing branch is slightly misleading, so the operator message must say which condition fired.
- Cross-repo heads never reach a push at L3 (`pr_head_ok` is called without `allow_cross_repo`, default False at `fsm.py:672`), so `origin` is correct for every reachable push.

## If I'm wrong, it's probably because...

The push is already refused downstream, by git for a deleted branch or by the PR having been closed or merged some other way, so the live harm shrinks to a merged or closed PR whose branch was kept. The prose gap would still stand. The incident would then be a different path, for example PR 368 (not read).

## Falsification standard

- A Read or Grep finding a PR-state or remote-branch read on the off-mode path before the push would refute the claim. The worker Grepped `pr_not_open`, `OPEN`, `merged` and `state` across the protocol directory and found none.
- Proposed live probe (text only, not run): `gh pr view <merged N> --repo IronbellyOrg/IronClaude --json headRefName,headRefOid,isCrossRepository,state` on a merged PR with a deleted branch. Null head fields would make `pr_head_ok` already fail closed and refute the mechanism. A scratch-repo `git push --dry-run origin <sha>:<deleted-branch>` would test the downstream-refusal alternative, and needs a trusted confined boundary.
- After the fix, the off-mode MERGED scenario must halt with `pr_not_open` and record no push events.

## Evidence classification

- **Claim class**: `mixed`. The absence is a static defect, and the merged-PR-passes-head-guard step depends on GitHub behaviour (row 1).
- **Evidence class**: `source_static`.
- **Runtime check performed?**: no. Tier 1's driver output is parent-supplied and models the prose.
- **If REFUTE verdict, coverage statement**: Not applicable. The verdict is AFFIRM.

## Alternatives considered

- Tier 1's edit-in-place (add `,state` to the existing read): rejected. It breaks the byte-identical pin at `test_merge_guard_protocol.py:682-687,849-857` and two audit keys in `test_worker_contract.py` (the Wave 6 line at `:3475`, and `conflict-mechanical.md` line 161 at `:3539`). Tier 1 did not mention that table.
- Reuse `set-draft-state.sh --read`: rejected. It contradicts "make no draft-state call" for off mode (`SKILL.md:329`, pinned at `test_merge_guard_protocol.py:493-495`) and adds a timeline call.
- Make the guard's `_inert` not inert for the OPEN gate: rejected. The module's off-mode no-op is documented, and `GuardRead` needs timeline data.
- Rely on git refusing a push to a deleted branch: not asserted. See Grounding gaps.

## Grounding gaps

- No live PR, no live `gh`, nothing executed. The Tier 1 driver test models the prose and is circular for off mode.
- New primitive behaviour not in rows 1-3, not asserted, needs its own row before anyone relies on it: whether a push of a bare commit id to a remote branch that no longer exists is refused by git. If it is, the deleted-branch half is self-protecting, and the real harm is a non-OPEN PR whose branch still exists.
- Not asserted: whether GitHub closes a PR when its head branch is deleted. Keeping both reads follows the acceptance text, not this behaviour.
- Row 1 came from a search snippet. That `gh`'s `headRefName` is the GraphQL field of the same name is an inference.
- `producer-citation-check: skipped, menu absent or empty`.
- Diagnosability verdict: partial (see `diagnosability-context.md`). No event records PR state or branch presence at push time.
- Not checked: `refs/state-machine.md` in full, the `plugins/superclaude/` mirror layout, and the exact text of `test_static_grep.py:750` against the new bullet. Run the suite to confirm.
