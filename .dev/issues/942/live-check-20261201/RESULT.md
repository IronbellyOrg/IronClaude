# Live check result, issue 942 (run by the coordinator, 2026-12-01)

- Date, run and versions: 2026-12-01 08:21Z to 08:27Z, Run run_194a4f5c4a71, Claude Code 2.1.333, Orca 1.4.245-aidev02, the worktree step from the merged PR 966 (orca_worktree.py of the issue-942 worktree).
- Saved files in this folder: startup-read-99001.raw.json (prepared), startup-read-99002.raw.json (control), after-turn-read-99001.raw.json (prepared), after-turn-read-99002.raw.json (control), first-read-*.raw.json (the ccsession name question screen, before Enter), handle-*.txt, *.time.
- Setup: issue-99001 prepared by the worktree step (settings.local.json holds promptSuggestionEnabled false and env CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION "false"); issue-99002 the control (settings.local.json deleted). Agents launched with orca agent launch, no prompt; the ccsession name question was answered with Enter; reads taken 08:25:06Z.
- Startup read, prepared: a bare input row (nothing after the prompt mark).
- Startup read, control: input row showed the placeholder text: Try "create a util logging.py that..." (the startup example, as in capture D1).
- After one two-command turn (pwd, then date -u; read after 75 s): prepared bare; control also bare.
- Outcome: the startup half passes (prepared bare, control shows text). The next-prompt half is "next-prompt suggestion not exercised": the control's second read shows no text, so that read proves nothing (as in capture D2).
- Which switch mattered: not separated by this run (both switches were present in the prepared worktree). The startup example is removed by the pair.
- Limits: one run, one Claude Code version, short turn; the suggestion after a longer multi-step turn was not produced in the control.
