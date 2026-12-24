model: claude-opus-5-6 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Met before (review-2.md:4). | Redo unchanged: attempt-2.diff:66-67 and the test at attempt-2.diff:390-415. |
| T1.AC2 | Met before (review-2.md:5). | Redo unchanged: attempt-2.diff:8-13, attempt-2.diff:104-105, and the tests at attempt-2.diff:186-205 and attempt-2.diff:390-415. |
| T1.AC3 | Met before (review-2.md:6). | Redo unchanged: attempt-2.diff:25-26, attempt-2.diff:34-35, and the tests at attempt-2.diff:239-251. |
| T1.AC4 | Met before (review-2.md:7). | Redo unchanged: attempt-2.diff:75-81, attempt-2.diff:91-94, and the tests at attempt-2.diff:301-312. |
| T1.AC5 | The code ignores case (attempt-2.diff:119). Every sweep test uses the same spelling in the allowed owners and in the config: `IronbellyOrg` at attempt-2.diff:337, `IronbellyGroup` at attempt-2.diff:345. So no test fails if the case folding is removed (review-2.md:14). | Keep the code. Add a three-row sweep test where the allowed owner and the config's owner differ in case (step 6). |
| T1.AC6 | Met before (review-2.md:9). | Redo unchanged: attempt-2.diff:315-324, compared with scripts/worktree_cleanup.py:88. |
| T1.AC7 | Met before (review-2.md:10). | None: leave `_precheck` alone, as attempt-2.diff:96-135 did. |
| T1.AC8 | Outside owners were looked for by hand, and one was missed each time (review-2.md:15). The suite cannot show the miss: `make_config` builds the object directly at tests/issue_watch/conftest.py:480 and skips the loader's owner rule. All 6771 tests therefore passed with an outside owner still in place (extras-2.log:2). | Make `make_config` refuse any owner the loader refuses (step 4), then fix every test it flags, including the missed one (step 5). |
| T1.AC9 | Met before (review-2.md:12). | None: only `_report` changes in `cli.py` (attempt-2.diff:5-15). The launch path stays as it is. |

differs-by: the shared test helper `make_config` enforces the loader's owner rule itself, so a leftover outside owner fails the suite instead of depending on a hand search.

