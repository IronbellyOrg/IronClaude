7bf370f76e98290f405139900ff2a7a2ceeaf465
A1 r1-1 F1.1 note tests/release_prep/test_script_rules.py:1 ac=T5.AC1 n,n,n,n the suite has more cases than the estimate of about 25 (parametrised); all pass.
A1 r1-1 F1.2 minor tests/release_prep/test_check.py:50-79 ac=T5.AC2 n,n,n,n removing one sub-rule inside a leg (for example the __init__.py version, the duplicate heading, the bracketed-placeholder pattern, the docs/releases/ exclusion, the first-parent base) is not always caught; add one bad input per sub-rule if wanted.
A2 r2-2 note tests/release_prep/test_check.py:196-223 ac=T5.AC1 n,n,n,n the inline line-4 copy reuses the script's own regexes, so it is not independent.
A2 r2-2 note tests/release_prep/test_script_rules.py:172-181 ac=T5.AC3 n,n,n,n a verb split across two string literals evades the text scan.
