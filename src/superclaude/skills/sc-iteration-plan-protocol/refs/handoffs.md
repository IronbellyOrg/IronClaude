# Wave 8: Handoffs, owner files and regression check

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing.
- The wave ends when `record.md` holds the one line `wave 8 not built in this version`. The driver writes it when it takes in the run.
- Plan files stay in the run folder (`PLAN.md` and `overview/`). The plan hash covers an empty `handoff/` folder, so no approval line changes when this wave is built.
- Until it is built, the approval brief names each story's launch route; for a manual story it says to claim it by hand.
- Wave 13 reports `outcome: partial` with the escalation `wave 8 is not built`.

Do not write owner files, feature files or story files by hand, and do not call the generators of a later version.
