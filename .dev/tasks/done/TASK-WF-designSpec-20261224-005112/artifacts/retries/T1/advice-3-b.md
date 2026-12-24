model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | met before (`.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/retries/T1/review-2.md:4`) | Redo as in `.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/retries/T1/attempt-2.diff:39-95` and `attempt-2.diff:373-420` (steps 2 and 9). |
| T1.AC2 | met before (`review-2.md:5`) | Redo as in `attempt-2.diff:1-16`, `attempt-2.diff:96-106` and `attempt-2.diff:176-205` (steps 3, 4 and 7). |
| T1.AC3 | met before (`review-2.md:6`) | Redo as in `attempt-2.diff:17-38` and `attempt-2.diff:239-252` (steps 1 and 8). |
| T1.AC4 | met before (`review-2.md:7`) | Redo as in `attempt-2.diff:75-95` and `attempt-2.diff:301-312` (steps 2 and 6). |
| T1.AC5 | The code ignored letter case, but its sweep tests used only exact-case names: `("IronbellyOrg",)` at `attempt-2.diff:337` and `IronbellyGroup/Beta` at `attempt-2.diff:345`. Attempt 1 got the same point as minor (`.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/retries/T1/review-1.md:14`), attempt 2 left it, and it became blocking (`review-2.md:14`). | Keep the code and tests, and add one sweep test with two letter cases (step 5). |
| T1.AC6 | met before (`review-2.md:9`) | Redo as in `attempt-2.diff:265` and `attempt-2.diff:315-324` (step 6). |
| T1.AC7 | met before (`review-2.md:10`) | No change to `_precheck`. |
| T1.AC8 | Both attempts missed configs that tests build directly. `make_config` returns a `Config` object without the loader (`tests/issue_watch/conftest.py:480`), so an outside owner there never fails a test. Attempt 1 missed `octo/repo` (`review-1.md:12`). Attempt 2 fixed that one and missed `Other-Org/Other-Repo` (`review-2.md:15`). | Redo every test edit and change that last config (steps 5 to 10). |
| T1.AC9 | met before (`review-2.md:12`) | No change to the launch path. |

differs-by: The test edits come from a full list of every place a test builds a config (loaded from a file or built directly) and of both sides of the new owner comparison, not from the tests that fail or that the plan names.

steps:

In these steps, "diff" means `.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/retries/T1/attempt-2.diff`. Files the failed change touched are located by quoted text, because their line numbers move back after the restore.

1. In `src/superclaude/cli/issue_watch/cycle.py`, apply diff 17-38 unchanged: the `ALLOWED_ORGS` constant and the refusal in `load_config` right after the `valid_repo` check.
2. In `src/superclaude/cli/issue_watch/defaults.py`, apply diff 39-95 unchanged: the docstring, the import, `BUILTIN_ALLOWED_OWNERS = ALLOWED_ORGS`, the `_owners` helper and its use in `load_defaults`.
3. In `src/superclaude/cli/issue_watch/dispatch.py`, apply diff 96-135 unchanged.
   - This holds the longer `foreign_owner` text, the `_owner_left_out` helper with `.lower()` on both sides, and the check right after `config_path = _config_path(base, repo.name)`.
   - The check must stay above both the config generation and the first-run retry. That placement is the approved F1 repair.
   - Do not touch `_precheck`, and do not edit `repos.py`.
4. In `src/superclaude/cli/issue_watch/cli.py`, apply diff 1-16 unchanged: `_report` adds the reason text on a `foreign_owner` line.
5. In `tests/issue_watch/test_dispatch.py`, append diff 333-372 unchanged. Then add this test right after `test_a_config_of_a_left_out_owner_is_not_run`:
   ```python
   @pytest.mark.parametrize("owner", ["ironbellyorg", "IRONBELLYORG"])
   def test_an_allowed_owner_in_another_letter_case_is_still_run(world, owner) -> None:
       prepare(world)  # every config names "IronbellyOrg"
       out = sweep(world, defaults=defaults.Defaults(allowed_owners=(owner,)))
       assert out.skipped == ()
       assert world.started() == ["Alpha", "Beta", "Gamma"]
   ```
   - Keep both values. The lower-case one fails if the config side loses `.lower()`. The upper-case one fails if the `allowed_owners` side loses it. Either fails if both are removed.
   - The repository list already ignores case (`src/superclaude/cli/issue_watch/repos.py:119` and `:140`), so the test does reach the new check.
6. In `tests/issue_watch/test_defaults.py`, apply diff 257-324 unchanged.
7. In `tests/issue_watch/test_cli.py`, apply diff 176-205 unchanged.
8. In `tests/issue_watch/test_cycle.py`, apply diff 206-256 unchanged. Then, in `test_two_repositories_never_share_a_snapshot__t_iso`, change `other = "Other-Org/Other-Repo"` to `other = "IronbellyGroup/Other-Repo"`. Nothing else in that test changes: its last assertion uses `other`, and the fake origin follows the config (`tests/issue_watch/conftest.py:714-718`).
9. In `tests/issue_watch/test_repos.py`, apply diff 373-420 unchanged.
10. In the two pipeline test files:
    - `tests/issue_pipeline/test_pending_list_cli.py`: apply diff 136-151 unchanged.
    - `tests/issue_pipeline/test_stage_status.py`: apply diff 152-175 unchanged. Also correct the two comments that would become false: `# it read, and the World asserts every argv names Other/Repo` and `# a default config (no repo key) against --repo Other/Repo is a mismatch too`. Write `IronbellyGroup/Repo` in both.
11. Leave these outside owners alone. I searched every config builder, `Defaults(...)` call and raw config in `tests/issue_watch` and `tests/issue_pipeline`, plus the watcher configs in `tests/skills`. The config in step 8 is the only one attempt 2 left behind. The rest are not watcher configs or defaults files:
    - Command-line `--repo` values that must not match: `tests/issue_pipeline/test_claim_status.py:373`, and `Other/Repo` in the `repo-mismatch` case of `test_pending_list_cli.py`.
    - Plain function arguments and origin addresses: `tests/issue_pipeline/test_reads.py:389`, `tests/issue_watch/test_github.py:298`, `tests/issue_watch/test_launch.py:1148-1154`, `tests/issue_watch/test_origin_parity.py:185-199`, `tests/issue_watch/conftest.py:372`, and the origins in `test_repos.py` and `test_dispatch.py`.
    - Approver policy objects, which are not `Config`: `tests/issue_watch/test_predicates.py:148` and `:1128`, `tests/issue_pipeline/test_membership_parity.py:158`, `tests/issue_pipeline/test_stage_predicates.py:368`.
    - Handoff and publish records: `tests/issue_pipeline/test_handoff.py:28`, `test_handoff_concurrency.py:27`, `test_handoff_crash.py:33`, `test_start_fault.py:46`, `test_publish_ok.py:19` (all in `tests/issue_pipeline/`).
    - `ChildResult` values `o/Alpha` and `o/A` in `test_cli.py`.
    - The refusal tests from diff 239-246 and 306-312, and the malformed names in `test_a_repo_key_is_read_and_must_be_owner_slash_name`. These must keep outside or invalid owners.
12. Check the result.
    - Search both test folders for `Other-Org`, `octo/repo`, `Other/Repo` and `SomeoneElse`. Every remaining hit must be in the step 11 list.
    - Run `uv run pytest tests/issue_watch tests/issue_pipeline` and `make lint`. The last recorded run was 6771 passed (`.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/retries/T1/extras-2.log:2`), so the same command should now give 6773.
    - Not checked by this advice: I had read-only tools, so no test was run and the new test is reasoned from the code only.
