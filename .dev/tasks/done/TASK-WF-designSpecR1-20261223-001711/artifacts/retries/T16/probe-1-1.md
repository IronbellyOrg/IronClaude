fea0514aba5196c3cbbdf440e2b6345e5760fde4
family: observer-page-claims-vs-code
defect form: the page states a behaviour that the live code does not have: orphan completion described as a conflict and as a default that differs from the design, an example row with stage 2/3 for a plan changed row, a promise of no smaller total, an invalid word shown to the person, and retries counted as every retry line.
command: grep -n -E -e 'orphan completion|smaller total|shown as invalid|count of retry lines|stage 2/3      plan changed' -- docs/user-guide/observer.md
before:
160:  issue-1301              stage 2/3      plan changed
167:- **Unknown is shown as unknown.** A package or worktree the sweep could not count shows its reason in words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`, `no evidence`) or t
185:| `retries`, `last change` | On worktree rows only: the count of retry lines in the ledger and the time of its last change |
189:A number is as old as one sweep run plus one observer poll, and the age is on the screen. The sweep rebuilds the progress each time the sweep module ticks (every 300 seconds); a quiet tick that publishes no new report pair sti
209:The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a specification record** (no; brain
coupled sites: docs/user-guide/observer.md only (src/superclaude/contracts/progress.py lines 235 to 243 hold the orphan rule, render.py the row text).
after:
211:The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a specification record** (no; brain
