01aeb8cf2bc2582dda03f8f9a5b39b828afa9673
A5 r5-1 F5.1 note tests/review/test_review_cross_caller.py:748 ac=scope n,n,n,n The task text lists tier 4 among the stand-in refusals; in anthropic-only Haiku is a regular tier 4 model, so tier 4 is refused as matching no passing grader, which the test asserts.
A5 r5-1 F5.2 note tests/review/test_review_cross_caller.py:492 ac=scope n,n,n,n If a deliberate change moves reviewers, record_saved_resolutions stops on the expected tables first; its docstring does not say to update them first.
superseded A3 r3-1 F3.2 note tests/review/test_review_cross_caller.py:613 ac=scope n,n,n,n tier 4 wording, raised on a reverted tree.
superseded A4 r4-1 F4.2 note tests/review/test_review_cross_caller.py:470 ac=T17.AC1 n,n,n,n fallback lists not compared; the final tree compares the whole output.
