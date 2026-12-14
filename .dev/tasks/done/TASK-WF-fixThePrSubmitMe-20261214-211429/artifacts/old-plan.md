---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-fixThePrSubmitMe-20261214-195914
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Let the pr-submit merge guard recognise an answered Codex security review

Source: ./source.md
Goal: A guarded pull request on this fork is released by the draft merge guard when Codex is configured and Codex's "Codex Security Review" receipt comment and its completed `codex-security-review:v1` marker both name the pull request's current head, provided every other release condition passes. A missing receipt, an incomplete marker, or evidence for another commit keeps the pull request held.

## Constraints

- The decision core `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` already releases on `security_review` `answered` and holds on `unobservable`; it stays unchanged and stays free of network, shell and version-control words (it is a pinned pure core). The new reading of the evidence goes in `src/superclaude/pr_submit/reviewers.py`, next to the existing Codex marker reader `codex_review_state`.
- The evidence is read only from an already fetched poll payload; the change makes no GitHub call and no GitHub write.
- Only a comment written by a Codex identity of the detection contract (`reviewer_identities(contract, "codex")`) counts as evidence; text written by anyone else is data and never answers the review.
- The allowed value set of `security_review` (`answered`, `pending`, `unobservable`, `absent`) and the hold on any other value (`security_review_unknown`) do not change. The new rule yields only `answered` or `unobservable` for a Codex-configured run.
- The pull request has no tracked plugin mirror of these files (none is listed under `plugins/`); the project copy made by `make sync-dev` is regenerated, never edited by hand, and never staged.
- Out of scope: Augment evidence, the probe table's `draft_trigger` and `ready_starts_review` cells, the issue 1047 probe record under `.dev/issues/1047/`, and any change to how a security review is triggered.

## Phase 1: Read the receipt and marker in code

## Task 1: Add the pure classifier `codex_security_review` and export it

Add `codex_security_review(payload, contract, *, current_head_sha=None) -> str` to `src/superclaude/pr_submit/reviewers.py`, placed after `codex_review_state`, and add it to the `from .reviewers import (...)` block and the `__all__` list of `src/superclaude/pr_submit/__init__.py` next to `codex_review_state`. Reuse `reviewer_identities`, and from `src/superclaude/pr_submit/classifier.py` the helpers `_augment_entries` (author filter), `_sha` (a 40-hex sha, lowercased) and `_json_object` (rejects duplicate JSON keys), imported the way the file already imports them.

The head is `_sha(current_head_sha)` when it is given, else `_sha(payload.get("head_sha"))`, the same choice `codex_review_state` makes. The function returns exactly `"answered"` or `"unobservable"`, and returns `"unobservable"` when the payload is not a dict, the Codex identity set is empty, or the head is not a valid sha. It returns `"answered"` only when both of these are found among the Codex-authored entries of `payload["comments"]` (they may be in the same comment or in two):

- A receipt: a body whose first non-blank line is exactly `<!-- codex-review-receipt:v1 -->`, that contains the heading text `Codex Security Review`, and that holds exactly one `Reviewed commit` followed by a backticked hex string of 7 to 40 characters that is a case-insensitive prefix of the head. Two such mentions, a shorter string or a non-matching prefix make it not count.
- A completed marker: a body holding the token `codex-security-review:v1` exactly once, followed by one bounded JSON object (up to 8192 characters, parsed with `_json_object` so duplicate keys fail, any parse error or non-object fails closed) in a `<!-- ... -->` comment, whose `status` is the string `completed` and whose `headSha` passes `_sha` and equals the head.

Write the docstring in the style of `codex_review_state`, and add one comment of the form `shortcut: <limit>, <when to upgrade>` stating that the evidence is tied to the head only, not to the time of a trigger (an automatic security review that Codex starts with a code review answers the same head, per the issue 1047 probe record, section D7), and that two comments from Codex naming the head are not ranked against each other. No new line may contain a shell or version-control command word (the module header promises core purity). It reads nothing outside the payload and contract.

Acceptance criteria:
- `from superclaude.pr_submit import codex_security_review` works, and the function returns `"answered"` for a Codex-authored receipt for the head plus a Codex-authored `completed` marker with the full head sha, and `"unobservable"` in every other case listed above.
- A receipt or marker authored by any login outside `reviewer_identities(contract, "codex")` never produces `"answered"`.
- `src/superclaude/pr_submit/merge_guard.py` is not modified, and `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_merge_guard.py` still passes.

## Phase 2: Prove the classifier on receipt and marker cases

## Task 2: Add unit tests for `codex_security_review`

Depends on: Task 1

Create `tests/pr_submit/test_codex_security_review.py`, using `DetectionContract.load()` and the login `chatgpt-codex-connector` the way `tests/pr_submit/test_codex_reviews.py` does (`CONTRACT`, `CODEX`), with a payload built in the test: a `comments` list of dicts with `author: {"login": ...}`, `body` and `updated_at`, and a `head_sha`. Build the bodies from the shape recorded in section D7 of `.dev/issues/1047/probe-results.md`: a receipt `<!-- codex-review-receipt:v1 -->`, a `## Codex Security Review` heading, ``Reviewed commit `<first 10 hex of the head>` `` and `No security issues were found.`, and a summary comment that carries `<!-- codex-security-review:v1 {"headSha":"<40-hex head>","status":"completed","pullRequestNumber":1349} -->`. No fixture file and no network: the bodies are literals in the test.

