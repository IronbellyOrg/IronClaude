172f6a6458495d1c49ae9c350530db6e9c0cdf35 tree=659fb761684cae0b3fe9fd575882697fc4598d3c
T2.AC1 met (caveat F1.2); T2.AC2 met; T2.AC3 met; T2.AC4 met
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/scripts/release.sh:2 anchor="Update the header comment: subcommand list and a one-line description." chk=n,n,n,y family=header-comment fix=update line 2 and describe wait and RELEASE_WAIT_SECONDS in the header first=A1 origin=new: the header subcommand list was not updated
F1.2 sev=blocking trigger=B4 ac=scope at=tests/skills/test_release_protocol.py:3203 anchor="one parametrized test, three cases" chk=n,n,n,y family=test-scope fix=remove the gh_failed and no_jq cases first=A1 origin=new: five cases where the task names three
