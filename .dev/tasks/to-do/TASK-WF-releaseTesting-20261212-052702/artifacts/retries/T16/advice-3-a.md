model: claude-opus-5-5 family: claude rung: top launch: default (the Agent model parameter was not passed: standing owner rule, no model override)
outcome: ready

I read the scripts, the design and the evidence files. Both blocking findings hold up against their citations. F2.1 is supported by file-tests.sh:824-833 (the `candidate_open` refusal sits under `if [ -n "$COMMIT" ]`) and by attempt-2.diff:46 (step 0 omits `--commit`). F2.2 is supported by file-tests.sh:528-535 (`propose` prints the output of `promote.sh check`, which ends in `CHECK_OK`, promote.sh:320) and by attempt-2.diff:46. The early exit that prints only `ASSIGNEES confirmed P=<n>` is file-tests.sh:522-525.

| AC | why attempt 2 missed it | change |
|---|---|---|
| T16.AC1 | The tests were green (extras-2.log:3, "34 passed") and the review marks the AC met (review-2.md:2), yet the tests asserted the two false claims word for word: attempt-2.diff:397-399 pins "`propose` does not print `X`" and the step-0 wording. The resume test only checked that script header strings exist (attempt-2.diff:400-405), never what the scripts do. The implementer said it did not check that step 0 keeps an owner `--commit` (approach-2.md:7). So a passing run certified the defect. | Keep the structure tests. Add two checks that fail on a wrong claim. First, every printed-line literal in the text must exist in the script that prints it. Second, every sentence that makes a claim about a script (what it prints, writes, reads or refuses) must be pinned to a named existing script test. Step 6 below has the details. |
| T16.AC2 | Not missed: the caps were met (review-2.md:3). SKILL.md was 81 lines (attempt-2.diff:7) and promote.md was 44 of 45 (attempt-2.diff:94). The risk is that the fix adds text to a file with one spare line. | Keep the cap assertions (attempt-2.diff:250-254). In `refs/promote.md`, replace text and do not add it. In SKILL.md the per-script token tables (attempt-2.diff:63-66) collapse into one list. That frees about 3 lines, and the reaction tables need about 10 of the 29 spare. |
| T16.AC3 | Not missed: met (review-2.md:4), tested at attempt-2.diff:304-315. SKILL.md line 18 (attempt-2.diff:18) still made an unanchored claim, "the scripts ... read no file". | Keep the test. Add a count: the `git config -f .github/branch-roles.conf --get roles.<role>` line appears exactly once across all skill files, in SKILL.md. Also assert that no script contains `branch-roles` or `git config -f`. Drop the "read no file" sentence from the text, because the test is the check. |

differs-by: The text stops predicting what a script does. It gives each call's command line and a table of "literal line printed, then action". This removes the step-0 probe call. `open` always gets `--commit C`, and the script's own `REFUSE candidate_open P=<P> X=<X>` line (file-tests.sh:829) tells the session the open parent's X.

Steps:
1. Delete the step 0 "open with no `--commit`" probe and every sentence of the form "X is taken from the parent (Wave 1 step 0 reads it)" (attempt-2.diff:16 and :46). Replace with this flow.
   - `C` is the owner's `--commit` if one was typed. Otherwise `C` is the full sha from `git fetch --no-tags origin` followed by `git rev-parse origin/<development>`, where `<development>` is the Wave 0 role value. Record whether the owner typed it.
   - Run `file-tests.sh propose --commit C ROLES`. `propose` requires `--commit` (file-tests.sh:513), and an open parent that holds the confirmed table is answered before any check (file-tests.sh:516-525).
   - Run `file-tests.sh open --commit C [--assignees F] ROLES`. Pass `--assignees` only when you wrote a file.
   - From the `PARENT <P> X=<X> state=new|open` line onward, `P` and `X` are those two values. Use them for `rows --parent P --commit X`, `promote.sh run --parent P --commit X` and the `/sc:pr-submit` line.
2. Add the reaction rows for `open`.
   - On `REFUSE candidate_open P=<P> X=<X>` (file-tests.sh:829):
     - If the owner typed `--commit`, stop with status `stopped` and tell the owner that parent P already holds X. The design says a `--commit` for a different sha refuses (design.md:58).
     - If `C` was defaulted, rerun `open --commit <X>` once (design.md:58, "a rerun after development moved resumes the same candidate").
   - `REFUSE candidate_open: ...` (two parents, file-tests.sh:816) falls under the generic `REFUSE` rule.
   - The text must not say when a script refuses. It only says what to do on the line.
3. Add the reaction rows for `propose`.
   - `ASSIGNEES confirmed P=<n>` (file-tests.sh:523): skip the owner question.
   - `CHECK_OK commit=<40-hex> version=<V> tree=<40-hex>` (promote.sh:320, passed through by file-tests.sh:530): the check passed, so go on to the `TEAM` and `ASSIGN` lines.
   - `TEAM missing|invalid ...` followed by `COLLAB <login>` lines (file-tests.sh:553-559): no proposal exists, so offer the collaborators and ask.
   - Do not write any sentence about whether `propose` prints X. Delete the F2.2 sentence and its test (attempt-2.diff:399).
