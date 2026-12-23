74e5d03ce3c01bef01ca2f4321e0162f8c896766
A1 r1-1 N1.1 note src/superclaude/cli/observe/sweepfile.py:129 ac=scope n,n,n,n _main_checkout starts at the nearest .git entry while project_scope starts at the given root, and it returns None inside a main checkout (the ancestor search already found any .dev/sweeps there); safe, and the same on the fixture shape.
A1 r1-1 N1.2 note src/superclaude/cli/observe/sweepfile.py:153 ac=scope n,n,n,n A .git entry that cannot be read ends the search with None instead of continuing upward; this matches project_scope's unreadable case.
