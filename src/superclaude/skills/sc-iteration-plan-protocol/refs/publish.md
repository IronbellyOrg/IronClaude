# Wave 12: Publish brief and messages

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verb `publish-prep` prints a not-built line and exits 2. It writes nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`, the verb appends it.
- The wave ends when `record.md` holds the one line `wave 12 not built in this version`.
- The fourth wait (the publication hand-off) does not occur, and `published` in the result block is null while the run has no `publish/` sub-folder (nothing in this version creates one).
- When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names (the config loader gives it a default when the field is absent; `none` or a lower-case skill name is accepted), at the monitor level of `publish_monitor` (0 to 3, default 3), and only after the person answers that the session should publish. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 12 is not built`.

Do not open, push or publish anything from this skill in this version.
