e0d6124cc31eb464b1be3bc7b1f7cae6a876337c tree=5ab406efa562f82db12f4bd4ffa2da5a7c2a388b
T16.AC1 met tests/review/test_review_handoff_prepare.py:177-270; src/superclaude/cli/review/handoff_cmd.py:255-289
T16.AC2 met tests/review/test_review_handoff_prepare.py:285-316; src/superclaude/cli/review/handoff_cmd.py:302,420
T16.AC3 met tests/review/test_review_handoff_prepare.py:447-466; src/superclaude/cli/review/handoff_cmd.py:385-405
T16.AC4 met tests/review/test_review_handoff_cmd.py:574; tests/review/test_review_handoff_prepare.py:518
T16.AC5 met tests/review/test_review_handoff_cmd.py:102; tests/review/test_review_handoff_accept.py:133; tests/review/test_review_handoff_assemble.py:121
T16.AC6 met src/superclaude/cli/review/__init__.py:19; tests/review/test_review_handoff_cmd.py:584
F16.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff_cmd.py:107 anchor=src/superclaude/cli/review/handoff/engine.py:477 chk=n,y,n,n family=policy-schema-ids fix=add the engine return, panel resolution, panel manifest, precheck and tiers schema ids to SCHEMA_IDS, or narrow the comment covers="It computes `policy_sha256` (Task 7) over the roles file, the template, the briefs, the schema ids and the assembly rules" first=A1 origin=new: the comment on SCHEMA_IDS said "every schema a run writes" but a run also writes handoff-round-return/1, review-panel-resolution/1 and review-panel-manifest/1, so a version change there would not change the policy hash
