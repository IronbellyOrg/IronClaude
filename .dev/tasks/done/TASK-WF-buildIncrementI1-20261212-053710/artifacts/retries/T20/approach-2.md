Implementer claims (A1 and A2, no repair):
- live.py makes one fresh read (the pull read plus ongoing and carryover), keeps the plan projection live/plan-facts.tsv (rewritten only on change) and a full read per call.
- The A1 fix pass moved the Approved read to the issue payload shape, shared the hard-edge reader with select (selection.collect_hard), required watcher_ready, added the approver rule and put board membership into the projection.
- The shared reader was extracted without the card rulings that select applies first (selection.apply_card_rulings), which is the open blocker.
- AC1 and AC2 believed met by test_ongoing_live.py.
