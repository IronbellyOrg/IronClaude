# Evidence Validation Report

Worker: evidence-validator. Persisted by the parent on receipt, 2026-12-18T08:28:10Z. Table of verified citations and the structural assertions are as returned; the notes are shortened.

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/REPORT.md.draft
**Timestamp**: 2026-12-18T08:25:44Z
**Total citations**: 12
**Verified**: 11
**Dropped**: 0
**Passed through (command, no reexec)**: 1
**Suggested report status**: success

The validator read every cited file at the cited line itself.

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:75` | verified |
| 2 | file:line | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:80` | verified |
| 3 | file:line | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:66` (also: the pr-submit call at line 75 has no read-back rule) | verified |
| 4a | file:line | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:118` | verified |
| 4b | file:line | `src/superclaude/commands/release-prep.md:66` | verified |
| 5a | file:line | `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:135` | verified |
| 5b | file:line | `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:139` | verified |
| 5c | file:line | `src/superclaude/commands/pr-submit.md:94` | verified |
| 6 | file:line | `scripts/release_prep.py:439` (no `draft` or `isDraft` anywhere in the script, case-insensitive) | verified |
| 7 | file:line | `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:295` | verified |
| 8 | file:line | `/home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/issues/1374/stage6-record.md:26` | verified |
| 10 | file:line | `tests/skills/test_release_prep_protocol.py:166` | verified |
| 11 | file:line | `tests/commands/test_release_prep_command.py:91` (the Will Not half is at line 92) | verified |
| 12 | test name | `tests/skills/test_release_prep_recovery.py::test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code` (defined at line 109; the three pins exist at lines 112-115, 127-128 and 129) | verified |

## Dropped citations

none

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 9 | `grep -c "gh pr ready 1 --repo clayphi/ic-scratch-1374-prep-test" .../stage6/run.jsonl` → `2` | Not re-run, per policy. A read-only pattern search by the validator found 2 matching lines, 726 and 727 of `run.jsonl`, which fits the draft's account (final assistant message and result record). Not degraded. |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no | none | none | No definite enum headline; all four calibrations 0.67 (at or above 0.50); `terminal_augment_no_response` and `merge_guard: held` both appear in the captured failing-run stream. |
| A2 | skipped | none | none | input absent: diff_path (null); `assertion_skipped: A2 (diff_path)` |
| A3 | no | none | none | The draft's only timestamp, `Date: 2026-12-18T08:24:15Z`, is earlier than the draft's mtime 08:25:22Z and is not T00:00:00Z. |
| A4 | no | none | none | `hc0-boundary-scan.md:3` has `pipeline_hardening_applicable = false`; its nine rows are all `not_applicable`. |
| A5 | no | none | none | `candidate-fixes.md:14` has cluster state `competing`; the Wave 4 debate ran. |
| A6 | no | none | none | `diagnosability-tasklist.md:14`: zero discriminator rows. |
| A7 | no | none | none | `execution-locus.md:6` resolves RUN-SITE to `SKILL.md:80`, not `pending-producers`. |
| A8 | no | none | none | The failing arm is a nested model session, not a CI job. |
| A9 | no | none | none | One failing arm, no reference arm; no Reference-context values. |
| A10 | no | none | none | `diagnosability-tasklist.md:3` has `capability-verdict: n/a`; `usable-capture-routes: 1`. |

## Notes

- Item 11 is looser than the others: the quoted assert at line 91 is the Will Do equality; the Will Not half is line 92. The report-writer may cite `:91-92` (applied by the parent).
- Item 12 is a slight paraphrase: the test asserts the Return contract names either no `E-` codes or every code of the table; a new paragraph must not name a single `E-` code.
- Citations outside the Evidence section also check out (`SKILL.md:66`, `scripts/release_prep.py:437-444`, `merge-guard.md:135-139`, `tests/release_prep/test_script_rules.py:24-28`, `docs/user-guide/commands.md:467` and `:486`; line 484 was not read in full).
- The validator did not read `run.jsonl` lines 52, 304-308, 514 and 726-727 in full (very long lines); pattern matches only. A1 does not depend on them.
- A5's second clause is ambiguous; read as tied to the consensus premise (no card claims consensus).
- No repo-rule violation found in the draft (no `.claude/` staging, no `gh pr create`, no installed primitive told to read a `src/superclaude/...` path).

## Parent receipt (2026-12-18T08:28:10Z)

Status merge: validator suggests success; no prior blocked or failed contribution; no structural FAIL; no citation dropped, so no consequence to apply in step 3.25 beyond the item 11 wording. Final status: success.
