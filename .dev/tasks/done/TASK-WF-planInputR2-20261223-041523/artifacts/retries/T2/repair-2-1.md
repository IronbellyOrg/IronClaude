f516b5987d7104e95032f5dfbf8a24067575147d
reviewed=ca75d1f205887ac25f0e698bf23010f30d6e92ae ref=r2-1
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:443 anchor="A failed or unavailable call is a recorded failure." chk=n,n,n,y family=jev-uncaught-error fix=catch http.client.HTTPException, treat a reply whose answers, answer entry or usage is not an object as invalid, add a test case for each covers="A failed or unavailable call is a recorded failure." first=A1 origin=late: some bad Jev replies crash the call instead of being recorded.
applied tree=4e990269791d3b1f61d7e5cac2bc0a9d76e70de0
