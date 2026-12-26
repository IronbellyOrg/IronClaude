dad3572f0d7d0df68a7fba42a07197ee19940e98
# Family probes for review r1-1 of T3

## family changelog-known-limit
defect form: the sentence that states the known limit says more is shown than the code shows (a version is shown only when it is `latest` or starts with a digit; a program only when it is made of letters, digits, `_`, `.` and `-`).
command: grep -n -F -e "typed in place of" -- CHANGELOG.md src/superclaude/cli/install_mcp.py
before: CHANGELOG.md:19 (the first part 12 bullet) and src/superclaude/cli/install_mcp.py:739 (the docstring of `_older_registration_text`).
after: CHANGELOG.md:19 src/superclaude/cli/install_mcp.py:739 (both hold the corrected sentence)
coupled sites: src/superclaude/cli/install_mcp.py:738-740, the docstring sentence the changelog sentence was copied from; it is edited with the same wording.
