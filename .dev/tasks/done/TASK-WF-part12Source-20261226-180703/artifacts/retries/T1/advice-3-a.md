model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed: attempt 2 met it (review-2.md:4). Its assertions compare the raw output with the raw values (attempt-2.md:172-174), so a failing run can print both values. That is what feeds the T1.AC6 failure. | Keep the same test cases. Read the output through a helper that swaps each made-up value for a label, then assert that the labels are absent and the program and package with version are present. |
| T1.AC2 | Not missed (review-2.md:5). It has the same raw comparison (attempt-2.md:191-192). No case tells the corrected package-name list from the old one (review-2.md:12). | Use the label helper. Keep the two required cases and add a third with the later word `npx@10.2.0`, which must be printed unchanged. |
| T1.AC3 | Not missed (review-2.md:6). It has the same raw comparison (attempt-2.md:255-257). | Use the label helper. Keep the assertions on the address and the header name. |
| T1.AC4 | Not missed (review-2.md:7). It has the same raw comparison (attempt-2.md:234-235). | Use the label helper. Keep the three `${NAME}` forms, printed unchanged. |
| T1.AC5 | Not missed: the three test files passed, 105 tests (extras-2.md:8). | Rebuild the same product change. Leave the up-to-date comparison and the two parse functions untouched. Run the three files again. |
| T1.AC6 | Attempt 1's failing-test record repeated both values (review-1.md:9). Attempt 2 cleaned that record afterwards, so the next review prompt listed the old lines as removed lines, and its saved copy still holds the values (approach-2.md:7, review-2.md:11). | Make the tests unable to print a value, so no record ever needs cleaning. Delete the two leftover copies, and check every new record and prompt before the review starts. |
| T1.AC7 | Not missed (review-2.md:10). The cited line is unchanged (src/superclaude/cli/main.py:331). | No change. Do not edit `src/superclaude/cli/main.py`. |

differs-by: The tests replace each made-up value with a label before any assertion sees the output, so a failing run cannot write a value into a record. Both earlier attempts asserted on the raw output and relied on cleaning up or hiding the test report afterwards.

steps:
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
