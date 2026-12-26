model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | Both attempts gave the known limit its own hand-written list of conditions, separate from the "What stays readable" list, and each time that list was looser than the code. Attempt 1 left out that a version must be `latest` or start with a digit (review-1.md:4). Attempt 2 added the digit but left out the allowed characters (review-2.md:5). In attempt 2 the readable list says only "a short plain name" and "a plain version" without defining them, while the limit sentence later in the same bullet tries to restate the conditions (attempt-2.md:23). The docstring has the same fault (attempt-2.md:38-40). | Define each readable form fully, once, in the "What stays readable" list. The known limit then points back to that list and has no length, character or first-character condition of its own. Do the same in the docstring of `_older_registration_text`. |
| T3.AC2 | Not missed: met in both attempts (review-1.md:3, review-2.md:4). | Keep the same placement: five added lines directly after the seventh bullet of the part 05 entry, and no other change in `CHANGELOG.md`. |

differs-by: The known limit no longer restates any condition. It refers to the forms defined once in the readable list, so it cannot say more or less than that list.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1766/CHANGELOG.md`, find the unreleased entry whose heading ends "(issue 1766, part 05)". Insert these five lines directly after its last bullet ("- An up-to-date registration that still holds a typed key is left alone until ..."), and keep the blank line before the next heading:

```text
- On Windows the hint for a variable that is not set names the `cmd.exe` form (`set NAME=...`) and the PowerShell form (`$env:NAME = "..."`), not `export`.
- A server name with any character outside letters, digits, `_`, `.` and `-`, or one that does not start with a letter or digit, is never put into a command and counts as not registered.
- A dry run with the variable not set reports only what a real run would do; it no longer also says that it would re-register or run anything.
- (part 12) When an older registration is replaced, the line that names it ("Re-registering ...", and "Would re-register ..." in a dry run) now shows only the parts of that registration that the installer recognises. Anything the installer does not recognise in the older registration is shown as three stars (`***`). What stays readable: the program, when it is the installer's own or a short plain name (at most 20 characters, only letters, digits, `_`, `.` and `-`); a word that the installer's own registration also holds; the installer's own package, alone, with `latest`, or with a short plain version (at most 20 characters, starting with a digit, only letters, digits, `.`, `+` and `-`); a `${NAME}` reference (NAME made only of letters, digits and `_`), alone or after a plain `name=`; and, for an http server, the address when it is the installer's own (otherwise only its scheme, host and port), every header name, and a header value that is the installer's own or such a `${NAME}` reference, alone or after the word `Bearer`. A package under another name is therefore shown as `***`. Known limit: the place and the form of a part decide, not its meaning. So a typed key that stands in one of these places and has the form described there is still shown, for example in place of the program name or of the version of the installer's own package.
- (part 12) A program name with any character outside letters, digits, `_`, `.` and `-`, or one that does not start with a letter or digit, is not run and counts as not available.
```

2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`, change only the docstring of `_older_registration_text`. Replace the list item about the package, whose current end "at most 20 plain characters" never says which characters are plain, with:

```text
    - a package of the installer's own registration, alone or with a version that is
      ``latest`` or a short plain version (starts with a digit; only letters, digits,
      ``.``, ``+``, ``-``; at most 20 characters);
```

3. In the same docstring, replace the last paragraph ("A package under another name ... is still shown.") with:

```text
    A package under another name is therefore shown as ``***``. Known limit: the place
    and the form of a part decide, not its meaning. So a typed key that stands in one
    of these places and has the form described there is still shown, for example in
    place of the program name or of the version of a package the installer knows.
```

4. Do not add a length, a character list or a "starts with" condition to either known-limit sentence, and do not write that no typed key can ever be printed. Change no code line, pattern or test.

5. Check the forms against the code from the checkout root:

```bash
PYTHONDONTWRITEBYTECODE=1 uv run python -c '
from superclaude.cli.install_mcp import _older_registration_text as f
for v in ("1_abc", "abc", "1abc", "latest"):
    print(v, "->", f({"transport": "stdio"}, f"Command: npx\nArgs: -y tavily-mcp@{v}", "npx -y tavily-mcp@0.2.22"))
'
```

   By reading the code, `1_abc` and `abc` should print `npx -y ***`, and `1abc` and `latest` should print the package with its version. I had no tool to run this, so confirm it.

6. Search for leftovers with `grep -n -F -e "typed in place of" -e "20 plain characters" -- CHANGELOG.md src/superclaude/cli/install_mcp.py`. It must print nothing.

7. Run `git diff -- CHANGELOG.md`: it must show exactly five added lines and no removed line, all inside the part 05 entry. Run `git diff -- src/superclaude/cli/install_mcp.py`: compared with the start of this task, only docstring lines may differ.

8. Run `uv run ruff check src/superclaude/cli/install_mcp.py`. Then run `tests/cli/test_mcp_honest_results.py`, `tests/cli/test_install_mcp_cli.py` and `tests/cli/test_install_mcp_registry.py` with a temporary HOME, using the same command form as attempt 2.
