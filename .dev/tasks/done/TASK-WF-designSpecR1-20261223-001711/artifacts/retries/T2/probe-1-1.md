22b99aaebc3100cfa06e1525e4ea336116114349
family: ledger-last-record
defect form: a record kind that section 4.2 names as a last-record kind (Ruling) does not set last_record, so the blocked and retrying counts ignore it.
command: grep -n -E -e 'last_record' -- src/superclaude/contracts/progress.py
before:
src/superclaude/contracts/progress.py:98:        "last_record",
src/superclaude/contracts/progress.py:108:        self.last_record: str | None = (
src/superclaude/contracts/progress.py:174:            task.last_record = "start"
src/superclaude/contracts/progress.py:185:            task.last_record = "verdict-" + m.group(2)
src/superclaude/contracts/progress.py:203:            task.last_record = "retry"
src/superclaude/contracts/progress.py:211:            task.last_record = "halt"
src/superclaude/contracts/progress.py:236:        elif t.last_record in ("verdict-blocked", "halt"):
src/superclaude/contracts/progress.py:238:        elif t.last_record == "retry":
coupled sites: the Ruling branch (around line 194-200) assigns no last_record; the counts at 236 and 238 read it; tests/test_progress.py has no case that ends on a Ruling.
after:
98:        "last_record",
108:        self.last_record: str | None = (
174:            task.last_record = "start"
185:            task.last_record = "verdict-" + m.group(2)
198:            task.last_record = (
206:            task.last_record = "retry"
214:            task.last_record = "halt"
239:        elif t.last_record in ("verdict-blocked", "halt"):
241:        elif t.last_record == "retry":
