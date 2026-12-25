# The write guard cannot be widened, and its tests leave the real home folder alone

## In plain words

Background: The evaluation harness may write only below a short list of allowed folders. Today, if an allowed folder is itself a symbolic link (a pointer to another folder), the harness accepts writes in the folder it points to. A folder name of `.` or `..` is also accepted as an evaluation folder. And one test file works on the developer's real `~/.claude` folder. This is part 2 of seven of issue 1763.
What each answer does: No answer needed.
Risks: A developer who made `/tmp/eval-runs` or `.dev/eval-runs` a link to a larger disk is refused after this change and must use a real folder or a mount. The pull request must say so.

Parent: issue 1763. Audit findings: C-1047, C-0423, C-0511, done in that order. Estimated size: about 4 hours (an estimate, not measured).
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, "Deliverable 2". Interfaces: `.dev/issues/1763/design-spec.md`, section 2.2.

## What it delivers

1. First (C-1047): `tests/cli/eval/test_hard_guard_real_home.py` uses a stand-in home folder inside a temporary folder. The skip for machines without `~/.claude`, the clean-up fixture and the assertions that accept a leaked folder are removed.
2. Then (C-0423): `_resolve_prefix` in `src/superclaude/cli/eval/config.py` resolves the parent of an allowed folder but leaves the folder's own name unresolved. An allowed folder that is a link no longer allows its target. A linked parent such as `/tmp` keeps working. The two other checks in `src/superclaude/cli/eval/isolation.py` use the same helper and change with it.
3. Then (C-0511): the path-safety pattern in `src/superclaude/cli/eval/artifact_layout.py` rejects `.` and `..`. Names such as `my_eval-1.0` stay valid.
4. One sentence in `docs/eval/scratch-roots.md` (line 38) is corrected. The existing test `test_resolve_prefix_helper_handles_relative_and_absolute` gets an expected value that does not depend on the machine.

Not included: a link deeper inside a folder given with `--output-dir` is still followed (a different hole, recorded as not done); a folder replaced by a link after the check.

## Acceptance checks

- A path below an allowed folder that is a link is refused with exit code 2, before anything is written in the link's target.
- A normal allowed folder inside a linked parent is still accepted.
- No test in `tests/cli/eval/test_hard_guard_real_home.py` reads or writes the real `~/.claude`.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line each for C-1047, C-0423 and C-0511 and says "Refs" with this sub-issue's number.

## Tests that fail before the change

| Test and file (under `tests/cli/eval/`) | It asserts | Why it fails today |
|---|---|---|
| `test_stand_in_claude_dir_is_temporary`, `test_hard_guard_real_home.py` | The folder under test is inside the temporary folder and is not empty | The fixture returns the real `~/.claude` |
| `test_symlinked_root_does_not_allow_its_target`, `test_scratch_root_allowlist.py` | A path below an allowed folder that is a link raises `ScratchRootViolation` | The link's target is accepted |
| `test_root_below_a_symlinked_parent_is_accepted`, same file | A normal allowed folder inside a linked parent still works | Guard: passes today; catches a fix that ignores links entirely |
| `test_allowlisted_symlink_root_is_refused_before_any_write`, `test_symlink_attacks.py` | `HomeIsolation.setup` raises with check `scratch_root_allowlist`, and the target stays empty | A HOME is created in the target |
| `test_compose_per_eval_dir_rejects_dot_names` (`.` and `..`), `test_artifact_layout.py` | `ValueError` | Both names are accepted |

## Needs first

Nothing to build it.

## Parallel or not

It may be built beside every other part; it shares no file with any of them. It merges after part 1.

## Revision 1

- Replaces package: TASK-WF-plan02WriteGuard-20261225-062736 (archived under .dev/tasks/archive/TASK-WF-plan02WriteGuard-20261225-062736/)
- Review report: .dev/reflect/pre-plan02WriteGuard-20261225063220/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan02WriteGuard-20261225-070429 (archived under .dev/tasks/archive/TASK-WF-plan02WriteGuard-20261225-070429/)
- Review report: .dev/reflect/rereview2-plan02WriteGuard-20261225/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
