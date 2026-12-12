90ae5bc4795071d51447265d15a043c9bdf9514c

## family ops-not-performed-incomplete

- defect form: the `Operations not performed` section of an evidence file does not name every forbidden operation of merged requirements 3.0 (G1, G2): contact with SuperClaude upstream, a `claude` or `ccsession-orca` run, `SendMessage`, `orca orchestration send` or `ask`, `orca terminal send`.
- search command: `grep -n -F -e 'upstream' -e 'terminal send' -e 'sourced' -- docs/designs/peer-coordinator-discovery-check.md`
- before-output: one hit, at line 32 (the section text: "neither run nor sourced"); no hit for `upstream` and none for `terminal send`.
- coupled sites: lines 27 (Method) and 28 (Action ledger) of the same file name the commands run, so they must stay consistent with the extended section; the same section of the four later check files (Tasks 3 to 6) must carry the same full list.
- after: line 32 now also holds `upstream` and `terminal send` (the section names SendMessage, the orchestration send and ask forms, terminal send, claude, ccsession-orca, SuperClaude upstream and git fetch); line 28 now names the date, sleep and rm commands.

## family raw-listing-temp-files

- defect form: the record says the raw listing output was "not saved in the repository" but does not say that all-project rows were written to temporary files outside the repository, where, for how long, or how they were deleted, against the Constraint "Rows and names of other projects are never copied into a file".
- search command: `grep -n -F -e 'temporary file' -e 'deleted' -e 'not saved' -- docs/designs/peer-coordinator-discovery-check.md`
- before-output: line 27 (Method step 5, "temporary files outside the repository"), line 28 (Action ledger, no delete or wait command named), line 32 (Operations not performed, "was not saved in the repository").
- coupled sites: lines 27, 28, 32 and the Limits section; the saved artifact `./artifacts/t2-samples-reduced.txt` header already says the raw output was deleted.
- after: hits at lines 27 (Method names the six temporary files, the `rm -f` and the deviation), 28 (the date, sleep and rm commands), 32 (the section points to Method and Limits) and 111 (the Limits bullet on the deviation).
