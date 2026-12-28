# Part 08 of issue 1672: cases, controls and pilot for check 1

Source: `.dev/issues/1672/parts/08-remove-fix-pilot.md`; design: `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` FR-4, FR-5, FR-10, FR-16 to FR-18, FR-66. Builds on `.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py` (part 07). `proof.py` already runs `prepare` (needs `pool`, `screen`), `pilot` and `run` (need `controls`, `run`).

## Deliverable

The case list (40 scored, 5 pilot, reserve), screening, ten plants, the unrelated-failure control, and the pilot with its figures written down.

## Requirements

1. `pool(repo, rule)`: every pull request on the first-parent line of `rules/shared.json` `base_commit` since the rule's `since` whose title starts with `fix`, that changes a `tests/**/test_*.py` file and a `.py` or `.sh` file under `src/`. A count on 2026-12-27 gave 109.
2. `screen(case, box)` answers only whether the case can run: the import probe and one run with the fix. It returns a reason (no changed test, no test passes with the fix, over the time limit, broken) or None, and never runs without the fix.
3. `proof.py prepare` writes `fix_removed/cases.json`; a screened-out case is replaced from the reserve and recorded.
4. Plants: the first 10 `proved` cases from the end of the reserve order, every proving test weakened by script. Five ways, two each: empty body; the compared value compared with itself; the condition replaced by `True`; the failure swallowed by `try/except`; a skip mark, with another passing test still in the run. A case a way cannot apply to is passed over for that way. Answer: `not_proved`.
5. `controls(box)` returns rows for the ten weakened cases (`not_proved`), the same ten unchanged (`proved`), and one made-up case whose test fails for an unrelated reason (must not be `proved`). A wrong answer is a `broken` row.
6. A `proved` case is labelled `text_only` in its reason when every proving test calls `read_text` in its body.
7. Pilot: run the controls and 5 pilot cases; write time per case, the share of cases screened out, and the share of flags that look false (read by the worker, no model) to `fix_removed/PLAN.md`.
8. Copies borrow the source's history (`git clone --shared`) instead of copying it: measured on 2026-12-27, a full copy takes 20 s and 3.1 GB, a borrowing one 7 s and 1.4 GB.
9. Every run of copied code finds stand-ins for `claude`, `gh` and `orca` first on `PATH`, each exiting with an error.

## Tests written first

Screening output holds no flag information; an unrelated failure does not read as `proved`; the pool filter on a made-up history; each of the five weakenings turns a proving test into `not_proved`; `text_only`; the stand-ins; a borrowing copy has no remote and leaves the source unchanged.

## Not in this part

Freeze, readers, the reader question for `items.py`, the scored run (part 09). No change to a file under a freeze. No paid model call.

## Constraints

- Change only under `.dev/eval-workspaces/exp-proof-checks/` and the task folder.
- Line budget: at most 450 hand-written lines; `cases.json` and `plants.json` are generated and counted apart.
- No model call.
- Old test code from past pull requests runs on this machine as this user. It is not a sandbox.

## Found by the review of the first plan (required)

- Each `screen` call copies into its own new subfolder of the box and removes it: `proof.py prepare` gives a case and all its replacements one box.
- A weakened control's case id differs from its unchanged twin's (suffix `:weakened`).
- The existing test `test_prepare_still_stops_by_name` is replaced before `screen` is added; no test calls `proof.py prepare` on the real repository.
- The unrelated-failure control has one passing test beside the failing one and requires state `ok` with outcome `not_proved`.
- A candidate is a plant only when every non-proving test that passed with the fix also passes or skips in both runs without it.
- The comparison rewrite replaces the whole comparison with `a == a`. The comparison and condition rewrites apply only when assert statements are the only checks in the test.
- Exactly ten plants, two for each way; otherwise stop and report.
- Also: a new box for each control; `plants.py` redraws the reserve and skips every case already in `cases.json`; the skip rewrite adds `import pytest`; the borrowing test checks `.git/objects/info/alternates`; screening reasons are redacted.

## Revision 1

- Replaces package: TASK-WF-removeFixPilot-20261227-203855 (archived under .dev/tasks/archive/TASK-WF-removeFixPilot-20261227-203855/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/reflect/pre-removeFixPilot-r2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-removeFixPilot-20261227-204200 (archived under .dev/tasks/archive/TASK-WF-removeFixPilot-20261227-204200/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/reflect/pre-removeFixPilot-r3/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
