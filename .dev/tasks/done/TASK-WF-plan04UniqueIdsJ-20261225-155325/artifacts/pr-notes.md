# Pull request notes for sub-issue 1831

- C-0427: the suite loader now refuses a suite file in which two evaluations have the same id, as written (before any capability check) or after the rows of `parameterize` are expanded (a written `E2.1` beside an `E2` with rows). The error is the existing `SchemaError` at `$.evals` and names every repeated id.
- C-0520: the XML test report counts a timed-out evaluation under `errors`, not `failures`, so each total of `<testsuite>` equals the number of its entries.
- A private suite file that repeats an id now stops loading with exit code 2.
- A suite addressed by name (not by path) that repeats an id is reported as not found, also exit code 2, without the message that names the ids; the name lookup in `src/superclaude/cli/eval/commands.py` is unchanged.
- Every other finding: out of scope for this run, stays recorded in issue 1703.

Refs IronbellyOrg/IronClaude#1831
Refs IronbellyOrg/IronClaude#1763
