8fe147b3886942a8d4f8ec4d262299929c0cc45a cb9c6f0f01ea57a47aba129166526cb09c0d47d0
T7.AC1 met .dev/issues/1731/research/winning-form.md:19-49, .dev/issues/1731/research/winning-form.md:80-93
T7.AC2 met .dev/issues/1731/research/winning-form.md:74-158
T7.AC3 unmet .dev/issues/1731/research/winning-form.md:106-128 (F1.1)
T7.AC4 met .dev/issues/1731/research/winning-form.md:60-70
T7.AC5 met .dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-checks.log:1-12, .dev/issues/1731/research/data/.gitignore:1
F1.1 sev=blocking trigger=B2 ac=T7.AC3 at=.dev/issues/1731/research/winning-form.md:118 anchor=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log:18 chk=n,y,n,n family=projection-order fix=in the projection section and the step 3 row, say the projection was recorded only after the second send, so it did not decide what was sampled, and could not have changed the choice (highest projected sample 1,619,910); remove "so all five were sampled" covers="states the one-case projection" first=A1 origin=new: the file says no projection passed the limit, so all five were sampled, while the run log says the projection was written after the second send.
F1.2 sev=minor trigger=none ac=scope at=.dev/issues/1731/research/winning-form.md:58 anchor=none chk=n,n,n,n family=trial-test-count fix=say that four tests read state existing_issues and need changing first=A1 origin=new: the instructions name only the test that pins the request shape; three other tests of the trial script would also fail.
F1.1 resolved
