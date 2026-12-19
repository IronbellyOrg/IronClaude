# Wave 1.5 branch C (semantic restrictions), returned by troubleshoot-analyst

| source | lines | restriction | applies to |
|---|---|---|---|
| tests/skills/test_closeout_protocol.py | 753-761, 817-823 | branch-landed.sh source (comments included) must not contain `merge-base`, `--is-ancestor`, `branch --merged`, `rev-list`, `git log`, `python3`; no em/en dash; no `/home/` or `/Users/`; stays executable | any new comment or code in branch-landed.sh |
| tests/skills/test_closeout_protocol.py | 764-780 | recorded git calls may only be `diff` (needs `--no-renames`, a three-dot range, no two-dot), `diff-tree` (needs `--no-renames`), `fetch`, `remote`. Any other subcommand (rev-parse, show, cat-file, ls-remote, config) fails | merge-kind detection must use only diff-tree/diff |
| branch-landed.sh | 8-14, 29-34, 149-159 | verdict from PR state only, no ancestry reasoning; match= compares file names with a three-dot diff and diff-tree; only write is git fetch; no stdin (`</dev/null` on every git call) | the fix |
| settle.sh | 20-24, 799-802, 876-880, 948, 1118, 1211 | `--match differs` makes every step print `escalated why=merge_differs` and write nothing, before any gh read or write (948/1118/1211 from grep only, surrounding code not read) | must stay unchanged |
| settle.sh | 341-367 | `scan_marker` keeps MARK_AT as the latest createdAt among counting markers, compared as a string with `[[ > ]]`; only OWNER/MEMBER/COLLABORATOR with permission yes count | MARK_AT semantics |
| settle.sh | 376-392 | timeline timestamps must match the fixed-width UTC regex; `reopened` strictly later than MARK_AT escalates `why=reopened`; an equal timestamp does not count (the defect); reopen_guard runs only after a counting done marker (call site 823-831) | reopen_guard |

Not observed by the analyst: the test code after line 826 that drives the scenarios; the settle.sh code around 948, 1118, 1211.
