f31cd538f6bfac9d88d1f8f80c91bd972819eeff
A2 r2-1 F3.1 note scripts/release_prep.py:467-481 ac=T3.AC1 n,n,n,n version_format ignores X's own tag, so X equal to the newest tag passes it and fails tag_absent (intended fix of F1.1).
A2 r2-1 F3.2 note scripts/release_prep.py:130-135 ac=T3.AC2 n,n,n,n under --pr the role file is still read from the working tree through git config; no leg reads it.
A2 r2-1 F3.3 note scripts/release_prep.py:606-610 ac=scope n,n,n,n a PR closed without a merge is refused with token gh_failed.
