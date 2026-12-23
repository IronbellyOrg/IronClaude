ed858792eb752c37417b28a150a902409a4a6843 d6a0f1a929e9a6e86e5b428e80f483ea33cc4295

T5.AC1: met. ./artifacts/t5-partition.txt:2, tests/ci_support/lanes.yaml:19
T5.AC2: met. ./artifacts/t5-shard-count.md:3
T5.AC3: met. ./artifacts/t5-test-summary.txt:4
T5.AC4: met. .github/workflows/test.yml:3

F1.1 sev=blocking trigger=B2 ac=scope at=./artifacts/t5-shard-count.md:47 anchor=./artifacts/timing-evidence.md:34 chk=n,y,n,n family=unsupported-queue-claim fix=say that more shards do not remove queue delays and may add to them, each shard being one more job; the concurrent-job limit is not verified first=A1 origin=new: The file states that the shard count does not change queue delays; nothing supports this, and 12 shards ask for five more runners per run than 7.
