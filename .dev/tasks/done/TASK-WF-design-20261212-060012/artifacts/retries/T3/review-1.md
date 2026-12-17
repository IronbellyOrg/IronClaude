f31cd538f6bfac9d88d1f8f80c91bd972819eeff
reviewed-tree=50dd4d2e66b1abf0418eb72f48db8888be35602e ref=r1-1
attempt=A1

AC marks: T3.AC1 unmet @scripts/release_prep.py:473-476,529-535 (F1.1); T3.AC2 met @scripts/release_prep.py:626-628,594-604; T3.AC3 met @scripts/release_prep.py:511-526,554-567; T3.AC4 unmet @scripts/release_prep.py:692 (F1.3)
F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=scripts/release_prep.py:473-476,529-535 anchor="each leg has an input that makes it the first failing leg" chk=y,n,n,n family=unreachable-leg fix=make tag_absent reachable first=start origin=new: tag_absent can only fail when X is already in the tag list, and then version_format has already failed.
F1.2 sev=blocking trigger=B4 ac=scope at=scripts/release_prep.py:524 anchor="(the sha is printed only on a pass)" chk=n,n,n,y family=sha-leak fix=print a fixed phrase instead of ctx['ref'] under --pr first=start origin=new: the CHECK entries_kept line prints <40hex>^1 even on a failing run.
F1.3 sev=blocking trigger=B1 ac=T3.AC4 at=scripts/release_prep.py:692 anchor="the whole file is about 130 to 160 lines" chk=y,n,n,n family=file-size fix=none that Task 3 can make first=start origin=new: the file is 692 lines (464 after Task 2); the design's estimate is about 145.
