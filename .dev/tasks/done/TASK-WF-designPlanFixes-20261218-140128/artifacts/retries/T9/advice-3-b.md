model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT T1 model on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T9.AC1 | It was not missed. review-2.md:3 marks it met, and extras-2.log:1-3 shows `84 passed`. The attempt failed on the one blocking scope finding at review-2.md:4. That finding is about the new `refs/promote.md` paragraph (attempt-2.diff:33). The new test pins the wrong sentences, at attempt-2.diff:112-114. | Keep the run.md, helpers.md and ban-test parts of attempt 2 as they are. Rewrite the promote.md test assertions (step 2 below), capture the red run again into `./artifacts/t9-red.log` before editing the refs, then run the full protocol test file green. |
| T9.AC2 | It was not missed. review-2.md:3 marks it met. The key check stays at attempt-2.diff:93 and `promote.sh` is not edited. | No change. |
| T9.AC3 | It was not missed. review-2.md:3 marks it met. | The new promote.md wording in step 1 must also have no em dash, no en dash, no command for a person to run and no `main`. |
| T9.AC4 | It was not missed. review-2.md:3 marks it met. | Run the worker-contract test and keep its output in the extras log. |

differs-by: The paragraph describes the progress line `TEMPLATE_BUILD dispatched` only by what triggers it in the script: the run the call started has been identified (build-template.sh:15, and :319-320). It says an ending line can come with or without it, and it no longer lists which calls print no progress line.

steps:
1. In `refs/promote.md`, section "The Coder test template build", keep attempt 2's paragraph except for two changes. (a) Replace the sentence "When the script starts a build it first prints the progress line `TEMPLATE_BUILD dispatched`." with: "The progress line `TEMPLATE_BUILD dispatched` is not an end: the script prints it once the run that the call started has been identified." (b) Delete the whole sentence "A call that finds a finished build (...), whose dispatch is refused (...) or that cannot read the runs (...) prints no progress line." and put in its place: "An ending line can come with or without the progress line before it." Add no number and no time word.
2. In `tests/skills/test_release_testing_protocol.py`, inside `test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states`, replace attempt-2.diff:112-114 with assertions for the new wording and against the old ("prints no progress line", "first prints the progress line").
3. Write the tests first, with the three refs still unedited, and save the failing output to `./artifacts/t9-red.log`.
4. Apply the run.md and helpers.md edits as attempt 2 made them, and the promote.md section with the wording from step 1.
5. Run the full protocol test file, the worker-contract test and ruff; grep the three refs for dashes and `main`; run `make sync-dev`. Never stage `.claude/`.

(parent note: adviser A won the pick, tie goes to -a; both answers passed the parent check.)
