f31cd538f6bfac9d88d1f8f80c91bd972819eeff
reviewed-tree=76eb4ab63a5d141c2c47a7d1edf92637db3ae811 ref=r2-1
attempt=A2

AC marks: T3.AC1 met @scripts/release_prep.py:614-669; T3.AC2 met @scripts/release_prep.py:588-636; T3.AC3 met @scripts/release_prep.py:515-574; T3.AC4 unmet @scripts/release_prep.py:702 (F1.3)
F1.1 resolved
F1.2 resolved
F1.3 open
F1.3 sev=blocking trigger=B1 ac=T3.AC4 at=scripts/release_prep.py:702 anchor="the whole file is about 130 to 160 lines" chk=y,n,n,n family=file-size fix=none that Task 3 can make first=start origin=new: the file is 702 lines against the stated 130 to 160.
F3.1 sev=note ac=T3.AC1 at=scripts/release_prep.py:467-481 n,n,n,n version_format ignores X's own tag, so X equal to the newest tag passes it and fails tag_absent (intended).
F3.2 sev=note ac=T3.AC2 at=scripts/release_prep.py:130-135 n,n,n,n under --pr the role file is still read from the working tree through git config.
F3.3 sev=note ac=scope at=scripts/release_prep.py:606-610 n,n,n,n a PR closed without a merge is refused with token gh_failed.
