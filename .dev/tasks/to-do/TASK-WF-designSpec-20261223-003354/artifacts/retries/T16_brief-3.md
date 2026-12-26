pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 16: Wire prepare to the roles file, the policy, the briefs and the reuse path

Acceptance criteria:
- `uv run pytest tests/review/test_review_handoff_prepare.py -v` passes: with `T3Model01` unset and no `SUPERCLAUDE_REVIEW_ENV`, `prepare` exits 6 `env_not_gateway`; with an explicitly unproven fixture roles file (never the committed one) it exits 6 `route_unproven`; with a fixture that holds the release minimum and `gpt-6.1-terra` unproven it succeeds; one failed fallback seat succeeds on the remaining ladder; below the minimum it exits 6; a missing agent file exits 6 `route_unproven`; a missing brief exits 2.
- Every brief path in the `prepare` JSON and in the output of `assemble` is inside the run folder and its hash equals the package brief's (F6).
- A second `prepare` on an unchanged published run returns `reused: true` with no new run folder; an edited OUT gives exit 7 `out_edited`.
- A test asserts that no option, flag or environment variable names a test roles file, agents folder or briefs folder (the seam is the context object only).
- The tests of Tasks 12, 13 and 14 (`test_review_handoff_cmd.py`, `_accept.py`, `_assemble.py`) pass after this task, each with an explicit fixture for the context object.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19
Ids in source order: T16.AC1 to T16.AC6 are the six bullets above, first to last.

steps:
1. Check that the tree is reverted: `tests/review/test_review_handoff_prepare.py` must not exist. When I read the worktree, it still held the attempt-2 code. If it still does, tell the parent instead of applying the diff twice. Otherwise run `git apply --check` on `attempt-2.diff`, then apply it. Leave `handoff_cmd.py` exactly as the diff makes it. This keeps the F16.1 and F16.2 fixes and `chunk_files`.
2. In `test_review_handoff_prepare.py`, replace the `if mid in proven:` block in `write_roles` with an assignment for every model:
   ```python
   for mid, entry in raw["models"].items():
       passed = mid in proven
       entry["route_proof"] = {
           "passed": passed,
           "calls": 3 if passed else 0,
           "probe_id": "probe-1" if passed else None,
           "date": "2026-12-23" if passed else None,
       }
   ```
3. In the same file, add `load_roles` and `route_ok` to the `handoff.roles` import, and add this test:
   ```python
   def test_the_roles_fixture_ignores_the_committed_route_proof(tmp_path, monkeypatch):
       name = "handoff-roles.default.json"
       raw = json.loads((DATA / name).read_text(encoding="utf-8"))
       for entry in raw["models"].values():
           entry["route_proof"]["passed"] = True
       (tmp_path / name).write_text(json.dumps(raw), encoding="utf-8")
       monkeypatch.setitem(globals(), "DATA", tmp_path)
       roles = load_roles(write_roles(tmp_path / "roles.json", MINIMUM))
       assert {m for m in roles.models if route_ok(roles, m)} == set(MINIMUM)
   ```
4. In `test_review_handoff_accept.py`:
   - Delete the local `write_roles`, `PROVEN` and `DATA`. Keep the `resources` import, because `SCHEMA_PATH` uses it.
   - Import `make_seam, write_roles` from `test_review_handoff_prepare`.
   - In `test_with_no_proven_next_model_the_second_failure_is_a_stand_in`, replace `committed = HandoffSeam()` and its comment with `unproven = HandoffSeam(roles_file=write_roles(tmp_path / "unproven.json", ()))`. Pass `seam=unproven` in both calls.
5. In `test_review_handoff_assemble.py`:
   - Delete the local `write_roles`, `PROVEN` and `DATA`, and import `make_seam, write_roles` the same way.
   - Rename `test_the_ladder_skips_unproven_models_and_is_empty_for_the_committed_file` to `test_the_ladder_skips_unproven_models_and_is_empty_when_none_is_proven`.
   - Replace its last `assemble_draft(run_dir)` call and comment with `assemble_draft(run_dir, HandoffSeam(roles_file=write_roles(tmp_path / "none.json", ())))`.
6. Search the prepare, accept, assemble and cmd tests for `handoff-roles.default.json`, `HandoffSeam()` and `load_roles()`. Only these may remain:
   - the base read in `write_roles`, and the file name in the new test
   - the `seam_of` equality check in the cmd test, which loads no file
   - the `load_roles().gateway_prefix` read in the accept test, which uses no route proof
7. Run `uv run pytest tests/review -k handoff` and `uv run ruff check` plus `uv run ruff format --check` on the changed files. Do not edit the committed roles file to simulate a pass, because step 3 covers that case.
8. Do not edit `tests/review/test_review_handoff_template.py`. The parent should log it for Task 31: its `_write` helper has the same flaw (tests/review/test_review_handoff_template.py:44-51), so its below-minimum checks (tests/review/test_review_handoff_template.py:236-243) can fail once passes are recorded. The all-unproven tests at lines 107-143 will also need changing then.

Not checked: I ran no tests, because I only had read and search tools.
Remaining risk: the fixtures still take seats, models and tiers from the committed file. That is safe for Task 31, which changes only `route_proof`.

differs-by: One shared `write_roles` helper sets `route_proof` explicitly for every model, and the accept and assemble tests use it instead of their own copies, so no test verdict depends on the committed file's proofs.
