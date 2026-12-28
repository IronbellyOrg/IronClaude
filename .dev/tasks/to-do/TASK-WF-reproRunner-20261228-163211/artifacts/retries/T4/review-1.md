1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking findings:** none on this first review, so there are no status lines.

**Criteria**

| Criterion | Mark | Citation |
|---|---|---|
| T4.AC1 (which arms run, in what order) | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:224-232` |
| T4.AC2 (retry, replacement, resume) | **unmet** (F4.1) | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:187-193` |
| T4.AC3 (journal and money ceiling) | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:153-176` |
| T4.AC4 (stops) | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:218-221`, `:237-238` |
| T4.AC5 (new round, fake and live kept apart) | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:131-139`, `:255-256` |

**Findings**

F4.1 ac=T4.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:189 anchor="unused reserve bug"; "The reserve is `bugs.json`'s reserve, without any id in `cases.json` or a journal" chk=y,n,n,y family=reserve-reuse fix=Build `used` from the `case` and `new` values of every `results/repro_first.*.journal.jsonl`, not only this round's journal, and add a test where a pilot replacement must not be picked again in a frozen round. covers="without any id in `cases.json` or a journal": The reserve picker looks only at the current round's journal. If the pilot bug breaks and is replaced by reserve bug R, that is recorded only in the pilot journal. The first replacement in the scored run walks the reserve in the same order and picks R again. A bug already used as the pilot then gets scored.

F4.2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:133 anchor="a repeated pilot reuses its journal and pays nothing again" chk=n,n,n,y family=pilot-journal fix=Use the round "pilot" when `place` is in the `pilot` list of `cases.json`, whatever freeze files exist, and add a test that repeats the pilot after a freeze file appears. covers="a repeated pilot reuses its journal and pays nothing again": The journal is chosen only by the highest freeze file. Once any freeze exists (for example, a pilot repeated after round 1 to check a repair), the pilot writes into that round's journal. Its two sessions are paid again. Any pilot replacement also uses up one of that round's two allowed replacements (line 237), and the pilot's lines sit among the scored results. Item 7 of the source says to take the round from the freeze file, but the later decision quoted here overrules it.

F4.3 ac=T4.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:176 anchor=none chk=n,n,n,n family=started-before-setup fix=Write the `started` line just before the program is launched, after the folder and environment are built: The line is written before the session folder and environment are set up. If setup fails (copying the code fails, or the model program is missing), nothing is launched, yet 8 US dollars and one attempt are counted. A second run then replaces the bug although no session ever ran.

F4.4 ac=T4.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:218 anchor=none chk=n,n,n,n family=stop-before-scoring fix=Apply the three-wrong stop only when the bug has no finished session in the journal: Suppose scoring an early bug failed because of this machine, and three later bugs were then wrong. On resume, the early bug hits the stop, so its already paid sessions are never scored. The verdict is FAIL either way.

**What I checked on money and resume**
- A finished session is reused from the journal, so resuming does not pay for it again. The exception is F4.2.
- The money ceiling is checked before every attempt and counts all journals. An unfinished or cost-less session counts as 8 US dollars.
- If scoring fails after the sessions finish, a resume scores the saved files without new sessions.

I could not run anything. The "91 passed" result comes from `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t4-test.md`, and I did not check that the protected files are unchanged against the start commit. The main risk is F4.1: fix it before any paid pilot or scored run.
