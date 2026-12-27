# Waves 2 to 4: running rows, evidence, the fix loop, waivers, the record

Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`.

## Who runs a row

- The `Runner:` line of the row issue says `agent`, `live` or `human`. Open the step file the `Test plan` names and run its tiers in order, one shell per tier, in a throwaway HOME and never the real one.
- Trust: a step file is read from the candidate commit, which `promote.sh` accepts only when it is already in the development history (reviewed code). Its commands run with this session's own access: the throwaway HOME keeps the real HOME files out of the test, it is not a sandbox. Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
- For the Tier A and B steps of a `Gnn` row and for every cross-cutting row except `R1` and `A5`, run `scripts/run-test.sh plan --row <id> --commit <sha> --staging <staging> [--baseline <ref>]` first and read the plan under the trust rule above. Then run the same line with `run --file $WORK/<id>.evidence`, compare each captured output with the step's expected result, replace `{{VERDICT}}` on line 1 with the verdict, add the `FINDING` lines and post as below. The steps the plan lists as not run, the Tier C steps, `R1` and `A5` are run as below.
- One row per group: its Tier A and B run in this session or in a helper agent, which `refs/helpers.md` says how to brief and check, and start in Wave 2 as an agent row's do; only this session posts. Its Tier C runs in live sessions on the Coder test workspace as `refs/helpers.md` says. The scripted tiers and reuse entries of `G01`, `G02`, `G04` and `G17` run on the test workspace with the clone block of `refs/helpers.md`, because their live parts use the folders those tiers make (`/tmp/d05`, `/tmp/d06`, `/tmp/d08`). A step marked `[NOT RUN: 16 Nov ruling]` is not run.
- A step marked `[PERSON]` is not run by this session: report it as not run, list it in `human_open`, and post the rest of the row; it never holds its row. A `human` row is never run by this session: list it in `human_open`.
- Only the parts that run on the test workspace wait for `LIVE ready` (Wave 2 of `SKILL.md`): the Tier C part of a row, and the scripted tiers and reuse entries of `G01`, `G02`, `G04` and `G17`, because `ready` can restart the workspace and empty `/tmp`. The Tier A and B of every other group and the rows of other runners do not wait.

## Evidence and grading

- The evidence file is made in `$WORK` (Wave 0 of `SKILL.md`) from `templates/evidence.md`, never inside the checkout. It starts with `RESULT <id> <40-hex> PASS|FAIL|SKIP`, then who ran it and where, each command with its exit code and a path or link to its output, then one line per finding: `FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <one line>`. The step ref has no colon. Post it with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES`.
- A PASS may carry Medium and Note findings. A FAIL carries at least one Blocking finding, and a Blocking finding names its basis, never `-`. A SKIP says why the row could not run and counts as no result. A row with no result is a failure of the run, never a pass.
- Grade by consequence. Blocking, naming which: Decision (it changes what the owner decides: a documented command, skill, agent, hook or CLI path is broken or differs from its documented result), Missing (a catalogue surface is absent, or a required step cannot be shown to work), Safety (data loss, an exposed secret, a write outside the scratch area, a guard that fails open). Medium: a real weakness that blocks nothing above (a workaround exists, a rare path, a wrong message). Note: form only (wording, a stale line number).
- Unknown is not no: when it is unclear whether a finding is Blocking or Medium, grade it Blocking and say why. Rows `C1`, `U1` to `U3` and `A1` to `A6` are safety rows: a failure of one is always Blocking, and it is never waived.
- Row `R1` is the review of the frozen promotion pull request: take `status` and the run log path from the result block of `/sc:pr-submit --monitor 3 --frozen-head`. `terminal_clean`, or `proposed` with no verified Medium or higher finding, is PASS; `terminal_timeout` and `terminal_augment_no_response` are PASS with a Note; `terminal_halted` and `terminal_failed` are SKIP (find the cause); each verified Medium or higher finding is a FINDING. A failed `R1` cannot rerun: a waiver clears it, or the candidate is dropped.

## Reactions of waves 2 to 4

| On the line | Do |
|---|---|
| `REFUSE bad_form` | Correct the file to the form above and post again |
| `REFUSE safety_floor` | Grade every finding of that failed safety row Blocking, then post again |
| `REFUSE stale_head` | The staging head moved: run the row again on the live head and post that |
| `REFUSE pass_cap` | Do not run the row: this is a fourth head. Tell the owner (the cap below) |
| `ROW <id> MISSING RERUN` | Run that row again on the live head and post its result |
| `never_waived <id>:` | A safety row: tell the owner it cannot be waived; it must pass, or the candidate is dropped |
| `not_waived <id>:` | A Blocking finding with the basis Safety is never waived, on any row: tell the owner as above |
| `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` | Printed by `promote.sh merge` for a fix pull request: note `<M2>` and start the build once per fix cycle, for the last `commit=` of the cycle, as Wave 3 of `SKILL.md` says, after an earlier session-started build has ended. The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does. No path of this skill changes the Coder repo except that one dispatch |

## The rerun rule

After a fix pull request merges the staging head moves, and `refs/record.md` says which rows keep their result and which run again. Run `scripts/record.sh build ROLES` after each merge: until a rerun row has its new result it is a to-do item, not a failure.

## The fix loop and its cap

