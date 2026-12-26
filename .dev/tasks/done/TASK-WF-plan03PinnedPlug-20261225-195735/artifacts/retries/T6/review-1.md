3103ad59d287e9c1649380148a196a1742355dc2 tree=285475684ecb62e3efb5fa120389488c8906067b
T6.AC1 met ./artifacts/t6-passing.log:92
T6.AC2 met ./artifacts/t6-parity.log:209
T6.AC3 met src/superclaude/cli/issue_watch/launch.py:319
T6.AC4 met ./artifacts/t6-by-hand.log:18
T6.AC5 met src/superclaude/cli/install_user_setup.py:367
T6.AC6 met src/superclaude/cli/main.py:249
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/issue_watch/launch.py:319 anchor=src/superclaude/cli/install_user_setup.py:338 chk=n,y,n,n family=orca-reply-recursion fix=add RecursionError to the except tuple in _find_orca (src/superclaude/cli/install_user_setup.py:338-344) first=A1 origin=new: The new docstring says the original `_find_orca` "does not raise on a malformed `topics` either", with one difference left, and `tests/issue_watch/test_find_orca_parity.py:7` says neither function raises on a malformed reply. Both are false for a very deeply nested reply such as `{"topics": [[[[...]]]]}`. Reading it raises `RecursionError`, which I reproduced on Python 3.11.15 at a depth of 1000. `_find_orca` does not catch it, and the installer's step wrapper (`src/superclaude/cli/main.py:23`) catches only operating-system errors, so `superclaude install` would stop with a traceback. The issue watcher's copy returns no result instead (`src/superclaude/cli/issue_watch/launch.py:309`).
