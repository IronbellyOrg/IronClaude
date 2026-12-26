fee0b4f3f155ab2823ac8fcf32e3583dae5374aa
# Family probes for review r1-1 of T1

## family test-values-in-records
defect form: a saved record repeats the two made-up 40-character test values, which the task allows only in the test file (and there they are built from two parts, so the full text is in no file).
command: grep -n -F -e made-up-typed-value-aaaa -e made-up-plain-value-bbbb -- src/superclaude/cli/install_mcp.py tests/cli/test_mcp_honest_results.py .dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-failing.md .dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-passing.md CHANGELOG.md
before: 40 hit lines, all in .dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-failing.md (the hit lines are not copied here, because they hold the values); 0 hits in the other four files.
after: 0 hit lines in all five files (t1-failing.md was saved again without the assertion text).
coupled sites: the two ignored raw copies under .dev/evidence/TASK-WF-part12Source-20261226-180703/ (the t1-failing log and the prompt-1-1 log, which holds the diff of t1-failing.md) and the full prompt copy /tmp/sc-part12-prompt-T1-1-1.md.

## family package-name-set
defect form: the set of known package names leaves out the program word and words that start with "-", which the plan's rule does not do.
command: grep -n -F -e expected[1:] -e "for word in expected" -- src/superclaude/cli/install_mcp.py
before: src/superclaude/cli/install_mcp.py:766:        for word in expected[1:]
after: src/superclaude/cli/install_mcp.py:764:    packages = {_package_and_version(word)[0] for word in expected}
coupled sites: none (one use, inside `_older_registration_text`).
