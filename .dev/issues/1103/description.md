# Description given to /sc:issue --create

Project Filter on Sweep Command (mode feature; owner order 2026-12-02 in chat: "File and claim the feature --pipeline full --submit. Start with a quick brainstorm, move to workflow and design.")

Background (issue 1094, pull request 1100, merged 2026-12-02): the worker contract now has rule WC-19, a coordinator reads only its own project. It could only be written as wording for the sweep report, because the sweep command (`superclaude sweep run`, backing `/sc:sweep`, in `src/superclaude/cli/sweep/`) collects every worktree discovered on the host and reads transcript tails before the coordinator sees its report. Augment's review of pull request 1100 caught this ("whose collection reads all discovered worktrees and transcript data before report-row filtering").

Wanted: the sweep command gets a project filter, so that the collection itself reads only the project's own worktrees and sessions (by the worktree folder of the checkout given with `--root`, or by repo id), and a report holds no row, path or transcript text of another project. Keep the existing flags (`--run`, `--window`, `--root`, `--output`) and their meaning. A test with a fixture of two projects proves the filter: a worktree and a transcript of the second project are neither read nor listed. The filter is on by default for a coordinator's run; a deliberate host-wide read, if kept at all, needs an explicit flag and is out of the coordinator's allowed use (rule WC-19).

Owner order of work: start with a quick brainstorm of how to filter (before reading versus after, which identifier is reliable), then design, then workflow, then implement, then pr-submit (claim at level full with submit).

Related: issue 1094 (the rule and its wording), the Coder launch prompt note in `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md`, WC-19 in `src/superclaude/core/WORKER-CONTRACT.md`.
