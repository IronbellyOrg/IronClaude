model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | The test helper `write_roles` starts from the committed roles file and overwrites `route_proof` only for models in `proven` (attempt-2.diff:622-631). Every other model keeps the committed value. "Unproven" is therefore true only while the committed file says so, which is the blocker (review-2.md:10). The engine test already sets the flag for every model (tests/review/test_review_handoff_engine.py:51-52). | `write_roles` writes a full `route_proof` for every model. One new test proves that the committed proofs cannot leak in. |
| T16.AC2 | not missed (review-2.md:3) | Port unchanged. |
| T16.AC3 | not missed (review-2.md:4) | Port unchanged. |
| T16.AC4 | not missed (review-2.md:5) | Port unchanged. |
| T16.AC5 | Marked met (review-2.md:6), but the `_accept.py` and `_assemble.py` fixtures have the same flaw, and one accept test reads the committed file directly (review-2.md:10). The review did not list a second direct read, in the assemble test named "is_empty_for_the_committed_file" (attempt-2.diff:475). | Both files import the one fixed `write_roles`. Both direct reads become a roles fixture with no proven model. |
| T16.AC6 | not missed (review-2.md:7; src/superclaude/cli/review/__init__.py:19) | Port unchanged. |

differs-by: One shared `write_roles` helper sets `route_proof` explicitly for every model, and the accept and assemble tests use it instead of their own copies, so no test verdict depends on the committed file's proofs.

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
