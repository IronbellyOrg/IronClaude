review: 2 of 4

**PASS with notes.** All three earlier blocking problems are fixed and I found no new blocking one. Seven medium problems remain: the six from the last review and one new one. I read both plans, the earlier review, the relevant parts of the specification and the code. I ran nothing and edited nothing.

The plan reviewed is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10C4Labels-20261228-000737/TASK-WF-part10C4Labels-20261228-000737.md`.

**Earlier blocking problems**
- **F1.1, a secret-like pattern stopped all label records: resolved.** The label records are now always written. A matching entry's text stays in the untracked private folder (the root `.gitignore` excludes `private/`), and the committed file lists only its id and hash. The acceptance line was changed to match.
- **F1.2, a second run replaced the labels: resolved.** A second run is refused, and an acceptance line checks that both files stay unchanged.
- **F1.3, dismissed security findings were recorded as ordinary catch questions: resolved.** The plan now writes the third question kind, keeps it off the sheet and checks it in an acceptance line.

**Medium problems (they do not block)**
- **F1.4:** findings that share one sheet entry can have different proposed fixes, and the plan does not say which one is shown. Pick it by a rule that does not depend on which review method produced it, and build the entry id without the fix.
- **F1.5:** calling the scorer's per-case function directly skips the checks the scorer makes first: scored rows only, no doubled rows, same study and freeze, consistent stored values. The plan also does not say where the label's study name and freeze hash come from. Apply the same checks and read both values from the freeze file.
- **F1.6:** label records carry no entry id, so the committed files cannot show which answer belongs to which entry. Add it to each record.
- **F1.7:** the plan does not say whether the labels command rebuilds the entries from the saved rows or trusts the saved sheet. Rebuild them and refuse if the sheet differs.
- **F1.8:** the coverage check compares the sheet with what the same function asked for, so it proves little. Require named cases: a catch seen only under the old two-step scoring, a dismissed security finding and a blocked clean case.
- **F1.9:** the study name is not checked before it is used as a folder name. Use the existing `freeze.study_name` check in all three commands.
- **F2.1 (new):** a label may name any finding with the same claim. A dismissed-security record could then point at a finding that was never dismissed. Name a finding that fits the question kind. The score does not change, only what the record says.

Not checked: I did not run any tests, or confirm that a made-up study can reach `PASS`.

blocking=0 medium=7 note=0

## Findings block

```findings-v1
{"prior": "F1.1", "status": "resolved"}
{"prior": "F1.2", "status": "resolved"}
{"prior": "F1.3", "status": "resolved"}
{"id": "F1.4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "An entry holds an opaque id, the question, the claim, place and proposed fix, the task text and diff", "refs": ["FR-34"], "claim": "Findings sharing one entry can carry different proposed fixes and the plan does not say which is shown, so the reader may see a method-biased one; choose by a method-neutral rule and derive the entry id without the fix."}
{"id": "F1.5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the scorer's own `robustness._summary` is run for each scored case with an answer table", "refs": ["FR-34"], "claim": "Calling the per-case function directly skips the scorer's row filtering and consistency refusals and leaves the label's study and root hash unsourced, so the sheet could be built from rows the scorer rejects; apply the same checks and read both values from the freeze file."}
{"id": "F1.6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`results/<study>/label-entries.jsonl` (entry id, claim, place, fix; deliverable 12)", "refs": ["FR-34"], "claim": "Label records carry no entry id, so the committed files cannot show which answer belongs to which entry; add an entry field to each label record."}
{"id": "F1.7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Every entry is answered exactly once; a missing, extra, repeated or unknown value is refused", "refs": ["FR-34"], "claim": "The plan does not say whether entries are rebuilt from the rows or read from the saved sheet, so a stale or edited sheet could attach answers to the wrong findings; rebuild from the rows and refuse a differing sheet."}
{"id": "F1.8", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the keys of the sheet equal the keys the scorer asks for", "refs": ["FR-34", "FR-36"], "claim": "The coverage check compares the function with itself and can pass while a kind of finding is missing; require a made-up study with a B-today-only catch, a dismissed security finding and a blocked clean case, each asserted on the sheet."}
{"id": "F1.9", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`F/label_study.py` with the `sheet --study <name>` subcommand", "refs": ["NFR-04"], "claim": "The study name is not validated before it becomes a folder name, so a value such as ../.. would write outside the study folders; use freeze.study_name in all three subcommands."}
{"id": "F2.1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "one record per entry, naming one finding that carries that claim", "refs": ["FR-34"], "claim": "Any finding with the claim may be named, so a dismissed-security label could point at a finding that was never dismissed; name a finding that fits the record's question kind."}
```
