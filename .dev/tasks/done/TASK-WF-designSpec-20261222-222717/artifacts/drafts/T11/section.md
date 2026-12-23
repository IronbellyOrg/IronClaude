### 7.7 Orca Orchestration: Commands as Workers

Orca can run IronClaude commands as workers under an Orca coordinator (the `/orchestration` skill). The rules live in one core file: its source is `src/superclaude/core/WORKER-CONTRACT.md`, and `superclaude install` copies it to `~/.claude/WORKER-CONTRACT.md`, the copy this guide tells you to open. This subsection says what the rules mean for someone writing a command, skill or agent. It points at each rule by its rule id (for example WC-2) and by the contract heading it sits under, never by line number, and it does not replace the contract, so read the contract before you rely on a worker rule. The installed copy is only as new as your last `superclaude install`, so when the two copies differ, read the source copy.

#### How the pieces fit

- A coordinator is a session that a person opened, or that a script started on the person's recorded authorization. It is never a worker. It plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report (`~/.claude/WORKER-CONTRACT.md`, the opening text and "Coordinator rules").
- A worker is a top-level Claude session, in its own Orca terminal, that received an Orca dispatch preamble. It runs the `Command:` lines of its Task brief and reports with `worker_done`.
- Commands contain no Orca calls (`~/.claude/WORKER-CONTRACT.md`, the opening text).
- A coordinator session is opened with `/sc:coordinator` (`src/superclaude/commands/coordinator.md`, backed by the `sc-coordinator-protocol` skill). The command file says which of its steps are built, so read it for that, not this guide.
- The `/orchestration` skill (`~/.claude/skills/orchestration/SKILL.md`) is a discovery stub that loads the guide of the Orca version you run from the Orca executable. The IronClaude coordinator rules are in the contract section "Coordinator rules". The "Orca coordination" section of `~/.claude/HOW-WE-WORK.md` gives the short routing view.

#### Rollout state

A command accepts `--unattended` only when its file has an `## Unattended mode` section. The coordinator decides this itself before it creates the first Task for a command, by the two-copy test in the contract ("Before the first task-create for a command", under "Coordinator rules"), not by a list in this guide. Without the flag a command behaves exactly as it does for a person today ("Command-side rules", opening sentence). The converted set is pinned in `tests/skills/test_worker_contract.py`: `UNATTENDED_EXPECT` holds one entry per converted command, and a test fails when a command file carries the section without an entry or an entry has no section. A command gains the flag and its section only when each of its gates has an unattended resolution (WC-2), so no command accepts the flag while it can still stop for a human.

#### Deciding whether a new command can be a worker

- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1, Terms): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:iteration-clickup`, `/sc:iteration-plan`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`. These commands are never dispatched as workers and get no `--unattended` mode. `/sc:pr-submit` is on the list too while decision D3 keeps it off workers, and the contract's one kind of exception is a governed work agent (Terms, "Governed work agent"), which runs `/sc:pr-submit --monitor 3` in its own session.
- The list changes only when the coordinator-only command set or decision D3 changes, never per phase (Terms, "Never-as-worker list").
- Adding a command to the list is a maintainer edit of `src/superclaude/core/WORKER-CONTRACT.md` and of `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py`, plus the list line above, which a test in `tests/docs/test_post_release_docs.py` keeps equal to the contract.
- Any other command gets `--unattended` only after each of its gates has an unattended resolution (WC-2).

#### Coordinator rules

The coordinator's rules fill section 4 of the contract ("Coordinator rules"). Every retry is a new Task, never `worker-start --retry-of` (WC-6). A project uses one Orca Run (the "Run rule"). Each Task brief follows the "Brief layout": a guard line, a chain line and one labelled `Command:` line per command, filled in from the template of section 5 ("Coordinator brief template"). Before the first Task for a command, the coordinator runs the two-copy test to decide whether that `Command:` line carries `--unattended` ("Before the first task-create for a command"). The coordinator performs every outward action itself ("Git and GitHub ownership"), reads a worker's contract before anything depends on it ("Reading a result before anything depends on it"), and creates a merge Task for several workers' results only under the "Fan-in rule". The coordinator loop (WC-16) re-arms every wait and never stops watching its Run, and the rules for project scope (WC-19), read-only peer questions (WC-18), escalation checks (WC-21) and the "Issue pipeline duties" complete the section.

