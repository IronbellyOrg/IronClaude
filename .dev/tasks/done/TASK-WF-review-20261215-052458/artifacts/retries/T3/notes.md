693bc04be123f6f3dfd48cb4a679570de200f6fb
A1 r1-1 F1.1 minor docs/designs/sc-release-testing.md:19 ac=scope n,n,n,n the design document still says the catalogue holds up to 49 rows (lines 19 and 280), which now disagrees with ROW_CAP=100; the design is also edited by pull request 1381, so it is corrected after that merge
A1 r1-1 F1.2 note tests/skills/test_release_testing_coverage.py:443 ac=T3.AC2 n,n,n,n the new test reads the ROW_CAP= value of the script with a regex; advisory only, the 1381 detector flags module level _CAP assignments and line ceilings
