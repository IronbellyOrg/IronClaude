# Hypothesis: one shared "Wave 6 pre-push open check" in SKILL.md, built from the existing pure-bool pattern, closes every push site without touching any pinned sentence

**Agent**: troubleshoot-analyst (lens: system-architect, multi-component design)
**Tier**: 2
**Timestamp**: 2026-12-20T23:05:02Z (set by the parent on receipt; the worker had no clock reading)
**Cause class**: Other (a missing precondition in prose, plus no pure helper for it)
**Claim class**: `static_defect` — the missing check, and the coverage of the push sites, are readable in source.
**Evidence class**: `source_static` — every cited line was Read by the worker. Nothing was executed. The Tier 1 driver run is cited only as the Tier 1 card reports it.
**Verdict direction**: `AFFIRM` (the Tier 1 mechanism stands; the design is changed to cut blast radius)
**Consistency with docs**: conflicts — `refs/merge-guard.md:157` promises the OPEN read "whatever the guard phase is", but `SKILL.md:339` gates it to draft mode.
runs-in=SKILL.md:338 Wave 6 pre-push head guard step, in the agent session at monitor level 3

## Claim

No pull-request-state read or remote-branch read runs before a remediation push outside `--merge-guard draft`. The fix is ONE new always-loaded step in `SKILL.md`, defined once and placed right after the Wave 6 line. Every other push site reaches it through words that already say "runs the Wave 6 pre-push head guard", or through one pointer step in the sync ref. The step reads state and branch with NEW commands and leaves the pinned head-guard read alone. The decision is a pure bool `pr_open_ok(state, branch_exit_status)` in `fsm.py` beside `pr_head_ok`, and it reuses `pr_not_open`.

## Evidence

- Push sites, and why one definition is enough:
  - `SKILL.md:338` is the Wave 6 guard and the push.
  - `SKILL.md:342` says "An L3 CI push runs the Wave 6 pre-push head guard and push triad".
  - `SKILL.md:327` says the Branch B re-drive "first runs the Wave 6 pre-push head guard".
  - `SKILL.md:264-265` binds `--worktree` to the same guard.
  - `recovery.py:163-173` (Branch B) only appends an event and returns `S4_PUSHING`. It holds no push and no halt reason; its one `terminal_halted` reason is `ambiguous_remote_tip` (`recovery.py:180`).
  - `conflict-mechanical.md:156` calls step 10 "the Wave 6 pre-push head guard with three deltas", yet 10(a) restates its own read (lines 158-164). The sync path is therefore the only site with its own copy.
- The precedent for a separate line is already in the tests. `test_merge_guard_protocol.py:748` says "The bullet is a new physical line after the pinned wave line, never inside it". Lines 682-687 and 849-857 pin `PREPUSH_SENTENCE` (the `--json headRefName,headRefOid,isCrossRepository` read) as byte-identical, exactly once, inside the Wave 6 line.
- Why Tier 1's `,state` edit is expensive. `test_worker_contract.py:3242-3245` keys every line holding `gh pr` or `git push` by its exact text. The grep shows the whole Wave 6 line keyed at `:3474-3475` and the 10(a) read keyed at `:3539`. `tests/pr_submit/test_conflict_e2e.py:312` also reads that exact field list. A NEW short line needs only one new key row. Tier 1's open item, `test_conflict_sync_protocol.py:780`, pins only the fragment `pr_head_ok(<local branch>, pre_push_sha,` (lines 779-785) and is not affected.
- Helper shape. `fsm.py:638-689` and `:711-729` return plain bool, and `merge_parent_ok` (`conflicts.py:1139`) matches. `merge_guard.py:92-130` returns `GuardDecision(action, reason, cause, notes)` because it has about 13 actions. Here there is one stop code, and the SKILL already knows which read failed. A richer return would only invite a second code.
- Code collision check. `HALT_REASONS` (`conflicts.py:151-178`) is read only by `tests/pr_submit/test_conflicts_core.py:1304-1314`, which pins its overlap with `REPORT_REASONS` (`conflicts.py:121-149`) at eight reasons. Neither set holds `pr_not_open`, so adding it to `HALT_REASONS` keeps that pin at eight. Its comment, "every reason ever written to `terminal_halted` by a conflict path" (`conflicts.py:150`), would go false without the addition. `merge_guard.py:516` and `:579` and the `refs/merge-guard.md:349` row already emit the same string with the same meaning. `recovery.py` and `merge_guard.py` need no edit.
- Family consistency. The sync path renames the Wave 6 codes: `sync_head_mismatch` (`conflict-mechanical.md:164`, `:302`) and `sync_range_mismatch` (`:166`). A `sync_pr_not_open` would match the family, but the story forbids a second code. The deliberate exception is stated in the new row.
- Guard model blast radius. `test_merge_guard_scenarios.py:290-298` returns True when the guard is off, and `:884` and `:892` assert `pre_push() is True` and `fake_gh.calls() == []` for OFF. `:2474` asserts `script_calls == []`. Editing that driver would break those tests, so leave it alone.
- `state-machine.md:8-12` is a core-pure file (no `gh` or `git` word, per `test_static_grep.py:136-147`). Its pre-push paragraph is `:214-220`.
- behaviour-definition: row 1 (head fields survive a deleted ref), row 2 (`state` is a `gh pr view` field), row 3 (`ls-remote --exit-code` exits 2 when no ref matches).

