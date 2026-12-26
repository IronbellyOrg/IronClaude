Implementer claims for attempts 1 and 2 of Task 4 (claims, not facts).
1. Built `check_reply` in answer.py: every reply value is turned into text first, one answer row per finding, proof by answer word.
2. One shared helper `_in_pool_file` tests `quote_path` for `refuted` and `put off`; `fixed` goes to `check_fixed` of Task 3.
3. A finding answered twice copies no reply field; an unknown answer word keeps the copied fields and gets `unanswered`.
4. I believed all eight criteria met after attempt 1; the first review confirmed them and found that a `quote_path` naming a link to another repository made git fail (F1.1).
5. Fix pass (attempt 2): `_file` now reads with `git cat-file blob` and returns None when git fails; a wrong reason word of `refuted` is labelled `failed:no reason word`.
6. The fix pass added one parametrized test for the link case. Its comment says two of the three test quotes stand in the linked commit; only one does (F2.1). The product code is not affected.
7. Where I believed each criterion met: T4.AC1 to T4.AC7 in test_answer.py under "Task 4"; T4.AC8 in t4-red.md, t4-green-2.md, t4-lint-2.md.
