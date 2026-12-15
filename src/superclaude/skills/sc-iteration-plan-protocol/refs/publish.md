# Wave 12: Publish brief and messages

Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.

What happens instead:

- The verb `publish-prep` prints a not-built line and exits 2. It writes nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`, the verb appends it (a stopped run gets no line).
- The wave ends when `record.md` holds the one line `wave 12 not built in this version`. `intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`.
- The fourth wait (the publication hand-off) does not occur, and `published` in the result block is null while the run has no `publish/` sub-folder, that is, no folder inside `publish/` (nothing in this version creates one).
- When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names (the config loader gives it a default when the field is absent; `none` or a lower-case skill name is accepted), at the monitor level of `publish_monitor` (0 to 3, default 3). What gates that call is not stated in this version: the approval line may carry `no-publish` (after any `without` part and before any `accept-findings` part), which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
- Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 12 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation).

Do not open, push or publish anything from this skill in this version.
