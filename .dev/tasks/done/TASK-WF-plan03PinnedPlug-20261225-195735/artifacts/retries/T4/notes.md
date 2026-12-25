ce8b2c588e1be36f15ea0076f3d319b73511540c
A1 r1-1 F1.1 minor src/superclaude/cli/install_user_setup.py:570 ac=scope n,n,n,n On the failure return the sentence still says to remove the unpinned marketplace even when the pinned copy was not installed, so a user who follows it has no copy until a later run installs the pinned one. The plan requires this exact sentence on that return.
A1 r1-1 F1.2 minor tests/cli/test_install_user_setup.py:905 ac=scope n,n,n,n The new test covers only the success and "already installed" returns, so dropping the line from the failure return would not fail it.
