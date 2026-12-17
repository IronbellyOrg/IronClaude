# Fix log for review-r3-1 (one fix cycle)

Finding R3-1 (blocking, Decision): the feature file template dropped each story's link to its story file and the back links, which shortens repository-side content (brief 3d).

Applied exactly the reviewer's minimal fix, three edits in design-spec.md, section 9 "Owner, feature and story files" and "What a story file repeats":
1. `feature.md` now includes "links back to the owner file of each person in it and to the handoff README".
2. Each story row now has "its story file link with the story's title, GitHub link, size, start rule, assignee".
3. The M33 paragraph's list of repeated story-row parts now reads "story file link, GitHub link, size, start rule, assignee".

Not applied (not blocking, recorded as follow-up candidates and notes in review-r3-1.md): M-1 task id uniqueness, M-2 "epic" ban on issue titles in HND-17, M-3 merged tiny task placement, M-4 ClickUp status rule, notes N-1 to N-10.

Name check after the fix: Result: PASS. Snapshot before the fix: review-r3/design-spec-before-fix.md.
