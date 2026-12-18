b8d650633ef128aeba3c4dd4b0e74e8ef76e284b
A1 r1-1 F1.2 minor src/superclaude/cli/asks/decision_store.py:290 ac=scope n,n,n,n directory fsync on first creation is keyed on existed (lexists), so a retry after a failed first attempt never fsyncs the folder (fix: fsync the folder when the file was empty or new)
A1 r1-1 F1.3 note src/superclaude/cli/asks/decision_store.py:283 ac=scope n,n,n,n the result of _commit is ignored when the conflict flag is written; the flag is skipped when it would pass a cap; the refusal is still returned
