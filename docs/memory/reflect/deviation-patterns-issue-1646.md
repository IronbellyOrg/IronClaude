# Reflect deviation patterns: issue-1646

## pre-issueSummary-20261225041953 (UC-1, first plan for the repeated Decide build, 2026-12-25)
- Recurring pattern: a plan that reuses an existing folder judges it by one file (the request) and ignores the other files a later step reads (the result, the run clock). Check every file of the folder that a later step opens, and test "is something there" without following links.
- Recurring pattern: a plan changes what a command returns and leaves its caller unchanged, without reading what the caller does next. Here the caller starts a helper after every build that did not refuse, so "return the old folder" meant "run a second helper in it". Read the caller's next step before deciding what to return.
- Recurring pattern: a plan reuses a shared lock helper and inherits its plain open; the helper opens a file beside the given path, not under it. Name the exact file the helper opens and guard that file against links.
- Process note: the panel ran with two reviewers (sonnet and haiku pins); both reported gateway tier names, so identity is requested, not observed.
- Process note: the debate converged 7 of 7 but the invariant probe found two more high-rated points, one of which became a fourth blocking finding.
- Full review: .dev/reflect/pre-issueSummary-20261225041953/REPORT.md

## pre-regenSource-20261225051931 (UC-1, second plan for the repeated Decide build, 2026-12-25)
- Recurring pattern: a test that pins the clock names a case ("the same second") that its own clock steps never reach. Write the clock value of every build next to the case it is meant to prove.
- Recurring pattern: an acceptance line claims keys of the output that no assertion of the test checks. Every key an acceptance line names needs an assertion.
- Recurring pattern: one text is given twice (the refusal detail in the code task and in the test task) with a small difference in marks. Give an exact string once and point the other place at it.
- Recurring pattern: a link check that uses "exists and is a link" misses a dangling link, a plain file and a folder in the place of a file; each then fails later with a different exit code.
- Process note: the invariant probe of the debate found one Medium finding no reviewer had (the two detail strings).
- Full review: .dev/reflect/pre-regenSource-20261225051931/REPORT.md
