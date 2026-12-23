58cb06b8fa337cc06ab3e903a711b5f41e678d0c
reviewed=faaa8a1ec2f16e2c5b92be9528d88f1c88237b05 ref=r2-1
F2.1 sev=blocking trigger=B2 ac=scope at=./artifacts/trials/S-08.patch:95 anchor=tests/skills/test_issue_l2_install.py:593 chk=n,y,n,n family=fixture-reexport fix=keep the once-per-process seed inside git_repo itself, regenerate the patch and also run tests/skills/test_issue_l2_install.py with it applied first=A1 origin=late: git_repo depends on a new fixture that test_issue_l2_install.py does not borrow, so three of its cases would fail at setup.
applied tree=2a33fc2e449e2a6e6c182ab9841eb14ec8521ed7
