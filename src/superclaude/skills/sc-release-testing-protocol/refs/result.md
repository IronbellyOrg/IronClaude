# The result block: what each key holds

Loaded in wave 4 of `SKILL.md`. The fixed shape is `templates/result.md`: copy it, fill every slot, and print the one block last, also after a stop. Every key stays, none is added, and `next` is the last. A value is the word or number of the script line named below, copied and not reworded; a key whose line did not come holds the word in the last column, never a guess. The table lists the keys in the order of the template.

| Key | Where the value comes from | Allowed values | When nothing is known |
|---|---|---|---|
| `status` | `complete` after a `POSTED record` line followed by a `RECORD ok` or `RECORD refuse` line; `partial` while the run waits on a person (`ESCALATE`, an open `human` row, the owner's answer to an escalation) and after a `REFUSE` line whose row in the error table of `SKILL.md` says `No` (`checks_pending`, `bad_form`, `safety_floor`, `stale_head`, `secret_found`) until the new answer or the corrected post is made; `stopped` after a `REFUSE` line whose row says `Yes`, or a STOP code | `complete`, `partial`, `stopped` | never empty: a run that ended before any script line is `stopped` |
| `candidate` | `X=<X>` of the last `PARENT <P> X=<X> state=<state>` line of `file-tests.sh open`, or of a `candidate_open P=<P> X=<X>` refusal | the full sha | `none` |
| `parent` | `<P>` of the same `PARENT` line, or of the `candidate_open P=<P> X=<X>` refusal | the issue number | `none` |
| `promotion_pr` | `pr=` of the `PROMOTED commit=<c> source=<X> pr=<n>` line of `promote.sh run`, or of a `WAITING needs_approval pr=<n>` line | the pull request number | `none` |
| `passes` | `passes=` of the `BUILD` line of `record.sh build` | a number | `none` before `build` ran |
| `rows` | the `ROW <id> <status> ...` lines of the same `BUILD` report, counted by status word | `<n> PASS, <n> FAIL, <n> WAIVED, <n> MISSING` | `none` before `build` ran |
| `verdict` | the `VERDICT` line of the same report | `PASS`, `FAIL` | `none` before `build` ran |
| `owner_decision` | the decision word of the `POSTED record #<P> <decision> <sha>` line of `record.sh post`, or `decision=` of an `already_final record` line | `GO`, `NO-GO`, `pending` | `pending` until the record is posted |
| `record_check` | the whole `RECORD ok` or `RECORD refuse` line of `record.sh check` | that line, `not_run` | `not_run` |
| `human_open` | the ids of the rows whose Runner line is `human` and whose `ROW <id> MISSING` line is in the report, and each `[PERSON]` step reported as not run (for example `G17 Step 8`); such a step changes neither `status` nor the verdict | ids and steps separated by commas | `none` |
| `escalations` | the text after `ESCALATE` in the same report, copied | that sentence | `none` when no `ESCALATE` line came |
| `stop` | the `<token>` of a `REFUSE` line that stopped the run (its row says `Yes`; a `No` row is not a stop), or `unset` or `orphan` when a `ROWS` line shows that count above 0 | that code, token or word | `none` |
| `next` | after a `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` line, the words `the release stage is next for X.Y.Z` (with the `version=` value; no command to type) | those words, `none` | `none`, also after any `RECORD refuse` |
