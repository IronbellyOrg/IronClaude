e982a1d32745e07809424255aa605be1b9395bf4
reviewed-tree=9b4753466d8ae4cb4c59b7a2a3d79853f02da8a9 ref=r2-1
attempt=A2 (the review after the one fix pass)

AC marks: T2.AC1 met, T2.AC2 met, T2.AC3 met, T2.AC4 met (@scripts/release_prep.py:299-311), T2.AC5 unmet (@scripts/release_prep.py:460-461, F2.1)
F1.1 resolved
F1.2 resolved
F2.1 sev=blocking trigger=B1 ac=T2.AC5 at=scripts/release_prep.py:460-461 anchor="whose `next:` names `/sc:release-prep X.Y.Z`" chk=y,n,n,n family=propose-next-text fix=make the no-version PROPOSED next: text contain the literal /sc:release-prep X.Y.Z first=A1 origin=late: the no-version last line named three concrete commands and not the literal X.Y.Z.
F2.1 resolved (r2-2)
