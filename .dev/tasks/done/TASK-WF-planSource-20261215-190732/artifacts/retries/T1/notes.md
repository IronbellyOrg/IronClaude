fb7f3566d9750daa63023f552fe6ea912ebb3ac9
A1 r1-1 F1.1 minor tests/cli/test_coordinator_standing_store.py:47 ac=scope n,n,n,n concurrency test runs try_create_marker (which sets the process-wide umask) in 8 threads; pytest process umask could be left changed if restores interleave; production unaffected
A1 r1-1 F1.2 minor src/superclaude/cli/coord_standing/store.py:115 ac=scope n,n,n,n write_record checks session_id but not started_by, while read_record rejects an empty started_by as corrupt
