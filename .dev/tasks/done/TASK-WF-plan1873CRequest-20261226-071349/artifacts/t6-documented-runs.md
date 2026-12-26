# Task 6: one run of each documented command

Every output file went to a temporary folder outside the repository (/tmp/ic1671-t6.gUbreC), which is not kept. Under each command line are the lines it printed (both streams), then its exit code. The trial seed 4711 was picked for this record only; it is not the real seed and is written nowhere else.

## candidates, on this checkout

```
uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py candidates --out <temporary folder>/candidates.jsonl
ledgers 225
task-starts 1966
candidates 69
packages-with-candidate 46
repeated-start 4
last-task 224
no-snapshot-id 0
not-first-pass 131
no-files 87
snapshot-gone 491
binary-file 0
no-added-line 20
size 793
no-code 131
other-file-changed 3
diff-unreadable 0
case-size 9
secret-scan 4
```

Exit code: 0.

```
cmp <temporary folder>/candidates.jsonl .dev/eval-workspaces/exp-find-then-disprove/draw/candidates.jsonl
```

Exit code: 0.
Exit code 0 of cmp with no printed line: the two files are equal byte for byte (69 lines).

## draw, twice with the same trial seed

```
uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py draw --seed 4711 --candidates .dev/eval-workspaces/exp-find-then-disprove/draw/candidates.jsonl --out <temporary folder>/draw-1.jsonl
slots 33 packages-with-two-slots 0 spare 36 rejected 0
```

Exit code: 0.

```
uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py draw --seed 4711 --candidates .dev/eval-workspaces/exp-find-then-disprove/draw/candidates.jsonl --out <temporary folder>/draw-2.jsonl
slots 33 packages-with-two-slots 0 spare 36 rejected 0
```

Exit code: 0.

```
cmp <temporary folder>/draw-1.jsonl <temporary folder>/draw-2.jsonl
```

Exit code: 0.
Exit code 0 of cmp with no printed line: the two draw files are equal byte for byte (69 lines each).

## trim, on task T1 of TASK-WF-designSpec-20261211-194345

```
uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py trim --plan .dev/tasks/done/TASK-WF-designSpec-20261211-194345/TASK-WF-designSpec-20261211-194345.md --task T1 --out <temporary folder>/task.md
criteria_removed 0 constraints_removed 0
```

Exit code: 0.
Lines written: 29.
