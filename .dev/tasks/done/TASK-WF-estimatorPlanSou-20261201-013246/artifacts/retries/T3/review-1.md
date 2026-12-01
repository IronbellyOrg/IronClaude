dc6f2c381e266b4b01ec6cbc0fb05c7f48f01f3c 5112e66adea780a609f08a0a69cbe042598b86ec
T3.AC1 met tests/estimate/test_table.py (235 passed)
T3.AC2 met tests/estimate/test_table.py (byte-for-byte test)
T3.AC3 met artifacts/t3-split.log
T3.AC4 met .dev/estimation/evidence/proposal.md:41
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/test_classify_paths.py:83 anchor="the cases and helpers that use neither `rebuild` nor `per_claim`, including `first_snapshot` and the `SAMPLE` registry, move now to `tests/estimate/test_classify_paths.py`; the cases that use `rebuild` or `per_claim` stay" chk=amiss:n,false:n,harm:n,constraint:y family=split-scope fix=move the two cases that call neither rebuild nor per_claim into tests/estimate/test_classify_paths.py first=start origin=new: test_the_local_per_claim_file_is_ignored_by_git (line 83) and test_the_live_committed_per_claim_file_names_no_non_public_claim (line 92) call neither rebuild nor per_claim but stayed.
