model: gpt-6.1-sol family: gpt rung: T3 launch: opus family-fallback: GPT spawn path: none verified on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | Both attempts wrote the known limit as a second, shortened copy of the code's display rule, and each copy dropped a condition. Attempt 1 left out that a version must start with a digit (review-1.md:4). Attempt 2 added that but left out the allowed characters (review-2.md:5, attempt-2.md:23, attempt-2.md:38-40). The list of what stays readable could not correct it, because it says only "a short plain name" and "a plain version" (attempt-2.md:23). | State the full form of a shown program name and a shown version once, in the list of what stays readable. The known limit then points back to those forms and repeats no character rule. Do the same in the docstring of `_older_registration_text`. |
| T3.AC2 | Not missed: the review marks it met (review-2.md:4). The changelog part of the diff only adds five lines inside the part 05 entry (attempt-2.md:16-24). | Keep the same placement: five added lines after the entry's seventh bullet, and no other changelog edit. |

differs-by: The display rule is written in full once, in the "stays readable" list, and the known limit refers to it. Both earlier attempts restated the conditions inside the known-limit sentence.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1766/CHANGELOG.md`, find the unreleased entry that ends "(issue 1766, part 05)". Add five bullets directly after its last bullet, which starts "An up-to-date registration that still holds a typed key". Keep the blank line before the part 07 heading and change no existing line.
2. For bullets 1, 2, 3 and 5, reuse the text at attempt-2.md:20, attempt-2.md:21, attempt-2.md:22 and attempt-2.md:24, without the leading diff `+`. No finding is open on them.
3. Write bullet 4 as this one line:
   ```text
   - (part 12) When an older registration is replaced, the line that names it ("Re-registering ...", and "Would re-register ..." in a dry run) no longer repeats that registration unchecked. Anything the installer does not recognise in the older registration is shown as three stars (`***`). These parts stay readable: the program, when it is the installer's own, or is at most 20 characters long and made only of letters, digits, `_`, `.` and `-`; a word that the installer's own registration also holds; a package of the installer's own registration, with no version, with `latest`, or with a version that starts with a digit, is at most 20 characters long and is made only of letters, digits, `.`, `+` and `-`; a `${NAME}` reference, alone or after `name=`; and, for an http server, the address when it is the installer's own (otherwise only its scheme, host and port), every header name, and a header value that is the installer's own or a `${NAME}` reference, alone or after `Bearer `. A package under another name is therefore shown as `***`. Known limit: the installer checks only the place and the form of a part, so a key of at most 20 characters is still shown when it is typed in place of the program name, or in place of the version of such a package, and has the form listed above for that place.
   ```
4. In `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`, edit only the docstring of `_older_registration_text`. Replace its package bullet, which now ends "is at most 20 plain characters;", with:
   ```text
       - a package of the installer's own registration, alone or with a version that is
         ``latest``, or that starts with a digit, is at most 20 characters long and is made
         only of letters, digits, ``.``, ``+`` and ``-``;
   ```
5. In the same docstring, replace the last paragraph, from "A package under another name" to "is still shown.", with:
   ```text
       A package under another name is therefore shown as ``***``. Known limit: only the
       place and the form of a part are checked, so a key of at most 20 characters is still
       shown when it is typed in place of the program name, or in place of the version of
       such a package, and has the form listed above for that place.
   ```
   Change no code, pattern or test.
6. Compare both texts, condition by condition, with the code: `_SHOWN_PROGRAM`, `_SHOWN_VERSION`, `_SHOWN_REFERENCE`, `_SHOWN_HEADER_REFERENCE` and the body of `_older_registration_text`. For the version rule, `tavily-mcp@1_abc` and `tavily-mcp@abc123` must read as hidden, and `tavily-mcp@1abc` as shown.
7. Run `grep -n -F -e "Known limit" -e "typed in place of" -- CHANGELOG.md src/superclaude/cli/install_mcp.py` from the checkout root. The only hits about this rule must be the new changelog bullet and the docstring, both with the new wording.
8. Run `git diff -- CHANGELOG.md`. It must show exactly five added lines, no removed line, and all of them inside the part 05 entry.
9. Rerun the two checks with the commands recorded at extras-2.md:1 (use a new temporary HOME) and extras-2-2.md:1. Expect the three test files and the lint check to pass, as they did at extras-2.md:8 and extras-2-2.md:8.
