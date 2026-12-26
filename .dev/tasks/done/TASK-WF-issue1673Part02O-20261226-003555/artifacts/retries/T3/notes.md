aa4b874ab99fc077471cc1a04ec9b88bcc264d32
A3 r3-1 F3.1 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:627 ac=scope n,n,n,n Curly quotes, a long dash or an ellipsis character stay stuck to a path, so such a path cannot match a changed file.
A3 r3-1 F3.2 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:630 ac=scope n,n,n,n An address without a scheme, such as localhost:8080/api/v1 or example.co.uk/a/b, is returned as a file path. It cannot match a changed file, but the issue then does not count as one that names no path.
A3 r3-1 F3.3 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:671 ac=scope n,n,n,n In "**Files in src/cli/**" the closing bold marks are read as a wildcard, so no path is returned.
superseded A1 r1-1 F1.4 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:610 ac=scope n,n,n,n The long form naming this same repository was in neither number list. Attempt 3 reads it as a mention.
superseded A1 r1-1 F1.5 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:608 ac=scope n,n,n,n A closing word reached over a blank line to a number. Attempt 3 allows no line end in between.
superseded A2 r2-1 F2.3 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:611 ac=scope n,n,n,n The long form in lower case was in neither number list. Attempt 3 matches it in any letter case.
superseded A2 r2-1 F2.4 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:620 ac=scope n,n,n,n Italic mark removal broke __tests__/unit/__snapshots__. Attempt 3 keeps such names.
superseded A2 r2-1 F2.5 minor .dev/eval-workspaces/exp-claim-preflight/collect.py:633 ac=scope n,n,n,n A home path was returned as a path. Attempt 3 ignores it as absolute.
