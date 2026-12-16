# Wave 1.5 Branch C: semantic restrictions (returned by troubleshoot-analyst, persisted on receipt)

degraded: false (augment on IronbellyOrg/Coder main; installed script read locally because the Coder checkout lacks it; contract test augment-only)

```json
[
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 4, "quoted_text": "# what is missing, and it never touches a project that already has a coordinator.", "applies_to": "coordinator_count; start_or_resume"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 17, "quoted_text": "#      `orca agent launch`, but only after it has been missing for COORD_GRACE_SECS (default 600, so several runs):", "applies_to": "start_or_resume"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 18, "quoted_text": "#      after a workspace restart Orca may reopen the old tab itself, and an immediate launch would give a second", "applies_to": "start_or_resume; coordinator_count"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 19, "quoted_text": "#      session. The terminal list is read again right before the launch. More than one connected session is", "applies_to": "start_or_resume; coordinator_count"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 20, "quoted_text": "#      logged as a warning and nothing is started.", "applies_to": "coordinator_count; close_extras"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 24, "quoted_text": "# Runs from cron every 5 minutes (own flock, own log) and once at boot. COORD_WAIT_SECS makes it wait that long", "applies_to": "start_or_resume"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 125, "quoted_text": "[ \"${n}\" -le 1 ] || log \"${name}: WARN ${n} connected Claude sessions in the Coordinator worktree; none started, close the extras by hand\"", "applies_to": "coordinator_count; close_extras"},
  {"source_file": "/usr/local/bin/coordinator-ensure", "file_line": 129, "quoted_text": "# would give a second one, so a missing session must stay missing for COORD_GRACE_SECS (several runs) first.", "applies_to": "start_or_resume"},
  {"source_file": "IronbellyOrg/Coder main .github/contract-tests/test-82-coordinator-ensure.sh (augment-only)", "file_line": 7, "quoted_text": "#     refs/heads/Coordinator, origin equal to the project's, nothing pushed; a second run makes no Orca create/launch call", "applies_to": "start_or_resume; coordinator_count"},
  {"source_file": "IronbellyOrg/Coder main .github/contract-tests/test-82-coordinator-ensure.sh (augment-only)", "file_line": 10, "quoted_text": "#   - Coordinator worktree but no connected Claude terminal: one `agent launch`, no create; then a run changes nothing", "applies_to": "start_or_resume"},
  {"source_file": "/home/coder/.claude/WORKER-CONTRACT.md", "file_line": 103, "quoted_text": "After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`.", "applies_to": "start_or_resume"},
  {"source_file": "/home/coder/.claude/WORKER-CONTRACT.md", "file_line": 326, "quoted_text": "it never uses the terminal close command, closeout does not either, and the order is the exception named in the opening sentence of the Post-merge finish duty.", "applies_to": "close_extras"},
  {"source_file": "/home/coder/.claude/WORKER-CONTRACT.md", "file_line": 373, "quoted_text": "It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. ...", "applies_to": "wake_cron"},
  {"source_file": "/home/coder/.claude/WORKER-CONTRACT.md", "file_line": 386, "quoted_text": "- A coordinator MUST ignore a foreign session: it MUST NOT monitor it, relay for it, resume it or start it.", "applies_to": "start_or_resume; close_extras"},
  {"source_file": "/home/coder/.claude/WORKER-CONTRACT.md", "file_line": 431, "quoted_text": "Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down.", "applies_to": "coordinator_count; start_or_resume"},
  {"source_file": "/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/coordinator-never-stop-polling.md", "file_line": 15, "quoted_text": "Keep a recurring CronCreate sweep (every ~10 minutes, off-minute) ...", "applies_to": "wake_cron"},
  {"source_file": "/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/orca-restart-only-when-all-work-done.md", "file_line": 11, "quoted_text": "Owner 2026-12-02, in chat: \"We restart once all work is done. Stop asking me about that.\"", "applies_to": "start_or_resume"}
]
```

Full 26-row list returned by the branch also includes script lines 2, 7, 8, 16, 41 and WORKER-CONTRACT.md lines 83, 156, and memory close-finished-worker-terminals.md:15. Branch notes: only one "one coordinator per project" rule (WORKER-CONTRACT.md:431); the script's two guards are the 600 s grace and the pre-launch re-read; extras are only logged, "close the extras by hand"; no rule limits how many sessions may run the same wake check.

<!-- provenance: carried unchanged from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/wave1_5-branch-C.md (prior run of the same symptom, 2026-12-15T14:11Z to 14:18Z, written by the Coordinator session). Not re-dispatched in this run; script line citations spot-checked against /usr/local/bin/coordinator-ensure on 2026-12-15T15:03Z. -->
