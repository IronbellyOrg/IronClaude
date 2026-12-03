673799e31a84e3a2d0d2c63b5e5e7c971b491cd8 tree=a4cdcc62f41041315e9759bc802868543c55a6e2
T3.AC1 met T3.AC1@tests/core/test_project_claude_md_absolute_rules.py:39
T3.AC2 met T3.AC2@tests/core/test_project_claude_md_absolute_rules.py:138-153
T3.AC3 unmet T3.AC3@tests/core/test_project_claude_md_absolute_rules.py:127 F1.1
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=tests/core/test_project_claude_md_absolute_rules.py:127 anchor="Every failure message of the new tests says the change needs the issue 769 owner's yes" chk=y,n,n,n family=ac3-message fix=append the owner-yes text to the archive-section assert first=start origin=new: the archive-section assert in _archived_part_hashes has a failure message without the owner's yes
