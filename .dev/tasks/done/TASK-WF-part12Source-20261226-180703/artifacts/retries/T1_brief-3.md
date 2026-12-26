pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Mask values that could be a key in the two re-register lines
Acceptance criteria:
T1.AC1
- A new test gives an older stdio entry of a keyed server (variable set to a made-up value) whose arguments hold a made-up 40-character value after a key-like name, in both the `NAME=value` form and the flag-then-value form, and a second made-up 40-character value as a plain argument with no name in front of it; the older entry holds the package of the installer's table with another version. The output of a real run and of a dry run contains neither made-up value, and both contain the program name and the package with its version of the older entry. The test fails on the code before the change.
T1.AC2
- A new test gives an older `tavily` entry `-y tavily-mcp@latest` followed by a made-up 40-character plain argument, and another with `-y tavily-mcp` followed by the same value; the older command is printed as `npx -y tavily-mcp@latest ***` and `npx -y tavily-mcp ***`. The test fails on the code before the change.
T1.AC3
- A new test gives an older http entry (the `litellm` server) whose header holds a made-up 40-character value; the output of a real run and of a dry run does not contain the value and does contain the address and the header name. The test fails on the code before the change.
T1.AC4
- A test shows that an older entry holding a `${NAME}` reference has that reference printed unchanged.
T1.AC5
- The existing tests of `tests/cli/test_mcp_honest_results.py`, `tests/cli/test_install_mcp_cli.py` and `tests/cli/test_install_mcp_registry.py` pass, which shows that an up-to-date registration is still reported as up to date and a changed one is still replaced.
T1.AC6
- No real key is in any test; the made-up values appear in no file outside the test file.
T1.AC7
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331
Steps:
1. Before building, delete the leftover copies that hold the values. I counted 40 matching lines in each of the first and third files.
   - `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-2-20261226T182151Z-8bb44e49.log`
   - its companion in the same folder, `.9453ac49aeac96cb34b112f84b39dce4a44591b7217b0c5f2164416f606fb5bf.prompt-1-2-20261226T182151Z-8bb44e49.log.json`
   - `/tmp/sc-part12-prompt-T1-1-2.md`

   Delete them; do not move them aside with the other attempt records, because a moved copy still breaks T1.AC6.
2. In `tests/cli/test_mcp_honest_results.py`, add the values and the helper first. `ljust` guarantees 40 characters, so drop the old `assert len(...) == 40` line, which would print the values if it failed.
   ```python
   TYPED_A = "made-up-typed-value-".ljust(40, "a")
   TYPED_B = "made-up-plain-value-".ljust(40, "b")

   def labelled_output(capsys):
       """The output with labels for the made-up values, so a failing assertion prints neither."""
       output = "".join(capsys.readouterr())
       return output.replace(TYPED_A, "<TYPED_A>").replace(TYPED_B, "<TYPED_B>")
   ```
3. Write the seven tests of attempt 2 again (attempt-2.md:144-280) with two changes. Every test gets its output only from `labelled_output(capsys)`, and every check for a hidden value becomes `assert "<TYPED_A>" not in output` or `assert "<TYPED_B>" not in output`. No assertion may name `TYPED_A`, `TYPED_B`, `keyed.get` or `keyed.commands`.
4. In the known-package test, add the parameter `"tavily-mcp@0.0.1 npx@10.2.0"` beside `"tavily-mcp@latest"` and `"tavily-mcp"`. The existing assertion `npx -y {package} *** ` then proves that `npx@10.2.0` stays readable. This closes the minor finding F2.2.
5. With `src/superclaude/cli/install_mcp.py` still at its start state, run the new tests with a temporary HOME and `-k reregister_line --tb=no --show-capture=no -q -p no:cacheprovider`. Save that as the failing record. The two report options are a second guard, for the case where a test stops before the helper has read the output.
6. Rebuild the product change as in attempt 2 (attempt-2.md:20-126): the `urlsplit` import, the patterns, `_package_and_version`, `_older_registration_text` with the known limit in its docstring, and its use for `old_display`. Build the package set from every word of the new registration: `{_package_and_version(word)[0] for word in expected}`. Leave the up-to-date comparison, `_parse_mcp_get_command` and `_http_signature` alone.
7. Run the three test files of T1.AC5 with the same report options and a temporary HOME, then run `ruff check` on the two changed files. Save both records.
8. Build the next review prompt with the tree of the second review, `29c3333cc73801dc61e152e32dd46e1f5040160d` (review-2.md:1), as the "last reviewed state". Never use the first review's tree, `08df3504d096a83ae490f22098bd8a0eed4579eb` (review-1.md:1): its failing-test record holds the values, so they would come back as removed lines.
9. After the prompt and its copies are written, and before the reviewer starts, search for the full values with a pattern that does not itself contain them:
   ```
   grep -rlE 'made-up-(typed-value-a{20}|plain-value-b{20})' .dev/tasks .dev/evidence/TASK-WF-part12Source-20261226-180703 src tests CHANGELOG.md /tmp/sc-part12-*
   ```
   It must list no file. If it lists one, delete that file and write it again from a clean source before the review. Use this pattern in every later search record too, never the values or their beginnings.
differs-by: The tests replace each made-up value with a label before any assertion sees the output, so a failing run cannot write a value into a record. Both earlier attempts asserted on the raw output and relied on cleaning up or hiding the test report afterwards.
