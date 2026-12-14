# Wave 12: Publish brief and messages

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verb `publish-prep` prints a not-built line and exits 2. It writes nothing.
- The wave ends when `record.md` holds the one line `wave 12 not built in this version`.
- The fourth wait (the publication hand-off) does not occur, and `published` in the result block stays null.
- When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names, at the monitor level of `publish_monitor`, and only after the person answers that the session should publish. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
- Wave 13 reports `outcome: partial` with the escalation `wave 12 is not built`.

Do not open, push or publish anything from this skill in this version.
