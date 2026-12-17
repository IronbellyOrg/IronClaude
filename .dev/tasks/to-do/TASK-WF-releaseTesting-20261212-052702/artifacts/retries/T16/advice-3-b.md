model: gpt-6.1-sol family: gpt rung: T1 launch: default family-fallback: no verified GPT spawn path on this install; the Agent model parameter was not passed (standing owner rule: no model override)
outcome: ready

| AC | why attempt 2 missed it | change |
|---|---|---|
| T16.AC1 | Its 34 tests pass (extras-2.log:3), but the resume test locks in the false text. It asserts the sentence "`propose` does not print `X`" (attempt-2.diff:399). Its "behaviour" checks only grep the script headers for substrings (attempt-2.diff:401-405), so they show a string exists and not what the script does. Review 2 still found both defects (review-2.md:5-6). | Replace those assertions (attempt-2.diff:389-406) with a claim ledger and an output-line check (steps 4 to 6). A wrong claim then fails the pytest run. |
| T16.AC2 | Met (review-2.md:3), but not by much. SKILL.md is 81 lines (attempt-2.diff:7), and the long Wave 1 line is where both defects sit. refs/promote.md is 44 of 45 lines (attempt-2.diff:94). Nothing in the findings touches promote.md. | Keep promote.md exactly as in attempt 2. Rewrite only the Wave 1 line and the intro paragraph of SKILL.md. Removing step 0 makes SKILL.md shorter. |
| T16.AC3 | Met (review-2.md:4). The test at attempt-2.diff:304-315 is sound. | Keep that test unchanged. Add no new read of the identity file anywhere. |

differs-by: The session never learns or compares `X` before `open`. It passes the owner's `--commit` straight to `open`, so the script makes the `candidate_open` refusal itself. The only source of `X` afterwards is the `PARENT <P> X=<X> state=...` line that `open` prints. Attempt 2 added a pre-read (step 0) and then described a refusal the pre-read bypasses.

Steps:

1. **Delete Wave 1 step 0.** Cut attempt-2.diff:46 "(0) ... finds `X`" and the intro sentences at attempt-2.diff:16 ("`X` is the one in its marker ... refused as `candidate_open`"). Why it is wrong, from the scripts:
   - `open` refuses a different sha only when `COMMIT` is non-empty (file-tests.sh:824-832).
   - `open` without `--commit` and with a parent runs the settings pass, which is a write (file-tests.sh:839). So step 0 was not read-only either.

2. **Define two letters in the intro, nothing more.**
   - `C` is the candidate sha. It is the owner's `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`. `propose` needs a sha, so a `C` always exists (`need_set commit`, file-tests.sh:513).
   - `X` is the `X=<X>` of the last `PARENT` line `open` prints, and nothing else.
   - Say nothing about which script prints `X`.

3. **Rewrite Wave 1 as follows.** Each clause is checked against the script line shown.
   - **(a)** `scripts/file-tests.sh propose --commit C [--team F] ROLES`. It prints what its header lists (file-tests.sh:14-24).
     - If the open parent already holds the table, the output is `ASSIGNEES confirmed P=<n>` and no check is run (file-tests.sh:516-525).
     - Otherwise it passes through the output of `promote.sh check` (file-tests.sh:528-531), then the TEAM and ASSIGN lines. `check` ends with `CHECK_OK commit=...` (promote.sh:320).
     - Write no sentence saying whether `propose` prints `X`. That sentence was F2.2.
   - **(b)** Ask the one question unless (a) printed `ASSIGNEES confirmed`. Keep the attempt 2 wording.
   - **(c)** `scripts/file-tests.sh open [--commit C] [--assignees <file>] ROLES`.
     - Pass `--commit C` when the owner typed `--commit`, or when (b) was asked. An omitted `--commit` is valid only with an existing parent (file-tests.sh:824, 847).
     - Pass `--assignees` only when (b) was asked. It is not read for an existing parent (file-tests.sh:35-38).
     - `X` and `P` come from the last line `PARENT <P> X=<X> state=new|open` (file-tests.sh:841, 867).
     - On `REFUSE candidate_open P=<P> X=<X>` (file-tests.sh:829): stop with status `stopped` and stop token `candidate_open`. Tell the owner the open parent's `P` and `X`. The owner either reruns without `--commit`, which resumes that parent (file-tests.sh:35-39), or drops it (the four commands in refs/promote.md).
   - **(d)** `promote.sh run --parent <P> --commit X ROLES`, with `X` from the `PARENT` line.
   - In Wave 2, `rows --commit X` uses that same `X`. `rows` refuses `candidate_open` when the parent's `X` does not start with `--commit` (file-tests.sh:1177-1182), so a wrong sha cannot slip through.

