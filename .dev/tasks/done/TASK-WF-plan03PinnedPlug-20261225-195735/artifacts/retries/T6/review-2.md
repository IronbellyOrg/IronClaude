3103ad59d287e9c1649380148a196a1742355dc2 tree=ab93d48c7bd58ad0c877da7767e6b64dc0499366
F1.1 resolved
F2.1 resolved
T6.AC1 met ./artifacts/t6-passing.log:92-93
T6.AC2 met ./artifacts/t6-parity.log:210-211
T6.AC3 met src/superclaude/cli/issue_watch/launch.py:319-322
T6.AC4 met ./artifacts/t6-by-hand.log:18-19
T6.AC5 met src/superclaude/cli/install_user_setup.py:368-370
T6.AC6 met src/superclaude/cli/main.py:249
F2.1 sev=blocking trigger=B2 ac=scope at=tests/issue_watch/test_find_orca_parity.py:13 anchor=src/superclaude/cli/issue_watch/launch.py:328 chk=n,y,n,n family=parity-difference-wording fix=at lines 13-14 say a non-object entry "beside" (before or after) an orca-cli object, as launch.py:321 already does; at line 151 say "for every reply in _SAME_RESULT" first=A1 origin=late: The module docstring says the two checks give the same answer, with one difference left, when a non-object entry comes before the `orca-cli` object. They also differ when it comes after it. For `{"topics": [{"name": "orca-cli"}, 1]}` the installer's check accepts (`install_user_setup.py:335-337`) and the issue watcher's copy rejects (`launch.py:328`). Line 151, "both give the same candidate where the original returns", is now false too, because the original returns on `[1, orca-cli]` and the two differ there (`:201-202`). Only wording changes; no code or test result does.
