T27 notes (review-1 PASS, no blocking finding)
- Medium M1 (follow-up candidate, not edited): the job row of HOW-WE-WORK.md for /sc:release-testing says it "never runs a human test or waives a test without the owner's own words". SKILL.md says a safety row (C1, U1 to U3, A1 to A6) is never waived at all. Suggested wording: "never runs a human test, never waives a safety test, and waives no other test without the owner's own words". The plugin copy must follow with cp and cmp.
- Note N1: the job row attaches "asks first" to the go or no-go too; only the assignee question comes before filing.
- Note N2: "changes files" is loose: the working files are in a private temporary directory; what changes is GitHub and a temporary checkout.
- Note N3: sc:release-prep and sc:release are written without a slash on purpose (no command file exists in this checkout, a test resolves every slash name to a file). Change to the slash form when those commands land.
- Note N4: two CLAUDE.md guard tests were red at review time because of the Task 28 CLAUDE.md edit, since taken out (patch saved in artifacts/t28-claudemd-promote.patch).
- No routing-table row was added (only the job row and an Other commands row): the tests allow it, but /sc:recommend then reaches the command only through the Other commands list.
