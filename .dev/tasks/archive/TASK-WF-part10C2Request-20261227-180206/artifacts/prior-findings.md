review: 2 of 4

G1 (restates F1, regressed): the P11 rule appends the status and summary lines of `tests/test_reply.py:119` to the last finding's claim, so the equality at line 120 fails and Task 1 cannot pass. Repair: P11 also stops at any line that starts with a finding id, with or without answers.

G2 (restates F2, open): a later line such as `Safety: y` is appended to a two-step claim (`ftd/reply.py:278-279`) and P12 does not remove it, so the blind reader learns the method. Repair: P12 removes `safety` followed by `=` or `:`, with optional spaces and bold or code marks, then `y`, `n`, `yes` or `no` as a whole word; the Task 1 check covers the colon and spaced forms.

G3 (Medium): closing prose after the last finding of today's review becomes part of its claim.

```findings-v1
{"prior":"F1","status":"regressed"}
{"prior":"F2","status":"open"}
{"id":"G1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"It stops at the next finding line, a mark line","claim":"The P11 rule makes the existing reply test fail, so Task 1 cannot pass.","repeat_of":"1:F1"}
{"id":"G2","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"removes every `safety=` tag with its value","claim":"A colon or spaced safety tag on a later line reaches the blind reader.","repeat_of":"1:F2"}
{"id":"G3","severity":"MAJOR","blocking":false,"category":"other","anchor":"adds to a finding's text the lines after its finding line","claim":"Closing prose after the last finding of today's review becomes part of its claim."}
```
