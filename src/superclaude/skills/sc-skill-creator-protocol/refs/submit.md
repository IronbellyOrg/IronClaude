Loaded in waves 6 (Commit and push) and 7 (Pull request) of `/sc:skill-creator`, and only then; read it when the session reaches wave 6 and keep it for wave 7.

Waves 6 and 7 publish what the build made: wave 6 stages, commits and pushes the approved files on the feature branch, and wave 7 opens the pull request on the fork and arms the review monitor of `/sc:pr-submit`. They are waves of their own because they are the only waves that write outside the run folder and the working tree, and every one of those writes must be a plain, visible command with every value written out. Every decision (what may be committed, whether the plan gate passed, whether the push is needed, which pull request call to make) is a verb of `scripts/creator.sh`; the session runs the verb, reads its one stdout line and acts on it. From the moment `intake.md` read `Status: complete` nothing in these waves asks the person anything: only a real failure stops the run.

## Who can continue the run

Workers may invoke this command. The session applies its existing brief, launch rules and worker contract before each action, including the effects of a nested call. Invocation, nesting and a successful review grant no rights. The ordinary authorized session continues end to end. A narrow end-of-task local commit grant does not authorize this chain's staging, commit or push. A governed worker with Full Submit approval may continue for its own approved issue on its recorded branch, after the plan gate and within the limits of its one authorized submission and review. No grant passes to another session.

Apply this rule before wave 5 (attended Implement stages `.dev/tasks` itself, so a worker that may not stage hands over there) and again before wave 6. Before any staging, commit, push, review or submission that the worker may not perform, the worker yields exclusive use and hands the original invocation, the checkout and branch, the run folder, the last proof, the plan and ledger if present, and the next action to the already authorized coordinator through the existing reporting route. The coordinator reads those files and continues the same run under its own authority, not a new intake. There is no permission request, no worker flag, no dispatch inside the command, no guard bypass and no routine pause. If no authorized continuation is available or the transfer fails, stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line. A transfer alone is not completion.

## Inputs

- `<run>/baseline.txt`, every build record, the package ledger `progress.md` and its last `FINAL:` record, the working tree status and the index, as `scripts/creator.sh` reads them.
- `<run>/stage.txt`, `<run>/commit.md` and `<run>/gate.json`, which only `scripts/creator.sh` writes; the session never edits them.
- For wave 7: the spec's `## In plain words` text, `<run>/commit.md`, the package id, the pull request lookup, and every `monitor-run-<N>.jsonl` log of the run's `<run>/pr-submit*/` folders and of pr-submit's default folders `.dev/pr-monitor/pr-<N>-*/`.
- `<run>` is the run folder `.dev/skill-creator/<key>/`; `<key>` is the twelve hex characters of its name; `<id>` is the plan id saved by wave 4.

## The four git lines

These are the only four lines in the creator that write to git. They stand alone in one block so the launch-level guard can read each one. Each is run as its own Bash call, with every path and value written out: no variable, no glob, no force option and no `--no-verify`. Where the block shows an angle-bracket word, the session writes the real value in its place: `<each path of the stage list, written out>` stands for the paths of the `stage:` list of `<run>/stage.txt`, one after the other, and `<branch>` stands for the `branch:` line of `<run>/commit.md`.

```bash
git add .dev/tasks
git add -- <each path of the stage list, written out>
git commit --only -m "feat: add /sc:<x> command and sc-<x>-protocol skill" -m "Skill-creator-run: <key>" -- <each path of the stage list, written out>
git push -u origin <branch>
```

The closing lines that the session's own instructions require for a commit message go in as a further `-m` value when the session runs the commit line. The block above stays as it is.

What the first line does: it stages all of `.dev/tasks`, the repository rule, so every other package under it is staged here and never committed. What the third line does: `--only` records the current content of exactly the listed paths and disregards anything else already staged, so the commit holds only the stage list; the other packages and the person's own staged files stay staged and are not committed.

## Procedure

### Wave 6: commit and push

A rerun that finds `<run>/commit.md` with a commit id skips steps 1 to 4.

