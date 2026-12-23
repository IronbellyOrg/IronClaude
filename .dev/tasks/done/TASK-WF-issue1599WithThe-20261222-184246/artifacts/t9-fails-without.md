# T9: the gate tests fail when the lone-ampersand detection is disabled

Command: uv run pytest tests/hooks/test_block_detached_background.py -q (run twice). For the first run the statement that sets the detection flag was removed from the scanner in src/superclaude/hooks/scripts/block-detached-background.sh (the line 'lone = 1; cmdpos = 1; pc = "&"; continue' lost its 'lone = 1;'); for the second run the script is as written.

With the detection disabled (the failed tests are the blocked cases):
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[trailing]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[setsid-nohup]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[subshell]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[between-commands]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[later-line]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[group]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[after-and-chain]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[wait-is-an-argument]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[after-fd-redirect]
    FAILED tests/hooks/test_block_detached_background.py::test_blocked[no-space-before]
    FAILED tests/hooks/test_block_detached_background.py::test_the_gate_reads_only_its_standard_input
    =================== 11 failed, 47 passed, 1 warning in 1.23s ===================

With the script as written:
    ======================== 58 passed, 1 warning in 1.40s =========================
