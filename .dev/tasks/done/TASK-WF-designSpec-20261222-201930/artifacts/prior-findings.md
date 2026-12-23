review: 4 of 4
verdict: PASS (no blocking finding is open; prior blocker F2 is resolved)

Saved by the coordinator session from the returned text of the re-reviewer (agent a5e69b0d0159414e6, claude-gw-tier1b). Baseline: `.dev/tasks/archive/TASK-WF-designSpec-20261222-200838/TASK-WF-designSpec-20261222-200838.md`. Candidate: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-201554/TASK-WF-designSpec-20261222-201554.md`. The `diff -w` output is in `re-review-3-diff.txt` beside this file.

## Step 1: evidence block

The reviewer used the coordinator's `diff -w` output (`re-review-3-diff.txt`). It has two hunks: L6, which only changes the slug, and L94.

**L94 (Task 4 acceptance, search of `scripts/creator.sh` for the protected names)**

BEFORE (baseline):
```
- The script holds no branch name in any form (a search of it for each name that `PROTECTED_BRANCHES` lists finds none), reads the names beyond the three roles only from the shared protected-branch list (F1), and `uv run pytest tests/identity/test_no_typed_names.py -q` passes unchanged.
```

AFTER (candidate):
```
- No protected branch name is used in the script as a branch value (F2): a search of it for each name that `PROTECTED_BRANCHES` lists finds no hit that is quoted or in backticks as a branch to use, in a comparison or `case` pattern, or after `origin/`, `refs/heads/`, `--base` or `--base-branch`, and each remaining hit is a role key (the key argument of `read_role`, the `roles.<role>` key path) or a comment about role keys; the names beyond the three roles are read only from the shared protected-branch list (F1); and `uv run pytest tests/identity/test_no_typed_names.py -q` passes unchanged.
```

## Prior blocking finding

**F2: resolved.** Checked against the AFTER text only.

- **The failure is gone.** `PROTECTED_BRANCHES` is `("master", "main", "integration", "staging")` (`vcs_rules.py:36`). The model script calls `read_role staging STG` (`preflight.sh:39`) and reads `roles.$1` (`preflight.sh:29`). Both are role-key uses. The new line explicitly allows "the key argument of `read_role`" and "the `roles.<role>` key path" as remaining hits. A script that reads development, staging and release as Task 4 requires can therefore pass.
- **A protected name cannot be typed as a branch value.** The line forbids hits that are quoted or in backticks as a branch, in a comparison or `case` pattern, or after `origin/`, `refs/heads/`, `--base` or `--base-branch`. The second clause is a catch-all: any remaining hit must be a role key or a comment about role keys, so a bare assignment such as `X=master` or a command argument such as `git merge-base HEAD main` still fails. The words `master`, `main` and `integration` are not role keys, so they cannot survive as remaining hits.
- **It matches `tests/identity/test_no_typed_names.py`.** That test matches backticks, `origin/` or `refs/heads/`, and `--base` or `--base-branch` (lines 41-44). Every form it matches is in the new list. The new line is stricter, not looser, and its "passes unchanged" clause is intact.
- **It fits the other Task 4 lines.** L89 still requires the three roles plus a readable shared list. L95's throwaway-repository smoke is a test of the script, not of the script's text; the shared-list refusal still comes from the copied helper folder. The "names beyond the three roles are read only from the shared protected-branch list (F1)" clause agrees with L24, L134 and L152.
- **It fits Task 16 and Task 15.** Task 16's "Branch values come from the copied roles file or the copied shared list" is unaffected. Task 15's backtick test over the roles helper values is compatible.
- **No new contradiction and no unpassable check.** The only residual risk is a reading of "remaining hit" that is too literal (F7, a Note).

## New findings

None blocking.

## Follow-up candidates (Medium, held, not graded blocking)

All of these are carried from the prior report. None of them is in a hunk changed this round, so they are origin=unchanged. The reviewer judges each still a real defect in substance, and nothing named rests on any of them.

- **F3 (Task 16, Task 7).** The rehearsal's fake `uv` must forward `vcs.py` calls to the real Python. `FAKE_UV` in `release_testing_fakes.py` accepts only `run --no-project python ...`, and the Constraints say only `uv run --no-project`. A fake `uv` that merely answers the plan gate would break the "refusal comes from the copied list" checks in Task 16 and Task 4.
- **F4 (Task 4 or Task 7).** There is no stop code for a roles file or shared list that vanishes after wave 0. `E-SKC-NOT-IRONCLAUDE` is defined for missing or invalid files only at preflight. `push-check` in wave 6 reads the shared list again.
- **F5 (Task 12).** The fourth stop line and the `Run folder: none` rule are not stated in the Result task text.
- **F6 (Task 11).** The wave 5 "no other writer" reminder is not stated in the Resume task text.

## Notes

- **F7 (origin=changed, Note).** "Each remaining hit is a role key ... or a comment about role keys" is read by hand, not by script. A bare-word search also matches a shell function named `main`, the word "integration" in an unrelated comment, or substrings such as "remain". Such a hit is neither a role key nor a comment about role keys. An implementer can avoid it by choosing different names. Nothing named rests on it, so it is a Note.
- Task 5, Task 6 and Task 7 still say "types no branch name" without the by-form detail. They are unchanged lines, they agree with L94 in meaning, and the reviewer records no finding.

## What I covered

- Both diff hunks. L6 is only a slug change, so L94 was treated as the only substantive change.
- Prior blocker F2, against the AFTER text only.
- The consistency checks named in the brief: `tests/identity/test_no_typed_names.py`; `preflight.sh` lines 26-40; `vcs_rules.py:36`; L89, L95 and L96 of Task 4; Task 7 (L134, `push-check`), Task 8 (L152) and Task 16 (L279).
- The reviewer ran no commands, edited nothing, and did not run the throwaway-repository smoke.

scoped PASS: changed lines + prior blockers; 4 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a fake `uv`; and stand-in writers for the callees' proof files", "refs": ["Task 16", "Task 7", "release_testing_fakes.py FAKE_UV"], "claim": "The rehearsal's fake uv is not told to forward vcs.py calls to the real Python, so a fake that only answers the plan gate cannot produce the refusal that must come from the copied shared list."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`.", "refs": ["Constraints base adaptation 1", "Task 7 push-check"], "claim": "No stop code is stated for a roles file or shared list that vanishes after wave 0, although push-check in wave 6 reads both again."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`## Result` (rule sentence, the three stop lines, the result block with every key of section 2.5", "refs": ["Task 12"], "claim": "The fourth stop line and the Run folder: none rule are not stated in the Result task text."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`## Resume` placed between `## Waves` and `## Nesting`", "refs": ["Task 11"], "claim": "The wave 5 no-other-writer reminder is not stated in the Resume task text."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and each remaining hit is a role key (the key argument of `read_role`, the `roles.<role>` key path) or a comment about role keys", "refs": ["Task 4 L94"], "claim": "The remaining-hit clause is judged by hand and a literal bare-word search also hits a function named main or an unrelated comment word, which an implementer avoids by naming."}
{"prior": "F2", "status": "resolved"}
```

reviewer_model_self_report: claude-gw-tier1b[1m]
