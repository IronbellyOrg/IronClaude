model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T9.AC1 | Not missed. The reviewer marked it met (review-2.md:3), and the full protocol test run passed with 84 tests (extras-2.log:3). The risk is in the test itself: the build-section test pins the wrong sentences as required text (attempt-2.diff:112-113). Once the prose is fixed, that test fails unless it is changed in the same step. | Keep the name `test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states` so the existing `t9-red.log` still matches it. Replace its asserts at diff lines 112-114 as in step 2, then run the full file again. |
| T9.AC2 | Not missed. Marked met (review-2.md:3), and the merge-row test still checks both script keys (attempt-2.diff:93). | No change. |
| T9.AC3 | Not missed. Marked met (review-2.md:3). | Keep the rewritten sentence free of dashes, free of any command, and free of `main`. |
| T9.AC4 | Not missed. Marked met (review-2.md:3). | Run it again after the edit. |

The one blocking finding is about scope: the promote.md text says something the build script does not do (review-2.md:4). The new `refs/promote.md` paragraph (attempt-2.diff:33) gets two things wrong about the build script (`scripts/build-template.sh`, which this attempt did not change):

1. It says "When the script starts a build it first prints the progress line `TEMPLATE_BUILD dispatched`". That is false. The script sends the start request at build-template.sh:209, but the progress line is printed only at :320, after the script has found the run it started. When the request is accepted but the run is not found, the script ends with `TEMPLATE_BUILD uncertain` at :238 or :247, and no progress line is ever printed.
2. It says a call "that cannot read the runs (`TEMPLATE_BUILD uncertain`) prints no progress line". That is also false. `TEMPLATE_BUILD uncertain` can come after the progress line: at :259, :261 and :266 while waiting on the run, and at :290, :293 and :295 while checking its log.

A third sentence, "Every call ends with one ending line", is also too broad. A usage error prints nothing on the normal output (build-template.sh:10 and :21-22). The review did not flag it, but it is the same kind of overstatement.

differs-by: Describe the progress line only by the script's own trigger: it is printed once the run that this call started has been found (build-template.sh:15, :320). Say that any ending line can come with or without it before. Drop every list of which calls do or do not print it. Attempt 1 said it always comes first. Attempt 2 tied it to "starts a build" and listed calls that skip it.

steps:
1. In `refs/promote.md`, line 48, replace the three sentences from "When the script starts a build it first prints..." through "...prints no progress line." with this text: "The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line." Keep every other sentence of the paragraph as it is: never delays, `PROMOTED` only, only done and resumed carry a version, and a person makes the version active.
2. In `tests/skills/test_release_testing_protocol.py`, in the same test function, replace the asserts from diff lines 110-114 with asserts that:
   - `"is printed only once the script has identified the run that its own dispatch started"` is in `body`;
   - `"can come with or without the progress line before it"` is in `body`;
   - none of `"When the script starts a build"`, `"prints no progress line"` or `"Every call ends with"` is in `body`.
   Leave the state loop, the no-number regex and the admin-rights assert as they are.
3. Run `uv run pytest tests/skills/test_release_testing_protocol.py -q` and `uv run pytest tests/skills/test_worker_contract.py -q`, then `make sync-dev`. Do not stage anything under `.claude/`.
4. Check the edited paragraph for em dashes, en dashes and the word `main`: `grep -nP '\x{2014}|\x{2013}|\bmain\b'` on the three refs should print nothing.