## Proposed Fix

One fix, five parts.

**1. Pure helper.** Add `pr_open_ok(state: str | None, branch_exit_status: int | None) -> bool` after `pr_head_ok` (`fsm.py` after line 689). It is True only for `state == "OPEN"` and an int `0` that is not a bool. It fails closed on `None`, `"null"`, bool, 2 (branch gone) and any other value (read failed). The text must not contain a `gh` or `git` word.

**2. Shared step.** Add ONE new bullet right after the Wave 6 line (`SKILL.md:338`), named `- **Wave 6 pre-push open check (L3, every push, whatever --merge-guard says):**`. It carries no `--merge-guard` gate, so `_guard_bullet` (`test_merge_guard_protocol.py:691-694`) does not match it. It states:
- It is the last part of the Wave 6 pre-push head guard, after the parent check and just before `push_decision`, so the read is as fresh as possible.
- It reads `gh pr view <N> --repo "$REPO" --json state -q .state` and `git ls-remote --exit-code origin "refs/heads/$HEAD_BRANCH"`, with no `--heads`. Under `--worktree` the second is `git -C "$WT" ls-remote ...`, per the rule at `SKILL.md:262`.
- It requires `pr_open_ok(state, <exit status>)`. On False or an unreadable read, append `terminal_halted` with reason `pr_not_open` and a `detail` such as `state=MERGED` or `branch_exit=2` (the `detail` precedent is `SKILL.md:401`). Push nothing, write no push record, and name the local commit `<target_sha>`.
- The CI push and the Branch B re-drive inherit it through the existing "runs the Wave 6 pre-push head guard" words, so `:327`, `:338` and `:342` need no edit.

**3. Sync path.** In `conflict-mechanical.md`, add `Step 10(d). Open check` after 10(c) and before the "Every step 10 failure" sentence at line 179. It says "run the Wave 6 pre-push open check of `SKILL.md` unchanged; failure: `pr_not_open`", with no command text. Add a section-12 row for `pr_not_open` (raised at step 10(d); same code as Wave 6, not renamed `sync_*`). Add `"pr_not_open"` to `HALT_REASONS`. Leave 10(a) and `sync_head_mismatch` untouched.

**4. Draft-mode duplicate.** Keep `SKILL.md:339` and `merge-guard.md` section 3 verbatim. `test_merge_guard_protocol.py:172-177` and `:717-724` require `OPEN`, `pr_not_open`, `before push_decision` and `disabled` in them. Append one sentence to section 3: "With `--merge-guard off` this ref is not loaded; the Wave 6 pre-push open check of `SKILL.md` runs the same stop." Then `:157` is true in effect. In draft mode two reads give one result, which is harmless.

**5. Docs.**
- `SKILL.md` Error Handling: add one row (reason `pr_not_open`: not OPEN, unreadable, or head branch not on origin). The table is at `:386-406`. Keep `gh pr` and `git push` out of that row.
- `state-machine.md`: add one sentence after `:220` saying the open check appends `terminal_halted` `pr_not_open` and writes no `push_decision`. Leave the pinned phrases at `test_conflict_sync_protocol.py:788-789` alone, and use no `gh` or `git` word.
- `docs/developer-guide/pr-submit-merge-guard.md`: add one sentence under "When the guard acts" (`:21-27`) saying `mode_off` does not disable the universal open check.
- Mirrors: Glob found no `plugins/**/sc-pr-submit*`. Run `make sync-dev` and `make verify-sync`. Never stage `.claude/`.

