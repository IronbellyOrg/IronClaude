5d9ec2f8bd4eaa1634a08393b21dd82c4cd272d0 3d8fadafcb4d94114ce346b0aeba25d653a1f164

T7.AC1: met. ./artifacts/trials/S-03-after.txt:9
T7.AC2: met. ./artifacts/trials/S-03.md:18

F1.1 sev=blocking trigger=B2 ac=T7.AC1 at=./artifacts/trials/S-03.md:13 anchor=./artifacts/trials/S-03-after.txt:2 chk=n,y,n,n family=note-figure-mismatch fix=give 30.9 for the control cases after the change first=A1 origin=new: the note says 30.6 s, the saved output adds up to 30.89 s.
F1.2 sev=blocking trigger=B2 ac=T7.AC1 at=./artifacts/trials/S-03-check.txt:2 anchor=./artifacts/trials/S-03.patch:3 chk=n,y,n,n family=vacuous-apply-check fix=record the full command run from the checkout root with its verbose output first=A1 origin=new: the recorded command names a path relative to the package folder, where git skips the patch and checks nothing.
