# Search for commands that take text chosen by others

Searched: every Markdown file under `src/superclaude/skills/sc-pr-submit-protocol/` and `src/superclaude/commands/pr-submit.md`, both command blocks and inline commands (every `<...>` placeholder in a command, and every `--body`, `--title`, `--search`, `--body-file` and `body=` use), plus the sentences that describe a trigger phrase without a command.

Changed: the places of the "Places" table in ../source.md, and the pull request body check command in SKILL.md (now checks the file is not blank).

## Left as it is, with the reason (the pull request text is built from this section)

- Ids and numbers from GitHub or git, and the fixed phrases `auggie review` and `augment review`: not chosen by the author of a pull request.
- The checkout folder, the fixed body template name, and an output folder the operator chooses with `--output-dir`: typed by the operator about their own machine.
- A review thread's path compared against the diff: the document describes it in words and runs no command for it.
- A repository's declared check commands (read from the base branch), names inside Python calls, and text printed to a person.
- The rule that the Write tool creates each file is an instruction: no check can see how the file was made.
- Running tests, hooks and lock commands still runs the pull request's own code (the existing trust limit). The listed-tests form also puts the current folder on Python's search path, as running that code already does.
- A single value holding more than one line is passed as one quoted value; the commands do not refuse it.
