The plan does not pass: it has three blocking problems. I read the plan, the source request, the specification (lines 105-439) and the code; I ran nothing and edited nothing.

Your specific questions:
- **Does recording what `robustness._summary` asks for give the right set of findings?** Yes. It asks for every answer before testing for a "yes", so answering "no" hides none, and the robustness checks reuse those same summaries. It cannot tell you *which kind* of question was asked (F1.3).
- **Can one label cover every finding with the same claim?** Yes. `catch.answers` files the answer under case, question and the claim-and-place hash.
- **Do sheet entries leak the method or the outcome?** Not by their listed fields. The one risk is which proposed fix gets shown (F1.4).
- **Will the refusals break a legitimate study?** Failed rows, outside-fault rows, rows with no findings and unknown token counts are consistent with the scorer. The secret-pattern refusal can break one (F1.1).

In the lines below, "plan" means `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10C4Labels-20261228-000429/TASK-WF-part10C4Labels-20261228-000429.md`.

F1.1 blocking at=plan:32: (Decision, affects the labels command and the verdict) If one claim, place or fix matches a secret pattern, no label records are written. The texts are fixed model output, so the study can then never get a verdict. The pattern also matches ordinary quoted code such as `token = generate_session_token(...)` (`ftd/casecheck.py:149-161`), and security cases invite such quotes. The specification (`SPEC.md:425`) only makes the check a condition for committing the entry texts. Fix: always write `labels.jsonl`, which holds no text; keep a matching entry's text in `private/`, list it by id and sha256, and change the acceptance line at plan:60 to match.

F1.2 blocking at=plan:32: (Missing, affects the labels command) The specification says "Labels are written once, committed before the scorer prints any count, and never edited" (`SPEC.md:247`). The plan lets a second run silently replace `labels.jsonl` with different answers. Fix: refuse when `labels.jsonl` or `label-entries.jsonl` already exists, and test that the files stay unchanged.

F1.3 blocking at=plan:32: (Decision, affects the content of the label records) The specification's label record holds one of three question kinds, including "dismissed security finding" (`SPEC.md:245`, `ftd/formats.py:298`). The plan writes only `catch` or `clean-block`, so dismissed security findings are recorded as catch questions. The recording table cannot separate them, because both map to the same key (`ftd/catch.py:10,44`). Fix: at label time, write `dismissed-security` when no finding behind the key passes the catch test and at least one is a dismissed security finding. Keep the kind off the sheet, since it would reveal the outcome, and add a test.

F1.4 medium at=plan:29: The claim-and-place hash leaves out the proposed fix (`ftd/rows.py:61`), so findings sharing an entry can have different fixes. The plan does not say which one is shown; taking the first row would always favour today's review. Fix: choose by a rule unrelated to the method (for example the smallest hash of the fix text) or show all distinct fixes, and derive the entry id only from case, question and claim hash.

F1.5 medium at=plan:28: Calling `_summary` directly skips what `summaries` does first (`ftd/robustness.py:63-74`): keeping only scored rows, refusing doubled or unknown-case rows, refusing rows from another study or freeze, and checking stored values. The plan only refuses missing rows, and does not say where the label record's study name and freeze hash come from. Fix: apply the same filter and refusals, and take both values from the freeze file.

F1.6 medium at=plan:32: The committed entries file holds only id, claim, place and fix. The label records carry no entry id, so the repository cannot show which answer belongs to which entry. Fix: add an `entry` field to each label record; the record format keeps extra fields (`ftd/formats.py:105-108`).

F1.7 medium at=plan:55: The plan does not say whether the labels command rebuilds the entries from the rows or trusts the saved sheet. A stale or edited sheet could attach answers to the wrong findings. Fix: rebuild from the rows and refuse if the saved sheet differs.

F1.8 medium at=plan:43: The only coverage test compares the sheet's keys with keys recorded by the same function, so it proves little. Fix: require a made-up study with a catch seen only under B-today (the two-step replies scored the old way), a dismissed security finding and a blocking finding on a clean case from a failed two-step run, each asserted to be on the sheet.

F1.9 medium at=plan:33: The plan does not say `--study` is checked before it becomes a folder name, so a value like `../..` would write `.gitignore` outside the results folder. Fix: use `freeze.study_name`, as `ftd/run.py:303` does, in all three subcommands.

Not checked: the existing tests and the two purity tests were not run, and I did not confirm that a made-up study can already reach `PASS` through the scorer.

blocking=3 medium=6 note=0

FAIL
