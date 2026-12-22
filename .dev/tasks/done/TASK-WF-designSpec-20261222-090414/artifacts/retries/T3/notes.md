b92eda782474c42893a7a86bb32010d7f1deb90c
A1 r1-1 F1.1 note tests/issue_watch/test_audit.py:260 ac=scope n,n,n,n The test name test_reasons_pin_79_names__ac14_fr020_nfr006 still says 79 while its asserts say 80; the name is a label, nothing reads it, and the task asked only for the numbers (text present in the start snapshot, so inherited).
