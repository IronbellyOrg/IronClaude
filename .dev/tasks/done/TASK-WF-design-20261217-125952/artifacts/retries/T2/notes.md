fcb85372c88717cda16389afc1fbb5350bf912a3
A1 r1-1 F1.2 minor tests/skills/test_post_release_anchor.py:77 ac=T2.AC1 n,n,n,n No test isolates the offline-fallback reason (fetch ok but default branch from the local pointer); the code at resolve.py is correct.
A1 r1-1 F1.3 minor tests/skills/test_post_release_anchor.py:141 ac=T2.AC4 n,n,n,n The write-guard test checks tags, status and HEAD but not a full ref snapshot.
A1 r1-1 F1.4 note src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:330 ac=scope n,n,n,n The anchor line carries ref= (bad ref) and fetch_error= keys that the spec output line does not list; they only add information.
A1 r1-1 F1.5 minor src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:295 ac=scope n,n,n,n A TOML table header with a trailing # comment is not recognised, so such a version is read as unknown instead of wrong.
A2 r2-2 F3.1 note src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:376 ac=scope n,n,n,n fetch_error= is an extra key on the anchor line (same as F1.4).
