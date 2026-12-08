model: opus family: claude rung: top launch: opus
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | All four required mutation cases are present, and all 13 tests pass (review-2.md:5, extras-2.log:10). The attempt was still blocked under the scope rule by finding F4.4 (review-2.md:7). The contract-label mutation case added in attempt 2 passes the real directory, `check_precedence(SKILL_DIR, contract)` (attempt-2.diff:226-230; that is test-file line 224, matching the finding's `at=`). This is the same kind of failure as F4.3 in attempt 1 (review-1.md:6). Each fix pass patched only the line a finding named. Nobody checked that every mutation case passes a copied directory, so the fix for one finding let the next one in (review-2.md:7, `origin=fix-induced`). | In that test, add `skill = _copy(tmp_path)` as the first line and call `check_precedence(skill, contract)`. Keep the temporary contract file as it is (attempt-2.diff:227-228). |
| T4.AC2 | This was not missed. The whole `tests/skills` run passed with both new files: `test_coordinator_startup_contract.py`, `test_coordinator_guide_load.py` and `test_worker_contract.py` all ran, 1068 passed, and lint printed "All checks passed!" (extras-2.log:10-12, 29-30; review-2.md:6). | No change to the code. Run it again after the T4.AC1 edit, because that edit touches the same file. |

differs-by: Audit all the mutation cases together before finishing. Apart from `test_real_skill_passes_every_check`, every `check_*(...)` call in the file must get the directory that `_copy(tmp_path)` returns, and outside that test `SKILL_DIR` may appear only in its definition and inside `_copy`. Earlier fix passes only patched the line a finding pointed at.

steps:
1. Open `/home/coder/workspaces/worktrees/IronClaude/issue-785/tests/skills/test_coordinator_startup_contract.py`. In `test_a_label_that_is_not_a_contract_rule_label_fails_the_precedence_check`, add `skill = _copy(tmp_path)` as the first line and change the call to `check_precedence(skill, contract)` (attempt-2.diff:226-230).
2. Read every `def test_...` in the file. Confirm that each one except `test_real_skill_passes_every_check` (attempt-2.diff:141-146) starts with `skill = _copy(tmp_path)` and passes `skill` to its check. Fix any that do not. In the file as attempt 2 left it, the cases at attempt-2.diff:149-245 already do this, apart from the one in step 1.
3. Search the file for `SKILL_DIR`. It must appear only in the constant definition (attempt-2.diff:23), in `_copy` (attempt-2.diff:138) and in `test_real_skill_passes_every_check` (attempt-2.diff:142-146). Any other hit breaks the rule.
4. Leave the check functions, the rest of the tests and every other file unchanged.
5. Run `uv run pytest tests/skills/test_coordinator_startup_contract.py -v`, then `uv run pytest tests/skills -q`, then `uv run pytest tests/skills/test_worker_contract.py -q`, then `make lint` and `make format`. Save the logs where the earlier `./artifacts/t4-*.log` files went.

I could not search WORKER-CONTRACT.md (the search tool could not start ripgrep: permission denied). So I did not confirm the exact rule-label lines there myself. The attempt-2 run shows that the real-contract check passes (extras-2.log:10), and the steps above do not depend on those lines.
