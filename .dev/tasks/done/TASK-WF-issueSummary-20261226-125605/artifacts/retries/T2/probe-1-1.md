2d56be85fdb40055d74f7cd74f6b2215fb87b3b6
family: comment-ahead-of-contract
defect form: a comment or docstring added by Task 2 says that WORKER-CONTRACT step H6 already uses the shared phrase, before Task 3 puts it there.
command: grep -n -F -e "H6" -- src/superclaude/cli/issue_pipeline/cli.py tests/issue_pipeline/test_approval_record.py
note: the launch guard refuses a shell command that names the test file, so the command was run on the first file with Bash and on the second with the Grep tool (same literal pattern).
before:
src/superclaude/cli/issue_pipeline/cli.py:45:# approval refusals and WORKER-CONTRACT step H6 all use these words.
(no hit in tests/issue_pipeline/test_approval_record.py)
coupled sites: none. No other line in the two touched files states or depends on what H6 says.
after:
(no hit in src/superclaude/cli/issue_pipeline/cli.py; the test file is unchanged by the fix and had no hit)
