8dc1f80b545e15cea98c2d3fc4c709f0a853e1e8
family claim-4b-spawn-prompt
defect form: a count word in the step text (five items) that does not match the list that follows.
command: grep -nE 'five items|six items|these items|nothing else' src/superclaude/skills/sc-issue-protocol/refs/claim.md
before-output:
68:c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these five items and nothing else: 
coupled sites: tests/skills/test_issue_estimate_claim_wiring.py (the spawn-prompt pin), src/superclaude/skills/sc-issue-protocol/SKILL.md item 5 (no count there).
after:
68:c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these items and nothing else: the j
