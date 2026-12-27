9ff968863146264fa01eba1043d8d3b3306688eb
A1 r1-1 F1.2 note src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:96 ac=scope n,n,n,n the local and snapshot reviewer brief omitted the saved search; fixed in the same pass
A1 r1-1 F1.3 note src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:99 ac=scope n,n,n,n the comparison did not say how a changed file is named; fixed in the same pass
A1 r1-1 F1.4 note src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:7 ac=scope n,n,n,n two files outside the allowed list: catalogue.md and docs/testing/release/G03-review-reflect.md, changed because the release coverage tests require every command of the program to be listed
A2 r1-2 F2.1 minor src/superclaude/cli/secret_scan.py:488 ac=scope n,n,n,n a hit in a file the name search only displays is listed as a finding, so a review can report a secret in a file it did not review (Medium; fix in the pull request loop or note it in the pull request)
A2 r1-2 F2.2 note docs/testing/release/G03-review-reflect.md:250 ac=scope n,n,n,n same as F1.4; the reason is the F1.4 line
