# Scout report

- Mode: <claim | create>
- Repo: <owner/repo>
- Written by: issue-worker-t3

<!-- Fill the section for this mode and delete the other one. Write "Not known yet" where nothing is known. -->

## Claim

- Issue: #<N>
- url: <the url field returned by the issue lookup>
- is_pull_request: <true when url contains /pull/, else false>
- State: <OPEN | CLOSED>
- Assignees: <logins, or "none">
- Current login: <login>
- Earlier claim comment ID: <id, or "none">
- Earlier accuracy-check comment ID: <id, or "none">
- Created at: <createdAt>

### Merged pull requests since creation

- Result truncated at the 200 limit: <yes | no>

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #<number> | <title> | <mergedAt> | <paths> |

### Commits on the default branch since creation

| Commit | Changed files |
|---|---|
| <sha> | <paths> |

### First guesses

- Complexity: <simple | medium | complex>: <one-line reason>
- Type: <feature | bug>: <one-line reason>

## Create

### Repo labels

<label names, one per line>

### Repo issue types

<issue type names, one per line, or "lookup failed: <reason>">

### Complexity field

- Field id: <id, or "not found">
- Data type: <single_select | text | number | date>
- Options: <option names separated by commas, or "none">
- Lookup: <ok | lookup failed: <reason>>

### Related issue candidates

<!-- The counts are the lines `fetch_candidates.py` printed. Never copy an issue title or body here: you did not read one. -->

- Issues read: <count>
- Pull requests skipped: <count>
- Index parts: <count>
- Check did not run: <the reason the script printed, or delete this line>