1. `scripts/creator.sh stage-plan --run <run> --plan-id <id> --key <key>` writes `<run>/stage.txt` and prints one line. `stage-plan: ok stage=<n> left_out=<m>` goes on. `stage-plan: adopt <40-hex>` means the stage list is empty and the HEAD commit message already holds the line `Skill-creator-run: <key>` (a rerun after a commit whose `commit.md` was not written); go to step 4 with the adopt form. `stage-plan: refused E-SKC-OWNERSHIP <stretch> <path>...` stops the run: it also wrote `<run>/conflict.md`, and the stop prints a fourth line, the recovery line below. `stage-plan: refused E-SKC-COMMIT <nothing_to_commit|outside_repo|unsafe_path> ...` stops the run with that code (`unsafe_path`: a file to be committed has a name that cannot be typed into the git lines as it is). The script stages nothing.
2. On `ok`, run `scripts/creator.sh stage-guard --run <run> --at commit`. It checks `.dev/tasks/` and the approved set for a path that is staged only in part. `stage-guard: refused E-SKC-PARTIAL-STAGE <path>...` stops the run before any git line: the person's partly staged version stays exactly as it was, and the stop names each path and says to commit, stage in full or unstage it by hand, then rerun the same line.
3. On `stage-guard: ok`, run the first three git lines of the block above, in order, each as its own Bash call: stage all of `.dev/tasks`; stage each path of the stage list; commit those paths. A failed stage or commit (for example a hook refused it) stops `E-SKC-COMMIT`: what the staging lines added stays staged and the person's work is untouched. Never force, never skip a hook.
4. `scripts/creator.sh record-commit --run <run> --key <key>` (with `--adopt` after an `adopt` line) checks that the branch is the one `preflight.md` recorded, that the only parent of HEAD is the saved baseline commit, that the HEAD message holds the `Skill-creator-run: <key>` line and that the commit's own file list equals the stage list. It writes `<run>/commit.md` with `plan gate: not run` and `pushed: no`, and prints `record-commit: ok <40-hex>`, else `record-commit: refused E-SKC-COMMIT ...` (stop).
5. `scripts/creator.sh gate --run <run>` runs the plan gate of the workflow skill and keeps its JSON in `<run>/gate.json`. It prints `gate: ok` and sets `plan gate: ok`, or `gate: refused E-SKC-PLAN-GATE` and sets `plan gate: refused`; name each refused package id and its code from `gate.json` in the stop, and say that a failed package of an earlier wave 4 attempt is the common cause: archive it, then rerun. A rerun whose `commit.md` already says `ok` prints `gate: kept`.
6. `scripts/creator.sh push-check --run <run>` needs `plan gate: ok`. It refuses `E-SKC-PUSH` with `branch_moved`, `commit_gone` or `head_moved` when the current branch is not the recorded one, a branch named by a role of the roles file or by the shared protected-branch list, or HEAD is not the recorded commit. It prints `push-check: done` when the remote already holds the recorded commit, else `push-check: needed <branch>`. A failed read also prints `needed`: pushing a commit the remote already has changes nothing.
7. On `needed`, run the fourth git line of the block as its own command with the branch name written out. It is the one form the launch-level guard accepts; never a force push; it pushes only the current feature branch. A failed push stops `E-SKC-PUSH` with `pushed: no`: the commit stays local, and a rerun after the person restores the recorded branch and commit pushes it.
8. `scripts/creator.sh record-push --run <run>` reads the remote tip again. Equal to `commit:` it sets `pushed: yes` and prints `record-push: ok`; otherwise `record-push: refused E-SKC-PUSH not_on_origin`.

An `E-SKC-OWNERSHIP` stop prints the three stop lines and then this fourth line: `Recovery: read <run>/conflict.md and inspect with the git diff lines it lists (they only read); preserve your changes separately and restore the last verified state of each affected file before rerunning the same /sc:skill-creator line. For an unfinished task without an end record, use its verified start state so Implement can redo the work. If that state cannot be established, do not guess.` Nothing is reverted, reset, stashed, staged or committed by the run, and no flag publishes a path of uncertain ownership.

