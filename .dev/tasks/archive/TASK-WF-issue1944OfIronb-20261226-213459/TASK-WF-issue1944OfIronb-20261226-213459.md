---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issue1944OfIronb-20261226-213459
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Stop-rule plan review: a long grader reason no longer loses the verdict, and the ledger names only a grader model that was passed

Source: ./source.md
Goal: A grader reply whose only fault is a `why` of more than 25 words is accepted with its `blocking` and `q2` values kept and its stored reason cut to 25 words and marked as cut; every other rejection stays; the ledger and the sentinel record `unknown` as the grader model unless the calling session passes one.

## Constraints

- Nothing may let a review confirm fewer findings than its grader marked. A blocking mark of the grader survives an overlong reason. An invalid reply never counts as "no finding".
- Do not change `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`, `refs/canaries.json`, `src/superclaude/agents/finding-grader.md` (its `model: sonnet` line and its "`why` is at most 25 words." line stay) or `src/superclaude/commands/spec-panel-stoprule.md`.
- The 25-word limit stays the format rule the grader is told: the prompt line in `stoprule.py` that says `"why":"<= 25 words"` (line 763) is not changed, and nothing a reviewer or the reviser is told changes.
- `src/superclaude/` is the source. After each edit of `SKILL.md` or `stoprule.py` there, copy the file byte for byte to the same path under `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/`, then run `make sync-dev`. Never stage anything under `.claude/`.
- No installed text may name a `src/superclaude/` path.
- Run only the named test files, `make lint` and `make verify-sync`; do not run the full test suite.
- Out of scope: the audit reply path (`parse_audit_reply`), issue 1037, any change of which model the grader runs on.

## Phase 1: The script

## Task 1: Accept a grader line whose only fault is a reason over 25 words, and store the reason cut and marked

Files: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` (functions `parse_grader_reply` line 789, `cmd_apply_grades` line 833, `cmd_check` line 1611), its copy `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, and `tests/skills/test_stoprule_script.py`.

Write the new tests first and see them fail, then change the script.

In `parse_grader_reply`: a `why` that is not a string is still rejected, now with the message `why missing or not a string for <cid>`. A `why` string of more than 25 whitespace-separated words no longer rejects the reply: the returned grade holds `why` as the first 25 words joined by single spaces, plus `why_cut: true` and `why_words: <the original word count>`. A `why` of 25 words or fewer is returned unchanged and gets neither field. All other checks of the function stay as they are and in the same order.

In `cmd_apply_grades`: the `grade` record of a claim whose reason was cut also holds `why_cut: true` and `why_words`; other `grade` records are written exactly as today. The `grade-raw` record still holds the full reply text and its sha256. The printed line for an accepted batch also names how many reasons were cut when that number is above 0.

In `cmd_check`: a report written before this change can hold a `grade-reject` whose reply the new rule accepts. Such a report must still pass `check`: when a `grade-raw` reply replays as accepted, and the ledger holds a `grade-reject` for the same batch and attempt whose `reason` starts with `why missing or over 25 words`, the expected item is that reject and no grades. In every other case the comparison stays as it is.

Acceptance criteria:
- A new test `test_over_25_word_why_is_accepted_and_cut` replaces `test_over_25_word_why_is_rejected` (line 842): a reply that is valid except for a 26-word `why` on a claim graded `blocking: true` gives exit code 0 from `apply-grades`; the claim's status is `confirmed`, not `unconfirmed`; its `grade` record keeps `blocking` and `q2`, holds a `why` of exactly 25 words, `why_cut` true and `why_words` 26; the `grade-raw` text is the full reply. The test fails on the code before the change (captured in `./artifacts/t1-red.md`) and passes after it.
- A test shows a 25-word `why` is stored unchanged and its record has no `why_cut` and no `why_words` key.
- One test case per other rejection, each ending in a `grade-reject` record and no `grade` record: not a JSON line, wrong keys, unknown cid, repeated cid, `blocking` not a boolean, bad `q2`, `why` not a string, a missing line, a wrong canary answer. A reply that has an overlong `why` and one of these faults is still rejected.
- `test_two_bad_replies_leave_claims_unconfirmed` (line 852) passes unchanged: two invalid replies still leave the claims `unconfirmed`.
- A test builds a ledger that holds a `grade-raw` with an overlong reason and a `grade-reject` with the old reason text for it, finalizes it and shows `check` exits 0; and a test shows a report made with the new code, where the same reply was accepted, also passes `check`, and that changing a `blocking` value in its `grade` record makes `check` exit 6.
- `uv run pytest tests/skills/test_stoprule_script.py -q` passes (summary in `./artifacts/t1-green.md`), and the plugin copy of `stoprule.py` is byte-identical to the source.

