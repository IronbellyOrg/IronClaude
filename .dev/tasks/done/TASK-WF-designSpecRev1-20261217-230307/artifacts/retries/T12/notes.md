8df4b1cf18f09dc9ecafd80e0a80adaac3f74614
A1 r1-1 F1.1 note src/superclaude/cli/asks/module.py:202 ac=T12.AC1 n,n,n,n record_scan has no time budget of its own; several locked files could each wait the lock timeout before the relay starts, and a first tick that writes 2,000 new asked events took about 10.8 s (fsync per append); the spec bounds only the forward read and the mirror copy by time
A1 r1-1 F1.2 note tests/asks/test_module_relay.py:485 ac=T12.AC3 n,n,n,n the 2,000-entry timing covers the module's ledger steps over entries already in the ledger and leaves out the Coordinator lookup and the fixture build
A1 r1-1 F1.3 note src/superclaude/cli/asks/module.py:93 ac=scope n,n,n,n a cursor_behind reason token was added for a stopped forward read; the plan names no token for it