The approved set that `stage-plan` computes is every path in the `files=` field of the latest `complete` record of each task of the package ledger, plus every path under this run's package folder (except an entry added to the index and then removed from the tree by the archive move), minus every `.claude/` path other than `.claude/settings.json`, every path under `.dev/skill-creator/` and any path that is absolute, holds `..` or leaves the repository. Everything else the status lists is left out and named in `left out:` of `commit.md` with its reason (`before the run`, `during the run`, `not approved`, or `other package: staged, not committed`); the person's own work is never committed.

### Wave 7: pull request

1. `scripts/creator.sh pr-lookup --run <run>` prints one line. It takes no base argument: it reads the development role of `.github/branch-roles.conf` itself. It makes one read-only pull request list read for `origin`'s `owner/repo`, the head branch of `commit.md` and that base, all states included, and never creates, writes or guesses. Its lines:
   - `pr: done <N> <url>`: the newest `<run>/pr-submit*/` folder holds a log whose last terminal event is `terminal_clean`; wave 7 is finished (the URL is `#<N>` when the read fails).
   - `pr: done <N> <url> person-run=<log path>`: a recorded failure was followed by exactly one later person-run log that passes the identification rule below and ends `terminal_clean`.
   - `pr: resume <log path>`: a log with no terminal event.
   - `pr: create <F>`: no pull request exists for the branch.
   - `pr: attach <N> <F>`: one open pull request for the branch and no run log of that number anywhere the creator reads (the lost-create case).
   - `pr: refused E-SKC-PR-LOOKUP <reason>`: the read failed (`read_failed`), more than one pull request or log was found (`ambiguous`, `ambiguous_log`), the one found differs in head, base, repository or fork flag (`mismatch`), or it is closed or merged (`closed <state>`). No pull request is created or attached; name what was found and say what the person checks before the rerun.
   - `pr: refused E-SKC-STEP-FAILED <status> reason=<recorded reason or none> [<detail>]`: a recorded failure with no passing person-run log. No call is made; print the stop with its `Recovery:` line (table below).
   `<F>` is the next free `<run>/pr-submit-<k>/` folder.
2. Make the one call that line gives. Every form carries `--monitor 3`, or resumes a log pr-submit wrote at that level, so the review monitor is armed in every case. `<development-branch>` is the value `git config -f .github/branch-roles.conf --get roles.development` prints, and `<branch>` is the `branch:` line of `<run>/commit.md`; write both out.

   ```text
   Skill sc:pr-submit-protocol --monitor 3 --base <development-branch> --head <branch> --title "<title>" --body "<body>" --output-dir <F>
   Skill sc:pr-submit-protocol --monitor 3 --pr <N> --output-dir <F>
   Skill sc:pr-submit-protocol --resume <log>
   ```

   The first form follows `pr: create <F>`, the second `pr: attach <N> <F>` (and only that line), the third `pr: resume <log>`. No other form exists: there is no retry form, no round option and no way to start a new review of a pull request whose review already ended without a clean result. `--output-dir` keeps the run log inside the run folder. The pr-submit skill runs the plan gate again before it creates a pull request or attaches to one; the wave 6 gate has already run, so a refused package was never pushed.
3. After the call returns, run `scripts/creator.sh wave-check --run <run> --wave 7`. `wave-check: ok 7` means the last terminal event of the log is `terminal_clean`; run `pr-lookup` once more for the `pr: done <N> <url>` line, which finishes wave 7 (an `attach` adds `W-SKC-PR-ATTACHED`). `wave-check: refused 7 E-SKC-STEP-FAILED <status> reason=<reason>` stops the run naming wave 7, the pull request, the status (`terminal_max_rounds`, `terminal_halted`, `terminal_timeout`, `terminal_augment_no_response`, `terminal_failed`, `no_terminal_event` or `no_run_log`) and its recorded reason, followed by the `Recovery:` line below; the result block says `status: stopped`, `pr_submit_status: <status>` and `pr_submit_reason: <reason>`.

A rerun goes back to step 1: it resumes a log with no terminal event, stops again on a recorded failure unless a person-run review passes the identification rule, and for a folder with no log sees any pull request pr-submit did open and attaches only when no log of it exists. So a rerun never opens a second pull request, never starts a new review after a recorded failure and never skips wave 7.