## Task 2: Record the grader model only when the session passes one

Depends on: Task 1

Files: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` (`cmd_finalize` line 1558, the option at line 2013), its plugin copy, and `tests/skills/test_stoprule_script.py`.

The option `--grader-model` of `finalize` loses its default `sonnet`. Without the option the verdict record and the sentinel hold `grader_model` `unknown`, and no `,same-class` suffix is added. With the option the value is recorded as passed, and `,same-class` is added by the existing rule when `--reviewer-model` holds that value. `verdict_record`, `cmd_check` and the sentinel format are not changed otherwise: `check` keeps re-using the recorded value, so reports written before this change still pass.

Acceptance criteria:
- A new test shows `finalize` without `--grader-model` writes `grader_model=unknown` in the sentinel and `"grader_model": "unknown"` in the verdict record, also when `--reviewer-model` is passed, and that `check` exits 0 on that report.
- A new test shows `finalize --grader-model claude-haiku-5-5` records exactly that value, and with `--reviewer-model claude-haiku-5-5` records `claude-haiku-5-5,same-class`.
- The text `sonnet` no longer appears as a default in the option table of `stoprule.py`; a test fails if a default is put back.
- These pass without an edit to them: `uv run pytest tests/review/test_review_stoprule_roundtrip.py tests/review/test_review_ledger.py tests/skills/test_implement_unattended_report.py -q`. If one of them fails, stop and report it; do not change a reader in `src/superclaude/cli/review/`.
- `uv run pytest tests/skills/test_stoprule_script.py -q` passes (summary in `./artifacts/t2-green.md`), and the plugin copy of `stoprule.py` is byte-identical to the source.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:2013

## Phase 2: The skill text

## Task 3: Make the skill text say what the script now does

Depends on: Task 2

Files: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, its copy `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, and `tests/skills/test_spec_panel_stoprule.py` or `tests/skills/test_spec_panel_stoprule_unattended.py` for the pins. Read the string and hash pins of both test files before editing; change a pin only where the pinned sentence itself changes, and name each changed pin in `./artifacts/t3-pins.md`.

Changes, each as small as the sentence allows:
- Row S5 (apply-grades): add that a reason of more than 25 words does not reject the reply; the script stores its first 25 words and marks the grade record `why_cut`.
- Row S9 (finalize; F1): `--grader-model` is passed only when the session read the served model id from the grader call's own result or transcript; a requested model, an alias or a setting is never passed; otherwise the option is left out and the record says `unknown`. It never names a model that was not checked. Remove the literal `--grader-model sonnet` example.
- The failure row "grader reply invalid twice" (line 52) and the unattended status table (line 72) stay true and stay as they are; add no sentence that widens them.

Acceptance criteria:
- `SKILL.md` states both behaviours in rows S5 and S9, names no `src/superclaude/` path, and its plugin copy is byte-identical (`test_mirror_parity` passes).
- A test pins one phrase of each new sentence (the cut reason and the `unknown` model) so a later edit cannot drop them silently.
- `src/superclaude/agents/finding-grader.md`, `refs/rubric.md` and `src/superclaude/commands/spec-panel-stoprule.md` have no diff against `origin/integration`, and the rubric hash test passes.
- `uv run pytest tests/skills/test_spec_panel_stoprule.py tests/skills/test_spec_panel_stoprule_unattended.py tests/skills/test_stoprule_script.py -q`, `make lint`, and `make sync-dev` followed by `make verify-sync` all pass (summary in `./artifacts/t3-gate.md`).
- `./artifacts/t3-no-weaker.md` names, for the pull request text, the tests that show no review passes that fails today for a reason of substance: the per-rejection tests of Task 1 and `test_two_bad_replies_leave_claims_unconfirmed`.
