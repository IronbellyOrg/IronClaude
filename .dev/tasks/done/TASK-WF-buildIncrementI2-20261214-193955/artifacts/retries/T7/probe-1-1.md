6cdde4c7ee590e7909ed7267b658d7e5fc48f7a5
family: write-signature
defect form: the delivered method signature differs from the one the task text names.
command: grep -n "def write\|def build_write\|def validate_write" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
before: def write(self, call, *, url=None, item_id=None ... body=None, tmp_dir=None) -> Result
coupled sites: the tests in tests/skills/iteration_plan/test_gh.py that call g.write(...) with keyword arguments; the Task 11 to 14 callers (not yet written).
family: scan-allowlist
defect form: the AST scan lets a function hold write text that the task does not list.
command: grep -n "WRITE_FUNCTIONS" tests/skills/iteration_plan/test_gh.py
before: WRITE_FUNCTIONS = {"write", "validate_write"}
coupled sites: the assertion `WRITE_FUNCTIONS <= names` in the same test.
after (write-signature): grep -n "def write\|def build_write\|def validate_write" gh.py -> write(self, call_name, args, input_text=None, tmp_dir=None) and build_write(...); every test call goes through do() which uses build_write then write (grep -n "g.write(\|\.write(\"" test_gh.py shows only do() and the new signature test).
after (scan-allowlist): grep -n "WRITE_FUNCTIONS" test_gh.py -> WRITE_FUNCTIONS = {"write"}; validate_write and build_write hold no write text and the scan passes.
