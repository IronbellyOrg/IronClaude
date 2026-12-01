8dc1f80b545e15cea98c2d3fc4c709f0a853e1e8 df1f027474fb7e8833063eee0eb6b58807192980
T15.AC1 met tests/skills/test_issue_protocol.py:878-927 (unedited)
T15.AC2 met tests/skills/test_issue_estimate_claim_wiring.py:140-182
T15.AC3 met tests/skills/test_issue_estimate_claim_wiring.py:501-591
T15.AC4 met make verify-sync
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/refs/claim.md:68 anchor=src/superclaude/agents/issue-estimator.md:25 chk=amiss:n,false:y,harm:n,constraint:n family=claim-4b-spawn-prompt fix=remove the wrong count (say these items) first=start origin=new: claim.md says the prompt carries these five items and then lists six (job, repository, issue number, run id, input.md path, definitions path).
