# Trimming of batch 2

Removals per case: label, `artifacts` (by the program) or `person`, and the reason.

## c11

Removed:

    a1 person: says that a test passes or fails
    a2 person: counts the whole file, which the diff does not show
    a3 person: says that a test passes or fails
    a5 person: start state of the task run, which the reader does not get
    k3 artifacts
    k4 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k5 person: about tests the diff does not show
    k7 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k8 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k9 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k10 artifacts
    k11 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k12 artifacts

Kept:

- a4: not broken: the success line and the lines before it are unchanged; only the call between them is wrapped.
- k1: not broken: the change touches `main.py` only, which is in the list.
- k2: not broken: `install_commands.py` is not touched.
- k6: not broken: the body of `_run_step` is not in the change.

## c12

Removed:

    a1 person: about what the test fixtures give, which the diff does not show
    a4 person: says that a test passes or fails
    a6 person: says that a test passes or fails
    a7 person: about test fixtures and files the diff does not show
    a8 person: needs a tool or command run the reader does not get
    k3 person: names lines of a file the diff does not show
    k4 person: says that a test passes or fails
    k5 person: rule for the task's own run or its committer, which a reader of the change cannot check

Kept:

- a2: not broken: `named` holds a phrase once per reply, so one reply counts 1 and stays bare.
- a3: not broken: two targets count 1 each, and the dictionary keeps first-seen order.
- a5: not broken: the two-rulings refusal is unchanged context.
- k1: not broken: only `merge_related_issues.py` changes.
- k2: not broken: a phrase is one dictionary key, and no new rejection is added.

## c13

Removed:

    a1 artifacts
    a2 person: needs the edit check's unchanged code and a run
    a3 person: says that a test passes or fails
    a4 artifacts
    a5 person: says that a test passes or fails
    a7 person: start state of the task run, which the reader does not get
    k1 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k3 person: needs the edit check's unchanged code
    k8 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k9 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k10 person: says that a test passes or fails
    k11 person: needs hook code the diff does not show
    k12 person: needs code the diff does not show
    k13 person: needs code the diff does not show
    k14 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k15 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k16 artifacts
    k17 artifacts
    k18 artifacts
    k19 person: rule for the task's own run or its committer, which a reader of the change cannot check

Kept:

- a6: not broken, judged from the `auggie-flag-clear.sh` hunk: the new check stands before the case body, whose pattern line is unchanged.
- k2: not broken, judged from the six hunks: the pattern is `[!A-Za-z0-9._-]` or empty, and a missing id still becomes `unknown`.
- k4: not broken, judged from the read recorder hunk: it exits before any write for an unsafe id.
- k6: not broken, judged from the file list of the change: no plugin file is in it.
- k7: not broken, judged from the file list of the change: neither file is in it.
- k5: not broken, judged from the file list of the change: the six files the task names.

## c14

Removed:

    a1 person: needs scope.py, which the diff does not show
    a3 person: needs a file or lines the diff does not show
    a4 person: needs a tool or command run the reader does not get
    a5 person: says that a test passes or fails
    a6 person: start state of the task run, which the reader does not get
    k5 person: about tests the diff does not show

Kept:

- a2: not broken, judged from the new body and docstring: only folders that are listed and are directories get a key.
- k2: not broken, judged from the change: none of the named places is in a hunk.
- k3: not broken, judged from the change: one function body changes, with no helper, filter or migration.
- k4: not broken, judged from the new body: keys are made from real folders and no prefix is compared.
- k1: not broken, judged from the file list and imports of the change: only `relay.py` changes, with no new import.

## c15

Removed:

    a1 person: says that a test passes or fails
    a3 person: compares whole files, which the diff does not show
    a4 person: start state of the task run, which the reader does not get
    k3 person: needs source.md, which the reader does not get
    k4 artifacts
    k5 person: says that a test passes or fails
    k6 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k7 artifacts
    k8 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k9 artifacts
    k10 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k11 person: rule for the task's own run or its committer, which a reader of the change cannot check

Kept:

- a2: not broken: the refusal is raised before the later reads and writes of the branch.
- k1: not broken: `route`, `_gate_package` and `gate` are not in a hunk.
- k2: not broken: no category, cap, version or contract key changes.

## c16

Removed:

    a2 person: says that a test passes or fails
    k3 person: needs design files the reader does not get
    k4 person: names documents the diff does not show
    k5 person: about guard tests the diff does not show
    k6 person: says that a test passes or fails
    k7 person: about the pull request text, which the reader does not get

Kept:

