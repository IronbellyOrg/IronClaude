# Task 15 stop: cited paths changed after the pin

Read 2026-12-01T07:20Z after `git fetch origin`. The plan's Task 15 says: if `origin/integration` moved past the pin and any path the draft cites changed, stop with the list.
- pin: 02076ed80ce47ac078d15bfacec47827b6722953
- origin/integration: a84c7af6f6fe8a329fb7b73c002e93ccd903abe4 (75 commits after the pin; 857 files changed in all)
- cited paths (backticked, with a slash) in the draft: 187; changed after the pin: 23

path | commits after the pin | draft sections that cite it
---|---|---
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md | c19649a42 | gap-18,register,search-scope
docs/designs/issue-watcher-setup.md | c19649a42 | conflicts,gap-13,gap-15,gap-18,gap-8,register,search-scope
docs/designs/issue-watcher-status-pipelines.md | c19649a42 | conflicts,gap-18,gap-3,gap-5,gap-8,gap-9,register,search-scope
docs/designs/issue-watcher-zero-setup-coder-handoff.md | c19649a42 | gap-13,register
docs/designs/sc-issue-claim-pipeline-flag.md | c19649a42 | gap-18,register
docs/designs/sc-issue-command.md | 152858c72,1cd9b27ea,188ec2231,ee38ebaf6,c19649a42,086ec30f6,6131cce2d | gap-18,register
docs/designs/sc-issue-launch-level-hook.md | c19649a42 | register
src/superclaude/cli/issue_pipeline/brief.py | c19649a42 | gap-9,register
src/superclaude/cli/issue_pipeline/cli.py | c19649a42 | gap-18,gap-5,gap-7,gap-9,register
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt | c19649a42 | conflicts,gap-3,gap-9,register
src/superclaude/commands/issue.md | 152858c72,ee38ebaf6,c19649a42,6131cce2d | gap-1,gap-10,gap-18,register
src/superclaude/core/WORKER-CONTRACT.md | a84c7af6f,54c4440c3,d9ada9450,398f97689,4dcecd0ad,938ee8644,4d717603f,8f4da1d36,f07e5018b,2eba2d81f,548505c74,c19649a42,071559177,26825b5a9 | conflicts,gap-11,gap-12,gap-18,gap-3,gap-4,gap-5,gap-6,gap-7,gap-9,register
src/superclaude/hooks/hooks.json | 1c934c220 | register
src/superclaude/hooks/scripts/launch-level-guard.sh | c19649a42 | register
src/superclaude/skills/sc-issue-protocol/SKILL.md | 152858c72,758198437,1cd9b27ea,8f4da1d36,188ec2231,7f0153fa5,ee38ebaf6,c19649a42,086ec30f6,6131cce2d,071559177 | gap-18,register
src/superclaude/skills/sc-issue-protocol/refs/claim.md | 4dcecd0ad,5efb7621b,8f4da1d36,c19649a42,071559177 | gap-1,gap-10,gap-18,register
src/superclaude/skills/sc-issue-protocol/refs/labels.md | 6131cce2d | register
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py | 8f4da1d36,548505c74,c19649a42,c85afbe70,071559177 | register
tests/hooks/test_launch_level_guard_worker.py | c19649a42 | register
tests/issue_pipeline/test_brief.py | c19649a42 | gap-2,gap-9,register
tests/skills/test_issue_orca_worktree.py | 8f4da1d36,548505c74,c19649a42,c85afbe70,071559177 | gap-10,register
tests/skills/test_issue_protocol.py | 152858c72,ee38ebaf6,e519497da,c19649a42,6131cce2d | conflicts,end,gap-10,gap-18,register
tests/skills/test_worker_contract.py | a84c7af6f,54c4440c3,d9ada9450,152858c72,ded6fe01f,758198437,398f97689,1cd9b27ea,8f4da1d36,188ec2231,7f0153fa5,ee38ebaf6,e519497da,2eba2d81f,c19649a42,086ec30f6,6131cce2d,483c85eee,071559177,26825b5a9 | gap-10,gap-12,register,search-scope

Merge commits after the pin that relate to sources the draft cites (git log --oneline, first parents):
a84c7af6f Merge pull request #988 from IronbellyOrg/ironbelly/issue-755-fix
1df36c3c1 Merge pull request #981 from IronbellyOrg/ironbelly/issue-950
54c4440c3 Merge pull request #968 from IronbellyOrg/ironbelly/issue-949
152858c72 Merge origin/integration into ironbelly/issue-949 (sc:pr-submit sync, tier 2)
ded6fe01f Merge pull request #977 from IronbellyOrg/ironbelly/issue-755
2a73fb8f4 Merge pull request #983 from IronbellyOrg/clayphi/issue-932-agent-tier-access
5cc7a263a Merge pull request #979 from IronbellyOrg/clayphi/issue-916
4de943f25 Merge pull request #978 from IronbellyOrg/ironbelly/issue-771
3e9d48633 Merge pull request #972 from IronbellyOrg/clayphi/issue-915-routes
2f94f7e8c Merge pull request #969 from IronbellyOrg/clayphi/issue-898
758198437 Merge pull request #967 from IronbellyOrg/clayphi/issue-963
8f4da1d36 Merge origin/integration into ironbelly/issue-949 (sc:pr-submit sync, tier 2)
2eba2d81f Merge pull request #966 from IronbellyOrg/ironbelly/issue-942
358341a7a Merge pull request #965 from IronbellyOrg/ironbelly/issue-950
d6ce621bd Merge pull request #964 from IronbellyOrg/clayphi/issue-915-effort
b3e78e55b Merge pull request #960 from IronbellyOrg/clayphi/issue-915-part2
29fee6151 Merge pull request #962 from IronbellyOrg/clayphi/iteration-3-william-addendum
a1b03269e Merge pull request #959 from IronbellyOrg/clayphi/issue-901-followup
