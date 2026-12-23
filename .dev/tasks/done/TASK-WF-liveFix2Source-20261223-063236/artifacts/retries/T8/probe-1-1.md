117822fa09817a415c749a2d04461a23ddc868bd

## guide-overclaim
Defect form: a guide sentence giving a class to every session without the code's exception.
Command: grep -n -E -o '.{0,60}(is `working` even|`live but silent`:|is not reported silent).{0,40}' <the two guides and sweep.md>
Before:
before: docs/user-guide/orchestrator-mode.md:75:w and its log, or an unfinished job Orca does not call live is not reported silent.
before: docs/user-guide/commands.md:919:w and its log, or an unfinished job Orca does not call live is not reported silent.
before: src/superclaude/commands/sweep.md:14: session whose own log shows a reply in the last 45 minutes is `working` even when Orca says its job is over (the rep
before: src/superclaude/commands/sweep.md:14:fter its job closed, and that has not replied for longer is `live but silent`: a request to look, never a stall verdic
before: src/superclaude/commands/sweep.md:14:w and its log, or an unfinished job Orca does not call live is not reported silent. Workers that settled in Orca but have 
Coupled sites: the two user guides already state the person-session exception and the not-finished condition.

## no-contract-group
Defect form: text listing every settled worker with no contract under could not determine.
Command: grep -n -E -o '.{0,40}(Settled workers with no contract read).{0,40}' <the two guides and sweep.md>
Before:
before: docs/user-guide/orchestrator-mode.md:101:whose contract it could not read under "Settled workers with no contract read".
before: docs/user-guide/commands.md:910: no readable contract are listed under "Settled workers with no contract read" inside could not determine, and having
before: src/superclaude/commands/sweep.md:14: no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no 
Coupled sites: none outside these three files.

## after the fix pass
after: docs/user-guide/orchestrator-mode.md:75:d its log, or a job still open that Orca does not call live is not reported silent.
after: docs/user-guide/commands.md:919:d its log, or a job still open that Orca does not call live is not reported silent.
after: src/superclaude/commands/sweep.md:14: session whose own log shows a reply in the last 45 minutes is `working` even when Orca says its job is over (the rep
after: src/superclaude/commands/sweep.md:14:ed again after its job closed (inside the sweep window), is `live but silent`: a request to look, never a stall verdic
after: src/superclaude/commands/sweep.md:14:d its log, or a job still open that Orca does not call live is not reported silent. Workers that settled in Orca, have no 
after: docs/user-guide/orchestrator-mode.md:101:, and that match no other class, under "Settled workers with no contract read".
after: docs/user-guide/commands.md:910:or `live but silent`) are listed under "Settled workers with no contract read" inside could not determine, and having
after: src/superclaude/commands/sweep.md:14:or `live but silent`) are listed under "Settled workers with no contract read" inside could not determine; having no 
