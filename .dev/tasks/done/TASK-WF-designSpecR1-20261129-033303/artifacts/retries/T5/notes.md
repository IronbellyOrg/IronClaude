3431429f07be6e6c91eeb3971ca1dfa8471b555b
A3 r3-1 F3.1 note .dev/estimation/tools/records.py:45 ac=scope n,n,n,n the comment on CREATE_FIELD_WINDOW_SECONDS says gaps at creation are 1 to 12 s; the stored data also shows 23 s (#610) and 27 s (#597); the anchor line alone does not contradict the comment, so the reviewer's yes failed its read-back; no record changes (both gaps are inside the 60 s window)
A3 r3-1 F3.2 note .dev/estimation/tools/records.py:39 ac=scope n,n,n,n FIELDS holds the Task 8 and R2-2 fields early, as null, one schema version
superseded A1 r1-1 F1.2 minor .dev/estimation/tools/records.py:236 ac=scope n,n,n,n the pull_detail prefix pull-{n} also matches pull-90.json for #9; fixed with the prefix pull-{n}.
superseded A1 r1-1 F1.3 minor .dev/estimation/tools/records.py:96 ac=scope n,n,n,n emitted channel names (branch, closing_keyword) differ from policy.json names (branch_named_issue_N, closing_keyword_in_body); later tasks read the record names
superseded A1 r1-1 F1.4 minor .dev/estimation/tools/records.py:175 ac=scope n,n,n,n the zero-population check is per repository; Task 6 should apply the run-wide total
superseded A1 r1-1 F1.5 minor .dev/estimation/tools/records.py:263 ac=scope n,n,n,n a range estimate is never compared with the wall clock (0 range claims in the live data)
superseded A1 r1-1 F1.6 note .dev/estimation/tools/records.py:34 ac=scope n,n,n,n FIELDS holds the Task 8 and R2-2 fields early, as null, so the schema is one version
superseded A1 r1-1 F1.7 minor .dev/estimation/tools/records.py:211 ac=scope n,n,n,n timeline cross references are not filtered by repository in records.py (acquire.py filters them)
superseded A2 r1-2 F2.2 minor .dev/estimation/tools/records.py:96 ac=scope n,n,n,n emitted channel names (branch, closing_keyword) differ from the policy.json names (branch_named_issue_N, closing_keyword_in_body)
superseded A2 r1-2 F2.3 minor .dev/estimation/tools/records.py:240 ac=scope n,n,n,n the claim_comment source takes the hash of the first comments page, not the page holding the claim comment (no live issue has a second page)
superseded A2 r1-2 F2.4 minor .dev/estimation/tools/records.py:264 ac=scope n,n,n,n a range estimate is not compared with the wall clock (0 range claims in the live data)
