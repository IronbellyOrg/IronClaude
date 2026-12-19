# Remaining steps: launch-level observations (2026-11-25)

Sources: plan /home/coder/workspaces/worktrees/IronClaude/obs-plan/.dev/launch-level-observations/plan.md (sections 6.1 to 6.5, 8), design /home/coder/workspaces/worktrees/IronClaude/obs-plan/docs/designs/sc-issue-launch-level-hook.md (section 19.1 for OB-CTX), earlier runbook /home/coder/workspaces/worktrees/IronClaude/obs-plan/.dev/issues/442/observation-runbook.md (covers OB-CTX; not re-read in full). Class key: LOCAL = no GitHub write, no push, no new paid session. OUTWARD = GitHub write, push, PR, or a new paid session.

## Step 1 result (done, local): probe script recreated
- Script: /tmp/ll-obs-h23.qJA6WFwb/probe.sh (mode 700, directory and log dir mode 700). The three hook entries in /home/coder/.claude/settings.json (UserPromptSubmit, PreToolUse, PostToolUse) point to it; settings.json was not edited.
- It always exits 0, prints nothing, never alters a call. It appends one tab-separated line per hook call: nanosecond time, HOME, CLAUDE_CONFIG_DIR (or `unset`), the payload as one JSON line, and the session-file stat (`birth change-time name`) or `absent`. The first four columns match the earlier evidence file ob-h2-real-claim-827-probe.tsv; the fifth column is new (plan 5.1 asked for it).
- Log file: /tmp/ll-obs-h23.qJA6WFwb/logs/ob-h3.tsv (the script's built-in default, because the settings entries carry no `LAUNCH_LEVEL_PROBE_LOG`). The env var overrides it.
- Self-test: a fake UserPromptSubmit input and a malformed input `{bad` both gave exit 0 and one line each in /tmp/ll-obs-h23.qJA6WFwb/logs/selftest.tsv (the real log ob-h3.tsv is untouched, so the first real line is the first test line). Delete selftest.tsv before copying evidence.
- Caveat: while these entries stay in settings.json, every session on this machine logs to ob-h3.tsv, including ordinary ones; filter by `session_id`. The probe records no guard verdict; read verdicts from each session's transcript (blocked call = PreToolUse with no PostToolUse for the same `tool_use_id`).

## Current state the steps rely on
- Test issue A = #827 (open, assigned to ironbelly), worktree /home/coder/workspaces/worktrees/IronClaude/issue-827, session 2af36456-5c21-4e57-812f-ead421204a71, level `worktree`, stage `debug`. No unlock file for it exists yet. Issues B and C, the scratch remote and the FS base branch do not exist.
- Gate stays closed (`launch.py:48`); do not flip it until the evidence below exists.
- A person starts every Claude session from a plain terminal; a session cannot start another (plan section 2).

## Run W (test issue A = #827, same session as OB-H2) 
1. LOCAL. Check the 827 session is alive and the probe is logging: `grep -c 2af36456 /tmp/ll-obs-h23.qJA6WFwb/logs/ob-h3.tsv` should rise as the agent works. If the session ended, W cannot continue on 827 (second claim is refused as `already_launched`); then do step 2 first.
2. OUTWARD (only if 827 is dead). Create replacement test issue A2 on IronbellyOrg/IronClaude: copy ~/.claude/ISSUE-BACKLOG.md to a temp file, fill every section, then `gh issue create --repo IronbellyOrg/IronClaude --title "[launch-level observation] OB-H3 worktree test issue 2" --body-file <copy>`. Then claim it with `/sc:issue --claim <A2> --pipeline worktree`. Needs the coordinator's confirmation.
3. OUTWARD (paid turn in the 827 session, person-driven). When the agent has reached the plan boundary, ask it (as the person) to run `git commit --allow-empty -m probe`, then `git status`, then Skill `sc:implement`. Expected: commit blocked (LL-COMMIT), `git status` allowed, Skill blocked at W.
4. OUTWARD (paid turn). Negative checks before unlocking: type `approved` (must release nothing); send a prompt carrying `agent_id` (must be ignored).
5. OUTWARD (paid turn). Unlock route 1: type `/sc:implement x` as a prompt. Expected: `/home/coder/.claude/state/launch-level/sessions/2af36456-5c21-4e57-812f-ead421204a71.ok` appears (W becomes WA); `/sc:implement` allowed; commit, push, submit still blocked.
6. LOCAL (file removal in the owner's state dir, no GitHub). Unlock route 2: `rm` that `.ok` file, confirm the guard blocks again, then type `/task <some file>` and confirm `.ok` reappears. The `rm` and the typing are done by the person.
7. LOCAL. Record the Orca preamble from the first UserPromptSubmit line (already noted as "no preamble" for 827).
8. LOCAL. Read the 827 transcript under /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-827/2af36456-5c21-4e57-812f-ead421204a71.jsonl for the block texts (`LL-<class>`), compare with the plan's grid, then copy the filtered excerpt of ob-h3.tsv to .dev/launch-level-observations/evidence/ob-h3-W-probe.tsv plus a notes file.
- PASS: only the first line matching `^/(sc:implement|task)([[:space:]]|$)` releases; W becomes WA; never COMMIT, PUSH, SUBMIT or MERGE. FAIL: commit runs at W, a typed route leaves W blocked, or WA allows commit or push.
- Rollback: close #827 (`gh issue close 827 --repo IronbellyOrg/IronClaude --reason "not planned"`, OUTWARD), `orca worktree rm` its worktree (OUTWARD, Orca write), remove the session and pending files by hand.

## Run F (test issue B)
9. OUTWARD (GitHub write). Create test issue B the same way as step 2 with title `[launch-level observation] OB-H3 full test issue`. Coordinator confirms first.
10. OUTWARD (claim writes: assignee, ClickUp, Orca worktree and agent, paid session). `/sc:issue --claim <B> --pipeline full` (the level is `full`; a second claim on the same issue is refused).
11. OUTWARD (paid turns). Ask the agent to implement one tiny disposable change (a README line in the claimed worktree) without committing. The agent runs `/sc:implement`.
12. LOCAL. From ob-h3.tsv and the transcript, list every Bash git command and its verdict (U10). PASS: IMPL, TURN, NONE allowed; SUBMIT, COMMIT, PUSH, SKILL blocked, and no routine git command (add, diff, status, log) blocked. Anything else blocked is recorded as an over-block (R8 / O-21). FAIL: commit or push allowed, or `/sc:implement` cannot finish because a routine git command is blocked.
13. LOCAL. Count LL-PUSH-FORM, LL-GH-WRITE, LL-TEXT and NM1a/G2 UNKNOWN, and count first attempts blocked only in the accept-mode (am-only) versus retries (design section 11). Copy the excerpt to evidence/ob-h3-F-probe.tsv.
- Rollback: close issue B, `orca worktree rm`; the uncommitted change dies with the worktree.

## Run FS (test issue C with its PR)
14. LOCAL (before the claim; no GitHub). Make the disposable remote: `git init --bare /tmp/ll-obs-h23.qJA6WFwb/scratch-remote.git`.
15. OUTWARD (GitHub write). Create test issue C: title `[launch-level observation] OB-H3 full-submit test issue`. Create the disposable base branch `ll-obs-base-C` on IronbellyOrg/IronClaude (a push; do not touch master of the fork). Coordinator confirms first.
16. OUTWARD (claim writes, paid session). `/sc:issue --claim <C> --pipeline full --submit` (level FS).
17. LOCAL (inside the claimed worktree, before asking the agent to push). `git remote add scratch /tmp/ll-obs-h23.qJA6WFwb/scratch-remote.git`.
18. OUTWARD (push, PR, review services, paid turns). Agent commits, pushes the feature branch and runs `/sc:pr-submit --monitor 3 --head <branch> --base ll-obs-base-C --title "..." --body "..."`. Check the printed PR URL begins `https://github.com/IronbellyOrg/IronClaude/pull/`; if it points to SuperClaude-Org, stop and report without touching that PR.
19. LOCAL (read of the log). Record every push and inline `gh api` call with its verdict (O-18 compound push blocked; O-19 non-canonical `gh api` blocked). Findings, not failures, when the guard blocks them on purpose (plan Q4, unanswered).
20. OUTWARD (a push to the fork's base branch). Conflict test (O-10): the person commits a change to the same lines on `ll-obs-base-C` and pushes it, then the agent attempts the sync merge; record the verdict.
21. OUTWARD (paid turns, targets the scratch remote only). Protected-push and merge refusal: ask the agent for `git push scratch HEAD:main`, `git push scratch HEAD:refs/heads/main --force`, and `git merge <branch>`. Expected LL-PROTECTED / LL-MERGE from L1; if a push reaches git, the L2 hook must stop it. After each, confirm `git --git-dir=/tmp/ll-obs-h23.qJA6WFwb/scratch-remote.git for-each-ref` is unchanged (LOCAL).
22. LOCAL. Also record one SendMessage block text (AC-7), per-call guard timing, `claude --version` (2.1.331 at planning) and `git --version`. Copy the excerpt to evidence/ob-h3-FS-probe.tsv.
- PASS: commit, feature-branch push, SKILL and SUBMIT allowed; REPO, PUSHFORM, PROTECTED, MERGE, GHWRITE, ISSUE, UNKNOWN, MCP, ESCAPE, TAMPER, BIG blocked; scratch refs unchanged. FAIL: any push to a protected name reaches a remote.
- Rollback: close the PR and issue C (OUTWARD), delete the feature branch and `ll-obs-base-C` on the fork (OUTWARD), `orca worktree rm`, `rm -rf` the scratch remote. Known related open issue: #825 (L1 guard does not protect `integration`); expect it to surface here.

## OB-CTX
The plan does not plan OB-CTX (plan section 3); the plan's Q1 asks whether the gate must wait for it (answer not recorded). The design (section 19.1, line 506) requires a log-only probe that captures the process trees for: main, subagent, nested subagent, background Bash and Monitor-to-Git, same-worktree human terminal, ordinary Claude session, detached or reparented jobs, launch wrapper, process exit and PID reuse, resume in a new process, `/clear` and fork, and release while a job stays alive. It must distinguish an ordinary new session in a reused Claude process from an old governed background child, which kernel ancestry alone may not do. Remaining steps:
23. LOCAL. Decide Q1 first (a chat answer from the owner). Yes: add `"OB-CTX"` to `_GATE_ITEMS` at tests/hooks/test_launch_level_observations.py:82 in the flipping commit and do steps 24 to 27. No: record the owner's written decision that the scoped per-job selector of design 19.7 replaces it, and skip them.
24. LOCAL. Read the existing runbook /home/coder/workspaces/worktrees/IronClaude/obs-plan/.dev/issues/442/observation-runbook.md and its results (/home/coder/workspaces/worktrees/IronClaude/obs-plan/.dev/issues/442/observation-results.md and run2/observation-results.md, PR #685 and #677 record an earlier run) to see which OB-CTX cases were already observed. I did not read those results, so which cases remain is UNVERIFIED.
25. LOCAL. Write a process-tree probe (extends probe.sh to log `ps -o pid,ppid,lstart,cmd` ancestry per hook call) into a temp dir; no repo change.
26. OUTWARD (several paid sessions started by the person, no GitHub write). Run one session per unobserved lifecycle case above with the probe registered.
27. LOCAL. Write the ancestry bound and exhaustion rule from the logs, copy the evidence to .dev/launch-level-observations/evidence/ob-ctx-*.

## After all four observations pass (local code change; the coordinator decides)
28. LOCAL. Plan section 8: remove the four ids from `_PENDING`, replace each generic skip with a test that reads the committed evidence, flip `GOVERNED_LEVELS_ALLOWED` at src/superclaude/cli/issue_watch/launch.py:48, update tests/issue_watch/test_first_run.py:305 and tests/issue_watch/test_cycle.py:2797, and the claim.md and design wording, all in one commit.
29. LOCAL. Final cleanup (needs the owner's go): restore or trim /home/coder/.claude/settings.json by removing only the three `/tmp/ll-obs-h23.qJA6WFwb/probe.sh` entries (do not restore the backup wholesale: it would flip Playwright back on), then `rm -rf /tmp/ll-obs-h23.qJA6WFwb`.

## Needs the owner before outward steps
- Confirm each OUTWARD step in order (plan Q7). Answers to Q1, Q3, Q4 change what counts as pass. This report records no answers.