**Files:**
- `src/superclaude/pr_submit/fsm.py`
- `src/superclaude/pr_submit/conflicts.py` (one set entry)
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`
- `docs/developer-guide/pr-submit-merge-guard.md`
- `tests/skills/test_worker_contract.py` (one new `never-worker` row for the new bullet, keyed on its exact text)

**Tests:**
- New in `tests/pr_submit/test_pre_pr_checks.py`:
  - `pr_head_ok(BRANCH, SHA, BRANCH, SHA, False)` is True while `pr_open_ok("MERGED", 2)` is False (the acceptance case).
  - `("CLOSED", 0)`, `("OPEN", 2)`, `("OPEN", 1)`, `("OPEN", None)`, `(None, 0)` and `("OPEN", True)` are False; `("OPEN", 0)` is True.
  - A small recording fake: with a merged PR and a deleted branch it appends `terminal_halted` `pr_not_open`, and the recorded push list is empty.
- New static pins:
  - The new SKILL bullet contains `pr_open_ok(`, `--json state`, `ls-remote --exit-code`, `pr_not_open` and `before push_decision`, and does NOT contain `(L3 with --merge-guard draft only)`.
  - `conflict-mechanical.md` has `Step 10(d)` before the "Every step 10 failure" sentence.
  - `HALT_REASONS` contains `pr_not_open`.
- Existing, unchanged: `test_merge_guard_protocol.py` (all the pins above), `test_static_grep.py` (`:107-147`), the `Guarded` scenarios, `test_conflicts_core.py:1304`.

## Confidence

Self-reported confidence: 0.80

- Evidence grounding: 1.0 — every cited line was Read by the worker, including the pins that decide the design.
- Runtime check: 0.5 — claim class `static_defect`, but nothing was run. The Tier 1 driver result is the Tier 1 card's, and the worker did not re-read `tier1-observation.md`.
- Symptom coverage: 0.5 — it covers the off-mode, CI, Branch B, worktree and sync pushes. The PR 368 incident was not read.
- Reproducibility fit: 0.5 — no failing run exists.
- Fix directness: 1.0 — one helper, one bullet, one pointer step, existing code.
- Domain coherence: 1.0 — a pure bool like its siblings, the read stays in prose, and it follows the "new physical line" convention.

## Risks

- A bullet after the Wave 6 line relies on the agent reading it before the push. The mitigation is the "last part of the Wave 6 pre-push head guard" wording. An inline pointer inside `:338` would be stronger, but it costs two rewritten keys in `test_worker_contract.py` and an edit to a pinned line.
- `pr_not_open` also covers a missing branch with an OPEN state. Only the `detail` field and the Error Handling row tell the two apart.
- Recovery-state risk: before a Branch B re-drive halts on this check, `recovery.py:166-172` has already appended `push_aborted_or_not_landed`. That finalizes the key, so no dangling push remains, but a later `--resume` will not retry it. This is the intended safe direction.
- A network blip stops the run. The recovery is to re-run with `--pr <N>`.

## If I'm wrong, it's probably because...

An earlier gate on the off-mode path already stops a merged PR before Wave 6, or some other test pins the whole `SKILL.md` text and breaks on a new bullet, which would make an inline edit the cheaper route.

## Falsification standard

Proposed, not run: with the new bullet added and `SKILL.md:338` left byte-identical, `uv run pytest tests/pr_submit tests/skills/test_worker_contract.py -q` must fail only on the one missing classification row until it is added, then pass. If any other pin fails, the "no pinned line is touched" claim is false. After the fix, the merged-PR and deleted-branch test must end in `terminal_halted` `pr_not_open` with an empty push list. Tier 1's live probe (a `gh pr view --json headRefName,headRefOid,isCrossRepository,state` on a merged PR with a deleted branch) remains unrun.

## Evidence classification

- **Claim class**: `static_defect` — the missing check and the coverage map are visible in source.
- **Evidence class**: `source_static` — source and test Reads with line numbers.
- **Runtime check performed?**: no — this worker takes no execution.
- **If REFUTE verdict, coverage statement**: Not applicable — AFFIRM.

## Alternatives considered

- Tier 1's `,state` appended to the existing read. Rejected: it breaks `PREPUSH_SENTENCE` and the keys at `test_worker_contract.py:3475` and `:3539`, and the read is older than a late one.
- A richer decision type like `GuardDecision`. Rejected: one code, so there is nothing to select.
- Repeating the check text at each push site, or putting it in a new lazy ref. Rejected: five copies would drift, and a lazy ref or `merge-guard.md` is not loaded when the guard is off.
- Making `Guarded.pre_push` do the universal read. Rejected: it breaks the off-mode tests at `:884`, `:892` and `:2474`.

## Grounding gaps

- `producer-citation-check: skipped, menu absent or empty` (`producers.md` has no rows).
- New primitive behaviours with no `behaviour-definitions.md` row:
  - `gh pr view --json state -q .state` printing the bare string `OPEN` (row 2 confirms only that the field exists).
  - A push of a commit id to a branch name absent on origin re-creating that branch (used only in the risk narrative).
  - `git ls-remote` matching a pattern by its trailing path components, so `refs/heads/<name>` could in principle match a longer ref. This is untested here.
  - Whether GitHub closes a PR when its head branch is deleted.
  Caps on calibrated confidence apply to any of these the parent decides are load-bearing.
- Not read: `tier1-observation.md` and `tier1-calibration.md`, the e2e driver at `test_conflict_e2e.py:312` beyond its grep line, `src/superclaude/commands/pr-submit.md:28` and `:59` (a possible halt-reason list), and `docs/user-guide/commands.md`.
- Diagnosability: the Tier 1 card says partial (no event records state or branch at push time). The `detail` field in this fix addresses that.
- Codegraph was stale and not used.
