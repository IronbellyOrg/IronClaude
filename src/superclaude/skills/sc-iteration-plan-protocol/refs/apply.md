# Wave 11: Apply to the board

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verbs `apply` (without `links`) and `ready-check` print a not-built line and exit 2. They write nothing, and no GitHub call is made.
- The wave ends when `record.md` holds the one line `wave 11 not built in this version`.
- An approval line is still recorded by `ruling approve` and bound to the plan hash, but it has no effect: nothing is written to GitHub, and the approver is told so in the brief.
- Planned writes stay in `apply-plan.tsv` (rows for writes, re-reads and left-alone pieces), where `plan-writes` put them. No row is a record of a write.
- Wave 13 reports `outcome: partial` with the escalation `wave 11 is not built`.

`apply links` belongs to wave 4 and is built; it writes plan files in the run folder only.

Do not write any board field, label, assignee or blocked-by link from this skill in this version.