4. **Add a claim ledger to tests/skills/test_release_testing_protocol.py.**
   - It is a list of pairs: a phrase of SKILL.md, and the name of a passing script test that already pins that behaviour in tests/skills/test_release_testing_file_tests.py.
   - The test asserts that the phrase is in the text and that `def <name>(` exists in the script test file.
   - Pairs to include:
     - "ASSIGNEES confirmed", pinned by `test_confirmed_block_prints_assignees_confirmed_and_runs_no_check` (test_release_testing_file_tests.py:763).
     - "rerun without `--commit` resumes", pinned by `test_open_with_an_open_parent_of_the_same_x_runs_the_pass_again` (:1255-1256, which runs both with and without a commit).
     - "`candidate_open` for another sha", pinned by `test_open_refuses_another_x_naming_the_open_parent` (:1305).
     - "no parent and no `--commit` is a usage error", pinned by `test_open_without_a_commit_and_without_a_parent_is_a_usage_error` (:1764).
   - A claim with no passing script test behind it cannot be added to the text.

5. **Add a negative-claim gate.**
   - Scan the Waves section and refs/promote.md for sentences that name a backticked subcommand (`propose`, `open`, `rows`, `check`, `build`, `post`, `run`, `merge`).
   - If such a sentence matches `does not|do not|never|prints? no|prints? nothing|writes? nothing|reads? no`, it must appear in the step 4 ledger or in an allow-list tied to a script header.
   - The allow-list is the read-only claims for `propose`, `check` and `build`, which the "Contract" header lines back (file-tests.sh:27-30).
   - An unproved "does not print X" then fails by default.

6. **Add an output-line gate that reads script code, not comments.**
   - For each backticked output line in SKILL.md or refs/promote.md whose first word is one of the following, the exact format must appear in a `printf` or jq string of the named script:
     - PARENT (file-tests.sh:841 and 867)
     - ASSIGNEES (file-tests.sh:523)
     - CHECK_OK (promote.sh:320)
     - NEXT open_pr (promote.sh:607)
     - WAITING needs_approval (promote.sh:460)
     - PROMOTED (promote.sh:619)
     - ROWS (file-tests.sh:1252)
     - RECORD ok and RECORD refuse (record.sh:1102 and 1007)
   - Delete the old header-substring asserts at attempt-2.diff:401-405.
   - Keep the other attempt 2 tests, including the AC3 test at attempt-2.diff:304-315.

7. **Check.** Run `uv run pytest tests/skills/test_release_testing_protocol.py -q`, then `make sync-dev` and `make verify-sync`. Confirm SKILL.md is at most 110 lines and `refs/promote.md` at most 45.

Follow-ups only, not steps, since the scripts are out of scope:
- **Read-only lookup:** add a `file-tests.sh find` that prints `PARENT <P> X=<X> state=open` or `NONE` and writes nothing. Today only `open` reports an open parent's `X`, and it writes (file-tests.sh:839).
- **Optional `--commit` on `propose`:** make it optional when a parent exists. The script forces a sha it then ignores on the `ASSIGNEES confirmed` path (file-tests.sh:513, 523).
- **Always print the source of `X`:** have `propose` print a line such as `CANDIDATE X=<X> source=parent|check` on every path, so no text has to describe when `X` appears.

The resume rule belongs in the text. The script already implements it as "`--commit` given means refuse, omitted means resume" (file-tests.sh:35-39), so the text only has to forward the flag.

What I did not check: the full bodies of the `promote.sh` and `record.sh` printf lines beyond the grep hits, and whether `rows` has its own script test for the prefix refusal. The implementer must find or add that evidence test for the ledger.
