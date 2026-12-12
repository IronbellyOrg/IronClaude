4f697dd1cf86eb0330652832b24216798f7d22b8
F1.1 Medium (follow-up candidate, closed in place): the <command-message> test could not tell whether the prefix is excluded, because the record sat in the byte-0 chunk; now 20 records come first and the test asserts has_human_reply([command]) is False.
F1.2 note (form): the statement that a plain prompt counts and <command-message> does not is in docstrings, not # comments. No edit.
