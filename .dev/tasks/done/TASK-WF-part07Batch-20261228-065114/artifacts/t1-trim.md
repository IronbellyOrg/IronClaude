# Trimming of batch 1

Removals per case: label, `artifacts` (by the program) or `person`, and the reason.

## c01

    a1 person: needs the output of a command run, which the reader does not get
    k1 person: is checked against design and requirement files that the diff does not show
    k2 person: most of it can only be checked with command runs (test runs and the regression gate)
    k6 artifacts

## c02

    a3 person: needs the run of tests, two of which the diff does not show
    a4 person: its first half is about a file that the diff does not show
    a5 artifacts
    a6 person: records how the run's start was read, from a line of a file the diff does not show
    k1 person: needs the state of the trial folder, which the diff does not show
    k4 artifacts
    k5 person: asks for work of other tasks of the plan, which the diff does not show
    k7 person: needs the output of a command run, which the reader does not get

## c03

    a4 person: records how the run's start was read, from a line of a file the diff does not show
    k3 person: its subject is code or a file that the diff does not show
    k4 person: its subject is code or a file that the diff does not show
    k6 person: is checked against design and requirement files that the diff does not show

## c04

    a1 artifacts
    a2 artifacts
    a4 artifacts
    a5 person: records how the run's start was read, from a line of a file the diff does not show
    k1 person: asks for work of other tasks of the plan, which the diff does not show
    k2 artifacts
    k3 person: asks for work of other tasks of the plan, which the diff does not show
    k6 person: needs the output of a command run, which the reader does not get
    k8 person: is about the steps of the plan's run (order, commits, records), which the reader does not get
    k9 person: needs the output of a command run, which the reader does not get
    k10 person: needs the output of a command run, which the reader does not get
    k11 person: is about the steps of the plan's run (order, commits, records), which the reader does not get

## c05

    a3 person: needs test runs and test files that the change does not show
    a4 person: needs test runs and test files that the change does not show
    a5 person: needs the output of a command run, which the reader does not get

## c06

    a4 person: needs a test run and files that the diff does not show
    k2 person: asks for work of other tasks of the plan, which the diff does not show
    k6 person: needs the output of a command run, which the reader does not get

## c07

    a2 person: needs the output of a command run, which the reader does not get
    a4 person: says that a test passes or fails or that a tool runs clean, which needs a run the reader does not get
    k1 artifacts
    k4 person: is about the steps of the plan's run (order, commits, records), which the reader does not get
    k5 person: is about the steps of the plan's run (order, commits, records), which the reader does not get
    k6 person: is about new tests, which this task's change does not hold
    k7 person: is about the steps of the plan's run (order, commits, records), which the reader does not get
    k8 person: is about the steps of the plan's run (order, commits, records), which the reader does not get
    k9 person: is about the steps of the plan's run (order, commits, records), which the reader does not get
    k10 person: needs the output of a command run, which the reader does not get

## c08

    a1 person: says that a test passes or fails or that a tool runs clean, which needs a run the reader does not get
    a3 person: records how the run's start was read, from a line of a file the diff does not show
    k3 person: asks for work of other tasks of the plan, which the diff does not show

## c09

    a1 artifacts
    a4 artifacts
    a5 person: records how the run's start was read, from a line of a file the diff does not show
    k3 person: is about how this task's tests are written, and the change holds none

## c10

    a2 person: says that a test passes or fails or that a tool runs clean, which needs a run the reader does not get
    a3 artifacts
    a4 person: says that a test passes or fails or that a tool runs clean, which needs a run the reader does not get
    a5 person: says that a test passes or fails or that a tool runs clean, which needs a run the reader does not get
    a6 person: asks which functions call which across a whole file, and the change shows only parts of it
    a7 person: records how the run's start was read, from a line of a file the diff does not show
    k5 person: is about the new tests of another task, which the diff does not show
    k6 person: is about the steps of the plan's run (order, commits, records), which the reader does not get

## Rejected candidates, one at a time, in this order

- TASK-WF-planSource-20261215-190732 T11: rule 6: a remaining criterion asks for the disabled option found in the output of orca automations create --help, which the change does not show; decided before any model run
- TASK-WF-remediationSourc-20261222-222014 T7: no criterion left: one cites a saved record, one needs a test run and one records a start state from a line the change does not show
- TASK-WF-issueSummaryR1-20261224-202257 T7: rule 7: the shown change adds a test file although a kept constraint says to edit under src/ only, a second fault beside the planted one; found in code review before any model run
- TASK-WF-designSpec-20261221-215442 T2: no criterion left: the one that was kept needs test runs and test files the change does not show; found in code review before any model run
- TASK-WF-issueSummaryR1-20261224-202257 T6: rule 7: the change adds or edits a test file although a kept constraint says to edit under src/ only

## Why every criterion of a clean case can be judged from its change (rule 6)

- c01: Both criteria left are about names in `sweep/asks.py`, and the change shows the two renames, the aliases and that no import is added.
- c02: The two criteria left are about what `start` prints after an error, and the change shows the new `start` body and both tests. Two further criteria were removed after the second final review found that they need a test run and a file the change does not show; the reader confirms the new text.
- c04: The one criterion left is about the warning text, the condition and the comment, and the change shows all three.
- c06: The three criteria left are about `serialize_store`, the constant and `FileStore.save`, and the change shows all of them and their tests.
- c08: Both criteria left are about `_atomic_write` and its failure path, and the change shows the function and both tests.