4. Replace the three per-script refusal rows (attempt-2.diff:63-66) with one rule and one flat list. The rule: a line `REFUSE <token>: <advice>` (exit 1) ends the wave, you say the advice in plain words, and the token goes in `stop`. The list names every token once, with no script attribution. Delete attempt 2's `git_old` wrangling (attempt-2.diff:64 and tests 378-386). The test asserts the backticked tokens in that list equal the union of the tokens the three scripts print. A token is any lowercase word with an underscore after `refuse ` or `REFUSE `, as in attempt-2.diff:232. The match is equality, not subset.
5. Rewrite the other prose about scripts as reactions, each tied to a printed line.
   - Wave 2: `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>`. If `c` or `d` is above 0, stop and report (file-tests.sh:1252-1253).
   - Wave 3: `MERGED pr=<n> commit=<M> head=<sha>`, `already_final merge pr=<n> commit=<M>` and `WAITING needs_approval pr=<n>` (promote.sh:16-17 and :460).
   - Wave 4:
     - `build` is read by exit code: 0 is `PASS`, 10 is `FAIL`, 11 is `ESCALATE` (record.sh:113).
     - `post --decision GO` refused as `not_pass` (record.sh:127-129).
     - `check` prints its `RECORD ...` line, which goes into the result block.
   - `refs/promote.md` run steps, one line per printed line: `NEXT open_pr` (promote.sh:607), `already_final open_pr pr=<n>` (:614), `WAITING needs_approval` (:460), `PROMOTED commit=<M> source=<X> pr=<n>` (:619). Name the refusals `checks_not_green`, `pr_head_moved` and `tree_differs` where each stops the run. Keep the "30 minutes" (promote.sh:411, default 1800 seconds) only if it is pinned (step 6.d).
6. Rewrite the structure tests in `tests/skills/test_release_testing_protocol.py`. Keep the existing frontmatter, caps, no `src/superclaude`, no branch name, row ids, path and no-dash tests. Add these four.
   - (a) Literal-line test.
     - Pull every backticked span in SKILL.md and `refs/promote.md` that starts with one of `PARENT, ASSIGNEES, CHECK_OK, NEXT, WAITING, PROMOTED, MERGED, ROWS, FILED, EXISTS, UNSET, POSTED, BUILD, VERDICT, ESCALATE, RECORD, REFUSE, TEAM, ASSIGN, COLLAB`.
     - Cut it at the first `<` and trim spaces. Assert the remaining prefix (for example `REFUSE candidate_open P=`) occurs in one of the three scripts.
     - Also assert the printed key names (`X=`, `state=`, `pr=`, `commit=`) appear in the same script's `printf` or header Output block.
   - (b) Claim-ban test.
     - Split the text into sentences. Any sentence that names a script or a subcommand (`propose`, `open`, `rows`, `check`, `run`, `merge`, `build`, `post`, `result`) and also holds one of `prints, print, writes, write, reads, read, refuses, fetches, never, no, nothing, does not` must equal a phrase in a `CLAIMS` dict, or the test fails.
     - Allow at most about 6 claims, for example "`propose` is read-only", "`check` ... no ref", "`build` writes nothing on GitHub".
   - (c) Pin test. Each `CLAIMS` entry holds the exact phrase, a pin of the form `file::function`, and a script header literal.
     - Parse the pin file with `ast` and assert the function exists. Use only these real functions:
       - `tests/skills/test_release_testing_file_tests.py::test_propose_writes_nothing` (886)
       - `tests/skills/test_release_testing_file_tests.py::test_confirmed_block_prints_assignees_confirmed_and_runs_no_check` (763)
       - `tests/skills/test_release_testing_file_tests.py::test_open_refuses_another_x_naming_the_open_parent` (1305)
       - `tests/skills/test_release_testing_file_tests.py::test_open_with_an_open_parent_of_the_same_x_runs_the_pass_again` (1255; it passes with and without `--commit`)
       - `tests/skills/test_release_testing_file_tests.py::test_open_accepts_a_short_commit_that_starts_the_parents_x` (1319)
       - `tests/skills/test_release_testing_promote.py::test_check_creates_or_moves_no_ref_and_writes_no_remote` (359)
       - `tests/skills/test_release_testing_record.py::test_build_makes_no_write_call` (2056)
       - `tests/skills/test_release_testing_record.py::test_check_writes_nothing_on_github_or_in_the_checkout` (2734)
     - Assert the header literal (for example `propose is read-only` at file-tests.sh:27, `It writes NOTHING on GitHub` at record.sh:72) is in the script.
     - Also pin the resume rule: the Wave 1 line must name `REFUSE candidate_open P=<P> X=<X>`, the owner-typed stop and the defaulted rerun. The 1305 and 1255 pins cover it.
   - (d) Order test for `check`.
     - Read the text of `do_check()` in promote.sh (lines 256-313).
     - Assert this order inside it: `no_staging` (268), `not_on_development` (279), `already_on_staging` (285), the call `check_version_files` (292, which holds all `version_not_ready` refusals), `staging_differs` (302), `release_not_contained` (312).
     - Assert the table rows of `refs/promote.md` are in that order. Do not use whole-file first-occurrence positions: the `version_not_ready` and `not_on_development` refusals sit in helper functions at promote.sh:213-251, before `do_check`.
7. Run `make sync-dev` and `make verify-sync`. Run `uv run pytest tests/skills/test_release_testing_protocol.py -q`, then the other four `test_release_testing_*.py` files, to prove the pins still pass. Confirm SKILL.md is at most 110 lines and `refs/promote.md` at most 45.

Known corner, not a defect of this design: a hand-edited parent with no confirmed table, plus a defaulted `C`, lets `propose` ask the owner (file-tests.sh:528-562). `open` then refuses `candidate_open` (file-tests.sh:824-833) and, on the rerun, `no_assignees` (file-tests.sh:834-835). The generic `REFUSE` rule covers it. Do not add text about it.

I did not run any test or script. I did not read `templates/result.md` or `refs/run.md`, so Wave 4's result-block wording is unchecked. The 6-claim cap in step 6(b) is my estimate; tune it when the text is written.
