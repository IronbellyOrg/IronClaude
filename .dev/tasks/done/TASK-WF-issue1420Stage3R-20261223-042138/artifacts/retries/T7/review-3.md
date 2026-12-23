5d9ec2f8bd4eaa1634a08393b21dd82c4cd272d0 33be04997c8ebbde0e4e62434184309af09ad2c8

T7.AC1: met. ./artifacts/trials/S-03-check.txt:8
T7.AC2: met. ./artifacts/trials/S-03.md:20

F3.1 sev=blocking trigger=B4 ac=scope at=./artifacts/trials/S-01-check.txt:1 anchor="Each task changes only the files it names" chk=n,n,n,y family=outside-task-files fix=put S-01-check.txt back to its content at the task start covers="Each task changes only the files it names" first=A3 origin=new: the diff rewrites the check file of task 6, which task 7 does not name.
F3.2 sev=blocking trigger=B2 ac=T7.AC1 at=./artifacts/trials/S-03-check.txt:1 anchor=./artifacts/trials/S-03-before.txt:1 chk=n,y,n,n family=evidence-overclaim fix=say the timing and summary lines are in S-03-before.txt and S-03-after.txt first=A3 origin=new: the check file says the full output is in the two files, which hold only the timing lines and the count line.

F3.1 resolved
F3.2 resolved
