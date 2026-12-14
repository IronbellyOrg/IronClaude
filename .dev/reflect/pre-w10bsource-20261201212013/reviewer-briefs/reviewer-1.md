## T1 card excerpt

(Persona: analyzer. Slice of /home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/reflect/pre-w10bsource-20261201212013/t1-card.md, "Deviations / risk register".)

- F5 [Medium]: plan Task 4 acceptance (plan line 75) uses `git diff --stat origin/integration -- src tests` printing nothing as the proof that no code changed. The branch tracks origin/integration, so any later fetch that moves integration makes this check fail without any local change.
- F6 [Medium]: Task 4 cites the merged pull request body (agent-written, source.md:69) as the evidence of an owner decision. The primary evidence is chat and is not in the repo; the task says so (plan line 70) but offers no second repo-visible record other than the closeout comment on issue 818 (2026-12-01T21:12:32Z, also agent-written).
- Risk: the plan writes a partial live-test record before the live test. Runbook section 8.5 (setup.md:266) says the record exists after the test passed and was committed. A partial file named exactly like the gate file could be read as the gate artifact. Mitigated by Task 1 (header says the test has not run) and by no code reading the file (repo grep: only docs name it).
- No regression candidates (docs-only plan).
- F1 [Medium] and F2 [Medium] from the qa slice also touch your area: fu1.md:18 is the sentence the owner is told to send (still containing "#<N>"), not a recorded acceptance; and source.md:80 says a "second approver" grep finds only the R19 and FU-6 rows, but the grep finds nothing.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T21:17Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-818 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-818

(Docs-only plan: codegraph is of little use. Read, Grep and Glob are enough. The full spec and plan are on disk and unchanged during the run; Read them in full first.)

### .dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/source.md:1-94
The spec under review (the plan's source). Read it.

### .dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/TASK-WF-w10BSource-20261201-211753.md:1-86
The plan under review. Read it.

### docs/designs/issue-watcher-setup.md:621-660
Runbook section 14.1.2 (permission-mode record) and 14.2 (permissions of the launched session). The verdict rule is lines 637 to 645, the pre-enable condition is line 660. Read it.

### docs/designs/issue-watcher-setup.md:264-268
```
### 8.5 The live-test record

The live test (follow-up FU-1, section 14) must have passed, and its record `docs/designs/issue-watcher-live-test.md` must be written and committed. The agent that runs the live test writes that file from what it observed, and you give your go and any acceptance in chat; you write no file. The implementation does not write it.
```

### docs/designs/issue-pipeline-fu1.md:14-18
```
## 2. Written acceptance the owner must give before the test

Copy this sentence into your own message, replace `<N>`, and send it before precondition a:

> I accept, for test issue #<N> only, that the plan-writing worker runs with permission checks off and with no launch-level guard (nothing blocks a commit, push, merge, GitHub write or /sc:implement), reading issue text that I wrote myself. This is separate from my 2026-11-14 acceptance of permission checks off.
```

### docs/designs/issue-pipeline-fu1.md:148-152
The record section: line 150 says the written acceptance "are given in chat"; line 152 starts `RECORDED: a argv ...`. Read it.

### src/superclaude/cli/issue_watch/launch.py:145-182
```
def launch_argv(orca, worktree, prompt) -> list[str]:  # 12 elements, no permission flag
    return [orca, "agent", "launch", "--agent", ORCA_AGENT, "--worktree", "path:" + str(worktree),
            "--surface", "terminal", "--prompt", prompt, "--json"]
def retry_argv(...):  # launch_argv with "--retry-launch", operation_id inserted before "--json" (14 elements)
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2012-2016
```
    text = f"Read .dev/issues/{number}/launch-prompt.md and follow it."
    argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]
    argv += [f"path:{wt}", "--surface", "terminal", "--prompt"]
    marked = argv + [f"[sc-launch:v1:{nonce}] {text}", "--json"]
    res = run(marked)
```

## Coverage slice

| Requirement | Task | Status | Grounding |
|-------------|------|--------|-----------|
| INF-009 verdict is exactly one of five values (source.md:20) | Task 1 | covered (ratio 1.0) | plan:30 |
| INF-010 never take a verdict from X (source.md:20) | Constraints | unmatched by task-only matcher; carried by plan:21 | plan:21 |
| INF-011 allow-dangerously is not bypass; never read environment (source.md:20) | Task 1 | covered | plan:34, 22 |
| INF-012 session id "unavailable" unless demonstrated (source.md:20) | Task 2 | unmatched (ratio 0.4444); plan:44 says session `unavailable` for row 1 only | plan:44 |
| INF-019 gate dropped by owner decision (source.md:68) | Task 4 | covered | plan:70 |
| INF-020 build no refusal or flag; R19 stays proposed (source.md:73) | Task 4 | covered | plan:70, 19 |
| INF-021 coordinator asks owner to amend issue text (source.md:84) | none carries it | matcher says Task 2 at 0.6364 (spurious) | plan has no task or constraint for it |
