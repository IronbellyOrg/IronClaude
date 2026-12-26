7ab9ab6c4c813646c99ff8e655b9e9ff977ab1b3
## family unnamed-tests (from review r1-1, finding F1.1)

- defect form: a row of the table of changed tests in `./artifacts/pr-notes.md` gives a helper or a fixture and a count of tests instead of the name of each changed test.
- search command: `grep -n -E -e "\([0-9]+ (tests|cases)\)" -e "tests use it" -- .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md`
- before-output (each line cut after its second column):

```
23:| `tests/swarm/test_swarm_run_inputs.py` | fixture `fake_dispatch` (4 tests use it) and `test_three_modes_resolve_to_equivalent_jobspec` |
26:| `tests/swarm/test_parse_error_salvage.py` | helper `_run_job_with_one_parse_error` (2 tests) |
28:| `tests/swarm/test_bare_review_parity.py` | helper `_run_cli` (5 tests) |
30:| `tests/swarm/test_battle_resume_20261120.py` | `test_two_partial_resumes_truthful_paths`, `test_saved_retention_toggle_between_partial_resumes` (12 cases) |
```

- coupled sites: line 30 already names both of its tests (the count there is the number of parameter cases), so it needs no change. Line 27 names the third user of the helper of line 26. The other rows name their tests.

## family false-statement (from review r1-1, finding F1.2)

- defect form: a sentence in `./artifacts/pr-notes.md` says what the unlisted search hits are about, and that is not true of all of them.
- search command: `grep -n -F -e "The other hits" -- .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md`
- before-output:

```
64: ... The other hits speak of other commands or of milestone exits.
```

- coupled sites: none; the sentence appears once. `docs/swarm/user-guide.md` lines 173 and 414 and `docs/swarm/operator-runbook.md` line 72 were read again: they are about `swarm run` (a failed preflight, the refusal of a background run without its helper program, a refused run with code 2) and stay right.

## family false-number (from review r1-1, finding F1.3)

- defect form: `./artifacts/raw-records.md` names a longest file and its line count, and the name and the number are wrong.
- search command: `grep -n -F -e "the longest" -e "The longest" -- .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/raw-records.md .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md`
- before-output:

```
raw-records.md:12:No file in the plan package or in the two archived packages has more than 1000 lines (the longest is `artifacts/old-plan.md` with 203 lines). The longest captured test log has 190 lines; the folder `.dev/evidence/` is ignored by git.
```

- coupled sites: the second sentence of the same line (the longest captured test log); it is counted again in the after lines.

- after: family unnamed-tests: pr-notes.md:30 is the only hit left (it names both of its tests; "(12 cases)" counts parameter cases). Lines 23, 26 and 28 now name each test.
- after: family false-statement: pr-notes.md:64 now ends "The other hits need no change."
- after: family false-number: raw-records.md:12:No file in the plan package or in the two archived packages has more than 1000 lines. The longest captured test log has 190 lines; the folder `.dev/evidence/` is ignored by git.
- after: the longest captured test log was counted again: `t1-fail-20261226T043718Z-a2977b43.log` has 190 lines.

