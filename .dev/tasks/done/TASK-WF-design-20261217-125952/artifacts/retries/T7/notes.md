847d9523b423f034dcf51915805969826cb540cb
A1 r1-1 F1.1 note tests/release_prep/test_script_rules.py:69 ac=T7.AC4 n,n,n,n SCENARIOS is keyed by result word and has no slot for a state; the synced and committed shape checks live in test_docs_sync.py and test_script_rules.py.
A1 r1-1 F1.2 minor scripts/release_prep.py:24 ac=scope n,y,n,n The new module docstring says leftovers of an interrupted docs update are not dirty; that holds only with a version typed (a proposal run with no version still refuses them, pinned by a test). Task 8 rewrites this docstring.
A1 r1-1 F1.3 note scripts/release_prep.py:17 ac=scope n,n,n,n The shape line and docstring paragraph belong to change 7 of section 5.2, owned by Task 8; done early, an authorized expansion.
A1 r1-1 F1.4 note scripts/release_prep.py:617 ac=scope n,n,n,n _committed repeats the three HEAD reads already made once before the dirty rule; same answer both times.
A1 r1-1 gap advisory scripts/release_prep.py:564 A propose with no version prints the docs state and the protect line from the late read but skips the resume and moved-development rules (every documented rerun types the version).
