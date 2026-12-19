bb06f8f80f76bf59e5326fb24520c27dbb0b3293
family lacked-first-line-only: defect form: a function whose text says it reads only the first line of a file reads the whole file. search: grep -n "read_text" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py. coupled sites: read() reads the whole file on purpose (it needs every row); no other new function of this task reads a file.

after: grep -n "read_text" tables.py: lacked no longer calls read_text; read() (line 66) and the pre-existing _atomic writers are the only users.
