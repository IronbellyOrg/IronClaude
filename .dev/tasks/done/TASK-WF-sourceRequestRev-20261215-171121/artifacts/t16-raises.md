# Task 16: raise sites of five error codes

For each code the wave and exit cells of `SKILL.md` and `data/error-codes.json` are given with the code line that raises it on this branch.

| Code | Wave cell | Exit cell | Raise-site lines |
|---|---|---|---|
| `E-ITER-REPO-RENAMED` | 0 | 4 | `lib/intake.py:105` (the live full name differs from the configured name) and `lib/intake.py:112` (on resume the node id differs from the recorded one), both inside `read_repositories`, which only `intake` calls (`lib/intake.py:467`, driven from `iterplan.py:599`); the exit 4 is the last argument of the error. No code of `lib/live.py` or of the wave 10 verbs reads a repository's node id, so waves 10 and 11 raise nothing. |
| `E-ITER-PROJECT-FIELD` | 0 | 2 | `lib/intake.py:154` (the configured Project does not resolve, exit 2 as the last argument) and `lib/intake.py:190` (the Iteration field is missing or is not an iteration field). A missing Status, Pipeline or Approved name is recorded in `facts.json` by `resolve_release` and stops nothing. |
| `E-ITER-GH-AUTH` | 0 | 4 | `lib/intake.py:56` (`gh auth status` failed after three tries; the `gh` wrapper allows only that one `auth` call, `lib/gh.py:118`). No scope is inspected anywhere in `lib/gh.py` or `lib/intake.py`. |
| `E-ITER-USAGE` | any | 2 | `iterplan.py:405` (a `UsageError`: a missing or bad argument, `Result("error", 2, ...)`), `iterplan.py:370` and `iterplan.py:379` (an unknown flag or verb), and `iterplan.py:310`, the fallback code for any error that carries none: a `TablesError` (`lib/tables.py:20-23`) or a `KeysError` (`lib/keys.py:16-21`) has `exit_code = 1`, so that case prints this code with exit 1 (ledger code question 25). `lib/closeout.py:31` lists the code among those that print no block. |
| `E-ITER-CYCLE` | 3 | 1 | `lib/themes.py:303` (`check buckets` prints `E-ITER-CYCLE: the dependencies form a cycle: ...` as a problem line, so the verb exits 1). The only other cycle messages are `lib/workmap.py` problem lines at wave 7 (`<person>: a cycle among <keys>`), which carry no code. |
