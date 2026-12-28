7ca26e2f3854966913146fcc46f9440817110011
defect form: edit inside a byte-pinned block
command: grep -n -F "Moved from CLAUDE.md" docs/developer-guide/technical-architecture.md tests/core/test_project_claude_md_absolute_rules.py
before: the example edit sat inside the fence
coupled: tests/core/test_project_claude_md_absolute_rules.py pins
after: fence restored, rule stated between heading and fence; 79 tests pass
