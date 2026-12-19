0c7a99b52922973331c3a33111da818beb71069d
family=setup-claim-accuracy
defect form: the artifact states a workspace setting as part of the setup, but the live file no longer holds it
command: grep -n -i -E "theme|hasCompletedOnboarding|hasTrustDialogAccepted" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t2-pairing.md
coupled sites: any other line in t2-pairing.md that names the first-run settings
before:
47:The first try stopped on Claude Code's first-run screen ("Choose the text style"); `terminal wait` returned `satisfied: false` with `blockedReason: agent-interactive-prompt`. The workspace is a fresh home, so `~/.claude.json` had no theme and no onboarding flag. One-time setup on the workspace: `theme` set to `dark`, `hasCompletedOnboarding` set to `true`, and `projects["/tmp"].hasTrustDialogAccepted` set to `true` so the folder trust screen does not stop sessions in `/tmp/rt-*` scratch folders (the old file was kept as `~/.claude.json.pre-1478`).
after: (probe re-run) 1 hit line(s), 47 only
