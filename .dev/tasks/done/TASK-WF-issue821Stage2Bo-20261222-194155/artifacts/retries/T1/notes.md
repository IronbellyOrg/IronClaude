8676d33dfe2ae245de4edabf5cc3a3523d15c706
A1 r1-1 F1.1 note tests/issue_watch/test_record.py:2468 ac=scope n,n,n,n two tests were renamed because their names carry the version number; only the version changed.
A1 r1-1 F1.2 note tests/issue_watch/test_record.py:3353 ac=T1.AC2 n,n,n,n the bad-key cases sit in their own parametrized test, not in the malformed-row one; coverage is complete.
A1 r1-1 F1.3 note tests/issue_watch/test_record.py:158 ac=T1.AC1 n,n,n,n byte-identical is shown for save, load, save again (the seed file is compact JSON, saving writes indented JSON).
A1 r1-1 F1.4 note src/superclaude/cli/issue_watch/record.py:285 ac=scope n,n,n,n the validate docstring did not mention the completed rules; fixed after the review.
