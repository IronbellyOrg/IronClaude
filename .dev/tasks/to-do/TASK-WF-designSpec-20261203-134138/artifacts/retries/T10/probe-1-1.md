19e88f37f8e346cb74e0c0181b9902b12a4b78f6
family=iso-z-py310
defect: datetime.fromisoformat called on text that can end in Z
command: grep -n -F -e fromisoformat -- src/superclaude/cli/observe/sweepfile.py
before-output: 200:        when = datetime.fromisoformat(value);
coupled sites: the test END_ISO in tests/observe/test_sweepfile.py
after: 201:        when = datetime.fromisoformat(text);
