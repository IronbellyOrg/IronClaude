e78875d0c98263179b93376619589441a166c27f
family=independent-reader-coverage
defect form: a T9 ledger row whose verifier cell records a parent check instead of the independent reader.
command: grep -nE '^\| R09\.[0-9]+ .*parent (check|re-check)' guide-evidence.md
before-output: R09.83, R09.84
coupled sites: the verifier cells of those rows
after:
