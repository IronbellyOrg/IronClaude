# Tier 1 observation

Captured 2026-12-15T14:11:48Z (date -u in this run) on the IronClaude workspace (this host). The reported symptom is on a different Coder workspace (projects shrapnel-gameUE and NeonGitAnalysis), seen only through the owner's screenshot; that workspace is not reachable from here.

## O1. The reported symptom (screenshot, other workspace)

- Orca sidebar, group "Coordinator": four Claude sessions with ccsession labels `Coordinator-1213-200…` (1d ago), `Coordinator-1211-1930…` (24m ago), `Coordinator-1213-200…` (23m ago), `Coordinator-1212-030…` (16m ago). The labels carry the creation date and time (MMDD-HHMM), so they were created on Dec 11, Dec 12 and Dec 13, not at the same restart.
- The visible session shows "Running scheduled task (Dec 13 2:16pm)", "(Dec 13 2:46pm)", then "(Dec 15 1:46pm)", each a wake check with the same text ("nothing changed ... None until the issue watcher claims an issue for shrapnel-gameUE"). The Dec 15 one says "after a pause of about 47 hours".
- The NeonGitAnalysis project below has one session renamed `COORD-NeonGitAnal…`.

## O2. Cron on this host (`crontab -l`, run 2026-12-15T14:09:43Z)

```
*/5 * * * * /usr/bin/flock -n /home/coder/.aidev/coordinator-ensure.lock /usr/local/bin/coordinator-ensure >> /home/coder/.aidev/logs/coordinator-ensure.log 2>&1
```

## O3. Script identity

`sha256sum` of `/usr/local/bin/coordinator-ensure` and of `IronbellyOrg/Coder` `templates/VSCode-AIDev02/image/bin/coordinator-ensure` (fetched with `gh api .../contents/...`): both start `4241e74fef30a926`; `diff` printed nothing. The installed script is the template's current script.

## O4. coordinator-ensure log on this host, launches and waits (grep of `/home/coder/.aidev/logs/coordinator-ensure.log` and `.log.1`)

```
2026-12-09T07:04:26Z IronClaude: no connected session for 0s; waiting 600s ...
2026-12-09T07:15:02Z IronClaude: no running coordinator session; starting one
2026-12-09T20:49:23Z IronClaude: no connected session for 0s; waiting 600s ...
2026-12-09T21:00:03Z IronClaude: no running coordinator session; starting one
2026-12-09T22:21:23Z IronClaude: no connected session for 0s; ...   (no launch followed)
2026-12-10T02:03:54Z IronClaude: no connected session for 0s; ...   (no launch followed)
2026-12-13T20:25:29Z IronClaude: no connected session for 0s; waiting 600s ...
2026-12-13T20:40:02Z IronClaude: no running coordinator session; starting one
```

The same pattern runs for Coder, IronOrca, Ironeye and Ironbrain in the same runs ("starting one" count: 74 lines in `.log.1`, 20 in `.log`, all projects).

## O5. Connected Claude sessions counted in the IronClaude Coordinator worktree, per run (derived from the same log: "WARN n connected" lines, "ok" = 1)

```
2026-12-13T11:05 4
2026-12-13T20:25 0    (restart; grace starts)
2026-12-13T20:45 1    (the session started at 20:40)
2026-12-13T22:45 2
2026-12-14T00:35 3
2026-12-14T01:55 5
2026-12-14T16:40 22
2026-12-14T21:20 18
2026-12-14T21:25 1    (extras closed by hand)
```

Earlier: `2026-12-07T18 3`, `2026-12-07T22 5`, `2026-12-08T19 2`, `2026-12-09T22 3`, `2026-12-10T07 5` (hourly samples). Every WARN line reads "WARN n connected Claude sessions in the Coordinator worktree; none started, close the extras by hand".

## O6. Current Orca terminals in Coordinator worktrees (`orca-ide terminal list --json`, this run)

```
IronClaude/Coordinator  claude true  Coordinator-1213-204041-06d1
Coder/Coordinator       claude true  Coordinator-1213-204118-2eb8
IronOrca/Coordinator    claude true  Coordinator-1213-204156-7ad4
Ironeye/Coordinator     claude true  Coordinator-1213-204235-0a09
Ironbrain/Coordinator   claude true  Coordinator-1213-204311-66e2
```

The label times 20:40:41 to 20:43:11 match the 2026-12-13T20:40 launch run (one project after another, about 37 s each).

## O7. The wake prompts are session crons

`CronList` in this coordinator session: two recurring `[session-only]` jobs (the IronClaude wake at minutes 7 and 37, and the release monitor). Each coordinator session arms its own wake job; a second coordinator session in the same project arms a second, identical one.

## O8. Reproducer

No repro run: the failing workspace is not reachable from here (OBSERVE-VIA nobody for it). This host runs the same script and shows the same pattern in its log (O4, O5).

## O9. Orca keeps agent-resume records per terminal tab (`orca-ide skills get orca-cli`, lines 222-224 of its output, this run)

"Use `terminal close --worktree <selector> --all` to stop every terminal process in exactly that workspace and durably remove its terminal tabs, layouts, and agent-resume records." / "Use workspace Sleep, not close, when the terminals and agent sessions should resume later."

So a saved Claude tab keeps a resume record until it is closed, and Orca resumes that agent session when the tab comes back. When the tab comes back after a workspace restart (at boot, or when the Orca client next attaches) is not stated: UNVERIFIED.

## O10. Claude session files of the IronClaude Coordinator worktree, active after the 2026-12-13T20:25 restart

Command (this run): for each `*.jsonl` in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/` modified after 2026-12-13 20:00, the first `"timestamp"` in the file and the first timestamp at or after 2026-12-13T20:25.

```
2471fb62 first=2026-12-13T20:40:43Z  first-after-boot=2026-12-13T20:40:43Z   (new: the coordinator-ensure launch of 20:40, this session)
5aea13b8 first=2026-12-09T22:56:06Z  first-after-boot=2026-12-13T22:41:18Z   (old session resumed)
ebb78f4f first=2026-12-14T00:33:20Z  first-after-boot=2026-12-14T00:33:20Z   (new, 14 lines)
7e40406f first=2026-12-13T03:05:16Z  first-after-boot=2026-12-14T01:53:03Z   (old session resumed)
4012d9d6 first=2026-12-11T18:08:38Z  first-after-boot=2026-12-14T01:53:07Z   (old session resumed)
91622ea9 first=2026-12-09T21:00:47Z  first-after-boot=2026-12-14T16:39:20.285Z (old; created 44 s after the coordinator-ensure launch of 2026-12-09T21:00:03Z)
8b7ede81 first=2026-12-07T06:55:41Z  first-after-boot=2026-12-14T16:39:20.303Z (old session resumed)
e6c99219 first=2026-12-09T07:15:45Z  first-after-boot=2026-12-14T16:39:20.599Z (old; created 43 s after the coordinator-ensure launch of 2026-12-09T07:15:02Z)
```

These line up with the O5 count changes: 22:45 -> 2 (5aea13b8 resumed 22:41), 00:35 -> 3 (ebb78f4f), 01:55 -> 5 (7e40406f and 4012d9d6 resumed 01:53), 16:40 -> 22 (three sessions resumed in the same second, 16:39:20, which looks like a bulk tab restore, not one-by-one clicks). Two of the resumed sessions are earlier coordinator-ensure launches (Dec 9 07:15 and Dec 9 21:00). The other connected terminals behind the count of 22 have no new session-file entries in this folder; what they were is not known.
