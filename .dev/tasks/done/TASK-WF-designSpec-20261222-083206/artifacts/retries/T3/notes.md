4fcd7bb20e4daea37500198cf871d5e6c12aee40
A1 r1-1 F1.1 minor tests/skills/test_issue_estimate_claim_wiring.py:736 ac=T3.AC3 n,n,n,n the wrong-root test checks the cause only by the substring "not the checkout root" and the basis by startswith and endswith, not by equality with the exact cause K (the exact K string is pinned in tests/skills/test_issue_estimate_preflight.py:272)
A1 r1-1 F1.2 note tests/skills/test_issue_estimate_claim_wiring.py:699 ac=scope n,n,n,n the _guard copy of the run_hook pattern leaves out hook_event_name, the HOME override and the 10 second timeout of the original