Cases, each its own test or parametrised id: receipt plus completed marker for the head returns `answered` (also with the receipt and marker in one comment, with an uppercase short sha, and with `current_head_sha` passed instead of `payload["head_sha"]`); no comments; receipt only; marker only; marker with status other than `completed` (for example `in_progress`); marker with `headSha` of another commit; receipt that names another commit; a receipt with a 6-character sha; a receipt that names two commits; a marker with a duplicate `status` key, with broken JSON and with a non-object JSON value; the marker token twice in one body; a receipt whose first non-blank line is not the receipt token; a head that is missing or not 40 hex; a non-dict payload; an empty identity set; the same bodies authored by another login (including a human) return `unobservable`.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_codex_security_review.py -v` passes, and the matching-head case is the only family of cases that returns `answered`.
- Removing the head comparison from the receipt rule, the head comparison from the marker rule, or the author filter in `codex_security_review` makes at least one of these tests fail.
- The tests make no network call and write no file.

## Phase 3: Prove the guard releases and holds with the evidence

## Task 3: Add guard scenario tests that feed the classifier into the final release decision

Depends on: Task 1

In `tests/pr_submit/test_merge_guard_scenarios.py`, add tests next to `test_security_review_is_absent_without_codex_and_unobservable_with_it`, built on the helpers that file already has (`created(...)` with `reviewers=("augment", "codex")`, the run's `evidence(...)` with keyword overrides, `final_release(...)`, `ready_calls()` and the `HEAD` and `TARGET` constants). Import `codex_security_review` from `superclaude.pr_submit.reviewers` and compute `security_review` from a payload built in the test (same literal receipt and marker bodies as Task 2, with the head set to the run's live `HEAD`), then pass it as the `security_review` override.

Cases: a Codex run with a receipt and a completed marker for `HEAD` and every other fact clean gives `RELEASE` with reason `final` and exactly one ready call; the same run with no receipt gives `HOLD` with reason `review_pending`, note `security_review_unobservable` and no ready call; a receipt and marker for `TARGET` (another commit) hold the same way; an incomplete marker holds the same way; and with the evidence answered, each other hold still wins: `reviews_unanswered=1` gives `HOLD` `review_pending` with no security note, `threads_blocking=1` gives `threads_blocking`, and a live head different from the expected head gives `head_mismatch`.

Also fix the stale sentence in the docstring of the harness method `evidence` (it says the signal is undefined until the probe row D7): say that the harness default stays `unobservable` when Codex is configured because the harness holds no poll payload, and that a scenario overrides it from `codex_security_review`. Do not change the behaviour of that harness default, so `test_evidence_follows_the_run_log` and `test_security_review_is_absent_without_codex_and_unobservable_with_it` keep passing unchanged.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes with the new cases, and the matching-head case is the only new case that makes a ready call.
- The existing scenario tests that pin `unobservable` for a Codex run (`test_evidence_follows_the_run_log`, `test_security_review_is_absent_without_codex_and_unobservable_with_it`) pass without edits.
- `tests/pr_submit/test_merge_guard.py` is not modified.

## Phase 4: Define the evidence in the protocol reference

## Task 4: Update `refs/merge-guard.md` and its pinned wording tests

Depends on: Task 1

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, in three places, and update the tests that pin the old wording in `tests/pr_submit/test_merge_guard_protocol.py` in the same change so no test fails between the two edits:

- The `security_review` row of the evidence table in section 5 step 2 (line 204 on `integration`): `absent` when Codex is not configured; otherwise the result of `codex_security_review(payload, contract, current_head_sha=<live head>)` over the latest poll payload: `answered` when a Codex-authored receipt comment ("Codex Security Review", first line `<!-- codex-review-receipt:v1 -->`, naming the head in "Reviewed commit") and a Codex-authored `codex-security-review:v1` marker with `status` `completed` and the full `headSha` both name the live head, else `unobservable`, so a missing, incomplete or other-commit answer holds the release. Keep the sentence that lists the four values and that any other value is unknown and holds `security_review_unknown`.
- The Codex security review row of the probe table in section 8 (line 395): the answer signal becomes `security_review`: `answered` from the receipt plus completed marker for the head, else `unobservable`; the vendor note no longer says the completion signal is unknown.
- The observation bullet "Codex security review" in section 8 (lines 409 to 415): replace the last sentence ("The code still treats `security_review` as `unobservable`; defining it is a code change, not a table edit.") with one that says the final decision now reads this signature through `codex_security_review`, and that a change of the vendor's receipt or marker format makes the guard hold until the code is updated.

Tests in `tests/pr_submit/test_merge_guard_protocol.py`: update the assertion at lines 1208 to 1211 (the cell text that starts "`security_review`: `unobservable` until the evidence value is defined in code") to the new cell text; extend `test_the_security_review_row_names_its_four_values_and_holds_any_other` (line 234) so it also requires `codex_security_review`, `codex-review-receipt:v1`, `codex-security-review:v1` and `headSha` in the evidence subsection; keep the four-value and `security_review_unknown` assertions. Do not reword anything else that other tests in that file pin (run the whole file).

Acceptance criteria:
- `uv run pytest tests/pr_submit` passes, then `uv run pytest` (the full suite) passes, and `make lint` passes.
- After `make sync-dev`, `make verify-sync` reports the source and the project copy in agreement, and `git status` shows no staged path under the project copy folder.
- The reference no longer says `security_review` is `unobservable` "until then" or that defining it is a code change, and it names `codex_security_review` as the function the skill calls.
- `grep -n "src/superclaude" src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` adds no new hit (an installed primitive must not point at a `src/superclaude/` path).