An attached pull request after a lost create stays a draft: pr-submit finds a draft with no guard record, treats it as owned by a person, settles it as skipped and never marks it ready. Add `W-SKC-PR-ATTACHED`, report `draft_guard: human-owned`, and say that the person checks the pull request and marks it ready by hand with the clear command pr-submit prints.

### The pull request title and body

- Title: `feat: add /sc:<x> command and sc-<x>-protocol skill`.
- Body: the text of the spec's `## In plain words` section, then a `## How it was made` part holding the run key, the complexity rating and both depths, the plan id, the path of the gate evidence in the package `artifacts/` folder, and the `left out:` list of `commit.md` when it is not empty; then the closing lines the session's own instructions require for a pull request body, if any.
- Before typing the call, remove every backtick, dollar sign, backslash and double quote from the body. The body holds spec text and file names, and a shell would run parts of it.

## What a wave 7 stop prints

A stop prints the three stop lines of `## Result` with the status and its recorded reason in the first line, then one `Recovery:` line that points at pr-submit's own instructions. The reason is the `reason` field of the last terminal event, read at the top level of the event and, if absent there, in its `payload`; when neither holds one, the line says `reason: none recorded`. The pointers name the installed copy `~/.claude/skills/sc-pr-submit-protocol/` (project copy `.claude/skills/sc-pr-submit-protocol/` second).

| Last terminal event | First stop line says | `Recovery:` line points at |
|---|---|---|
| `terminal_max_rounds` | pr-submit stopped at its round limit with findings still open, and the reason if one is recorded (a held final decision names its hold reason) | the round limit (the default is 4, the hard cap 6) and "round cap reached with residual findings"; the person reads the open findings on the pull request and decides; the creator does not raise the limit |
| `terminal_halted`, reason `needs_human_decision` or any reason a finding that needs a person records | pr-submit stopped for a decision only a person makes | the "needs_human_decision finding" row of pr-submit's Error Handling table and its rule that this halts at every monitor level, even level 3; the person decides the finding on the pull request |
| `terminal_halted`, reason `fix_commit_failed`, `pr_head_mismatch`, `push_range_mismatch` or `pr_not_open` | the reason as recorded | pr-submit's own HALT message for that reason, word for word as pr-submit printed it, and its row in the Error Handling table; for `fix_commit_failed`: separate the files by hand (do not discard them), then re-run with `--pr <N>` |
| `terminal_halted`, a conflict reason (`conflict_tier3`, `late_conflict`, `tier_above_cap`, `github_disagrees`, `probe_failed`, `merge_tree_unsupported`, `sync_cap`, `merge_preflight_dirty`, `sync_*`, `push_rejected`, `push_failed`) | the reason as recorded | the conflict rows of pr-submit's Error Handling table and the HALT message of the mechanical-conflict reference in pr-submit's own refs folder |
| `terminal_halted`, a draft-guard reason (`draft_guard_unavailable`, `draft_guard_release_failed`, `redraft_without_progress`, `auto_merge_armed`, `timeline_unreadable`) | the reason as recorded | the exit table of the merge-guard reference in pr-submit's own refs folder and the clear command pr-submit printed |
| `terminal_halted`, any other or no recorded reason | the reason, or `reason: none recorded` | pr-submit's Error Handling table |
| `terminal_timeout` | no reviewer completed in time, and the reason if recorded (`post_ready_window_timeout`) | the row "Review starts but never completes" of pr-submit's Error Handling table: `terminal_timeout`, no edits, no push |
| `terminal_augment_no_response` | no configured reviewer answered | the row of pr-submit's Error Handling table that says to check the App trigger mode, the allowlist and the quota, and to comment `augment review` by hand |
| `terminal_failed` | pr-submit failed, and the reason if recorded | "misrouted PR, corrupt run-log, or other unrecoverable failure" in pr-submit's state machine and, for a misrouted pull request, its instruction to halt and have the operator close it |

