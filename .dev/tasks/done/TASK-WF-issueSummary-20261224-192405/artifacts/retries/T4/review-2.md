27ecd4061811c5e0cf4b5be367dd3997958249ef 1bdda62a252526daf71951eb43a74d6ec57d52dd
T4.AC1 met src/superclaude/skills/sc-adversarial-protocol/SKILL.md:81, :488, :122, :1674-1675
T4.AC2 met src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2232-2234
T4.AC3 met docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1298-1308
T4.AC4 met ./artifacts/t4-test.log:12
T4.AC5 met src/superclaude/commands/adversarial.md:148
F1.1 resolved
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t4-ref-compare.md:10 anchor="list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`" chk=n,n,n,y family=ref-compare-incomplete fix=Extend item 2 to say that `refs/debate-protocol.md:150` also says `quick` depth has no convergence check, while `SKILL.md:1482-1485` says convergence at `quick` depth still uses the diff-point and taxonomy gates. covers="list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`" first=A1 origin=late: The list misses one contradiction. The reference's table row for `quick` depth says "No convergence check". `SKILL.md` says that at `--depth quick` only the invariant check (the search for unhandled assumptions) is dropped, and convergence (whether the debating agents agree enough) is still judged on agreement and topic coverage. Item 2 cites the same row but reports only the conflict about the number of rounds.
