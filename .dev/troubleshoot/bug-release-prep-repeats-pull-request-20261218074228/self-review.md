# Self-review of the merged fix proposal (Wave 4 sanity check)

Worker: troubleshoot-analyst (lens: self-review), an independent reviewer that did not produce the proposal. Persisted by the parent on receipt, 2026-12-18T08:23:30Z. Raw verdict: **PASS**. Mapping (Wave 4): PASS maps to `OK`; no blocker, so Wave 5 proceeds. CONDENSED from the returned review; findings and verdict are kept.

Reviewed: `adversarial/merged-output.md` (before the parent's follow-up edits listed at the end), the acceptance criteria, both target files, the five release-prep test files plus `tests/docs/test_release_procedure.py`, the write-verb scan in `test_worker_contract.py`, `tests/release_prep/test_parity.py` and `test_proof_selectors.py`, the pr-submit output table and merge-guard section 6. The proposal text has no em or en dashes (grep: 0 hits). The reviewer did not open all 26 test files that mention release prep; it grepped the rest and none reads these two files.

## 1. Tests: no existing test breaks

Walked through every assertion that the inserted text could affect and found all still pass: `test_release_prep_protocol.py` `:56-73` (E- code sets), `:76-96` (check, stage and commit lines), `:127-135`, `:138-143` (slash commands in the Waves section), `:146-155` (`integration`, `master`, source paths), `:158` (dashes), `:162-166` (`git push|merge|tag`, `gh pr|api`); `test_release_prep_ends_at_open_pr.py:36-61` (waves 0 to 3, the two-line window keeps the stop sentence, the `PREP_PR_OPEN` row); `test_release_prep_runs_post_release.py` `:81-88`, `:91-104`, `:123-140`, `:143-158`; `test_release_prep_recovery.py` `:112-125` (the first `RELEASE_PREP STOPPED` template stays in line 80), `:127-129` (no `E-` code, the word "table" stays), `:247-250`, `:392-400`, `:200-210`; `tests/commands/test_release_prep_command.py:88-92` (holds only if the new bullet sits at the same position in both files); `tests/docs/test_release_procedure.py:277-285`; `tests/release_prep/test_parity.py:261-277`; the scan in `test_worker_contract.py:3242-3296` (no `git add|commit|push|merge` or `gh pr|api` in the new text). No `plugins/` mirror of either file exists.

New test cases: 1 to 3 fail today (`SKILL.md` has no `merge_guard`, no "draft", no "Repeat, in any sentence"; its only "Read back only" is line 66, reading "`status` and `report_path`"); case 4 passes today.

## 2. Edge cases

- **Medium**: the Wave 3 sub-bullet takes the reason from `status` but says "nothing else of its report", while the Return contract paragraph said "never from the pr-submit report"; a strict reader could drop the reason (REQ-1448001). Correction: "from this skill, the script's last line and the three fields Wave 3 names". (Applied by the parent.)
- **Medium**: the script's last line says "merge PR N in GitHub (the Merge commit button)" (`scripts/release_prep.py:437-444`) while the sentence above it says "make it ready first". The proposal lists this as a follow-up; correct, because the criteria keep the result line intact.
- Note: a held draft still reaches `PREP_PR_OPEN` because the script ignores drafts, so it does not become `E-SUBMIT`; implied, not stated (added by the parent as a follow-up note).
- Note: `merge_guard` `held` also covers a merged or closed pull request and a failed push (`merge-guard.md:308-311`); a merged or closed one ends in `E-SUBMIT`, so the risk is low.
- Note: a `merge_guard_live` value of `unknown` has no wording; "with any other value except `released`, or none" reads awkwardly.
- Note: the proposal does not say which of the three sentences the fixed held sentence fills.

## 3. Requirements

REQ-1448001 met; REQ-1448002 met by reference, **medium**: the Return contract paragraph never used the words "draft" or "command", so the prohibition was indirect there (correction: add "held draft" and "no command, flag or snippet"; applied by the parent); REQ-1448003 met; REQ-1448004 met. The three-sentence limit and the final result line are restated in the Return contract paragraph.

## 4. Follow-up

- Note: the bullet-list equality test is ordered, so say "last bullet in both files" (applied).
- Note: the module docstring of `test_release_prep_ends_at_open_pr.py:5-6` says "Every case failed on the text before the change"; case 4 passes today (applied as a test-plan note).
- Note: case 2's phrase needs a plain ASCII apostrophe; case 1's phrase "Read back only" also exists at `SKILL.md:66`, so scope it to Wave 3 (applied).
- No docs page quotes the old or new sentences; `docs/user-guide/commands.md:484` and `:486` describe `PREP_PR_OPEN` and "open, green and clean" with no held-draft case (a doc follow-up, not a contradiction, pinned by no test).
- Not done: the live re-run, a draft word on the `PREP_PR_OPEN` line (pinned by `tests/release_prep/test_script_rules.py:24-28`), and whether the nested Skill-tool result exposes `merge_guard` at all.

VERDICT: PASS

## Parent actions after the review (2026-12-18T08:24:30Z)

Applied to `adversarial/merged-output.md`: the Return contract paragraph now names "a held draft" and "no command, flag or snippet is written" and the three fields; the new bullet is placed last in both files; test case 2 phrases and the case 1 scope were updated; the follow-up notes were added. No blocking finding was open, so no fix cycle ran.
