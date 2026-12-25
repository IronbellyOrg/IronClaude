a68827ca05ef70f2d929a4850fdfcaf9979fab45
family=silent-skip-transcript-line
defect form: a read of the saved conversation drops a line it cannot use and goes on
search: grep -n -E -e continue -e 'isinstance\(record, dict\)' src/superclaude/cli/asks/decide_worker.py
coupled sites: the except clauses of prove() and the module docstring sentence "any error or missing piece means unproven", both in src/superclaude/cli/asks/decide_worker.py
before: 72:                continue ; 73:            if isinstance(record, dict):
after:
(no hit)
