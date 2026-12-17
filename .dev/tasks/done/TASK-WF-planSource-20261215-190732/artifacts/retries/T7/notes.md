285c83343c4b40dd24023b7c922c839e7e0d49b3
A1 r1-1 F1.1 note src/superclaude/cli/coord_standing/commands.py:157 ac=T7.AC1 n,n,n,n begin-create catches only StandingStateError, so an unexpected exception would exit 1 instead of 3; no reachable case found (try_create_marker maps every OSError)
A1 r1-1 impl-note note src/superclaude/cli/coord_standing/decide.py:48 ac=scope n,n,n,n the closed reason set has 13 codes: the plan list of 12 plus several-connected-terminals (two matched connected terminals, no record), added in Task 4; the interface document must quote all 13
