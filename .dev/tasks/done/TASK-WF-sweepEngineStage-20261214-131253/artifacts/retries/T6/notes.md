92655eb6bdaa0ed446362a82fc2cabe26e77597e
A1 r1-1 F1.1 minor tests/coord_watch/test_observation.py:99 ac=T6.AC1 n,n,n,n the unusable table has no case for a non-string or empty row_id; the check exists in _parse_row and rows without class take the same path
A1 r1-1 F1.2 minor src/superclaude/cli/coord_watch/observation.py:224 ac=scope n,n,n,n an empty or relative scope.root resolves against the working folder, so it would compare equal when that folder is the root; the sweep always writes an absolute root, so a real payload is not affected