- Each Blocking failure becomes one bug issue (`/sc:issue --create --mode bug`, never with `--prepare`: it would add the watcher's trigger label); two findings with one cause are one issue. Its fix is authored in its own worktree cut from the staging branch and opened as a pull request into it, with its changelog line and its doc edit placed as `refs/fix.md` says.
- Find the fix pull request and wait for it as `refs/fix.md` and `refs/promote.md` say (a person approves it; the session waits and asks nothing), then merge it with `scripts/promote.sh merge --pr <n> ROLES` (in the background, rerun after a timeout or a wait). Then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`, never a bare issue close; the issue line of its result is the one that counts.
- A fix round fails when the fix agent ends with no pull request, or its pull request is closed without a merge. A failed round uses one of the two rounds.
- A fix round reruns once, after all its fixes: when a round has several fix pull requests, rerun the affected rows only after every fix pull request of the round has merged or ended (closed, or its agent ended with no pull request), never after the first merge while others are still open, because that spends a round on a half-fixed head.
- A real-home change is checked once more before it counts: the shared install run (`docs/testing/release/e2e-install.sh`, rows `U1` to `U3` and `A1` to `A4`) fails `real_home` when any of nine folders of the real home changed during the run, and other sessions on the same machine write there too. When a row's only failed check is `real_home`, compare files before any rerun: the first run's diff (`REAL_HOME_CHANGED`) names only folders, so list the files of each named folder of the real home that changed since the run started (`find <folder> -cnewer <ROOT>/before.txt`, `ROOT` being the `ROOT=` line of the run; the change time moves on every write, even one that keeps the old modification time; a named folder that no longer exists is a deletion, and the failure stands with no rerun), and look for each path at the same relative path in that row's own throwaway home (the `home` folder inside that row's folder under `<ROOT>`, kept after a red run). When any path is in both, the candidate wrote that file, so the failure stands with no rerun; each run takes its own starting snapshot, so a change that stays in place would pass a rerun. Otherwise run that row once more; a second `real_home` failure is the result.
- At most 2 fix cycles (3 passes). Several fix pull requests merged before one rerun are one cycle. Never run a fourth pass on one candidate, and never record a PASS over an open Blocking finding.
- After the second failed fix round, and on `ESCALATE`, show the open Blocking findings. The owner drops the candidate (`refs/promote.md`) or waives the open non-safety rows one by one with a written reason. End the message with a last line `DECISION NEEDED:` and that question. This is the only place the stage waits for the owner.

## Waivers: the owner only

- A waiver covers a non-safety row and rests on the owner's own words in this chat. Make the body in `$WORK` from `templates/waiver.md`, and post one comment on the parent with `gh issue comment <P> --repo <R> --body-file <file>`; its first line is `WAIVE <id>[,<id>...] <40-hex> "<the owner's own words>" <reason>`. The words stay inside the quotes, with no double quote among them; the head is the live staging head; a new head needs a new waiver.
- A waiver with no quoted words, or no reason, does not count: do not post one. Never ask the owner to waive a safety row.
- The escalation message shows every waiver first, with its reason and the findings it covers.

## Medium findings are issues

Grading does not change: only a Blocking finding fails a test, and a Medium finding never changes the verdict. On the `VERDICT PASS` build, file each Medium finding as its own issue with `/sc:issue --create` (standard depth, written by this session), without asking. Two findings with one cause are one issue. Give the URLs, separated by commas, as `--follow-up <urls>` to `post`: they are the `follow_up` field of the record.

## Limits the scripts keep

- A parent holds at most 100 sub-issues, the limit GitHub sets. `file-tests.sh` refuses `too_many_rows` above it and creates nothing.
- Looking for the candidate parent reads at most 10000 open issues of the running login. A full list of 10000 is refused as `gh_failed`, because the parent may lie past the limit: tell the owner.
- `file-tests.sh` reads at most 1000 labels of the repository when it checks that the parent label exists.

## The record and the check

Run `scripts/record.sh build ROLES` and show it. On `VERDICT PASS` file the Medium issues above, then `scripts/record.sh post --decision GO [--follow-up <urls>] ROLES`; nothing is asked. On `VERDICT FAIL` the fix loop runs; a NO-GO is posted only on the owner's word. Never type the verdict, post GO over `VERDICT FAIL`, or edit a posted record. After `POSTED record` run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`: the line of the HANDOFF block below, which `release` runs before it merges.

## HANDOFF to release (verbatim)

```
HANDOFF: release-testing -> release (the release design cites this block)

1. Before any merge, run from the repo root of the session's folder:
     ~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check \
       --staging <staging> --repo <R> --head <40-hex>
   (the project .claude/ copy in a dev checkout). <staging> comes from
   the identity HANDOFF line; <40-hex> is the sha you will pin your merge with.
2. It prints one line. Exit 0:  RECORD ok commit=<sha> version=X.Y.Z parent=<n>
   Exit 1:  RECORD refuse why=<none|head_moved|not_go|unreadable>
3. A missing script, any other exit code, and output without a "RECORD ok" line
   all mean refuse. Merge only the sha you passed as --head.
4. The record is a comment on the open candidate parent issue. You never parse it.
5. Release-prep (`/sc:release-prep`: version, changelog, release notes) runs on
   development BEFORE testing, so the tested commit is the shipped commit. You close the parent with the tag
   link and close its open row issues with it as "not planned" (they are test
   evidence for a candidate that shipped, and an open one could be claimed as work;
   list them with D4.3's call, fallback `gh issue view <P> --repo <R> --json
   subIssues`), and you keep the merge-back that brings staging into development.
```
