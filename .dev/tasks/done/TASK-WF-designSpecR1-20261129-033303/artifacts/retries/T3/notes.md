3bdee8bc0e136426050fff5ddb3691dd8fd3d6e9
A1 r1-1 F1.5 minor .dev/estimation/tools/survey.py:164 ac=T3.AC1 n,n,n,n when the search cap is reached the real total is not recorded beside claim_issues (the gh search CLI does not expose it; claim_issues is then a lower bound, flagged by cap_reached)
A1 r1-1 F1.6 minor .dev/estimation/tools/test_gh_calls.py:40 ac=T3.AC4 n,n,n,n the gh-detect regex matches only double-quoted "gh"
A1 r1-1 F1.7 minor .dev/estimation/tools/conftest.py:15 ac=T3.AC4 n,n,n,n _flag_value reads only the first --method; a second --method or a joined -XPOST would pass
