8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
family doc-route-record
defect form: the document states a fixed `pipeline` `standard` and `config` `v0` for the line `route` records, while the code takes both from `result.json` (its `depth`, default `standard`, and its `config`, default `v0`).
command: grep -n -E '`pipeline` `standard`|`config` `v0`' docs/reference/decision-ledger.md tests/asks/test_decision_decide_docs.py
before: docs/reference/decision-ledger.md:148 (the `route` row of the subcommand table) is the only hit; the test file has none.
coupled sites: docs/reference/decision-ledger.md:53 (the `decided` row) already says the pipeline is the `depth` of the result and defaults to `standard`, so it agrees with the code and needs no change.
after: docs/reference/decision-ledger.md:0 tests/asks/test_decision_decide_docs.py:0  (no hit of the defect form is left)
