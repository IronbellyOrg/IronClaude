8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40 tree=none
T11.AC1 met tests/asks/test_decision_decide_docs.py:25-67
T11.AC2 met docs/reference/decision-ledger.md:53
T11.AC3 met tests/asks/test_decision_store.py (all readers of the document pass)
F1.1 sev=blocking trigger=B2 ac=scope at=docs/reference/decision-ledger.md:148 anchor=src/superclaude/cli/asks/decide_commands.py:307-313 chk=n,y,n,n family=doc-route-record fix=Reword the route row to say the line records the result's depth (default standard) and its config (default v0), with attempt the run folder name first=start origin=unknown: the document says pipeline standard and config v0 are always recorded, but the code takes both from result.json when present. The reviewer called it minor; the anchor reads back, so the derivation makes it blocking.
