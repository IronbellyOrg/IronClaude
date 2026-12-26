# Reviewed-tree snapshot commands (run by the coordinator)

The launch guard of this worker refuses the private-index snapshot. The protocol pins every
reviewed tree of a task whose start is a tree (`refs/qa.md`, "Pinned reviewed trees"). Run from
`/home/coder/workspaces/worktrees/IronClaude/issue-1775` and send back the printed tree.

## Task 3, review r1-1 (the tree the first review of step 3 graded; run before the fix pass)

```bash
idx=$(mktemp); GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && tree=$(GIT_INDEX_FILE="$idx" git write-tree); rm -f "$idx"; echo "$tree"
git update-ref "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r1-1" "$tree"
```

## Task 3, review r1-2 (the tree after the one fix pass; run when the worker's line arrives)

```bash
idx=$(mktemp); GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && tree=$(GIT_INDEX_FILE="$idx" git write-tree); rm -f "$idx"; echo "$tree"
git update-ref "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r1-2" "$tree"
```

## Task 3, tree after the one repair (ref name r2-2, as `retries/T3/repair-2-1.md` says)

```bash
idx=$(mktemp); GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && tree=$(GIT_INDEX_FILE="$idx" git write-tree); rm -f "$idx"; echo "$tree"
git update-ref "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r2-2" "$tree"
```

## Adviser route for Task 3, checkpoint of failed attempt 2 (`refs/retry.md`, procedure step 1)

The rules want the ledger record written between the snapshot and the ref write, so this is two sets.

Set C1 (prints the checkpoint tree; changes nothing in the checkout):

```bash
idx=$(mktemp); GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && tree=$(GIT_INDEX_FILE="$idx" git write-tree); rm -f "$idx"; echo "$tree"
```

Set C2 (after the worker's line that the ledger holds `T3: retry n=3 step=open checkpoint=<tree>`; put the tree of set C1 in place of `<tree>`):

```bash
git update-ref "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/a2" "<tree>"
```

At `T3: complete` the ref `retry/T3/a2` is deleted with the others; sweep refs are kept.

## At `T3: complete` (the worker sends one line)

```bash
git update-ref -d "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r2-2"
git update-ref -d "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r1-1"
git update-ref -d "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r1-2"
git update-ref -d "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/T3"
git update-ref -d "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/a2"
git update-ref -d "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r3-1"
```

The sweep ref `retry/T3/sweep-2-1` that set R1 below creates is kept (it is the only copy of the bytes the revert replaced).

## Adviser route for Task 3, the revert of failed attempt 2 (`refs/retry.md`, "The revert")

Run only after the worker's line that the ledger ends with `T3: retry n=3 step=revert ...`.

**Revert domain (the only files this set may change in the checkout):**

- `src/superclaude/hooks/scripts/launch-job-identity.sh` (restored to the Task 3 start tree 29874800507b1832d5c25f3afcd96c1a0b8a2336)
- `tests/hooks/test_launch_job_identity.py` (restored to the same start tree)
- `tests/hooks/test_launch_job_identity_stdin.py` (deleted: it does not exist in the start tree; its text stays in the checkpoint tree 7fdd292d24a70fd8b28e33c914a5f0b5ac273641 and in `retries/T3/attempt-2.diff`)

Besides those three, the block moves the one evidence file `artifacts/t3-tests-3.log` of this package to `artifacts/retries/T3/artifacts-2/t3-tests-3.log`, writes `artifacts/retries/T3/revert-2.done`, and creates the ref `refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/sweep-2-1`. It reads the block from the installed rules file and changes nothing else; if it prints a `RESTORED` or `DELETED` line for any other path, that is a fault: stop and tell the worker.

Set R1 (send back everything it prints):

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1775
blk=$(mktemp); out=$(mktemp)
awk -v out="$blk" '/^```bash$/{f=1;buf="";next} /^```$/{if(f && buf ~ /sc_retry_revert\(\) \{/) printf "%s", buf > out; f=0; next} f{buf=buf $0 "\n"}' "$HOME/.claude/skills/sc-implement-protocol/refs/retry.md"
(
  source "$blk"
  LEDGER=/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/progress.md
  RUN_DIR=.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536
  RETRIES=.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/retries
  SOURCE=.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/source.md
  OWN_FILES=$'src/superclaude/hooks/scripts/launch-job-identity.sh\ntests/hooks/test_launch_job_identity.py\ntests/hooks/test_launch_job_identity_stdin.py'
  ARTIFACTS=./artifacts/t3-tests-3.log
  SLUG=TASK-WF-plan08JobIdentit-20261226-005536
  sc_retry_revert
) > "$out" 2>&1; echo "exit=$?" >> "$out"; cat "$out"; rm -f "$blk" "$out"
```

Expected: `MOVED ./artifacts/t3-tests-3.log -> ...`, `SWEEP .../sweep-2-1`, two `RESTORED` lines, one `DELETED` line, `DONE`, `exit=0`.

## Task 3, review r3-1 (the tree of the rebuilt step; run when the worker's line arrives)

```bash
idx=$(mktemp); GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && tree=$(GIT_INDEX_FILE="$idx" git write-tree); rm -f "$idx"; echo "$tree"
git update-ref "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/retry/T3/r3-1" "$tree"
```
