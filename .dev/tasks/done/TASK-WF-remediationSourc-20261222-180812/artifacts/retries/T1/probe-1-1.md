79f9f9fe09ded6fa92812d3de011c466f6c3153f
# Family probe for review r1-1

## family sources-folder-claim
- defect form: a sentence in SOURCES.md says what the fixtures folder holds and omits a tracked file.
- command: grep -n -F -e "the folder holds only" -e "ask-format-coverage" -- tests/sweep/fixtures/SOURCES.md
- before-output: line 42 holds "the folder holds only those, the synthetic transcripts below and this file"; no line names ask-format-coverage.
- coupled sites: SOURCES.md line 3 ("the only ones are the three transcripts") states which files are hand-made; it does not claim to list the folder, so it is not coupled.

## family sources-command-text
- defect form: the new Files-table cell differs from the command text the task gives.
- command: grep -n -F -e "orchestration worker-list --run <run> --json" -- tests/sweep/fixtures/SOURCES.md
- before-output: line 20 holds the `orca-ide` form.
- coupled sites: none (other rows document their own commands).

after (sources-folder-claim): the Notes sentence now reads "the folder also holds `ask-format-coverage.jsonl`, the synthetic transcripts below and this file"; the phrase "the folder holds only" no longer occurs.
after (sources-command-text): the Files row now carries the task-text command form, without the `-ide` suffix.
