pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 9: Edit the three refs and replace the workflow-run exemption with the ban test
Acceptance criteria:
T9.AC1: The new tests fail before the three ref edits (output in `./artifacts/t9-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes after, in full, with the ban test in place and `refs/run.md:31` rewritten in this same task.
T9.AC2: The key-word test (protocol-test lines 1285 to 1313) still finds `MERGED` and `already_final merge` as keys of the script lines (`promote.sh` lines 411 and 422, not edited).
T9.AC3: None of the three refs holds an em dash, an en dash, a command for a person to run, or the word `main` as a branch name.
T9.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).
Steps:
1. In `refs/promote.md`, line 48, replace the three sentences from "When the script starts a build it first prints..." through "...prints no progress line." with this text: "The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line." Keep every other sentence of the paragraph as it is: never delays, `PROMOTED` only, only done and resumed carry a version, and a person makes the version active.
2. In `tests/skills/test_release_testing_protocol.py`, in the same test function, replace the asserts from diff lines 110-114 with asserts that:
   - `"is printed only once the script has identified the run that its own dispatch started"` is in `body`;
   - `"can come with or without the progress line before it"` is in `body`;
   - none of `"When the script starts a build"`, `"prints no progress line"` or `"Every call ends with"` is in `body`.
   Leave the state loop, the no-number regex and the admin-rights assert as they are.
3. Run `uv run pytest tests/skills/test_release_testing_protocol.py -q` and `uv run pytest tests/skills/test_worker_contract.py -q`, then `make sync-dev`. Do not stage anything under `.claude/`.
4. Check the edited paragraph for em dashes, en dashes and the word `main`: `grep -nP '\x{2014}|\x{2013}|\bmain\b'` on the three refs should print nothing.
differs-by: Describe the progress line only by the script's own trigger: it is printed once the run that this call started has been found (build-template.sh:15, :320). Say that any ending line can come with or without it before. Drop every list of which calls do or do not print it. Attempt 1 said it always comes first. Attempt 2 tied it to "starts a build" and listed calls that skip it.