#### Supervising a Run: `/sc:sweep` (Phase 1)

`/sc:sweep` reads Orca Runs, worktrees and sessions once and publishes one read-only report (`src/superclaude/commands/sweep.md`, run through the `sc-sweep-protocol` skill). It is for a coordinator or a person, never a worker. The coordinator runs it as part of its loop (WC-16, "Coordinator loop") and checks each row of the report against the project scope rule (WC-19, "Project scope of every listing"). For the sweep as a scheduled engine module, its state files and its callers, read `docs/developer-guide/sweep-engine.md`; for the design of the report itself, read `docs/designs/orchestrator-mode.md`. This guide keeps no package summary of either, so it cannot drift from them.

#### What a command does under `--unattended`

These rules are in the contract section "Command-side rules" and bind a command only when the caller passes the flag. The flag counts only as a standalone argument token outside any quoted argument (Terms, "Flag parse rule"), and the flags that exist to involve a person are refused before any work (Terms, "Person-mode flags are refused"). Nothing asks the person: each gate resolves by a documented default, a flag the caller passed, or a blocked outcome (WC-2). The brief passes exactly one report directory, and the command writes `<report-dir>/return-contract.yaml` on every outcome, with `worker_status` as the outcome field (WC-4). A command that already writes its own `return-contract.yaml` there keeps its fields and adds the worker fields beside them, and a command whose own contract lives elsewhere lists it in `artifacts`; this guide calls these two cases the WC-4 two-case rule. A command never calls `worker-start`, `dispatch` or `task-create` (WC-8). Outward defaults stay off and no brief can turn one on, and the command's own commit step stays off (WC-9). A single blocking Bash call lasts at most 4 minutes (WC-10), and default output paths carry a timestamp or the coordinator's slug so two workers never write one file (WC-11). A command that invokes another `/sc:` command or protocol skill follows the nested propagation rule (Terms, "Nested propagation rule").

#### The worker session, not the command (WC-7)

The duties of the contract section "Worker-session duties" belong to the top-level session that received the dispatch preamble, not to the command. The worker runs the command at its own top level, never inside an Agent-tool subagent, and only that session sends lifecycle messages such as heartbeat, ask, check and `worker_done` (WC-7). A worker runs each chained `Command:` by invoking its Skill, because reading the command file and following it from memory does not satisfy WC-7. A question goes to the coordinator through the preamble's `ask`, not to a local prompt (WC-3). The `worker_done` outcome follows the contract's `worker_status` (WC-5). The session pulls coordinator follow-ups with `check` (WC-12), never starts another worker (WC-13), does not end its turn between chain steps (WC-14), writes a handoff file after each `Command:` line (WC-15), and ends a message that needs the owner or the coordinator with a `DECISION NEEDED:` block (WC-20). A command's own Agent-tool fan-out stays as it is (WC-7).

#### The `## Unattended mode` section of a converted command

A converted command carries a short `## Unattended mode` section. Per the contract it lists only that command's own gate resolutions and report file, names its nested invocations, and points to `~/.claude/WORKER-CONTRACT.md` instead of restating the shared rules (the opening text and Terms, "Nested propagation rule"). As this guide's template convention (the command template in the appendices), it also names its report directory flag and its resume input, if any.

A worker run is a session that received an Orca preamble with a Task ID and a Dispatch ID (Terms, "Worker run"); a session you start yourself is an ordinary session, and no worker rule applies to it. The brief guard is that session's own check (Terms, "Brief guard"). Before it runs anything, the worker reads every `Command:` line of its brief and every copy of the command file it can see, the project `.claude/commands/sc/<name>.md` and `~/.claude/commands/sc/<name>.md`. It refuses, with a `worker_done --outcome failed` body that starts `guard refused:`, when the flag and the section do not match, when the copies disagree, or when the command is on the never-as-worker list.

#### Skills and agents under a command

- As this guide's authoring convention, skills and agents that run under a command follow that command's `## Unattended mode` section (WC-2), and a skill follows the WC-4 two-case rule for its own contract file.
- Only the top-level worker session sends lifecycle messages, never a subagent (WC-7).
- No agent calls `worker-start`, `dispatch` or `task-create`, because the command it runs under never does (WC-8) and the worker session never does (WC-13).
- Under `--unattended` nothing asks the person. Only the worker session may put a blocked question to the coordinator, and only when its brief allows it (WC-2, WC-3).

---

