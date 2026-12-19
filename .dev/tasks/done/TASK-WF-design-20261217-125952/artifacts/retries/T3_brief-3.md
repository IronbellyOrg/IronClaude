pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 3: Extend `stub` and `finish` with the anchor fields and the carry rule, and update both templates

Acceptance criteria:
T3.AC1: `stub --anchor <sha> --since <sha>` writes the three keys with `tag` equal to the version before any tag exists; `stub` without `--anchor` writes `anchor_kind: tag`; the tag-route stub beside a complete same-version manifest with an anchor copies the anchor into the `.new` pair.
T3.AC2: `finish` prints `REFUSED reason=manifest-anchor-dropped` and `reason=manifest-anchor-invalid` in the two cases above, leaves the pair `incomplete`, and still finishes an anchor-route manifest whose `tag` equals the version with `DONE`; every earlier refusal test of `tests/skills/test_post_release_manifest.py` still passes (labelled regression guards).
T3.AC3: The manifest template parses as JSON and holds the new keys; a manifest without them is still a valid baseline; the report template names the exact commit scanned and has the `Needs the tag:` line.
T3.AC4: The new cases fail on the unchanged code and pass after the change.
T3.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649

Steps:
1. After the revert, confirm you are on the start code: `resolve.py` has no `_optional` and no `manifest-anchor-` text, and neither template has `anchor_kind`. Read `tests/skills/test_post_release_anchor.py`, `tests/skills/test_post_release_manifest.py` and `tests/skills/post_release_fixtures.py` in full. `TEMPLATES` (post_release_fixtures.py:24) and `run_resolve` (post_release_fixtures.py:109) already exist, so the fixtures file needs no change. Do not touch `resolve.py` or either template yet.
2. Tests only, in `tests/skills/test_post_release_anchor.py`: add the `TEMPLATES` import and every case at attempt-2.diff:213-440, with one change. Replace the docstring at attempt-2.diff:388-389 with a plain one that has no "Regression guard" wording, for example "The carry rule is for the tag route: an anchored rerun stores its own new anchor." The only guard label among this file's new cases is the strict-parser test's docstring (attempt-2.diff:320).
3. Tests only, in `tests/skills/test_post_release_manifest.py`, add:
   - the two template tests (attempt-2.diff:449-469);
   - the `anchor` word in the `_LINE` pattern (attempt-2.diff:478-479);
   - the two labelled `anchor` shape cases (attempt-2.diff:487-500);
   - the unlabelled `stub-created-anchor` case (attempt-2.diff:508-513);
   - a one-line "Regression guard: an earlier refusal kept unchanged" comment above each existing refusal test: `test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for`, `test_stub_refuses_when_a_template_is_missing`, `test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken`, `test_finish_refuses_a_manifest_whose_tag_differs_from_the_version`, `test_stub_and_finish_refuse_an_output_folder_reached_through_a_symlink`, `test_stub_refuses_a_manifest_or_report_that_is_itself_a_symlink`.
4. Red run, still on the start code: `{ echo "# T3 red run: start code d6077307, new tests only, no source or template edit"; uv run pytest tests/skills/test_post_release_anchor.py tests/skills/test_post_release_manifest.py -v; } > .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log 2>&1`. This overwrites any file of that name left from an earlier attempt. Write no other red log.
5. Read the saved log, not your memory, and check it by name:
   - These 17 must show FAILED: the 10 single new cases from step 2 (including `test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own` and the replaced-anchor case), the 4 values of the not-40-hex test, the 2 template tests, and `stub-created-anchor`.
   - These must show PASSED: the 4 values of the strict-parser test, both `anchor-*-regression-guard` shape cases, every refusal test labelled in step 3, and all earlier Task 2 tests.
   - If a labelled test failed, remove its label. If an unlabelled new test passed, label it. Then repeat step 4 so the saved log matches the final labels.
6. Only now change the code. Rebuild `resolve.py` from attempt-2.diff:5-141, the manifest template from attempt-2.diff:145-173 and the report template from attempt-2.diff:174-206. Run `make sync-dev`, then `make verify-sync`. Add or relabel no test from here on. If a later repair truly needs a new test, run it first on the start code in a `git clone --local` copy inside a `mktemp -d` folder, and add that output to `t3-red.log` under its own heading.
7. Green run: `uv run pytest tests/skills/test_post_release_anchor.py tests/skills/test_post_release_manifest.py tests/skills/test_post_release_resolve.py -v > .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log 2>&1`. Every test must pass, including all 17 that failed in the red run. Then run `make lint` (attempt 2's clean result is at extras-2.log:2) and `git diff --check`. Do not use `rm`. Stage `.dev/tasks` and nothing under `.claude/`.
8. In the approach notes, give the `t3-red.log` line where each guard-labelled test shows PASSED, and the line where the anchored-rerun test shows FAILED.

differs-by: All tests, including the anchored-rerun and replaced-anchor cases, are written before the first source edit. One by-name (`-v`) red run on the start code is the only evidence used for labels. No test is added or relabelled after that run, and the review step checks each label against a named line in that log.
