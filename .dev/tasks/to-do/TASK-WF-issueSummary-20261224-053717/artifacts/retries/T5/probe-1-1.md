40b9012416b00c4fe76450187d137972e4e5a515
family: enforcement-claim
form: a document row that names one test as the only check of arguments that test does not read
command: grep -n -F -e "static test" docs/developer-guide/sweep-engine.md
before: rows 103, 104 and 107 name the static test; only row 107 covers arguments built in engine/orca.py for the ledger
coupled sites: none
after: row 107 now says which test covers which arguments; rows 103 and 104 are unchanged; make lint and make verify-sync rerun below
