b497197735c723616128f5854fab256b590f66b6 tree=b185cf6e095a81d0f07af4277f8e3cf207661850
T7.AC1 met docs/getting-started/installation.md:655
T7.AC2 met ./artifacts/t7-checks.log:4-5
T7.AC3 unmet docs/getting-started/installation.md:461 findings=F1.1
T7.AC4 met ./artifacts/t7-checks.log:21-22
F1.1 sev=blocking trigger=B2 ac=T7.AC3 at=docs/getting-started/installation.md:461 anchor=.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t1-plugin-review.md:36 chk=y,y,n,n family=hook-optout-condition fix=change "or `CI` is set" to "or `CI` is set to a true value" covers="claims nothing about the plugin's hooks that `./artifacts/t1-plugin-review.md` does not say" first=A1 origin=new: The guide says the update check does nothing when any of the three variables "is set", but the saved review says only when "set to a true value". A reader who sets one to 0 or false would think the request to GitHub is off when, going by the review, it is not.
