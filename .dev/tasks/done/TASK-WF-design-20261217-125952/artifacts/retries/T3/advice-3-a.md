model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | Not missed. Both reviews marked it met (review-1.md:2, review-2.md:3). Attempt 2's optional-flag pass and carry rule work (attempt-2.diff:51-72, attempt-2.diff:80-82, attempt-2.diff:104-114). | Rebuild the same code: the `_optional` pre-pass runs before the strict `_parse`, `--anchor` and `--since` are written into the manifest, and the tag route carries the stored anchor when the stub is written beside a finished manifest. |
| T3.AC2 | Attempt 1 compared only whether an anchor was present, so a tag-route pair holding a different anchor was accepted (review-1.md:7). Attempt 2 fixed this by comparing the value (attempt-2.diff:134-141, review-2.md:4). Neither attempt marked the existing refusal tests of the manifest test file as regression guards: attempt 2's changes to that file touch only the template tests, the line-shape pattern and the shape cases (attempt-2.diff:441-517). | Rebuild the value comparison (attempt-2.diff:128-141). Add a one-line "Regression guard" comment to each existing stub and finish refusal test in `tests/skills/test_post_release_manifest.py` (it currently has none). Those tests pass on the start code. |
| T3.AC3 | Not missed. It was met in both reviews (review-1.md:4, review-2.md:5). | Rebuild the template edits and how `stub` fills the placeholders (attempt-2.diff:116-120, attempt-2.diff:145-206), plus the two template tests (attempt-2.diff:449-469). |
| T3.AC4 | Attempt 1 recorded its red run before two finish cases existed. Attempt 2's repair pass then added `test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own` and labelled it a regression guard because it "holds on the earlier condition too" (attempt-2.diff:387-389). That condition was attempt 1's code, not the start code. On the start code, `stub --anchor` is a usage error, so the test fails there, and its failing run is in no red log (review-2.md:8). Attempt 1's red output also listed results as dots instead of test names (the labelled guard tests sit at attempt-2.diff:320 and attempt-2.diff:487-500), so nobody could check a label against the run by name. | Write every test before any source edit. Run them once on the start code with `-v` so each test is listed by name as passing or failing. Label as a regression guard only the tests that this run shows passing. The anchored-rerun test carries no guard label and appears as FAILED in the red log. |
| T3.AC5 | Not missed. It was met (review-2.md:7). The task has no start state and reads no runtime id (plan TASK-WF-design-20261217-125952.md:69). | Nothing to do beyond not adding any start-state read. |

differs-by: Every test, including the anchored-rerun case and the case where a repair run replaces the stored anchor, is written before any source edit and recorded in one by-name (`-v`) red run on the start code. Regression-guard labels come only from the PASSED lines of that run, never from how a test behaves on an intermediate version of the code.

steps:
1. After the revert, confirm the start state. `resolve.py` has no `_optional` and no `manifest-anchor-` text, and the templates have no `anchor_kind`. Read `tests/skills/test_post_release_anchor.py`, `tests/skills/test_post_release_manifest.py` and `tests/skills/post_release_fixtures.py` in full before editing any of them. `TEMPLATES`, `SHA_A`, `_manifest` and `run_resolve` already exist, and the fixtures file needs no change (review-1.md:10).
2. Write the tests only. Touch no source file and no template yet.
   - In `test_post_release_anchor.py`, add the import and helpers (attempt-2.diff:213-247) and these new-behaviour tests, with no guard label:
     - stub with an anchor writes the three keys
     - stub without an anchor is the tag route
     - stub takes `--since` without `--anchor`
     - the tag-route stub carries the anchor
     - the anchor report names the commit
     - finish refuses a dropped anchor
     - finish refuses a replaced anchor (attempt-2.diff:367-384)
     - `test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own` (attempt-2.diff:387-399). Delete the "Regression guard ..." docstring at attempt-2.diff:388-389. If it needs a docstring, it says it tests the new anchored route.
     - finish keeps the carried anchor
     - finish refuses an anchor that is not 40 hex (four parameter values)
     - an anchor-route manifest finishes
   - Also add `test_stub_still_refuses_an_unknown_flag_a_missing_value_or_a_repeat` with its regression-guard docstring (attempt-2.diff:308-340).
   - In `test_post_release_manifest.py`, add:
     - the two template tests without a label (attempt-2.diff:449-469)
     - the `anchor` word in the line-shape pattern (attempt-2.diff:478)
     - the two `anchor` shape cases, labelled as guards (attempt-2.diff:487-500)
     - the `stub-created-anchor` shape case, without a label (attempt-2.diff:507-513)
     - a one-line "Regression guard" comment on each existing stub and finish refusal test: `test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for`, `test_stub_refuses_when_a_template_is_missing`, `test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken`, `test_finish_refuses_a_manifest_whose_tag_differs_from_the_version`, and the three symlink refusal tests.
3. Do the red run on the unchanged code: `uv run pytest tests/skills/test_post_release_anchor.py tests/skills/test_post_release_manifest.py -v > .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log 2>&1` (this overwrites the file). Put a first-line header saying it was run on start d6077307 before any source edit.
4. Check the red log by test name before touching any source.
   - Every new test without a label must show FAILED. That includes the anchored-rerun test (usage error), the replaced-anchor test (DONE instead of REFUSED), and all four not-40-hex parameter values.
   - Every test with a guard label must show PASSED: the four stub refusal parameter values, the two `anchor` shape cases, and the existing refusal tests.
   - If any labelled test fails, remove its label. If any unlabelled new test passes, label it as a regression guard. Then rerun step 3 so the saved log matches the final labels.
5. Only now change the code: `resolve.py` (attempt-2.diff:5-141, which covers the docstring, `import copy`, `_STUB_USAGE`, `_SHA`, `_E2E_NOTE`, `_optional`, the `cmd_stub` changes and the two `cmd_finish` refusals) and both templates (attempt-2.diff:145-206). Run `make sync-dev`, then `make verify-sync`.
6. Do not add or change any test after step 3. If a later repair needs a new test, run it on the start code in a throwaway checkout of d6077307 and add that failing output to `t3-red.log`. Do not use a separate fix-pass log, and do not label anything from an intermediate version of the code. If an old `t3-red-fix.log` survived the revert, leave it alone and do not cite it.
7. Do the green run: `uv run pytest tests/skills/test_post_release_anchor.py tests/skills/test_post_release_manifest.py tests/skills/test_post_release_resolve.py -v > .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-green.log 2>&1`. All tests must pass, including every test that showed FAILED in `t3-red.log`. Then run `make lint` (attempt 2's figures are at extras-2.log:2 and extras-2.log:8) and `git diff --check`.
8. In the approach notes, list the guard-labelled tests and the `t3-red.log` line where each one shows PASSED, and the `t3-red.log` line where the anchored-rerun test shows FAILED.

Files:
- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/retries/T3/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release/.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/retries/T3/review-2.md

Not checked: I did not run anything (I have no shell). That the four stub refusal parameter values and the two anchor shape cases pass on the start code comes from attempt 1's dot-format red log, which will not survive the revert. Step 4 checks this again by name. Labelling the existing refusal tests goes slightly beyond what review 2 asked for, but the T3.AC2 bullet says "(labelled regression guards)".
