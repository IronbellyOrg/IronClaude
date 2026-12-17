b53803fe798dd974e52e9170226d28e32c7cd3a3 tree=b073dabb7442bccb093482aa45f9eeb29dec3990
T3.AC1 met @tests/skills/test_issue_prepare.py:1198
T3.AC2 met @tests/skills/test_issue_prepare.py:1257
T3.AC3 unmet (F1.1)
F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_worker_contract.py:4162 anchor="each runs `uv run pytest -q` and `make verify-sync` on its own tip" chk=n,n,n,y family=worker-contract-classified-line fix=update the pinned entry of the table to the new SKILL.md line text, rerun tests/skills/test_worker_contract.py covers="each runs `uv run pytest -q` and `make verify-sync` on its own tip" first=A1 origin=new: the SKILL.md write-rules line rewritten by this task is pinned by the classification table of tests/skills/test_worker_contract.py; test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries fail (orchestrator confirmed by running the file: 1 failed, 739 passed with -x)