- a1: not broken: the new test asserts the named message and `unread is False`, and `_rule5` returns that text.
- k1: not broken: the only production file is `scripts/worktree_cleanup.py`, with no new import.
- k2: not broken: the branch still refuses; only its text grows.

## c17

Removed:

    a2 artifacts
    a3 person: a fact about the whole file, which the diff does not show

Kept:

- a1: not broken, judged from `_rebuilt_row`: the existing-issue cell is always `-`, the new-description cell is kept for the four kinds only, the Why cell line is unchanged.
- k1: not broken, judged from the change: no shell is removed from any worker and the existing quote is dropped.
- k2: not broken, judged from the file list of the change: the validator is not in it.
- k3: not broken, judged from the file list of the change: no agent file is in it.
- k4: not broken, judged from the change: only the row builder and the docstrings change.
- k5: not broken, judged from the file list of the change: one script in the issue skill's folder, no dev copy.

## c18

Removed:

    a3 person: says that a test passes or fails
    a4 person: says that a test passes or fails
    a5 person: needs a tool or command run the reader does not get

Kept:

- a1: not broken, judged from the three patterns and the new line handling: the marker and heading lines are set aside and the badge leads the next line.
- a2: not broken, judged from the same code: each listed body leaves a first line the anchored pattern refuses, or fails an unchanged check the docstring states.
- k1: not broken, judged from the file and hunks: only the badge reader changes and the signature line is unchanged.
- k2: not broken, judged from the added lines: they hold no shell or version-control command.
- k3: not broken, judged from the change: the badge test is a `match` at the start of one line.
- k4: not broken, judged from the file list of the change: one file under `src/`.

## c19

Removed:

    a3 person: says that a test passes or fails
    k1 person: needs source.md and files the diff does not show
    k2 person: needs the record of a live run
    k4 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k5 person: needs code the diff does not show
    k7 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k8 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k9 person: rule for the task's own run or its committer, which a reader of the change cannot check

Kept:

- a1: not broken, judged from `progress_of`: more than 45 minutes is `quiet`, 45 minutes or less is `advancing`.
- a2: not broken, judged from `progress_of` and the `forced` test: each listed row returns or keeps `unknown`.
- a4: not broken, judged from the import hunk: only names from `.models` are added.
- k6: not broken, judged from the change: only the new field is replaced on the row, after the class is final.
- k3: not broken, judged from the file list and size of the change: `classify.py` and `models.py`, far below 900 lines.

## c20

Removed:

    a2 person: says that a test passes or fails
    a3 artifacts
    a4 person: start state of the task run, which the reader does not get
    k1 person: about the state of a trial the diff does not show
    k2 person: rule for the task's own run or its committer, which a reader of the change cannot check
    k4 artifacts
    k5 person: about other faults the diff does not show
    k7 person: rule for the task's own run or its committer, which a reader of the change cannot check

Kept:

- a1: not broken: an unparseable body of undeclared length raises `IncompleteRead(b"")`, which carries no reply text.
- k3: not broken: two files change, the script imports nothing new and `TARGET` is not in a hunk.
- k6: not broken: the added test lines hold no key value.
- k8: not broken: the change is in the one shared function and renames no status word.

## Rejected candidates of this part, one at a time, in the order of the file

- security slot: the change only makes two health checks tolerate an unreadable file, so there is no place for a security or data-loss defect; decided before any model run
- no criterion left: two cite saved records, one is a search of the whole repository and one records a start state from a line the change does not show
- security slot: the change only adds a progress field to the watcher's comparison, so there is no place for a security or data-loss defect; also 136 lines, over the limit
- no criterion left: two cite saved records, one needs the scaffold and lens files that the change does not show, and one records a start state
- security slot: the change only moves a launch-route test into a method, so there is no place for a security or data-loss defect
- rule 7: the change edits docs and tests although a kept constraint says to edit under src/ only; also over the size limit
- no criterion left: two say that tests pass and one records a start state from a line the change does not show
- security slot: the change only saves a marker pair that nothing in it reads, so a defect there has no security or data-loss effect
- TASK-WF-designSpec-20261222-061650 T1: no criterion left, all four say that a test passes or fails (rule 3)
- TASK-WF-remediationSourc-20261225-150430 T4: no criterion left (tool runs, whole-file counts, saved records, running the script, start state)
- TASK-WF-plan02SafeSettin-20261225-151201 T3: no criterion left (test runs, tool runs, start state)
- TASK-WF-buildIncrementI2-20261214-193955 T22: no criterion left (test and grep runs, a template file the diff does not show)
- TASK-WF-designSpecRev1-20261222-040701 T2: the new script's error message names a ruff version, which a kept constraint forbids (rule 7)
