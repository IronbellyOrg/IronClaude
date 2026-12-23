c5fdc3a42cbced0020683aacbd4206d994ce3038 92be1b510bec79935e0f2ef4b478e23940130244

T14.AC1: met. ./artifacts/hosted-run-commands.md:3
T14.AC2: met. ./artifacts/hosted-run-commands.md:28
T14.AC3: met. ./artifacts/t14-command-check.txt:1

F1.1 sev=blocking trigger=B3 ac=scope at=./artifacts/hosted-run-commands.md:91 anchor=./artifacts/hosted-run-commands.md:91 chk=n,y,y,n family=trial-results-rows-lost fix=apply with --index and commit without -a, so uncommitted result rows stay in the checkout first=A1 origin=new: git commit -am on the trial branch commits the results table with the patch, and deleting the branch loses every earlier row.

F1.1 resolved
