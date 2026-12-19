1fe2eaefb25720aa1ee957832170cc9ccf20bf44
A1 r1-1 F1.1 note src/superclaude/cli/sweep/asks.py:532 ac=scope n,n,n,n an announcement counts as naming the file only when an Evidence token equals the Write path after dropping a leading ./; a relative path or a path with a line suffix does not match the absolute file path (the design says naming the path)
A1 r1-1 F1.2 note tests/sweep/test_asks.py:1467 ac=scope n,n,n,n the unbalanced-fence test asserts only that the ask is relayed with the legacy marker flag, not a richer quality list
A1 r1-1 F1.3 note src/superclaude/cli/sweep/asks.py:599 ac=scope n,n,n,n the soft check not_last (W1) can never be set by the sweep, because each ask is checked as a single block; the task does not require it
