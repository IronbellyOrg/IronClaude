# Reflect report (UC-1 pre, Tier 2, degraded)

Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-223554/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-223554/TASK-WF-remediationSourc-20261201-223554.md`
Verdict: FAIL (3 blocking findings). Status: partial.

## Degraded components (stated plainly)

Run by the coordinator session with the three reviewers (sonnet, haiku, opus). NOT run: per-card blind calibration, the adversarial merge through the adversarial protocol, and the evidence-validator agent. Instead the coordinator re-Read the cited lines of every blocking finding itself (B1, B2, B3 below) and merged by hand. Medium and Note findings were not independently re-verified.
Coverage: parsed_count 0, inferred_count 32, coverage_degraded parsed-sparse, union coverage 27/32 by script; the 5 misses were read by hand: 4 covered, 1 (K_swept = 5) implicit only.

## Blocking findings (all verified by coordinator Read)

- B1 Blocking (Missing): Task 2 adds an 18th `not_merged` row to `refs/settle.md`, but two tests pin the row count at 17 and no task changes them. Evidence: `tests/skills/test_closeout_protocol.py:2857` (`== 17`), `:3432` (`len(why_tokens) == 17`). Affected: Task 2, and the full-suite checks of Tasks 6 and 7. Found by haiku and opus.
- B2 Blocking (Missing): the new `gh pr view ... --json mergedAt` lines in `cmd_task` and `cmd_entry` need exact-text rows in `WRITE_VERB_CLASSIFICATION`, otherwise `test_every_write_verb_hit_is_classified` fails. Evidence: `tests/skills/test_worker_contract.py:3727-3751` (existing exact-text rows for settle.sh), `:3755-3756`. The plan neither lists that file nor runs it. Affected: Tasks 4, 5, 7. Found by opus.
- B3 Blocking (Missing): Task 7 requires `make verify-sync`, but this worktree has no `.claude/skills/` copy, so it fails today, and the plan forbids `make sync-dev`. Evidence: `Makefile:171-187`; Glob of `.claude/skills/sc-closeout-protocol/*` found nothing. Affected: Task 7. Found by all three.

## Medium findings (recorded, never repaired)

- M1 Task 6 `Depends on` lists only Task 5; its full-file check also needs Tasks 3 and 4 (sonnet).
- M2 Task 7 positive-witness command has no `-k not_merged -v` run, yet its acceptance line expects the cases listed (sonnet; graded Medium: the outcome is stated, only the flag is missing).
- M3 Task 1 unreadable-PR test does not name `--issue-done`, so `task` prints `not_reached` before the gate (opus).
- M4 HC3 (K_swept = 5) and HC5 (off-path post review) are constraint text only, with no step (sonnet, opus).

## Notes

- Error-table row for `not_merged` arrives in Task 6, leaving one SKILL.md table test red during Tasks 3 to 5 (opus).
- Text added to docs and comments must not contain `gh pr` or `gh api`; a comment naming `orca` must not contain ` --pr` (opus).
- Draft PR row equals the OPEN row in the fake gh; PR absent equals exit 1 (sonnet, opus).

## finding_counts

blocking: 3, label_high: 3, medium: 4, note: 3

Gate placements and the pinned tests (`:2607`, `:3013-3019`, `:2905`, `:3134`, `:4097-4136`) were checked by opus and sonnet and hold.
