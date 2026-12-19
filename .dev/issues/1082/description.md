# Description given to /sc:issue --create

Gaurdrails prevent worker agents from starting other claude processes and headless sessions.  Orchestrator to taken responsibility of spawning new session or terminal in the worktree that starts the process/headless session

Issue body details/instructions
- this is a change to the coordinator
- Determine where in the coordinator stack this needs to go.
- Fan out and have parallel agents pick a  skill/command and analyze them if they spawn claude proccess or headless agents, such as sc:implement
 -- Evaluate changes needed to any that do
- Any instance where an agent has a task or receives instructions to spawn a separate claude process and the sessions guard blocks the attempt, the agent must request that it's coordinator spawn a new terminal or session in the worktree to carry out that action and then instruct the original blocked worker agent to monitor that session and it's output and react accordingly
- Any instance where a tasklist is being generated that will include instructions to spawn a separate claude process, the tasklists instructions should be for the implementing agent to send that request directly to its coordinator and have the coordinator confirm when it has been started as well as any information needed for the worker agent to monitor it, at which point the worker agent should setup a monitor and reacto accordingly.

Flags given: --mode feature (no --type, no --depth: depth defaults to quick)
