5bfef8560d0b0fddcb47e18e0f04b3bf7d62cd83
family=unrunnable-standing-check
defect form: a verb named without the options it requires
search: grep -n -F -e 'superclaude coordinator-standing' src/superclaude/skills/sc-coordinator-protocol/SKILL.md
before:
58:2. After a restart or resume, first check that this session is the standing coordinator: `superclaude coordinator-standing decide` must report it as `keep`. A session listed under `extras`, or not matched to the standing record, reports to the person and does nothing else.
62:6. Then run the ownership report `superclaude coordinator-standing owned --repo <RepoName>`, record the result in the run note and report to the person the worktrees that are not under the Run.

coupled sites: the `owned` line of the same step (already carries --repo); WORKER-CONTRACT.md line 110 (not task-owned)
after:
58:2. After a restart or resume, first check that this session is the standing coordinator: `superclaude coordinator-standing decide --repo <RepoName> --worktree-path <Coordinator worktree> --terminals-json <file> --worktrees-json <file>` must report it as `keep`, where the two files hold the JSON replies of Orca's terminal list and worktree list. A session listed under `extras`, or not matched to the standing record, reports to the person and does nothing else.
62:6. Then run the ownership report `superclaude coordinator-standing owned --repo <RepoName>`, record the result in the run note and report to the person the worktrees that are not under the Run.
