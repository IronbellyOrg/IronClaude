# Reflect report (UC-1, pre-execution): plan TASK-WF-followupSource-20261201-120109

Mode: pre. Tier reached: 2 (two heterogeneous reviewers: sonnet and haiku, read-only `reflect-reviewer` agents). Status: partial.

Run limits, stated plainly: blind calibration by `confidence-calibrator` was not run, the `sc-adversarial-protocol` debate was not run, and no evidence-validator agent ran. The orchestrator merged the two cards by hand and re-read the cited lines for the five findings that carry the most weight (B1 to B5) in the current files. `merge_method` is therefore not `adversarial`, and the report is marked partial. The reviewers could not run tests, so test failures below are derived from reading the assertions.

## Findings (merged, de-duplicated)

Blocking (9):

- B1 (Missing). Task 1 adds `Secrets:` to the brief head but not to the `HEAD` golden constant of `tests/issue_pipeline/test_brief.py:21-30`, which `test_golden_brief_per_allowed_status` (lines 62-65) compares with exact equality. The task's own pytest check cannot pass. Re-read: confirmed. (reviewer 1 F1, reviewer 2 QA-1)
- B2 (Missing). Task 3 adds two parameters to `brief.build`, but `tests/issue_pipeline/test_brief.py:234` asserts the exact parameter list `["issue","stage","route","nonce","level"]`. Re-read: confirmed. (F2, QA-2)
- B3 (Decision). Task 4's `audit <PR> --issue <N> --verdict <file> --match <M>` has no `--dir`, but `verdict_load` (`settle.sh:544-552`) refuses without `--dir` and a matching `evidence.md`. The done and not_done golden cases cannot run. Re-read: confirmed. (F3, QA-3)
- B4 (Decision). `find_issue` and `read_issue` escalate through `issue_out` (`settle.sh:211-221`), which prints `ISSUE escalated ...`, so Task 4's "prints only AUDIT lines" cannot hold for lookup failures unless the plan says how the prefix is switched. Re-read: confirmed. (F4)
- B5 (Missing). Task 5 adds a top-level `audit:` result field, but `test_result_template_holds_every_field_and_parses` (`tests/skills/test_closeout_protocol.py:3318-3326`) asserts the exact key set and `templates/result.md` says no key is added. Task 5 names neither. Re-read: confirmed. (F5, QA-5)
- B6 (Decision). The source flags a merged `Fixes` pull request whose issue still has remaining items; Task 4 clears an open issue and Task 5 runs the audit only after `already_closed`, so an open or reopened issue with a merged `Fixes` pull request is never flagged. (QA-4)
- B7 (Missing). Task 4 defines `AUDIT escalated why=issue_lookup_failed|no_verdict`, but Task 5's `audit:` field can only say `flagged`, `clear` or `not_run`: a failed audit has no reported reason. (QA-6)
- B8 (Decision). Task 6 checks "no commit, push or pull request" with an unchanged local HEAD only, and no saved baseline hash; HEAD cannot show a push or pull request. (QA-7)
- B9 (Decision). Task 6 asks for "the four limits above" but the task text names three. (QA-8)

Medium (5):

- M1. The source lists the brief rules as Fixes or Refs, secrets, gate, round; the plan puts `Secrets:` in the head and pins only head, marker, handoff, launch. (F6)
- M2. Task 2 gives `Issue line:` and `Regression gate:` to levels worktree and full, where the launch prompt says no commit and no push. (F7)
- M3. `render_prompt` also refuses duplicate prior pull requests; Task 3 says it mirrors it but lists no duplicate refusal. (F8)
- M4. Task 3 adds the slots `{ROUND}` and `{PRS}` against the source's "slots are only `{N}`, `{STAGE}`, `{NONCE}`", and no task updates the stale template header and module docstring. (F9)
- M5. Task 4 does not fix the branch order (state, then links, then verdict) or the `unclear` outcome of the audit. (F10)

Note (4): `links=` is computed in `find_issue` (`settle.sh:285-292`), not near line 217; `settle.sh` usage text does not list `audit`; Task 5 says "three files" and names four; the `audit: not_run` check is a text grep, not a run. (F11 to F14)

## Counts

finding_counts: blocking 9, label_high 0, medium 5, note 4.

Route (Wave 4R rule): B >= 4, so `regenerate`.

## Coverage map

Every source requirement maps to at least one task (reviewer 1 and reviewer 2 coverage maps agree). Item 3's "remaining items" trigger is only partly met (B6).

## Grounding

All file, function and helper names the plan cites exist (reviewer 1 and 2 grounding checks). Wrong or incomplete: the `links=` location (N1), the tests listed in B1, B2 and B5, the `--dir` input (B3).
