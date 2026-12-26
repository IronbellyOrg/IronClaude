model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT T1 model not launchable from the Agent tool (no verified GPT spawn path)
served-by: claude-opus-5-6 in 30 entries of the session record, claude-gw-tier1a in 5 (the gateway name of the same alias); ladder entry: escalation 1, adviser B, other family; launch alias opus by the coordinator's answer msg_bed65225e085 of 2026-12-26
outcome: ready

Short names used below: P = `/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222`, R = `P/artifacts/retries/T4`, X = `/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: met in both reviews (R/review-1.md:2, R/review-2.md:3). | Rebuild the same code and tests (R/attempt-2.md:67-110, 172-204). |
| T4.AC2 | Not missed: met (R/review-1.md:3, R/review-2.md:4). Attempt 2 also gave a wrong reason word its own label (R/attempt-2.md:94-95). | Rebuild unchanged, label included (R/attempt-2.md:91-95, 225-242). |
| T4.AC3 | The criterion was met (R/review-2.md:5), but the attempt failed on a test of its `quote_path` rule. The comment at R/attempt-2.md:283 says two quotes stand in the linked commit. One of them, "a link to another repository", is the subject of the new commit (R/attempt-2.md:278), so the comment is false (R/review-2.md:11). The folder test has the same weakness: R/attempt-2.md:256 calls "src" a name of the listing, but `git show <commit>:` prints folders with a slash ("src/"). | Same product code. Rewrite the link test and the folder cases so that each test first asserts, by running git, that its quote stands in what git prints. No comment makes that claim. |
| T4.AC4 | Not missed: met (R/review-1.md:5, R/review-2.md:6). | Rebuild unchanged (R/attempt-2.md:105-108, 289-299). |
| T4.AC5 | Not missed: met (R/review-1.md:6, R/review-2.md:7). | Rebuild unchanged (R/attempt-2.md:100-102, 302-315). |
| T4.AC6 | Not missed: met (R/review-1.md:7, R/review-2.md:8). | Rebuild unchanged (R/attempt-2.md:103-104, 318-327). |
| T4.AC7 | Not missed: met (R/review-1.md:8, R/review-2.md:9). | Rebuild unchanged (R/attempt-2.md:330-335). |
| T4.AC8 | Not missed: met (R/review-2.md:10); tests and lint passed (R/extras-2.md:8, R/extras-2-2.md:8). | The tests change, so record the failing run again before the code is written, then record new passing runs. |

differs-by: every statement about what git prints for a folder or a link is an assertion that runs git inside the test. Attempt 2 stated it in a comment that nothing checked.

steps:

1. Start from the reverted tree and edit only X/test_answer.py and X/answer.py. Do not touch `answer.py` until step 5 is done.

2. In X/test_answer.py, change the one Task 2 assertion as in R/attempt-2.md:124-125, so the expected text is `(not readable as UTF-8 text at the pool commit)`. Then append the Task 4 section from R/attempt-2.md:133-335 without the leading `+`, with the changes of steps 3 and 4.

3. In `test_put_off_needs_a_quote`, delete the line at R/attempt-2.md:256 (the two folder cases and their comment). After that function add:
   ```python
   @pytest.mark.parametrize("path, name", [("", "src/"), ("src", "a.py")])
   def test_a_quote_path_that_is_empty_or_a_folder_never_passes(asked, path, name):
       repo, pool, _ = asked
       assert answer._quoted(name, answer.notes._git(repo, "show", f"{pool}:{path}"))
       row = one(asked, 2, "put off", reason="later", quote_path=path, quote=name)
       assert failed(row) and (row["answer"], row["proof"]) == ("put off", "failed:quote")
   ```

4. Replace the whole link test (R/attempt-2.md:274-286, including the comment on its `parametrize` line) with:
   ```python
   @pytest.mark.parametrize("held", [False, True])
   def test_a_quote_path_that_is_a_link_to_another_repository_never_passes(asked, held):
       """`held`: does this repository hold the linked commit?"""
       repo, fix, rows = asked
       git(repo, "update-index", "--add", "--cacheinfo", f"160000,{fix if held else '1' * 40},vendor/mod")
       git(repo, "commit", "-q", "-m", "add a link", when=T0 + 9)
       pool = git(repo, "rev-parse", "HEAD")
       if held:
           shown = answer.notes._git(repo, "show", f"{pool}:vendor/mod")
           assert answer._quoted("version 1", shown) and answer._quoted(GOOD, shown)
       assert "vendor/mod" in answer.notes._tree(repo, pool) and answer._file(repo, pool, "vendor/mod") is None
       assert answer.code_window(repo, pool, "vendor/mod", "1") == "(not readable as UTF-8 text at the pool commit)"
       for word, reason in (("put off", "later"), ("refuted", "not-true")):
           for quote in ("", "version 1", GOOD):
               reply = {"answers": [item(rows[2], word, reason=reason, quote_path="vendor/mod", quote=quote)]}
               row = answer.check_reply(repo, pool, rows, reply, ISSUES, "1")[2]
               assert failed(row) and row["proof"] == "failed:quote"
   ```
   I could not run these tests. If a `_quoted(..., git show ...)` assertion in step 3 or 4 fails, print what git shows and correct the quote. Never delete the assertion or replace it with a comment.

5. Record the failing run before any product code, replacing the old file named in T4.AC8:
   `uv run superclaude evidence capture --kind pytest --out .dev/tasks/to-do/TASK-WF-issue1674Parts03-20261226-113222/artifacts/t4-red.md --owner TASK-WF-issue1674Parts03-20261226-113222 -- uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`
   It must exit non-zero. Most new tests must fail with "module 'answer' has no attribute 'check_reply'". The link test may fail earlier, at `_file`, and the changed Task 2 assertion fails on its text.

6. In X/answer.py, apply R/attempt-2.md:19-111 exactly:
   - the `subprocess` and `schema` imports, `ANSWERS` and `REPLY`;
   - `_file` reading with `git cat-file blob` and returning None on `UnicodeDecodeError` or `subprocess.CalledProcessError`, with its new docstring and comment;
   - the new text in `code_window`;
   - `_in_pool_file` as the one shared path helper for `refuted` and `put off`;
   - `check_reply`, keeping the one-line docstring note that the rows are unmasked, and the `failed:no reason word` label.

   Do not go back to `git show` in `_file`: it raises for a linked commit the repository does not hold, and prints the commit for one it does hold.

7. Run the same capture command with `--out .../artifacts/t4-green-3.md`. Then run it with `--kind lint --out .../artifacts/t4-lint-3.md` and the command `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. Both must exit 0.

8. Read every comment, docstring and test name in the diff against the code it describes. Delete or narrow any that states more than the code or an assertion shows. In particular, no comment may say where a test quote stands, except `# the quote itself is good` (R/attempt-2.md:241), which is true because `GUARD` is a line of `src/a.py` at the pool commit.

9. Run `wc -l` on X/answer.py and X/prompts/answer.md. Expect 248 + 43 = 291, under the limit of 300. Confirm that only the two files of step 1 changed under X, then stage `.dev/tasks/` without committing.
