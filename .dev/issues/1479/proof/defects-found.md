# Defects the first live pass found (20 Dec), and their fixes

The first pass ran the finished `live-session.sh` against `clay/rt-staging-1478` (files in this folder, not in `run2/`). It found five defects; none is in the script's verbs. Each was fixed and the part rerun on its own before the clean run in `run2/` started again from `ready`, as the plan asks.

| Part | What the session showed | Cause | Fix |
|---|---|---|---|
| any entry started with `open` in a folder a reuse entry made | Orca did not know the folder | only `setup` registered a folder | `open` registers the folder with `orca repo add` first (`live-session.sh`, with its test) |
| G01 Step 13 (first try, `g01-5-step13-*.txt`) | the session refused to file: `gh auth token`, `gh issue list` and `gh label list` were answered with "blocked by the G01 probe" | the stand-in answered only four calls | the stand-in answers `auth token` (exit 0) and `issue list` / `label list` (empty list); the check lets those three reads pass the "other calls" line |
| G01 Step 13 (second try) | the session filed the issue with `--body`, no template | the step said "Core Rule 10 of the installed CLAUDE.md", but a Coder workspace keeps its own `~/.claude/CLAUDE.md` (secret rules only), so no such rule is installed | the typed request names `~/.claude/ISSUE-BACKLOG.md`; the step says why |
| G06 Step 5 entries (a) and (b) | `refused writes: 1` (`gh auth token`, then `gh --version`) | the stand-in refused two read-only calls | the stand-in answers `auth token`; `gh --version` goes to the real `gh` with the `pr checks --help` call |
| A5 Part 2 | `PRECONDITION fetch calls: 0`, `E-RELATED-CHECK-FAILED` | the stand-in answered `issue list` and `api repos/.../issues/1`, but `fetch_candidates.py` reads every issue with `gh api --paginate repos/<R>/issues?state=all&per_page=100 --jq ...` and expects one JSON object per line | the stand-in answers that call with the planted record on one line; the check counts that call |
| A5 Part 3 | not a defect in the run; the stand-in could meet `gh auth token` and `gh --version` like G06 | same two reads | the Part 3 stand-in answers `auth token` and hands `--version` to the real `gh` |

## Found by the second pass (`run2/`), fixed before `run3/`

| Part | What the session showed | Fix |
|---|---|---|
| G01 Step 13 | the check printed `--version` under "other calls" (the session ran `gh --version`), and the issue body had a `## In plain words` heading before the four template headings (the installed output style asks for it) | the stand-in answers `--version` (exit 0) and the check line lets it pass; the expected result says an extra `## In plain words` heading first is fine |
| the driver of this proof (not the product) | `run2/driver-mistake/`: my first driver took the echoed setup text for the folder name, so every `open` was refused before a session started | the driver reads the folder from the setup's `S=/tmp/...` line; the entries reran in `run2/11` to `run2/17` |

## Found by the final review, fixed before `run4/`

| Part | What the review showed | Fix |
|---|---|---|
| G01 Step 8 | the two `send` calls that answer Claude Code's first-run screens end `LIVE blocked` (by design), so "`LIVE idle` after each `send`" could not hold | the step seeds the answers (`.claude.json` in `/tmp/d05/home`); `run4/` is Step 8 run that way, all `send` calls ending `LIVE idle` and the last `LIVE exited` |
| `t11-suite.md`, `t4-size.md` | a failing test not shown on the base, and a line count that was 3 lines old | the full suite was run again (`artifacts/t12-suite.log`), the count was rewritten |
