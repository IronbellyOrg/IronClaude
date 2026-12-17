539e5d0bc2f146b8e813a939f16fb1b23aa4df02
A1 r1-1 F1.1 note src/superclaude/cli/coord_standing/owned.py:65 ac=scope n,n,n,n the Run lookup (bind_run, discover_project_run) runs through the sweep and ask-net read policies, not OWNED_ORCA; the module text says so and the task forbids editing those policies
A1 r1-1 F1.2 note src/superclaude/cli/coord_standing/owned.py:72 ac=scope n,n,n,n worktree list is called without --limit like the sweep ledger does; a cut list (truncated true) makes the command exit 3, never a wrong report
