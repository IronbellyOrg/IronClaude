# Wave 8: Handoffs, owner files and regression check

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it. `prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2.
- The wave ends when `record.md` holds the one line `wave 8 not built in this version`. The driver writes it when it takes in the run.
- Plan files stay in the run folder (`PLAN.md` and `overview/`). An empty or missing `handoff/` folder adds nothing to the plan hash; when this wave is built, the fenced bodies of its files join the hash, so the plan code then changes.
- Until it is built, the approval brief names each story's launch route; for a manual story it says to claim it by hand.
- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`.

Do not write owner files, feature files or story files by hand, and do not call the generators of a later version.
