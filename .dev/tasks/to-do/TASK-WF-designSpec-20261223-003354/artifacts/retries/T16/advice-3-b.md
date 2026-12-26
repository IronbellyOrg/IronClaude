model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it | change |
|---|---|---|
| T16.AC1 | `write_roles` only overwrites the models listed in `proven` (attempt-2.diff:624-631). Every other model keeps the committed proof, so the below-minimum, skipped-model and failed-fallback tests (attempt-2.diff:750, 764, 781) depend on that file (review-2.md:10). | Set `route_proof` for every model in `write_roles`, and add a guard test (steps 2 and 3). |
| T16.AC2 | Not missed (review-2.md:3; attempt-2.diff:294-295, 829-838). | None, port as is. |
| T16.AC3 | Not missed (review-2.md:4; attempt-2.diff:261-280, 991-1020). | None, port as is. |
| T16.AC4 | Not missed (review-2.md:5; attempt-2.diff:1062-1069). | None, port as is. |
| T16.AC5 | Marked met (review-2.md:6), but two tests still take their "nothing is proven" case from the committed file. One is in the accept tests (review-2.md:10). The other is `test_the_ladder_skips_unproven_models_and_is_empty_for_the_committed_file` (attempt-2.diff:475), which the review did not list. Its last check calls `assemble_draft(run_dir)` with no context object. | Give both tests an explicit all-unproven fixture, and have both files use the shared `write_roles` (steps 4 to 6). |
| T16.AC6 | Not missed (review-2.md:7; attempt-2.diff:138-143, 534-538). | None, port as is. |

differs-by: One shared `write_roles` sets the route proof of every model from its `proven` argument, and no test in the four files takes a proof value from the committed roles file. Earlier attempts overwrote only the proven models and kept separate copies of the helper.

steps:
1. Confirm the revert has happened: `tests/review/test_review_handoff_prepare.py` must not exist. It was still on disk when I read the tree. Then apply `attempt-2.diff` whole. Leave its `handoff_cmd.py` part unchanged, including `SCHEMA_IDS` with its comment and `chunk_files`.
2. In `test_review_handoff_prepare.py`, replace the `if mid in proven:` block of `write_roles` with an assignment for every model.
3. In the same file, add a guard test that fails on the attempt-2 helper.
4. In `test_review_handoff_accept.py` and `test_review_handoff_assemble.py`, delete the local `write_roles`, `PROVEN` and `DATA`. Import `make_seam, write_roles` from `test_review_handoff_prepare` instead. The default model set is the same seven models. Remove any import that ruff then reports as unused.
5. In `test_review_handoff_accept.py`, find `test_with_no_proven_next_model_the_second_failure_is_a_stand_in`. Replace `committed = HandoffSeam()` and its comment with `unproven = HandoffSeam(roles_file=write_roles(tmp_path / "roles.json", ()))`, and pass `seam=unproven` in both calls.
6. In `test_review_handoff_assemble.py`, rename the test named in the T16.AC5 row to `test_the_ladder_skips_unproven_models_and_is_empty_when_none_is_proven`. Replace its last call with `assemble_draft(run_dir, HandoffSeam(roles_file=write_roles(tmp_path / "none.json", ())))` and drop the "committed roles file" comment.
7. Search the four test files for `HandoffSeam()` and `assemble_draft(run_dir)`. The only hit allowed is the `seam_of` equality check in `test_review_handoff_cmd.py`. Leave `load_roles().gateway_prefix` in the accept tests: it reads the prefix, not a proof.
8. Run `uv run pytest tests/review/ -k handoff` and ruff check and format on the changed files. Do not edit the committed roles file to test this; the guard test covers that case.

Not checked: I ran no tests, because I only have read and search tools.

Risk for Task 31, outside this task: `tests/review/test_review_handoff_template.py` has the same flaw in its `_write` helper (lines 44-51). Its `test_committed_run_tiers_are_empty_and_the_hash_matches_the_file` (lines 136-143) also expects empty tiers from the committed file. Both will break once passing proofs are recorded, and Task 31 plans to change only the "all `passed: false`" test. Log this as a follow-up and do not fix it here.
