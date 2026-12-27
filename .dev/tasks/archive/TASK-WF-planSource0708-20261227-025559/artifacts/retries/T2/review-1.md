965cb0f3dca0ddda8eac106cac3bd647adab6241 1e233d0f6441387f3a4a01919b4e0a85fc74acf9
Earlier blocking findings: none (first review).

Acceptance criteria

T2.AC1 met: `check` names a changed or missing frozen file (.dev/eval-workspaces/exp-finding-followups/freeze.py:137-139), a changed tracked file outside `.dev/` (freeze.py:140-143), a changed, added or removed export file by its path (freeze.py:144-149), a changed helper definition (freeze.py:150-152) and another served model (freeze.py:153-154). Test cases at .dev/eval-workspaces/exp-finding-followups/test_freeze.py:192, :201, :209, :217.

T2.AC2 met: the eight gates, then a usage file of stage 1 or 2, then a missing frozen file (freeze.py:101-108, :114-118). One test case per gate and the gate-before-missing-file case at test_freeze.py:232-249.

T2.AC3 met: `void` moves replies, rows, drafts, packets, the export list, every result-<n>, freeze.json, result.md and result.json into the next free folder and does not touch `local/issues/` (freeze.py:157-170). Tests at test_freeze.py:258-283.

T2.AC4 met: freeze.py:173-177; test_freeze.py:273-283.

T2.AC5 met: `make_freeze` only returns the content (freeze.py:129-130); the only write of an export is in `build_export` (freeze.py:60-63) and `void` only renames; every `subprocess.run` passes an argument list with no shell (freeze.py:29-30, :121).

T2.AC6 met: freeze.py has 177 lines; t2-green.md names the counted total 1817 (.dev/tasks/to-do/TASK-WF-planSource0708-20261227-025559/artifacts/t2-green.md:10). The sha256 of the three raw logs match the red, green and lint evidence files; the green log ends in "336 passed".

Findings



Not checked: no test was re-run by this reviewer; the real served-model spelling in helper session records was not read.


F1.1 sev=blocking trigger=B2 first=A1 origin=new ac=scope at=.dev/eval-workspaces/exp-finding-followups/freeze.py:72 anchor=.dev/tasks/to-do/TASK-WF-planSource0708-20261227-025559/source.md:56 chk=n,y,n,n family=helper-name-from-model-spelling fix=Take the three helper names from a fixed role-to-name map (the names in the plan's "Model seats" constraint) instead of building them from the model spelling in pass-rule.json, and add a test with a corrected served-model spelling that still yields the three real names.: `helpers` builds each helper name as "decide-seat-" plus the model spelling of pass-rule.json. Reading R5 says that when the trial shows a helper served under another spelling, the spelling in pass-rule.json is corrected before the freeze. The helper definitions already request a different spelling from the one in pass-rule.json (for example `claude-gw-grok-4.7` in .claude/agents/decide-seat-grok-4-7.md:6 against `grok-4.7`). After such a correction `helpers` returns a name with no definition file (for example `decide-seat-claude-gw-grok-4-7`), and `make_freeze` stops at freeze.py:125 with a file-not-found error. Which spelling the trial will show is not known.
F1.2 ac=scope at=.dev/eval-workspaces/exp-finding-followups/freeze.py:140 anchor=.dev/eval-workspaces/exp-finding-followups/freeze.py:121 chk=n,n,n,n family=unreferenced-freeze-tree fix=In `check`, compare against the recorded commit with the same `.dev` exclusion (same result, and the commit stays reachable through the branch), or otherwise keep the tree referenced.: The tree made by `git mktree` is referenced by no commit or ref. Git's clean-up removes unreferenced loose objects after two weeks by default, and a fresh clone never has it. After that, `check` raises a git error instead of returning the empty text or a named difference. This matters only if scoring happens more than two weeks after the freeze or from another clone. Not run; it follows from git's default `gc.pruneExpire`.
