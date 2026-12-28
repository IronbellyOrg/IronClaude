# Summary: #1777 Part 4, the five cross-script findings

Part 4 of 4 of issue 1777 (the approved split). Parts 1 to 3 merged as PR 2036, PR 2043 and PR 2051. One pull request against `integration`; no follow-up issues. Scripts are under `src/superclaude/skills/sc-issue-protocol/scripts/`. All five findings are graded low in the audit report `.dev/audits/fable-consolidated/areas/15-skill-issue.md` at commit ef0a4989. Do not weaken any guard or check, including the existing tests that keep `issue_criteria.py`, `precedent_lookup.py` and `origin_repo.py` on the standard library only.

- C-0856: state files are replaced in six different ways and several writers write in place (`estimate_filter.py` input and active-run pointer, `merge_related_issues.py`, `build_shortlist.py`, `fetch_candidates.py`, `issue_prepare.py` `write_out`, `eval_allowed_files.py` `write_json`); `build_shortlist.py` deletes the old group files before it looks the flagged numbers up. Wanted: one new sibling helper used by the in-place writers, and the lookup before the delete. Already atomic writers with their own file-mode rules stay as they are.
- C-0857: the `--repo` value is checked by different patterns, and not at all in `issue_criteria.py extract` and `estimate_lookup.py`. Wanted: the pattern of `issue_prepare.py` in `issue_criteria.py`, `estimate_lookup.py`, `fetch_candidates.py`, `find_related_comment.py`, `precedent_lookup.py`, `clickup_claim.py` and `orca_worktree.py`, with a test that the copies are identical. `origin_repo.py` already rejects `.` and `..`.
- C-0858: four `git`/`gh` starts have no timeout: `issue_criteria._fetch_body`, `origin_repo.read_origin`, `jev_trial.store_dir` (which also raises when `git` is missing) and `eval_allowed_files.extract_checkout`. Wanted: a timeout treated as the same failure as a non-zero exit.
- C-0859: three parsers find the constants block of `refs/estimate.md`. Wanted: one function in `estimate_lookup.py`, used by `read_registry_path`, `_constants_span` and `estimate_filter.registry_from_constants`; the definitions hash of the shipped `refs/estimate.md` must not change.
- C-0860: `jev_trial.py` and `eval_allowed_files.py` ship in the installed skill. The finding asks to remove them once the trial and the eval are over. No code change; record why in the pull request text.

Wanted: each changed behaviour has a test that fails without the change. The pull request body has one line per finding and names the issue with `Refs`. Tests, lint and sync pass: `uv run pytest tests/skills -q -k issue`, `make lint`, `make sync-dev && make verify-sync`.

## Revision 1

- Replaces package: TASK-WF-part4Summary-20261227-211942 (archived under .dev/tasks/archive/TASK-WF-part4Summary-20261227-211942/)
- Review report: .dev/reflect/pre-part4Summary-20261227212000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part4Summary-20261227-212429 (archived under .dev/tasks/archive/TASK-WF-part4Summary-20261227-212429/)
- Review report: .dev/reflect/pre-part4Summary-20261227212000/rereview-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part4Summary-20261227-212837 (archived under .dev/tasks/archive/TASK-WF-part4Summary-20261227-212837/)
- Review report: .dev/reflect/pre-part4Summary-20261227212000/coordinator-review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-part4Summary-20261227-214000 (archived under .dev/tasks/archive/TASK-WF-part4Summary-20261227-214000/)
- Review report: .dev/reflect/pre-part4Summary-20261227212000/coordinator-rereview-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