steps:

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1715/`.

1. **Source files.** Redo these exactly as in attempt-2.diff:
   - `src/superclaude/cli/issue_watch/cli.py`: lines 1-15.
   - `src/superclaude/cli/issue_watch/cycle.py`: lines 17-38.
   - `src/superclaude/cli/issue_watch/defaults.py`: lines 39-95.
   - `src/superclaude/cli/issue_watch/dispatch.py`: lines 96-135. `_owner_left_out` must stay above the `if not config_path.exists()` block. That puts it before the first-run retry, which is the F1 repair asked for at approval.

2. **Tests that were already right.** Redo these exactly as in attempt-2.diff:
   - `tests/issue_pipeline/test_pending_list_cli.py`: lines 136-151.
   - `tests/issue_watch/test_cli.py`: lines 176-205.
   - `tests/issue_watch/test_defaults.py`: lines 257-324.
   - `tests/issue_watch/test_repos.py`: lines 373-417.

3. **`tests/issue_pipeline/test_stage_status.py`.** Redo attempt-2.diff:152-175. Also change `Other/Repo` to `OTHER` in the two comments that still use the old name:
   - in `test_without_repo_the_config_repo_is_read`
   - in `test_a_repo_that_differs_from_the_configs_is_refused_before_any_call`

4. **`tests/issue_watch/conftest.py`.** In `make_config`, replace the last line (tests/issue_watch/conftest.py:480) with:
   ```python
       config = cycle.Config(**values)  # type: ignore[arg-type]
       # built without load_config, so its owner rule is checked here (issue 1715)
       owners = {org.lower() for org in cycle.ALLOWED_ORGS}
       assert config.repo.split("/")[0].lower() in owners, config.repo
       return config
   ```
   Before step 5, run `uv run pytest tests/issue_watch tests/issue_pipeline`. The new assertion should fail in exactly these five tests:
   - `test_approver_policy_fields__t_cfg`
   - the three tests that call `make_config(tmp_path, repo=_OTHER_REPO)`
   - `test_two_repositories_never_share_a_snapshot__t_iso`

   `test_a_repo_key_is_read_and_must_be_owner_slash_name` also fails, but from the loader's refusal. If the assertion fails anywhere else, change that owner to `IronbellyGroup` too.

5. **`tests/issue_watch/test_cycle.py`.**
   - Redo attempt-2.diff:206-256.
   - In `test_two_repositories_never_share_a_snapshot__t_iso`, change `other = "Other-Org/Other-Repo"` to `other = "IronbellyGroup/Other-Repo"`. This is the line F2.2 names. It sits 15 lines higher in the restored file, at 9942.

6. **`tests/issue_watch/test_dispatch.py`.** Append the block at attempt-2.diff:333-372 with two changes.
   - Give the helper an owner parameter: the signature becomes `def _group_beta(world: World, *, enabled: bool, owner: str = "IronbellyGroup") -> Path:`, its docstring becomes `"""Beta's config names ``owner`` while its checkout is one the list keeps."""`, and the assignment becomes `data["repo"] = f"{owner}/Beta"`.
   - Add this test at the end:
   ```python
   @pytest.mark.parametrize(
       ("allowed", "owner", "served"),
       [
           ("ironbellyorg", "IronbellyOrg", True),
           ("IronbellyOrg", "IRONBELLYORG", True),
           ("ironbellyorg", "IRONBELLYGROUP", False),
       ],
   )
   def test_the_owner_check_of_a_loaded_config_ignores_case(
       world, allowed, owner, served
   ) -> None:
       _group_beta(world, enabled=True, owner=owner)
       out = sweep(world, defaults=defaults.Defaults(allowed_owners=(allowed,)))
       assert world.started() == (
           ["Alpha", "Beta", "Gamma"] if served else ["Alpha", "Gamma"]
       )
       assert [(s.name, s.reason) for s in out.skipped] == (
           [] if served else [("Beta", "foreign_owner")]
       )
   ```
   The served rows should reach the child process, because the repository list and the origin check already ignore case (src/superclaude/cli/issue_watch/repos.py:119, src/superclaude/cli/issue_watch/repos.py:140, src/superclaude/cli/issue_watch/launch.py:424).

7. **Prove the new test.** Temporarily remove both `.lower()` calls in `_owner_left_out` and confirm all three rows fail. Then put them back.

8. **Leave these outside owners alone.** I searched both test folders, and none of these is a config, a `Config` object or a defaults file:
   - Command builders and read helpers: tests/issue_watch/test_github.py:298, tests/issue_pipeline/test_reads.py:389.
   - Origin checks: tests/issue_watch/conftest.py:372, tests/issue_watch/test_launch.py:1148-1154, tests/issue_watch/test_origin_parity.py:185-199.
   - Bare approver policies: tests/issue_watch/test_predicates.py:148, tests/issue_watch/test_predicates.py:1031, tests/issue_watch/test_predicates.py:1128, tests/issue_pipeline/test_stage_predicates.py:368, tests/issue_pipeline/test_membership_parity.py:158.
   - A deliberate `--repo` mismatch: tests/issue_pipeline/test_claim_status.py:373, and the `repo-mismatch` case in `test_pending_list_cli.py`.
   - Handoff and publish records: tests/issue_pipeline/test_handoff.py:28, tests/issue_pipeline/test_handoff_concurrency.py:27, tests/issue_pipeline/test_handoff_crash.py:33, tests/issue_pipeline/test_start_fault.py:46, tests/issue_pipeline/test_publish_ok.py:19.
   - Result rows `o/Alpha` and `o/A` in `test_cli.py`, and the foreign origins in `test_repos.py` and `test_dispatch.py`.
   - The refused owners in the new refusal tests must stay outside the two organizations.

   Outside these two folders, the only tests I found that write a watcher config are in tests/skills/test_issue_prepare.py, and they use `IronbellyOrg/IronClaude` (tests/skills/test_issue_prepare.py:32).

9. **Final check.** Run `uv run pytest tests/issue_watch tests/issue_pipeline`, then `make lint`, and save both outputs as evidence. I had no way to run tests here, so the failures predicted in steps 4 and 7 come from reading the code.
