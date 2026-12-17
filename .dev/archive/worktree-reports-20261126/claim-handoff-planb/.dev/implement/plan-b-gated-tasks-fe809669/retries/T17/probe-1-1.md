dff722c5e54fa314eac076c27413dd562de62406
family stale-prompt-text (from F1.1 to F1.4, review r1-1)
defect form: a sentence still quotes the watcher prompt as /sc:issue --claim <n> without --pipeline none, or says the claim starts a second agent.
command: git grep -n -E -e "issue --claim (<n>|\{n\}|\[1-9\])" -e "second, marked agent|second agent" -- docs/designs/issue-watcher.md docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
before:
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:287:| 5.4 Launchers | Start non-worker (not supervised) Claude sessions through `orca agent launch`: the `/sc:issue --claim` script (agent-less 
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:544:| A1b | Path B first hop: the watcher builds a 12-element `orca agent launch` with prompt `/sc:issue --claim <n>` in a configured checkout |
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:668:| Watcher prompt gate | an issue number | exactly `/sc:issue --claim <n>` (integer 1 to 999999999) as the only text after `--prompt`; otherw
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1074:7. **Watcher (`launch.py`).** `launch_argv` returns exactly 12 elements: `[orca, "agent", "launch", "--agent", "claude", "--worktree", "pat
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1416:| `<orca> agent launch --agent claude --worktree path:<dir> --surface terminal --prompt "/sc:issue --claim <n>" --json` (12 argv elements) 
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1577:| Claim helper (`orca_worktree.py`) | Every runtime outcome prints one JSON object and exits **0** (`emit`, `:186-189`, re-read); exit 2 on
docs/designs/issue-watcher.md:700:The prompt is built from the `int` held in the candidate's `DiscoveredIssue.number`, which `github.discover` produced with `type(v) is int and 1 <= v <= 999_999_999` (a `bool` 
coupled sites: the lines listed above; docs/designs/issue-watcher-setup.md is reserved to T18.
after the fix:
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1577:| Claim helper (`orca_worktree.py`) | Every runtime outcome prints one JSON object and exits **0** (`emit`, `:186-189`, re-read);