Each stop also prints, as a fact and never as an action the creator takes: if the person decides to run pr-submit again on this pull request, adding `--output-dir <run>/pr-submit-<k>/` (the next free folder, named in the line) lets a later rerun of the creator find that run's log; without it the creator also looks in pr-submit's default folders.

## A recorded unsuccessful result is never retried

pr-submit's terminal states are final: it never moves out of one, and `--resume` of a log that already holds a terminal event runs no new review round. So `--resume` is used only for a log with no terminal event (a run that was cut off). A log whose last terminal event is not `terminal_clean` stops the run with `E-SKC-STEP-FAILED` naming wave 7, the status and its recorded reason, and every rerun stops again the same way. The creator never types the `--pr <N>` retry, never raises or resets the round limit and never answers a decision pr-submit left to a person. The re-run pr-submit's own halt messages describe is the person's; the creator only recognises its result afterwards, by the rule below.

## How a later, person-run review is recognised

`pr-lookup` and `wave-check --wave 7` apply this identification rule, read-only, whenever the newest `<run>/pr-submit*/` folder holds a log `F` whose last terminal event is not `terminal_clean`. A candidate log `L` counts only when all five checks hold:

1. Same repository: every event of `L` that carries `pr.repo` names `origin`'s `owner/repo`, and at least one does.
2. Same pull request: `L` is named `monitor-run-<N>.jsonl`, `<N>` being the number in `F`'s own name, and the `pr.number` of its events is `<N>`.
3. Same head branch: the `pr.head` of its events is the `branch:` of `commit.md`, and the read-only lookup finds exactly one row, number `<N>`, with this head, base, repository and fork flag.
4. Same revision: the remote branch tip equals the last recorded revision of this pull request (the `target_sha` of the last `push_completed` event of `L`, else that of `F`, else `commit:` of `commit.md`), and `commit:` is an ancestor of that tip.
5. Written after the failure: `L` is not `F`, its `run_id` differs from `F`'s, and the `timestamp` of its first event is later than the `timestamp` of `F`'s last terminal event. When either timestamp is missing or unreadable the logs cannot be ordered, so `L` does not count. File times are never used.

It looks at every `<run>/pr-submit*/monitor-run-<N>.jsonl` other than `F` and every `.dev/pr-monitor/pr-<N>-*/monitor-run-<N>.jsonl`. Exactly one candidate counts and its last terminal event is `terminal_clean`: wave 7 is finished with `W-SKC-PR-ATTACHED`, which records that log's path and that the person ran that review (`pr: done <N> <url> person-run=<log path>`). No candidate counts: stop again with `F`'s status and reason, listing each log found and the check it failed (`unmatched`). More than one counts: stop (`ambiguous_person_runs`). The one that counts has no terminal event (`person_run_unfinished`) or a last terminal event that is not clean: stop with that log's own status and reason. A log that cannot be read as JSON lines: stop (`unreadable_log <path>`). The creator never picks a log by file time and never guesses.

## Output

- Wave 6 writes `<run>/stage.txt`, `<run>/conflict.md` when `stage-plan` refuses `E-SKC-OWNERSHIP`, `<run>/gate.json` and `<run>/commit.md`, all through `scripts/creator.sh`; and the commit and the push to `origin` through the git lines above.
- Wave 7 writes only the `<run>/pr-submit*/monitor-run-<N>.jsonl` log and the pull request, both through pr-submit.

## Ending check

- Wave 6 is finished when `<run>/commit.md` holds `commit:` with a 40-hex id, `plan gate: ok` and `pushed: yes`.
- Wave 7 is finished when `scripts/creator.sh wave-check --run <run> --wave 7` printed `ok`: the newest `<run>/pr-submit*/` folder holds exactly one `monitor-run-<N>.jsonl` and the last terminal event of that log is `terminal_clean`; or `warn` (`W-SKC-PR-ATTACHED`) after a lost-create attach, or after a recorded failure followed by exactly one later person-run log that passes the identification rule and ends `terminal_clean`.
- A stop of either wave prints the three stop lines (and the fourth line where this file says so), then the result block with `status: stopped`; the run has ended and nothing is pending.
