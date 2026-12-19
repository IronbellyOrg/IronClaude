df5f36938acc177359803d46a6fd33ddeb537f10 6449d08cf3da48872d076b84f4f14ac5a8f04944
T23.AC1 met (t23-test.log:78; GET-only asserts).
T23.AC2 met (test_preview_iteration4.py:142-262, 314-335).
T23.AC3 met (test_rollover_worked_example.py:156-349).
T23.AC4 met (t23-optin.log: 16 passed, test names only).
T23.AC5 unmet through F1.1 (test_real_planning_run.py:29-131 otherwise asserts the full pass).
F1.1 sev=blocking trigger=B4 ac=T23.AC5 at=tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json:256 anchor="no real id, name, login or url is copied into the repository" chk=y,y,n,y family=real-names-in-fixtures fix=rename the story-group names, repository names and feature names in the fixtures to made-up words consistently (planning shape copy, scrubbed preview json and md, golden, receipts and handoff fixtures, tests) and correct deviations.md covers="no real id, name, login or url is copied into the repository" first=A1 origin=new: the product and feature names Jev preflight, IronOrca, claude-pve, Ironeye, Ironbrain, IronFlow repo and the Iteration 4 feature names are the real Iteration 4 preview's own wording and are in the scrubbed fixtures; the id scan checks digits only; deviations.md:182 says every name was replaced. (parent Read-back: the quoted words are byte-present in the plan Constraints; the same strings are also in tracked docs and in I-1's recorded shape file at the start, but the cap is lifted by covers= so the finding stands as blocking.)
F1.1 resolved
