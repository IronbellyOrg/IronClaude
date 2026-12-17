# Stage-skip report (2026-11-25)

Branch ironbelly/stage-skip-recommend (already contains origin/integration 4e35750e7). Committed locally, not pushed, no PR.

## Files changed
- src/superclaude/skills/sc-issue-protocol/refs/claim.md (Wave 5 steps 1, 2)
- src/superclaude/skills/sc-issue-protocol/SKILL.md (claim step 6, error table row)
- src/superclaude/skills/sc-issue-protocol/refs/chains.md (Goal sent section)
- src/superclaude/skills/sc-issue-protocol/templates/next-steps.md (Default row line is without --stage only)
- src/superclaude/commands/issue.md (--stage row, /sc:recommend row)
- tests/skills/test_issue_protocol.py (new test_stage_claim_skips_recommend_and_plain_claim_keeps_it)
- No change needed: templates/recommend-record.md; plugins/superclaude/ holds no copy of sc-issue-protocol or issue.md (only sc-recommend and help).

## Test output
- uv run pytest tests/skills tests/commands/test_issue_command.py: 2409 passed, 2 skipped
- make sync-dev, make verify-sync: All components in sync
- make lint: All checks passed
- Nothing under .claude/ staged.

## Diff stat
a616373de fix(issue): skip /sc:recommend when a claim carries --stage

 src/superclaude/commands/issue.md                        |  4 ++--
 src/superclaude/skills/sc-issue-protocol/SKILL.md        |  4 ++--
 src/superclaude/skills/sc-issue-protocol/refs/chains.md  |  2 +-
 src/superclaude/skills/sc-issue-protocol/refs/claim.md   |  4 ++--
 .../skills/sc-issue-protocol/templates/next-steps.md     |  2 +-
 tests/skills/test_issue_protocol.py                      | 16 ++++++++++++++++
 6 files changed, 24 insertions(+), 8 deletions(-)

## Pull request (2026-11-25)
- URL: https://github.com/IronbellyOrg/IronClaude/pull/833 (base integration, repo IronbellyOrg/IronClaude, body has "Fixes #832"). Open, not draft, not merged.
- Command: /sc:pr-submit --monitor 3. Status: terminal_clean (review) then CI clean.
- Review outcome: Augment and Codex both showed activity and both came back clean on head a616373de. No findings, no review fixes, round counter 0.
- CI outcome: first run on a616373de failed "Check ruff formatting" (my new test was not ruff-formatted); the two verify-sync hook test failures were a knock-on, because the sync step never ran after the format step failed. Fixed in dd1286445 (format only, one commit, pushed fast-forward). Re-run on dd1286445: all 6 checks pass.
- After the CI-fix push no re-review was requested (protocol: CI pushes do not re-trigger reviewers), so the reviewers' clean result is for a616373de; dd1286445 is a formatting-only change to the test.
- Merge guard: PR was made a draft before the fix commit and marked ready after the push (a first attempt to commit failed on a git flag order mistake, nothing pushed, then redone).
- Not done: the JSONL write-ahead run log was not kept for this run (polling and gates were run from an ad hoc driver in /tmp/prsubmit), so --resume is not available for it.
- Local ruff 0.17.3 also flags 6 other markdown files in src/ that this change did not touch; CI does not, so left alone.
