0ab185b70c03b9a84da94b016e944f7207d6759a
A1 r1-1 F1.3 note docs/reference/decision-ledger.md:60 ac=T4.AC2 n,n,n,n the selection_not_answered row leaves out "repeats a label ambiguously", which requirements section 5.4 (line 279) lists; the row is narrower, not false
A1 r1-1 F1.4 note tests/asks/test_spec_examples.py:72 ac=scope n,n,n,n for a flag line with a null ask_id the test reads the source name from the line's own event_id, so that part of the event_id check is circular
