# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #792
- url: https://github.com/IronbellyOrg/IronClaude/issues/792
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-24T20:51:17Z
- Plan sources: none found on origin/integration; the #790 plan explicitly defers this issue.

### Merged pull requests since creation

- Count: 171 (date-based search includes the creation date).
- Result truncated at the 200 limit: no

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1119 | Read only the project of --root | 2026-12-03T08:20:26Z | sweep contract reader and classifier |
| #1036 | Show settled workers with no contract read as their own group | 2026-12-02T02:01:41Z | sweep classifier |
| #948 | Markdown-bracket contract paths and a clear reason for removed worktrees | 2026-11-30T19:12:40Z | sweep contract reader |
| #945 | Resolve relative return-contract.yaml path against worker worktree | 2026-11-30T02:50:35Z | sweep contract reader |
| #937 | Classify finished workers and read large Runs in full | 2026-11-29T12:44:57Z | sweep classifier |

### Commits on the default branch since creation

- Count: 650. Relevant integration changes include 7c581a897, f92edf984 and 12e440692 in sweep files.

### First guesses

- Complexity: medium: validate several fields and outcome mapping in the existing reader with table tests.
- Type: feature: adds reporting of invalid worker contracts.
