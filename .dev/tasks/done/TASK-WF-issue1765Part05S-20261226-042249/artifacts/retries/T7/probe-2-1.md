7ab9ab6c4c813646c99ff8e655b9e9ff977ab1b3
## family false-statement (from review r2-1, finding F2.1)

- defect form: the sentence that opens the table of changed tests in `./artifacts/pr-notes.md` says something about every row ("Each of these ...") that is not true of every row.
- search command: `grep -n -E -e "^Each of these" -e "^Except the last two rows" -e "^No assertion" -- .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md`
- before-output:

```
16:Each of these pinned exit 0 for a run that did not succeed, or used a fake dispatch that returned no worker (a run with no successful worker is now `failed`, exit 1). No assertion is weakened except where the table says so.
```

- coupled sites: the second sentence of the same line ("No assertion is weakened except where the table says so"), which stays true; the last two rows of the table (lines 30 and 31), whose own reasons are right and stay as they are.

- after: 16:Except the last two rows, each of these pinned exit 0 for a run that did not succeed, or used a fake dispatch that returned no worker (a run with no successful worker is now `failed`, exit 1). The last two rows are a set of accepted codes that gets one more code, and one added assertion. No assertion is weakened except where the table says so.

