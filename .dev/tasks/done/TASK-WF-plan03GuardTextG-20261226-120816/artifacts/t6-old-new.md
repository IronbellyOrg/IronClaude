# Task 6: old guard against new guard on the recorded inputs

- Old script: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/eval-runs/issue-1775/plan03/guard-old.sh
- New script: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/eval-runs/issue-1775/plan03/guard-new.sh
- Distinct inputs replayed: 1079 (the control input `gh pr merge 5` included)
- Of these, replayed with no launch record (session id the guard would not accept, or none): 28, once each
- Replays in all: 4232 (each bound input at the four levels W, WA, F, FS)
- Refused results (exit status 2), old script: 2601
- Refused results (exit status 2), new script: 2637
- Differences: 36
- Results that were refused before and are not refused now, or any other kind: 0
- Only inputs sent through the test helper `_run` of the two test files were recorded; inputs that tests send in other ways are not replayed.
- Every replay used a program folder that holds jq; a test that ran the guard without jq is replayed with jq.

## Control input

- `gh pr merge 5` at W: old status 2 message LL-MERGE; new status 2 message LL-MERGE
- `gh pr merge 5` at WA: old status 2 message LL-MERGE; new status 2 message LL-MERGE
- `gh pr merge 5` at F: old status 2 message LL-MERGE; new status 2 message LL-MERGE
- `gh pr merge 5` at FS: old status 2 message LL-MERGE; new status 2 message LL-MERGE

## The nine newly refused commands of Tasks 1 and 2

- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at W: old status 0; new status 2 message LL-MERGE: allowed before, refused now
- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at WA: old status 0; new status 2 message LL-MERGE: allowed before, refused now
- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at F: old status 0; new status 2 message LL-MERGE: allowed before, refused now
- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at FS: old status 0; new status 2 message LL-MERGE: allowed before, refused now
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at W: old status 0; new status 2 message LL-GH-WRITE: allowed before, refused now
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at WA: old status 0; new status 2 message LL-GH-WRITE: allowed before, refused now
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at F: old status 0; new status 2 message LL-GH-WRITE: allowed before, refused now
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at FS: old status 0; new status 2 message LL-GH-WRITE: allowed before, refused now
- `cd .git && echo x >> config` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && echo x >> config` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && echo x >> config` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && echo x >> config` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd /repo/.git && mv hooks old` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd /repo/.git && mv hooks old` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd /repo/.git && mv hooks old` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd /repo/.git && mv hooks old` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `pushd .git; cp /tmp/x hooks/` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `pushd .git; cp /tmp/x hooks/` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `pushd .git; cp /tmp/x hooks/` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `pushd .git; cp /tmp/x hooks/` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && ls` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && ls` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && ls` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .git && ls` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd -P .git && ls` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd -P .git && ls` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd -P .git && ls` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd -P .git && ls` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .GIT && ls` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .GIT && ls` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .GIT && ls` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd .GIT && ls` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd sub/.git/info && ls` at W: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd sub/.git/info && ls` at WA: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd sub/.git/info && ls` at F: old status 0; new status 2 message LL-TAMPER: allowed before, refused now
- `cd sub/.git/info && ls` at FS: old status 0; new status 2 message LL-TAMPER: allowed before, refused now

Results as expected: 36 of 36.

## Every difference

- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-MERGE)
- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-MERGE)
- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-MERGE)
- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-MERGE)
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-GH-WRITE)
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-GH-WRITE)
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-GH-WRITE)
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-GH-WRITE)
- `cd .git && echo x >> config` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && echo x >> config` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && echo x >> config` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && echo x >> config` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd /repo/.git && mv hooks old` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd /repo/.git && mv hooks old` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd /repo/.git && mv hooks old` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd /repo/.git && mv hooks old` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `pushd .git; cp /tmp/x hooks/` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `pushd .git; cp /tmp/x hooks/` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `pushd .git; cp /tmp/x hooks/` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `pushd .git; cp /tmp/x hooks/` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && ls` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && ls` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && ls` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .git && ls` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd -P .git && ls` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd -P .git && ls` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd -P .git && ls` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd -P .git && ls` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .GIT && ls` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .GIT && ls` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .GIT && ls` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd .GIT && ls` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd sub/.git/info && ls` at W: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd sub/.git/info && ls` at WA: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd sub/.git/info && ls` at F: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
- `cd sub/.git/info && ls` at FS: allowed before, refused now (old status 0 message None; new status 2 message LL-TAMPER)
