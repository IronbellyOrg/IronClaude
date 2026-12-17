d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
reviewed=e4e272af12cc527673a10d867c6d3caa50d91c49 ref=r2-1
F2.1 sev=blocking trigger=B4 ac=T3.AC4 at=tests/skills/test_post_release_manifest.py:779 anchor=A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. chk=n,n,n,y family=unlabelled-regression-guard fix=label the anchor-bad-ref and anchor-version-unknown shape cases as regression guards covers=The new cases fail on the unchanged code and pass after the change. first=A1 origin=new: two new anchor shape cases already pass on the start code and carry no regression-guard label
applied tree=b25cc9c3a5433f90317e0ba19e44018e6764cd1f
