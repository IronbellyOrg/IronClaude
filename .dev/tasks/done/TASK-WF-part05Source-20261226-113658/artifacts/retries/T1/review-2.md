b08226fb8750ebcb7cd5ad15f20531e9d8264920 tree=b5e5b53b26f33a2f2b0230e194b637f35737546b
F1.1 resolved
F1.2 resolved
T1.AC1 met: ./artifacts/t1-proof.md:1, ./artifacts/t1-proof.md:9, ./artifacts/t1-proof.md:21, ./artifacts/t1-proof.md:27, ./artifacts/t1-proof.md:29, ./artifacts/t1-proof.md:32, ./artifacts/t1-proof.md:33
T1.AC2 unmet (F2.1): ./artifacts/t1-proof.md:55
T1.AC3 met (does not apply, the first line is "proof: succeeded"): ./artifacts/t1-proof.md:1
F2.1 sev=blocking trigger=B2 ac=T1.AC2 at=./artifacts/t1-proof.md:55 anchor=.dev/issues/1766/worker-spec/part05_review_prompt.py:70 chk=n,y,n,n family=outside-write fix=In line 55, change "The executor's own files of this task are in three places" so it speaks of the proof run's files only, and replace "so nothing of this task is left elsewhere under /tmp" with "so neither log is left at its first path". covers="nothing was written outside the scratch folder and `./artifacts/`" first=A2 origin=fix-induced: The record says nothing of this task is left elsewhere under /tmp, but full copies of this task's review prompts are there (/tmp/sc-part05-prompt-T1-1-1.md and /tmp/sc-part05-prompt-T1-2-1.md), written by the executor's own script.
