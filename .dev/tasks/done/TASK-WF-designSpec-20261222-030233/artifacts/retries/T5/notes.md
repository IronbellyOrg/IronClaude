15ad7f51998548219b2977507a102dc5dcb57f8b
A1 r1-1 F1.1 note tests/unit/test_ccsession_tag.py:2215 ac=T5.AC1 n,n,n,n None of the six tests installs a fake ps, so the wrapper's holder check reads the real process list; the unique repository name keeps it from matching another process and the AC does not require a fake ps.
