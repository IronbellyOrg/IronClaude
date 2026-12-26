model: claude-opus-5-6 family: claude rung: top launch: opus
served-by: claude-opus-5-6 in 27 entries of the session record, claude-gw-tier1a in 4 (the gateway name of the same alias); ladder entry: escalation 1, adviser A, top rung (executor tier unknown); launch alias opus by the coordinator's answer msg_bed65225e085 of 2026-12-26
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: met in attempt 2 (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:3). | Rebuild the same code and tests (steps 1 and 5). |
| T4.AC2 | Met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:4). The blocking finding is in the added link test, which covers `refuted` and `put off`. Its comment says two quotes stand in the linked commit (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/attempt-2.md:283), but one of them is the subject of the new commit that adds the link (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/attempt-2.md:278). | Replace the link test with one that asks git what the linked commit prints and asserts that its quotes pass against that text (step 2). |
| T4.AC3 | Met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:5). It has a similar unchecked comment: the quote `src` is called a name of the folder's listing (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/attempt-2.md:256). `git show` prints a folder as `src/`, so `src` alone is not a full line and would not catch a return to reading the listing. | Add the quote `src/`, and assert the two listing lines with git instead of a comment (step 3). |
| T4.AC4 | Not missed: met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:6). | Rebuild the same code and tests. |
| T4.AC5 | Not missed: met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:7). | Rebuild the same code and tests. |
| T4.AC6 | Not missed: met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:8). | Rebuild the same code and tests. |
| T4.AC7 | Not missed: met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:9). | Rebuild the same code and tests. |
| T4.AC8 | Not missed: met (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/review-2.md:10). The link test was added only in the fix pass (/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/approach-2.md:7), after the first failing run. | Record a new failing run that holds every Task 4 test, before any product code (step 4). |

differs-by: The tests prove their own premises. Where a test relies on a quote standing in a linked commit or a folder listing, it reads that text with git and asserts it. Earlier attempts only said so in a comment.

steps:
1. **Tests first.** Work from the reverted `/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/test_answer.py`.
   - The source is the added (`+`) lines in `/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/retries/T4/attempt-2.md`.
   - Take line 125, which is the changed assertion in `test_changed_lines_that_are_not_utf8_are_named`: `(not readable as UTF-8 text at the pool commit)`.
   - Append lines 133-272 and 287-335, without the `+` signs.
   - Do not copy lines 274-286 (the old link test). Step 2 replaces them.

2. **Put this link test where the old one stood**, between the not-UTF-8 test and `test_fix_kind_is_kept_only_for_a_passed_fixed`:
   ```python
   @pytest.mark.parametrize("held", [False, True])  # does this repository hold the linked commit?
   def test_a_quote_path_that_is_a_link_to_another_repository_never_raises(asked, held):
       repo, fix, rows = asked
       target = fix if held else "1" * 40
       git(repo, "update-index", "--add", "--cacheinfo", f"160000,{target},vendor/mod")
       git(repo, "commit", "-q", "-m", "add a link", when=T0 + 9)
       pool = git(repo, "rev-parse", "HEAD")
       quotes = ("version 1", GOOD)
       if held:  # `git show` prints the linked commit here, and both quotes pass against that text
           shown = git(repo, "show", f"{pool}:vendor/mod")
           assert all(answer._quoted(quote, shown) for quote in quotes)
       assert "vendor/mod" in answer.notes._tree(repo, pool) and answer._file(repo, pool, "vendor/mod") is None
       assert answer.code_window(repo, pool, "vendor/mod", "1") == "(not readable as UTF-8 text at the pool commit)"
       for word, reason in (("put off", "later"), ("refuted", "not-true")):
           for quote in ("", *quotes):
               reply = {"answers": [item(rows[2], word, reason=reason, quote_path="vendor/mod", quote=quote)]}
               row = answer.check_reply(repo, pool, rows, reply, ISSUES, "1")[2]
               assert failed(row) and row["proof"] == "failed:quote"
   ```
   I could not run git here. If the `shown` assertion fails for a quote, remove that quote. Never remove the assertion or replace it with a comment.

3. **In `test_put_off_needs_a_quote`**, add this before the `for bad in (` loop:
   ```python
       repo, pool, _ = asked
       listed = [git(repo, "show", f"{pool}:{folder}").split("\n")[-1] for folder in ("", "src")]
       assert listed == ["src/", "a.py"]
   ```
   In the loop, replace the line that ends in `# a name of the folder's listing` with this line, without a comment:
   ```python
           put_off("later", "src", path=""), put_off("later", "src/", path=""), put_off("later", "a.py", path="src"),
   ```

4. **Record the failing run before touching `answer.py`.** Run it from the checkout root:
   `uv run superclaude evidence capture --kind pytest --out .dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/t4-red.md --owner TASK-WF-issue1674Parts03-20261226-113222 -- uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`
   - It must exit 1.
   - The Task 4 tests must fail because `check_reply` is missing. The two link cases must fail at `_file` (an uncaught git error, or text instead of `None`), not at the `shown` assertion.
   - The `listed` assertion in step 3 runs after the first `put_off` call, so it is only exercised in step 6.

5. **Rebuild the product code** in `/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/answer.py` from the `answer.py` part of the same `attempt-2.md` (lines 16-115). Both reviews found its behaviour right against the criteria. Keep all of these:
   - The imports of `subprocess` and `schema`, and the constants `ANSWERS` and `REPLY`.
   - `_file` reading with `git cat-file blob` and returning `None` on `UnicodeDecodeError` or `subprocess.CalledProcessError`. This is the repair of the first review's blocking finding.
   - The `readable as UTF-8 text` wording in `code_window`.
   - One shared helper `_in_pool_file` for `refuted` and `put off`.
   - `check_reply` with its one-line note that the rows are unmasked.
   - The label `failed:no reason word` for a `refuted` answer whose reason has the wrong start.

   Make one wording change, because the old docstring says only "outside the tree" while the code also refuses any path that holds `..`. The `_in_pool_file` docstring becomes: `"""Does the quote pass against the file `quote_path` at the pool commit? An empty, `/...` or `..` path never does."""`

6. **Record the passing runs** with the same capture command and owner:
   - The test command goes to `artifacts/t4-green-3.md`.
   - `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` goes to `artifacts/t4-lint-3.md`, with `--kind lint`.
   - Both must exit 0. The expected test count is 135, the same as attempt 2.

7. **Check before handing over:**
   - Read every comment and docstring in the Task 4 diff against the line it describes. Delete any that an assertion does not already show or that the code contradicts.
   - Search `test_answer.py` for `the last two stand in` and `a link to another repository"`. Neither may be found.
   - Confirm `answer.py` plus `prompts/answer.md` is at most 300 lines (expected 248 + 43 = 291).
   - Confirm only `answer.py` and `test_answer.py` changed in the experiment folder.
