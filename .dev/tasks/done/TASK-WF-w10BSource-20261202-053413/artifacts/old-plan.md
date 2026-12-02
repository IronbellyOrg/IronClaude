---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-w10BSource-20261202-053034
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Write the partial live-test record with the observed permission modes (issue 818, W10 follow-up, revision 1)

Source: ./source.md
Goal: `docs/designs/issue-watcher-live-test.md` exists as a partial record written from read-only observation: it holds the permission-mode table of runbook section 14.1.2 with every row honest, states that the second-approver gate is dropped by owner decision, and says plainly that the live test has not run and the gates stay closed.

## Constraints

- Documentation only. No file under `src/` or `tests/` changes, and no refusal, flag or check for a second approver is built.
- No commit, no push. Do not stage `.dev/issues/`. Staging `.dev/tasks` follows the repo rule.
- The only file this plan creates or edits in the repo is `docs/designs/issue-watcher-live-test.md` (plus the package's own `./artifacts/` files). Gate text in `docs/designs/issue-watcher-setup.md` (sections 8.5, 8.6, 14.1, 14.2, 15) is not edited.
- The verdict rule is copied from `docs/designs/issue-watcher-setup.md` section 14.1.2 and is not weakened. A verdict is never taken from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. The token `--allow-dangerously-skip-permissions` is not bypass. A row for one session kind never covers another kind.
- Read process arguments only through the filtered commands of Task 1, which print counts and non-secret fields and nothing else. Never print or store a raw process argv, a process environment, a token value, or the content of a `--settings` argument. The elided quote `--settings {...}` taken from `docs/designs/issue-pipeline-fu1.md` is allowed; real `--settings` JSON content is not.
- Process facts are time-bound. The executor reads them at write time and writes what it sees with the UTC time. The figures in `./source.md` section 3 are planning-time readings that already moved (25 processes at 21:14 UTC and 32 at 21:27 UTC on 2026-12-01) and are used only if the executor cannot read.
- The final report of the run that executes this plan, not the file, carries the six-item list of issue text that conflicts with the owner's decision and the request that the coordinator ask the owner to amend it (`./source.md` section 7, with item 3 as corrected in Revision 1).
- Plain English, no em dashes. Mark every row that was not observed `unobserved` and say what was tried and what would observe it.

## Phase 1: The file and its method

## Task 1: Record the start commit and create the record file with its header, verdict rule and method

Before any edit, write the output of `git rev-parse HEAD` to `./artifacts/start-commit.txt`. Then create `docs/designs/issue-watcher-live-test.md` with a title and a header paragraph that says: this is a partial record written from read-only observation at the date and time of the read; the live test of `docs/designs/issue-watcher-setup.md` section 14.1 has NOT been run; so the gates of sections 8.5 and 14.2 stay closed. Do not state the value of `enabled`. Add the section "What the verdict means" that restates the five verdicts (`bypass (at launch)`, `default`, `other: <mode>`, `conflict`, `unobserved`) and the never-take-a-verdict-from list, copied from section 14.1.2 of the runbook (lines 637 to 645) and checked against it.

Add the section "What was read and how". It names the commands used, exactly as they were run: the process read below, `orca terminal list --json`, `orca --version` and `claude --version`. The process read is this filtered loop, which prints one line per process and never the argv:

```text
for pid in $(pgrep -x claude); do printf '%s\t%s\t%s\t%s\n' "$(readlink /proc/$pid/cwd | awk -F/ '{print $NF}')" "$(ps -o lstart= -p $pid)" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions')" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cxE -- '--permission-mode|--allow-dangerously-skip-permissions|bypassPermissions|acceptEdits|plan|dontAsk')"; done
```

State in the section that the `ps` output is consumed inside the command and never reaches the terminal, that no environment was read, that only the folder name, start time and the two token counts were kept, and that `orca terminal list` carries no process id so no process is tied to a terminal. Write the Orca and Claude Code versions read at write time.

Acceptance criteria:
- `docs/designs/issue-watcher-live-test.md` exists, and its first screen says in plain words that the live test has not run and the gates stay closed. The file does not state the value of `enabled`.
- `./artifacts/start-commit.txt` holds a 40-character commit id equal to `git rev-parse HEAD` at the start of the run, and a later `git merge-base --is-ancestor` of that id and `HEAD` succeeds.
- The five verdict names appear exactly as in section 14.1.2, and the text `--allow-dangerously-skip-permissions is not bypass` is stated. The never-take-a-verdict-from list in the file has the same seven items as line 645 of the runbook, checked by reading both.
- The distinct tokens of the file are listed by `grep -oE -- '--[A-Za-z-]*(dangerously-skip-permissions|settings)[^ ]*' docs/designs/issue-watcher-live-test.md | sort | uniq -c`, and the list holds only `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions` and `--settings` (with the elided `{...}` form only), each without `=` or a value. `grep -n -- '--settings' docs/designs/issue-watcher-live-test.md | grep -v -- '--settings {\.\.\.}'` prints nothing.
- The versions written equal the output of `orca --version` and `claude --version` run at write time.

## Phase 2: The permission-mode record

## Task 2: Write the permission-mode table with one row per session kind

Depends on: Task 1

In `docs/designs/issue-watcher-live-test.md` add the section "Permission-mode table" with the seven fields of section 14.1.2 as columns: session kind; session id or association; timestamp with timezone; launch method; evidence reference; acceptance reference; verdict. Write four rows.

Row 1: kind `worker`, method `hand`, session `unavailable`, timestamp "2026-11-17, date only; time and timezone not recorded", evidence "argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}`" quoted from the `RECORDED: a` line of `docs/designs/issue-pipeline-fu1.md` (section 6, near line 152; find the line number at write time), verdict `bypass (at launch)`. Its acceptance reference reads "none recorded": line 18 of that file is the sentence the owner is told to send (with `#<N>` still in it), lines 150, 152 and 163 say only that the acceptance "is given in chat" and that the steps were run on the owner's instruction, and none of them records the acceptance sentence. Add a note under the table saying that, so the worker row gives no section 14.2 mode pass until the owner's acceptance for the worker is recorded in that file.

Row 2: `claim`, `hand`, verdict `unobserved`. Tried: a count of live `claude` argv lines holding `[sc-launch:v1:` or `launch-prompt.md and follow it` (use `grep -c`, counts only), and the terminal list. Would observe: `ps -o args=` of the new claude within seconds of a hand launch, filtered as in Task 1, tied to the terminal handle in the launch reply.

Row 3: `claim`, `poll`, verdict `unobserved`. It cannot exist before the watcher's first real poll launch, and waits for that cycle.

Row 4: `coordinator`, `hand`, verdict `unobserved`. State the number of live processes whose folder is the IronClaude Coordinator worktree at write time and that nothing ties any of them to `COORD-<RepoName>`, and what would observe it: the argv of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link.

After the table add a short paragraph of the section 14.2 rule from line 660 of the runbook: each kind needs a `hand` row of `default`, or of `bypass (at launch)` or `other` with the owner's acceptance for that kind. Rows 2 and 4 are `unobserved`, so they give no pass, and row 1 gives none while its acceptance reference is "none recorded".

Acceptance criteria:
- The table has exactly four rows, each with all seven fields filled, and every verdict is one of the five allowed verdicts.
- Row 1's evidence text matches the `RECORDED: a` line of `docs/designs/issue-pipeline-fu1.md` word for word (checked with grep against that file). Its acceptance reference is "none recorded", and `sed -n '16,18p;150p;152p;163p'` on that file shows no recorded acceptance sentence.
- Row 1's timestamp field says "date only; time and timezone not recorded".
- Rows 2, 3 and 4 each name what was tried and what would observe them, and none claims a mode.
- The closing paragraph says rows 1, 2 and 4 give no mode pass and does not say any gate has opened.

## Task 3: Add the context observations and the launch-code facts

Depends on: Task 2

In `docs/designs/issue-watcher-live-test.md` add the section "Context observations (not live-test rows)": a table built from the filtered loop of Task 1, run again at write time, with columns folder, number of processes, start times (UTC), and the distribution of the `--dangerously-skip-permissions` token count per process (how many processes carry it zero, one, two or more times). State above the table that folder names are cwd only and prove no session kind, that the table gives no verdict to any kind, and report what the read showed for the other mode tokens (the second count of the loop) as it was. If a count is not one, say so; if the cause of a double token is not known, say that it is UNVERIFIED.

Then add the section "Launch code that sets the argv" with two facts. First, `launch_argv` in `src/superclaude/cli/issue_watch/launch.py` builds a 12-element argv with no permission flag, and `retry_argv` makes it 14 (read the current line ranges at write time; 145 to 166 and 169 to 182 at planning). Second, the claim launcher in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (the `argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]` block near line 2013) builds `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it." --json` with no permission flag. Say that this section is mechanism and not a verdict source, and that the poll launch's mode therefore comes from Orca's Claude command, its environment, `CC_CLAUDE_FLAGS` and Claude Code settings, as `docs/designs/issue-watcher-setup.md` section 14.2 says.

Acceptance criteria:
- The process total in the table equals the number of lines `pgrep -x claude` printed at write time, and the zero, one, two and more counts add up to that total (any distribution is acceptable).
- The line numbers written for `launch_argv`, `retry_argv` and the claim launcher block match a fresh Read of those two files at write time.
- The section states "not a verdict source", and the context table is never cited as evidence in the permission-mode table of Task 2.
- No raw argv, environment value, token value or `--settings` JSON content appears, checked with the token commands of Task 1's acceptance criteria.

## Phase 3: The dropped gate and the gaps

## Task 4: State the second-approver gate as dropped by owner decision

Depends on: Task 3

In `docs/designs/issue-watcher-live-test.md` add the section "Second-approver gate: dropped by owner decision". State that on 2026-12-01 the owner decided to drop the gate (no block, no flag, no refusal code), so nothing here refuses or flags a second approver. Give the evidence, each re-checked at write time: merged pull request 1027 (`gh pr view 1027 --repo IronbellyOrg/IronClaude --json mergedAt,body`) whose body says "The second-approver rule is dropped as a gate (owner decision 2026-12-01): no block, no flag", its merge commit on `origin/integration`, the R19 row of `docs/designs/issue-watcher-setup.md` section 15.1 (proposed, awaits the owner's acceptance), and the FU-6 row of section 15.3 ("After #722 gives agents their own login"). Say that the owner's own words are in chat, so the record cites the pull request and not a file the owner wrote, and that R19 stays proposed and is not marked accepted here. Do not build, and do not describe as built, any code that refuses a second approver.

Acceptance criteria:
- The section names the date 2026-12-01, pull request 1027 and the quoted body sentence exactly as `gh pr view` returns it.
- The R19 and FU-6 quotes match the text now in `docs/designs/issue-watcher-setup.md` (checked with grep).
- The section says R19 is proposed and awaits acceptance.
- Against the start commit in `./artifacts/start-commit.txt`, `git diff --stat <that commit> -- src tests` prints nothing and `git status --porcelain -- src tests` prints nothing, so no file there changed or was added.

## Task 5: List everything that was not observed

Depends on: Task 4

In `docs/designs/issue-watcher-live-test.md` add the section "Not observed", one bullet per item, each saying what was tried and what would observe it: the claim `hand` row; the claim `poll` row (the watcher's first real poll launch); the coordinator row; any new worker row (a `worker-start` session read at start); the in-session indicator of any kind (none was read); whether Orca applies its own default arguments to a launched agent (runbook sections 14.2 and 15.3 name this as part of FU-1); the cause of any double token; the recorded owner acceptance for the worker (none is recorded); and all other live-test items of section 14.1 (the slash-command run check and the fixture captures), which this file does not cover. End the section with one sentence: until the live test is run and each kind has a `hand` row that passes the section 14.2 rule, the gates stay closed.

Then, in the final report of the run (not in the file), list the six items of issue text that conflict with the owner's decision, with item 3 as corrected in Revision 1 of `./source.md`, and ask the coordinator to request the owner's amendment of items 1, 2, 5 and 6 on issue 818.

Acceptance criteria:
- The section has one bullet for each item named above, and each bullet has a "tried" part and a "would observe" part (or says "nothing was tried").
- The closing sentence is present and contains no claim that any gate has opened.
- The final report of the run lists all six conflict items and the amendment request; the file does not.
- `grep -n "live-test" docs/designs/issue-watcher-setup.md` still resolves every reference to this file, `uv run pytest tests/issue_watch/ -q` passes with no test file modified, and `make verify-sync` passes.
