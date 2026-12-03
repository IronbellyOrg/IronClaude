model: opus family: claude rung: top launch: opus family-fallback: critique adviser on the Claude top rung
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | The tests ran and passed (extras-2.log:10, extras-2.log:29). The review accepted the four required mutation cases (review-2.md:5). The only blocker is F4.4 (review-2.md:7). One mutation case, the contract-label one, does not copy the skill directory. It writes a made-up contract and then calls `check_precedence(SKILL_DIR, contract)` on the real directory (attempt-2.diff:226-230). Every other mutation case starts with `skill = _copy(tmp_path)` (attempt-2.diff:137-138, 150, 160, 172, 180, 188, 196, 203, 211, 219, 234, 241). So the brief's rule for every mutation case was broken only there, and the fix pass created the problem (review-2.md:7, `origin=fix-induced`). | Rewrite that one case. Copy the skill directory with `_copy(tmp_path)`. Copy the real `WORKER-CONTRACT.md` into `tmp_path`, then make one edit to the copy: turn the `- **WC-13.` rule label into a plain mention. That label is at src/superclaude/core/WORKER-CONTRACT.md:65, and `WC-8` and `Run rule` are at :41 and :91. Then call `check_precedence(<skill copy>, <contract copy>)` and expect it to raise. No mutation case may pass `SKILL_DIR` to a check. |
| T4.AC2 | This was not missed. The whole skills suite passed with both new files: 1068 passed (extras-2.log:8-12, extras-2.log:29), the review marked it met (review-2.md:6), and lint passed (extras-2.log:30). The attempt was rejected only because of F4.4 (review-2.md:7). | Make no change outside `tests/skills/test_coordinator_startup_contract.py`. Leave `tests/skills/test_worker_contract.py` untouched, and run both commands again after the edit. |

differs-by: The contract-label mutation no longer uses a hand-written stand-in contract (attempt-2.diff:227-228) or the real `SKILL_DIR`. It starts from a `shutil.copytree` copy of the skill and a copy of the real `WORKER-CONTRACT.md`, and makes exactly one edit, which demotes the `- **WC-13.` label, so it follows the same copy, one edit, expect a failure pattern as every other mutation case.

steps:
1. Read `/home/coder/workspaces/worktrees/IronClaude/issue-785/tests/skills/test_coordinator_startup_contract.py` to confirm the current text. Change only `test_a_label_that_is_not_a_contract_rule_label_fails_the_precedence_check` (file lines 220-224, attempt-2.diff:226-230).
2. Replace its body with this:
   ```python
   skill = _copy(tmp_path)
   contract = Path(shutil.copy(CONTRACT, tmp_path / "WORKER-CONTRACT.md"))
   text = contract.read_text()
   assert "- **WC-13." in text
   contract.write_text(text.replace("- **WC-13.", "- WC-13.", 1))
   with pytest.raises(AssertionError):
       check_precedence(skill, contract)
   ```
   The guard `assert` stops the case from passing for the wrong reason if the label text ever changes. The copy goes to `tmp_path / "skill"` and the contract to `tmp_path / "WORKER-CONTRACT.md"`, so the two paths do not collide.
3. Search the file for `SKILL_DIR`. It should appear only in the constant (attempt-2.diff:23), in `_copy` (attempt-2.diff:138) and in `test_real_skill_passes_every_check` (attempt-2.diff:142-146).
4. Run `uv run pytest tests/skills/test_coordinator_startup_contract.py -v`. All 13 tests should pass.
5. Run `uv run pytest tests/skills -q` and `uv run pytest tests/skills/test_worker_contract.py -q`. Both should pass.
6. Run `uv run ruff check tests/skills/test_coordinator_startup_contract.py` and `uv run ruff format --check tests/skills/test_coordinator_startup_contract.py`.

Not checked: I did not run the tests, because this role is read-only. I also did not open line 414 of `WORKER-CONTRACT.md`, the long line the search matched on `Run rule`. That does not affect this edit: only line 65 matches `WC-13\.`, so there is only one `- **WC-13.` for the replacement to hit.
