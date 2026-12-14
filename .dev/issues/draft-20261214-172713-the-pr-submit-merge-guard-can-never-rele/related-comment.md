New work was described with `/sc:issue --create` that overlaps with this issue: the pull request merge guard cannot release automatically on this fork when Codex is configured, because its security review evidence always stays unobservable.

What the new description adds:

- Current behavior: guarded pull requests 1352, 1354, 1356 and 1358 were held as drafts on 2026-12-14 and needed a person to mark them ready. The protocol supplies `unobservable` until the evidence is defined, and the decision core holds that value (`src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:204`, `src/superclaude/pr_submit/merge_guard.py:647`, read on `integration` at `9c2a1dd08`).
- Expected behavior: recognize an answered Codex security review from its "Codex Security Review" receipt comment and the completed `codex-security-review:v1` marker for the pull request's current head commit, and release when all other checks pass; keep holding when the receipt is missing, incomplete or names another commit.
- Evidence: the probe record `.dev/issues/1047/probe-results.md` (section D7) shows the receipt naming the reviewed commit and the completed marker carrying the full head SHA.
- Proposed fix: add failing tests first (matching head releases; missing, wrong-head and incomplete evidence hold; other holds unchanged) in `tests/pr_submit/test_merge_guard.py` and `tests/pr_submit/test_merge_guard_protocol.py`, then classify the evidence in `refs/merge-guard.md` and the pure decision logic of `merge_guard.py`, about 200 changed lines at most. Regression gate: `uv run pytest`, `make lint`, `make verify-sync`.

What this issue already covers:

This issue set the rule that the guard releases only after every started review, Codex's security review included, has answered; it did not define how to read the security review's answer, so that rule can never be met while Codex is configured.

Source: /sc:issue --create 909bfa319b83ae0f

<!-- sc:issue:create-related -->
