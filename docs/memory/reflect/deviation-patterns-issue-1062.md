# Reflect deviation patterns: issue-1062

## pre-designSpec-20261211174528 (UC-1, plan for the watcher-made operation id, 2026-12-11)
- Recurring pattern: a generated plan drops a build step that needs a later approval (here the post-build live smoke) and keeps only a written procedure. The approval is a reason to wait for the step, not to delete it; the plan should keep a pending, approval-gated step that holds the build open.
- Recurring pattern: acceptance checks written from memory name a sentence or a git state that the work cannot produce: a sentence the record never held, and a `git diff --stat` that must show only the last task's files when earlier tasks leave their edits uncommitted. Check each acceptance bullet against the working copy's commit rule and against a search of the target file.
- Recurring pattern: fixture searches by literal pattern miss values built in code (f-strings, concatenation); search the part that matters (the time digits), and check the canned replies a changed rule will no longer match.
- Process note: the panel engine refused (ExclusionExhausted: no tier5a model after exclusion) and the run fell back to the rotation; the advocate debate still converged at 0.94, and the invariant probe added the repair conditions that decided the Blocking repairs.
- Process note: the audit log was opened only at the end of the run; open it at Wave 0.8.
- Full review: .dev/reflect/pre-designSpec-20261211174528/REPORT.md
