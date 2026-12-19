# Issue 517 uncommitted fix: validation (2026-11-25)

Files under review (uncommitted, 78 lines added; base commit 4e35750e7):
- /home/coder/workspaces/worktrees/IronClaude/issue-517/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (+23)
- /home/coder/workspaces/worktrees/IronClaude/issue-517/tests/unit/test_ccsession_tiers.py (+55)

## Verdict: VALID and NOT A DUPLICATE (with test gaps to close before commit)

## 1. Is it valid?

**Matches the REPORT.md proposed fix: yes.** Checked against /home/coder/workspaces/worktrees/IronClaude/issue-517/.dev/issues/517/worker-debug/REPORT.md ("Proposed Fix"):
- New marker `_EFFORT_REJECT = "always engages in thinking"` beside `_TEXT_ONLY`.
- New branch `if status == 400 and _EFFORT_REJECT in text.lower()` right after the image branch, in `_forward_tier`. It audits, records `last = effort_error` and `continue`s. It is not tied to a model position, so it works for the first model as well as backups.
- It sits after the switch-rule block and the server-error block, and `SWITCH_RULES` is unchanged. A 400 never reaches `cool_down` or `model_failed`, so the model is neither parked nor failure-counted. (Confirmed by reading the control flow: `cool_down` is only inside `if reason:`, `model_failed` only inside the server-error branch.)
- Terminal notes, after the size branch: if other models were skipped for cooldown, it returns a 429 wait ("the ... models that did not reject this thinking effort are out of usage; next retry at ..."); otherwise it returns the original 400 with the note "no available ... model accepts this thinking effort". It never says "out of usage" or blames an image in that case. If an image error was also seen it says "this request" instead, which covers the mixed case the report asked for.

**Tests:** `uv run pytest tests/unit/test_ccsession_tiers.py` gives **221 passed** (187.78 s). This includes the three PR 738 image tests (test_text_only_model_rejecting_an_image_moves_on_without_parking, test_every_model_text_only_says_so_not_out_of_usage, test_text_only_model_plus_models_out_of_usage_is_a_wait_not_a_refusal) and the pre-existing unrelated-400, oversized-backup and cooldown tests, all green and unchanged.
**Ruff:** `ruff check` "All checks passed"; `ruff format --check` "2 files already formatted".

New tests (4 cases): streaming and non-streaming skip plus a following high-effort request answered by the first model again (the call order is asserted as `muse-spark-1.3, grok-4.7, muse-spark-1.3`, which only works if the model was not parked); every model rejects (400, effort note, no "out of usage" or "image"); first model rejects and the rest are cooling (429 wait).

## 2. Duplicate or conflict check

- PR 738 (merged 2026-11-23, closes issue 737, commit 720cbaf96) is an ancestor of HEAD. It handles only the text-only image 400. The new code adds a separate branch and reuses the same pattern; it changes none of the 738 lines. No duplication and no conflict.
- Open PRs (`gh pr list --repo IronbellyOrg/IronClaude --state open`): only one is open, #828 (branch ironbelly/issue-597). Neither the `--search ccsession` query nor a file-level check across all open PRs found a PR touching `local-gateway-alias-proxy.py` or `test_ccsession_tiers.py`.
- Branches: no other branch or remote head matching 517 exists; the only local branch is this one.

## 3. Still missing before it can be committed

1. **No direct assertion that the cooldown map has no entry** (and no failure count). Today it is only proved indirectly by the following high-effort request. Recommended: after the first rejection, assert `cooling_until`/`_cooldowns` has no entry for `muse-spark-1.3`, or read the proxy's cooldown audit line is absent. This is the check the coordinator named.
2. **Missing cases from REPORT.md's test list:** the only-model-rejects case (a tier or named model with no backup, 400 passed through with the note), and a named-model request (the loop is shared, so it should work, but it is untested for effort).
3. **Mixed image plus effort error** is untested (the "this request" wording path).
4. **The marker is unverified live.** The string comes from the issue's 2026-11-12 log line; if the gateway wording changed, the fix is a silent no-op. Capture one live rejection before merging.
5. **Housekeeping:** the stale repro test `test_current_effort_400_is_returned_and_next_model_never_tried` under /home/coder/workspaces/worktrees/IronClaude/issue-517/.dev/issues/517/worker-debug/repro/ now fails (expected) and must stay out of the PR; REPORT.md still says "no source changed"; a CHANGELOG entry was not checked for (not in the diff); no `make sync-dev`/`verify-sync` was run (no `.claude/` copy in this worktree). Per repo rules open the PR with `/sc:pr-submit --monitor 3`, base `integration`.
6. Owner approval of skip over the effort rewrite is still unrecorded.

## 4. Minor observation (not blocking)

When both an image error and an effort error occurred and no model is cooling, the returned body is the effort error's (the effort branch runs first), even if the image error was the later one. The note says "this request", so the message stays truthful.

## Run safety

Read-only apart from this file. Tests wrote only pytest temp data. No git add/commit/push, no GitHub writes, no model overrides.
