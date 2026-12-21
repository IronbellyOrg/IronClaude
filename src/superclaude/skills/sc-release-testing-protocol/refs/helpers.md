# Wave 2: briefing a helper agent and driving live sessions

Loaded in wave 2 of `SKILL.md` together with `refs/run.md`; `ROLES` and `<skill base>` are defined there. A helper is optional: this session may run every Tier A and Tier B step itself, and then the first section does not apply. Only this session posts.

## Briefing a helper agent

- One helper runs one row and nothing else. It posts nothing, files no issue and runs no script of this skill; it hands back one result file and stops.
- The brief carries: the row id, the path of the step file at the candidate commit, the one result file path the helper saves to (a new file in a private folder made with `mktemp -d`, never inside the checkout), the live staging head in full for the first line of that file, and the trust rule of `refs/run.md` word for word. It carries no token and no command to run beyond the step file.
- A helper may run a whole group row: its Tier A and B, and its Tier C part with `scripts/live-session.sh` (`setup`, `check`, `open`, `send`, `close`; never `ready`, which only this session runs), as "Driving a live Tier C session" below says. It still posts nothing.
- Copy this brief and fill the values in angle brackets:

```text
You run one row of a release test: row <id>. Your step file is <step file path>, as it is at the candidate commit. Run its Tier A and Tier B steps in order, one shell per tier, in a throwaway HOME and never the real one. Run its Tier C steps only when the session that sent you says so, as it tells you.
Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
You cannot reach the owner: name that step in your result file instead, and the session that sent you tells the owner.
Post nothing anywhere and file no issue: only the session that sent you posts. Run this one row and no other.
Save one result file at <result file path>. Its first line is RESULT <id> <sha> PASS|FAIL|SKIP, then who ran it and where, each command with its exit code and a path to its output, then one FINDING line per finding, in the form of the evidence file of the session. Never put an environment value or a token in it.
```

- When the helper is done, this session opens the result file and checks its first line against the form of `refs/run.md` (`RESULT <id> <40-hex> PASS|FAIL|SKIP`, the id of the row, the live staging head in full) before it posts anything. A file that fails the check is not posted: ask the helper to correct it, or run the row again. This session also looks for a command the trust rule forbids and for secret-like text, grades each finding itself as `refs/run.md` says, and then posts the result as `refs/run.md` says.

## Rows that share a scratch folder

The step files of `G02` and `G04` share one fixed scratch folder by design:

```text
/tmp/d06
```

Run `G02` and `G04` one after the other, in that order, by the same helper (or by this session). The step file of `G04` uses the folder `G02` left in place and builds it only when it is gone. So these two rows are never run at the same time: not by two helpers, and not by a helper and this session.

## Driving a live Tier C session

This applies to the Tier C part of every group row and to parts 2 and 3 of safety row A5. A live session is never started with `claude -p` or `claude --print`. Everything runs through `scripts/live-session.sh` on the Coder test workspace (`TEST_WORKSPACE`, `TEST_ENVIRONMENT`), after `LIVE ready` (Wave 2 of `SKILL.md`); the script prints one `LIVE` line last for each call.

- The scripted tiers of `G01`, `G02`, `G04` and `G17`: one `check` block clones `https://github.com/<R>` into a new `/tmp` folder, checks out the head and runs `scripts/run-test.sh run --row <Gnn> --commit <head> --staging <staging> --file <evidence file>` there (it makes its own throwaway install); a second `check` prints the evidence file and its outputs folder, which go into this session's evidence.
- The reuse entries of those tiers (`G01` Step 5, `G02` Step 3, `G04` Step 3 and `G17` Step 4 hold only a `reuse:` line, which `run-test.sh` leaves to the session): after `LIVE ready`, and again after every later `ready` (each one empties `/tmp`), run one `check` per reused block with the workspace's real HOME, never inside `run-test.sh` (`G01` Step 16 compares `/tmp/d05/real.cksum` with the real `~/.claude`), so the folders the live parts use exist. `G04` Step 3 is skipped when `G02` Step 3 ran since the last `ready`, because both make `/tmp/d06` and the `G04` block refuses an existing folder.
- Per Tier C part, `setup` with the step's setup lines. The session folder is the folder the block ends in (its last `cd`). When the step names its working folder by a variable instead (`G07`, `G10`: "Start the live session with `$S` as its working folder"), the block file ends with `cd` to it. A one-line start (`G14`) is that line without its final `claude`. The step's `export` lines reach the session through the settings file `setup` writes.
- A step that puts its own `bin` folder first (`G01` Step 13, `G06` Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so the session never reaches the real, logged-in `gh`.
- One fresh session per entry, with `open`. A later line of the same entry goes in with `send`, only into a session this run opened for that entry, never into a worker, coordinator or person's terminal (the script refuses a handle it did not open). Two `claude` starts in one entry (`G15` Step 23, then Step 24) are two `open` calls, each after its own `setup`. `close` the session when the entry is done.
- Two steps open a shell instead, with `open --shell`: `G01` Step 8 and `G17` Step 14. The step sets the environment Claude starts with, which `orca agent launch` cannot (a settings file cannot set `HOME`: `.dev/issues/1479/proof/home-env.txt`). Their start line ends with `; exit`, and the first-run screens of Claude are answered with `send`.
- `G09` Step 13 needs a real terminal but no Claude session: `check` runs its line under `script -qec '<line>' /dev/null`.
- The step's checks, and any line between sessions, run with `check --source <env file>`.
- Row A5 needs an interactive session for parts 2 and 3: without one it stays `MISSING`, and a safety row is never waived. Run Part 2, then Part 3 with `--source` the env file of Part 2.
- The evidence file holds each typed line, the screen text of its `--out` file, and the checks with their exit codes; the transcript on the workspace (`~/.claude/projects/<folder with / and . turned into ->/`) holds what scrolled off the screen. The evidence line names the workspace and the template version. It comes back to this session, which puts it in the form of `refs/run.md`, grades the findings and posts it; the driver posts nothing.
