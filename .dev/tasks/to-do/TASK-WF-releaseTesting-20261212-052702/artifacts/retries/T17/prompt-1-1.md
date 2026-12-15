9c2921b5d6b062b361da6185c092a97137f558c5
Review one task for spec compliance.

Task brief: ## Task 17: Write refs/run.md and the command file

Depends on: Task 16

Covers D6.8, D7, D8, D9.2, D1.3 and D12 item 1. Create `refs/run.md` (at most 90 lines: who runs a row, evidence and grading, the rerun rule, the fix loop with its cap and `/sc:closeout <fix PR> --issue <n>`, waivers with the owner's quoted words and the printed `never_waived`, the follow-up question for Medium findings of D6.8, the printed Coder pin lines of D8 that are never run, the record and `check`, and the HANDOFF block of D9.2 verbatim) and `src/superclaude/commands/release-testing.md` (at most 95 lines; frontmatter `name: release-testing`; options `--commit <sha>` and `--team <path>`; STOP rules before `## Activation`; the sentence that the command is never a worker; a blocking `## Activation` naming `Skill sc:release-testing-protocol`; no `model:`). Create `tests/commands/test_release_testing_command.py` by adapting `tests/commands/test_closeout_command.py`.

Acceptance criteria:
- `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes, including the HANDOFF block assertion of Task 15 now pointed at `refs/run.md`.
- `make sync-dev` then `make lint-architecture` pass for the new skill and command (the command now exists).
- The command file and the skill agree on the Will bullets (asserted).


Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 9c2921b5d6b062b361da6185c092a97137f558c5
Diff against the start snapshot: diff --git a/src/superclaude/commands/release-testing.md b/src/superclaude/commands/release-testing.md
new file mode 100644
index 000000000..12e726ada
--- /dev/null
+++ b/src/superclaude/commands/release-testing.md
@@ -0,0 +1,89 @@
+---
+name: release-testing
+version: "1.0.0"
+description: "Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes (at most 2 cycles), then record the owner's go or no-go for /sc:release"
+category: workflow
+complexity: advanced
+mcp-servers: []
+personas: []
+argument-hint: "[--commit <sha>] [--team <path>]"
+---
+
+# /sc:release-testing: Test a Release Candidate
+
+Running `/sc:release-testing` is the owner's "promote now". On the repository that `origin` points at it:
+
+- **Promotes.** Puts one development commit on the staging branch through a pull request pinned to that commit, after the checks of the skill pass.
+- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test, runs the tests, and posts each result as evidence on its issue.
+- **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, and reruns the rows the fix touches, at most 2 fix cycles.
+- **Records.** Builds the Release Candidate Record and its verdict, asks the owner for go or no-go in chat, posts it, and runs the one check that `/sc:release` runs.
+
+The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. The one question asked before anything is filed is who each issue is assigned to. `/sc:release-testing` is for a person or the orchestrator, never a worker: it opens issues, merges pull requests and asks the owner.
+
+## Triggers
+
+Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself.
+
+## Usage
+
+```text
+/sc:release-testing [--commit <sha>] [--team <path>]
+```
+
+## Options
+
+| Argument | Required | Meaning |
+|---|---|---|
+| `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the tip of the development branch. A run in progress for another commit is not replaced |
+| `--team <path>` | no | The team file (or its pointer file) that proposes who each issue is assigned to. Without it, the default team file is used; when it is missing the owner names the people |
+
+## STOP rules (checked before Activation)
+
+Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--team` whose value starts with a dash; any argument that is not a flag.
+
+## Examples
+
+```text
+/sc:release-testing
+/sc:release-testing --commit 3f2a9c1
+/sc:release-testing --team ~/.config/superclaude/iteration-plan.json
+```
+
+## Outputs
+
+One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which is `/sc:release X.Y.Z` only after a passing record check. The skill keeps its working files in a private temporary directory outside the checkout.
+
+## Boundaries
+
+**Will:**
+- Resolve `<R>` from `origin` only, and pass the three role values to every script.
+- Read GitHub before every write; rerun safely after an interruption.
+- Ask the owner who each issue is assigned to, once, and go or no-go once.
+- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
+- Print the result block last, also after a stop.
+
+**Will Not:**
+- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
+- Type a branch name, or use the identity file anywhere but Wave 0.
+- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
+- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
+- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
+- Start a fourth pass on one candidate, or write to the Coder repo.
+- Show or post a secret.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:release-testing-protocol
+
+Do NOT proceed with protocol execution using only this command file.
+The full behavioral specification is in `~/.claude/skills/sc-release-testing-protocol/SKILL.md` (the project `.claude/skills/sc-release-testing-protocol/SKILL.md` copy in a dev checkout).
+
+## Related Commands
+
+| Command | Difference |
+|---|---|
+| `/sc:release` | Tags and ships the commit this command recorded; it runs the record check first |
+| `/sc:release-prep` | Prepares the version, changelog and release notes on the development branch before this command runs |
+| `/sc:pr-submit` | Opens each pull request this command needs and fixes its review findings |
+| `/sc:closeout` | Settles the bug issue of a fix after its pull request merged |
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 351f15170..ac3d2893d 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -42,9 +42,9 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
    - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`.
    - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
    - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
-- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the full sha of the staging head the row ran on), and list the open `human` rows in the result block.
+- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block.
 - **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes), never a fourth pass.
-- **Wave 4, record.** `scripts/record.sh build ROLES`. After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below.
+- **Wave 4, record.** `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three). After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).
 
 ## Reactions to a script line
 
@@ -55,15 +55,16 @@ Run the command, then look at its lines. Each row is a command to this session,
 | `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run the same script again with `--commit <X>`, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
 | `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
 | `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`) |
-| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins; write one line per row id of `templates/catalogue.md` |
+| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins; write one line per row id of `templates/catalogue.md`, and a `parent <login>` line that names a person (the parent line is never `-`) |
 | `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
 | `NEXT open_pr` | Run the `cd` line and the `/sc:pr-submit` line that follow it, then run (d) again |
 | `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand), then run the same command again |
 | `PROMOTED` | Go to Wave 2 |
 | `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
 | `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`) |
-| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first; ask once whether to file one follow-up issue for the Medium findings; then ask the owner for go or no-go in chat |
-| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` with the full sha that ends that line (on `already_final record`, its `commit=` value) |
+| `QUESTION follow_up:` | Ask the owner once the follow-up question of `refs/run.md`, before go or no-go; ask it on no other line |
+| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first; ask the owner for go or no-go in chat, on every `VERDICT` |
+| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`; `<40-hex>` is the commit that ends that line (on `already_final record`, its `commit=` value) |
 | `RECORD ok` | `record_check` is that line; `next` is `/sc:release X.Y.Z` with its `version=` value |
 | `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |
 
@@ -76,7 +77,7 @@ Print the block of `templates/result.md` last, also after a stop; every key stay
 | Scenario | Behavior |
 |---|---|
 | Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing else is done |
-| `gh auth status` fails | STOP `E-GH-AUTH`; make no other `gh` call |
+| `gh auth status` fails | STOP `E-GH-AUTH`; it runs before any other `gh` call (the role lookups of Wave 0 come first) |
 | `jq` missing | STOP `E-NO-JQ` |
 | A `REFUSE <token>` line | Not a STOP code: end the wave as the table above says; do nothing by hand |
 | Generic tokens | `gh_failed`, `no_origin`, `git_old` |
@@ -97,7 +98,7 @@ Print the block of `templates/result.md` last, also after a stop; every key stay
 
 - Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
 - Type a branch name, or use the identity file anywhere but Wave 0.
-- Run a `human` row, waive a `safety` row, or record a `PASS` over an open Blocking finding.
+- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
 - Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
 - Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
 - Start a fourth pass on one candidate, or write to the Coder repo.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
index d8022a181..58a8c8a26 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -17,6 +17,8 @@ In this order. Say the advice of the refusal line in plain words.
 
 ## Reactions of `run` and `merge`
 
+Run `scripts/promote.sh run --parent <P> --commit <X> ROLES` and `scripts/promote.sh merge --pr <n> ROLES` in the background: the checks of a pull request can take a long time. After a tool timeout run the same command again: a rerun is safe (read first, write once).
+
 | On the line | Do |
 |---|---|
 | `REFUSE checks_not_green` | Stop; tell the owner the checks of the pull request are not green; run the same command again when they are |
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
new file mode 100644
index 000000000..fb21fa576
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
@@ -0,0 +1,79 @@
+# Waves 2 to 4: running rows, evidence, the fix loop, waivers, the record
+
+Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`.
+
+## Who runs a row
+
+- The `Runner:` line of the row issue says `agent`, `live` or `human`. Open the step file the `Test plan` names and run its tiers in order, one shell per tier, in a throwaway HOME and never the real one.
+- Tier A and B run in this session or in a helper agent that hands back a result file; only this session posts. Tier C runs in an interactive live Claude Code session with the candidate installed, never by `claude -p` or `claude --print`. A step marked `[NOT RUN: 16 Nov ruling]` is not run.
+- A step marked `[PERSON]` is done by a person: post the evidence they paste. The row stays `MISSING` until it is posted. A `human` row is never run by this session: list it in `human_open`.
+- Before the Coder test template exists a `live` row runs in a stand-in session: the evidence line says `where=stand-in` and says the pin check was skipped. With no interactive session every `live` row stays `MISSING`, and only the owner's waiver covers it.
+
+## Evidence and grading
+
+- The evidence file starts with `RESULT <id> <40-hex> PASS|FAIL|SKIP`, then who ran it and where, each command with its exit code and a path or link to its output, then one line per finding: `FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <one line>`. The step ref has no colon. Post it with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES`.
+- A PASS may carry Medium and Note findings. A FAIL carries at least one Blocking finding, and a Blocking finding names its basis, never `-`. A SKIP says why the row could not run and counts as no result. A row with no result is a failure of the run, never a pass.
+- Grade by consequence. Blocking, naming which: Decision (it changes what the owner decides: a documented command, skill, agent, hook or CLI path is broken or differs from its documented result), Missing (a catalogue surface is absent, or a required step cannot be shown to work), Safety (data loss, an exposed secret, a write outside the scratch area, a guard that fails open). Medium: a real weakness that blocks nothing above (a workaround exists, a rare path, a wrong message). Note: form only (wording, a stale line number).
+- Unknown is not no: when it is unclear whether a finding is Blocking or Medium, grade it Blocking and say why. Rows `C1`, `U1` to `U3` and `A1` to `A6` are safety rows: a failure of one is always Blocking, and it is never waived.
+- Row `R1` is the review of the frozen promotion pull request: take `status` and the run log path from the result block of `/sc:pr-submit --monitor 3 --frozen-head`. `terminal_clean`, or `proposed` with no verified Medium or higher finding, is PASS; `terminal_timeout` and `terminal_augment_no_response` are PASS with a Note; `terminal_halted` and `terminal_failed` are SKIP (find the cause); each verified Medium or higher finding is a FINDING. A failed `R1` cannot rerun: a waiver clears it, or the candidate is dropped.
+
+## Reactions of waves 2 to 4
+
+| On the line | Do |
+|---|---|
+| `REFUSE bad_form` | Correct the file to the form above and post again |
+| `REFUSE safety_floor` | Grade every finding of that failed safety row Blocking, then post again |
+| `REFUSE stale_head` | The staging head moved: run the row again on the live head and post that |
+| `REFUSE pass_cap` | Do not run the row: this is a fourth head. Tell the owner (the cap below) |
+| `ROW <id> MISSING RERUN` | Run that row again on the live head and post its result |
+| `never_waived <id>:` | A safety row: tell the owner it cannot be waived; it must pass, or the candidate is dropped |
+| `not_waived <id>:` | A Blocking finding with the basis Safety is never waived, on any row: tell the owner as above |
+| `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` | Show the owner `gh workflow run <workflow> --repo <coder-repo> -f sha=<M2>` and `coder update <workspace>`, and run neither: a person runs the first, merges the pin pull request it opens, then runs the second. No path of this skill changes the Coder repo |
+
+## The rerun rule
+
+After a fix pull request merges the staging head moves. A row keeps its PASS only when its evidence commit is an ancestor of the new head and no file changed since matches its `paths`; a failed row, and a row whose `paths` is `**`, runs again. Run `scripts/record.sh build ROLES` after each merge: until a rerun row has its new result it is a to-do item, not a failure.
+
+## The fix loop and its cap
+
+- Each Blocking failure becomes one bug issue (`/sc:issue --create --mode bug`, never with `--prepare`: it would add the watcher's trigger label); two findings with one cause are one issue. Its fix is a pull request into the staging branch, `/sc:pr-submit --monitor 3 --base <staging>`, whose changelog line is placed as `refs/promote.md` says.
+- Merge it with `scripts/promote.sh merge --pr <n> ROLES` (as `refs/promote.md` says: in the background, rerun after a timeout); a person approves it. Then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`, never a bare issue close; the issue line of its result is the one that counts.
+- At most 2 fix cycles (3 passes). Several fix pull requests merged before one rerun are one cycle. Never run a fourth pass on one candidate, and never record a PASS over an open Blocking finding.
+- On `ESCALATE` show the open Blocking findings. The owner drops the candidate (`refs/promote.md`) or waives the open non-safety rows one by one with a written reason.
+
+## Waivers: the owner only
+
+- A waiver covers a non-safety row and rests on the owner's own words in this chat. Post one comment on the parent with `gh issue comment <P> --repo <R> --body-file <file>`; its first line is `WAIVE <id>[,<id>...] <40-hex> "<the owner's own words>" <reason>`. The words stay inside the quotes, with no double quote among them; the head is the live staging head; a new head needs a new waiver.
+- A waiver with no quoted words, or no reason, does not count: do not post one. Never ask the owner to waive a safety row.
+- The go prompt shows every waiver first, with its reason and the findings it covers.
+
+## Medium findings: one follow-up question
+
+On `QUESTION follow_up:` ask the owner once whether to open one issue for the Medium findings (`/sc:issue --create`, standard depth, written by this session). Yes: file it and give its URL as `--follow-up <url>` to `post`. No: the findings stay in the record only. Ask again only after an `ESCALATE`.
+
+## The record and the check
+
+Run `scripts/record.sh build ROLES`, show it, ask the owner for go or no-go in chat, then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES`. Never type the verdict, post GO over `VERDICT FAIL`, or edit a posted record. After `POSTED record` run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`: the line of the HANDOFF block below, which `release` runs before it merges.
+
+## HANDOFF to release (verbatim)
+
+```
+HANDOFF: release-testing -> release (the release design cites this block)
+
+1. Before any merge, run from the repo root of the session's folder:
+     ~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check \
+       --staging <staging> --repo <R> --head <40-hex>
+   (the project .claude/ copy in a dev checkout). <staging> comes from
+   the identity HANDOFF line; <40-hex> is the sha you will pin your merge with.
+2. It prints one line. Exit 0:  RECORD ok commit=<sha> version=X.Y.Z parent=<n>
+   Exit 1:  RECORD refuse why=<none|head_moved|not_go|unreadable>
+3. A missing script, any other exit code, and output without a "RECORD ok" line
+   all mean refuse. Merge only the sha you passed as --head.
+4. The record is a comment on the open candidate parent issue. You never parse it.
+5. Release-prep (`/sc:release-prep`: version, changelog, release notes) runs on
+   development BEFORE testing, so the tested commit is the shipped commit. You close the parent with the tag
+   link and close its open row issues with it as "not planned" (they are test
+   evidence for a candidate that shipped, and an open one could be claimed as work;
+   list them with D4.3's call, fallback `gh issue view <P> --repo <R> --json
+   subIssues`), and you keep the merge-back that brings staging into development.
+```
diff --git a/tests/commands/test_release_testing_command.py b/tests/commands/test_release_testing_command.py
new file mode 100644
index 000000000..5b3290387
--- /dev/null
+++ b/tests/commands/test_release_testing_command.py
@@ -0,0 +1,184 @@
+"""Static tests for the /sc:release-testing command file (design sections 1, 12 item 1).
+
+Enforcement type: STATIC (command file text). Adapted from test_closeout_command.py;
+the closeout plugin-mirror test is dropped because this command has no plugin copy
+(design section 12 item 9).
+"""
+
+import re
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[2]
+COMMAND = ROOT / "src/superclaude/commands/release-testing.md"
+SKILL = ROOT / "src/superclaude/skills/sc-release-testing-protocol/SKILL.md"
+
+COMMAND_CAP = 95
+OPTION_ROWS = ["--commit", "--team"]
+FORBIDDEN_OPTIONS = [
+    "--repo",
+    "--dry-run",
+    "--supersede",
+    "--close",
+    "--unattended",
+    "--assignees",
+    "--development",
+    "--staging",
+    "--release",
+]
+
+
+def _text() -> str:
+    return COMMAND.read_text(encoding="utf-8")
+
+
+def _frontmatter() -> dict:
+    head = _text().split("\n---\n", 1)[0]
+    assert head.startswith("---\n")
+    fields = {}
+    for line in head[4:].splitlines():
+        key, _, value = line.partition(":")
+        fields[key.strip()] = value.strip()
+    return fields
+
+
+def _options_first_cells() -> list[str]:
+    section = _text().split("## Options", 1)[1].split("\n## ", 1)[0]
+    cells = []
+    for line in section.splitlines():
+        if not line.startswith("| `"):
+            continue
+        cell = line.strip().strip("|").split("|")[0].strip().strip("`")
+        cells.append(cell.split(" ")[0])
+    return cells
+
+
+def _bullets(text: str, start: str, end: str) -> list[str]:
+    block = text.split(start, 1)[1].split(end, 1)[0]
+    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]
+
+
+def test_frontmatter_fields():
+    fields = _frontmatter()
+    assert fields["name"] == "release-testing"
+    assert fields["version"]
+    assert fields["description"]
+    assert fields["category"] == "workflow"
+    assert fields["complexity"]
+    assert "mcp-servers" in fields
+    assert "personas" in fields
+    assert fields["argument-hint"] == '"[--commit <sha>] [--team <path>]"'
+
+
+def test_no_model_is_set():
+    assert "model" not in _frontmatter()
+    assert not re.search(r"^model:", _text(), re.M)
+
+
+def test_options_table_lists_exactly_the_two_arguments():
+    assert _options_first_cells() == OPTION_ROWS
+
+
+def test_no_forbidden_option_is_listed():
+    cells = _options_first_cells()
+    for flag in FORBIDDEN_OPTIONS:
+        assert flag not in cells
+    assert "--repo" not in _text()
+    assert "--supersede" not in _text()
+
+
+def test_options_agree_with_the_skill_text():
+    """The skill's opening paragraph names the same two options."""
+    skill = SKILL.read_text(encoding="utf-8")
+    assert "`--commit <sha>` and `--team <path>`" in skill
+    text = _text()
+    assert "`--commit <sha>`" in text and "`--team <path>`" in text
+    usage = text.split("## Usage", 1)[1].split("```", 2)[1]
+    assert "[--commit <sha>] [--team <path>]" in usage
+
+
+def test_stop_rules_come_before_activation():
+    text = _text()
+    stops = text.index("## STOP rules")
+    assert stops < text.index("## Activation")
+    rules = text[stops : text.index("\n## ", stops + 1)]
+    for rule in (
+        "an unknown flag",
+        "a flag with no value",
+        "a repeated flag",
+        "a `--commit` that is not 7 to 40 hex digits",
+        "a `--team` whose value starts with a dash",
+        "any argument that is not a flag",
+    ):
+        assert rule in rules
+    assert "usage block" in rules and "no write" in rules
+
+
+def test_commit_rule_is_the_one_the_scripts_apply():
+    """The 7 to 40 hex digit rule of the STOP line is the one of every script."""
+    scripts = ROOT / "src/superclaude/skills/sc-release-testing-protocol/scripts"
+    for name in ("promote.sh", "file-tests.sh", "record.sh"):
+        body = (scripts / name).read_text(encoding="utf-8")
+        assert "[0-9a-fA-F]{7,40}" in body, name
+
+
+def test_command_is_at_most_95_lines():
+    assert len(_text().splitlines()) <= COMMAND_CAP
+
+
+def test_activation_names_the_skill():
+    activation = _text().split("## Activation", 1)[1].split("\n## ", 1)[0]
+    assert "> Skill sc:release-testing-protocol" in activation
+    assert "**MANDATORY**" in activation
+    assert "Do NOT proceed with protocol execution using only this command file" in (
+        activation
+    )
+    assert "~/.claude/skills/sc-release-testing-protocol/SKILL.md" in activation
+    assert ".claude/skills/sc-release-testing-protocol/SKILL.md" in activation
+    # The installed copy is named first, the project copy second.
+    assert activation.index("~/.claude/skills/") < activation.index(
+        "(the project `.claude/skills/"
+    )
+
+
+def test_the_skill_the_activation_names_exists_and_pairs_with_the_command():
+    assert SKILL.is_file()
+    assert SKILL.parent.name == "sc-release-testing-protocol"
+    assert COMMAND.stem == SKILL.parent.name.removeprefix("sc-").removesuffix(
+        "-protocol"
+    )
+
+
+def test_the_command_is_never_a_worker_and_has_no_unattended_mode():
+    text = _text()
+    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
+    assert "never a worker" in text
+
+
+def test_no_source_tree_path():
+    assert "src/superclaude" not in _text()
+
+
+def test_no_branch_name_and_no_dash_characters():
+    text = _text()
+    # The names are joined from parts so that this file types none of them either.
+    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
+    assert re.findall(rf"\b(?:{names})\b", text) == []
+    assert chr(0x2014) not in text and chr(0x2013) not in text
+
+
+def test_boundaries_match_the_skill_will_do_and_will_not_do():
+    command = _text()
+    skill = SKILL.read_text(encoding="utf-8")
+    will = _bullets(command, "**Will:**", "**Will Not:**")
+    will_not = _bullets(command, "**Will Not:**", "## Activation")
+    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
+    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
+    assert will and will_not
+    assert will == skill_will
+    assert will_not == skill_will_not
+
+
+def test_the_command_names_the_one_question_and_the_resume_rule():
+    text = _text()
+    assert "who each issue is assigned to" in text
+    assert "running the command again resumes an interrupted run" in text
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 57ebf50bc..e3bb2291c 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1,28 +1,29 @@
-"""Tests for the text of the sc-release-testing-protocol skill (SKILL.md, refs/promote.md).
+"""Tests for the text of the sc-release-testing-protocol skill (SKILL.md, refs/promote.md,
+refs/run.md).
 
-The text states no fact about what a script prints, reads or writes, except three
-read-only claims worded as the script headers word them. Every script sentence is a
-command line, or "On <line form>: <action>", or a rule of the design. So the tests take
-every fact from the scripts and nothing is a hand-written phrase ledger:
+The text states no fact about what a script prints, reads or writes, except read-only
+claims worded as the script headers word them (and the exit codes of ``build``, worded
+as its header words them). Every script sentence is a command line, or "On <line form>:
+<action>", or a rule of the design. So the tests take every fact from the scripts and
+nothing is a hand-written phrase ledger:
 
 * each command line of the text is run through the real script (a fake ``gh`` that fails
   every call, a scratch git repository): a wrong or missing flag is a usage exit (2),
-  which the script's own ``parse_flags`` and ``need_set`` decide;
+  which the script's own ``parse_flags`` and ``need_set`` decide; the command line of the
+  HANDOFF block of ``refs/run.md`` is run the same way;
 * the set of ``(script, subcommand)`` pairs of the text is the set of arms of the three
   dispatchers;
 * every refusal token the text names is a token the scripts refuse with, and every token
   the scripts refuse with is named in the text;
 * every line word the text keys a reaction by is a word a script prints, read from the
-  code lines of the scripts;
+  code lines of the scripts, and every ``key=`` word of a backticked line form is a key
+  of the matching ``printf`` of the script;
 * the style rules (no verb that describes a script, no stray number) are text checks.
 
 The scripts themselves are tested in ``test_release_testing_promote.py``,
 ``test_release_testing_file_tests.py`` and ``test_release_testing_record.py``; the
-templates in ``test_release_testing_templates.py``.
-
-``refs/run.md`` is written by the next task. Until it exists it is named in the files
-table and is the one path allowed to be missing (``PENDING``); once it exists it is
-checked like any other file.
+templates in ``test_release_testing_templates.py``. The HANDOFF block of D9.2 is kept
+word for word in ``refs/run.md``; its key words are pinned in the record test.
 """
 
 from __future__ import annotations
@@ -52,7 +53,7 @@ RESULT_TEMPLATE = SKILL_DIR / "templates" / "result.md"
 SCRIPTS_DIR = SKILL_DIR / "scripts"
 SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
 
-PENDING = {"refs/run.md"}
+PR_SUBMIT_MODELS = REPO_ROOT / "src" / "superclaude" / "pr_submit" / "models.py"
 STOP_CODES = {"E-NO-ROLE", "E-GH-AUTH", "E-NO-JQ"}
 SKILL_CAP = 110
 PROMOTE_CAP = 45
@@ -70,6 +71,10 @@ READ_ONLY = {
     "promote.sh": "check changes no remote and no ref",
     "record.sh": "writes NOTHING on GitHub (reads only; it fetches origin into this checkout)",
 }
+# The exit codes of `record.sh build`, worded as its header words them.
+EXIT_CODES = "Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE"
+# The one step marker whose date is a digit run the number rule must not count.
+NOT_RUN_MARKER = "[NOT RUN: 16 Nov ruling]"
 # The verbs that would describe what a script does in the third person.
 BANNED_VERBS = re.compile(
     r"\b(?:prints|printed|printing|writes|reads|outputs|emits)\b", re.I
@@ -127,7 +132,7 @@ def read(path: Path) -> str:
 
 def text_files() -> list[Path]:
     """The Markdown files that carry the skill's instructions."""
-    return [p for p in (SKILL_MD, PROMOTE_MD, RUN_MD) if p.is_file()]
+    return [SKILL_MD, PROMOTE_MD, RUN_MD]
 
 
 def without_fences(text: str) -> str:
@@ -220,11 +225,12 @@ def commands_of_text() -> list[tuple[str, str, str]]:
 
     A command line is a backtick span that starts ``scripts/<script>.sh <sub>``. Every
     mention of that form in the text must be the start of such a span, so a command
-    line cannot hide inside a sentence.
+    line cannot hide inside a sentence. A fenced block is skipped: the HANDOFF block of
+    ``refs/run.md`` is kept word for word and is run by its own test.
     """
     found = []
     for path in text_files():
-        text = read(path)
+        text = without_fences(read(path))
         loose = [m.start() for m in COMMAND.finditer(text)]
         starts = [
             m.start(1)
@@ -260,8 +266,7 @@ def test_frontmatter_has_name_description_and_tools_and_no_model() -> None:
 def test_line_caps_are_asserted() -> None:
     assert len(read(SKILL_MD).splitlines()) <= SKILL_CAP
     assert len(read(PROMOTE_MD).splitlines()) <= PROMOTE_CAP
-    if RUN_MD.is_file():
-        assert len(read(RUN_MD).splitlines()) <= RUN_CAP
+    assert len(read(RUN_MD).splitlines()) <= RUN_CAP
 
 
 def test_no_src_superclaude_path_in_any_file_of_the_skill() -> None:
@@ -283,13 +288,13 @@ def test_files_table_names_every_file_and_every_named_path_exists() -> None:
     rows = table_rows(read(SKILL_MD), "Files of this skill")
     named = {re.sub(r"^`|`$", "", row[0]) for row in rows}
     on_disk = {rel(p) for p in skill_files()} - {"SKILL.md"}
-    assert sorted(n for n in named if n not in on_disk) == sorted(PENDING - on_disk)
+    assert sorted(named - on_disk) == []
     assert sorted(on_disk - named) == []
-    assert PENDING <= named
+    assert "refs/run.md" in named
 
 
 def test_every_path_named_in_running_text_is_a_file_of_the_skill() -> None:
-    on_disk = {rel(p) for p in skill_files()} | PENDING
+    on_disk = {rel(p) for p in skill_files()}
     for path in text_files():
         running = set(
             re.findall(r"(?:refs|templates|scripts)/[A-Za-z0-9_.-]+\.\w+", read(path))
@@ -530,7 +535,11 @@ def test_every_refusal_token_the_text_names_is_one_the_scripts_refuse_with() ->
     known = all_refusal_tokens() | set(check_why_tokens())
     result_keys = set(re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M))
     # `not_run` is a value of the `record_check` key of the result block, not a refusal.
-    allowed = known | result_keys | {"not_run"}
+    # The `terminal_*` words are the statuses of the pr-submit result block that row R1
+    # reads: they come from its own model, not from this skill.
+    statuses = set(re.findall(r'"(terminal_[a-z_]+)"', read(PR_SUBMIT_MODELS)))
+    assert {"terminal_clean", "terminal_halted", "terminal_failed"} <= statuses
+    allowed = known | result_keys | statuses | {"not_run"}
     for path in text_files():
         for span in spans(read(path)):
             if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", span):
@@ -663,6 +672,15 @@ def test_the_bare_lower_case_lines_are_in_the_code_of_the_scripts() -> None:
     assert "`orphan`" in text and "`already_final record`" in text
     assert printed_in_code("orphan")
     assert printed_in_code("already_final", "record")
+    # refs/run.md keys reactions by these bare lines.
+    run = read(RUN_MD)
+    for words in (
+        ("never_waived",),
+        ("not_waived",),
+        ("already_final", "merge"),
+    ):
+        assert f"`{' '.join(words)} " in run, words
+        assert printed_in_code(*words), words
 
 
 def test_the_few_line_forms_the_text_spells_out_match_the_scripts() -> None:
@@ -738,6 +756,7 @@ def test_a_reaction_to_a_line_more_than_one_script_prints_is_true_for_each_print
     tables = (
         (SKILL_MD, "Reactions to a script line"),
         (PROMOTE_MD, "Reactions of `run` and `merge`"),
+        (RUN_MD, "Reactions of waves 2 to 4"),
     )
     shared = {}
     for path, heading in tables:
@@ -782,6 +801,16 @@ def test_the_read_only_claims_are_worded_as_the_script_headers_word_them() -> No
         assert phrase in text, (script, phrase)
 
 
+def test_the_exit_codes_of_build_are_worded_as_its_header_words_them() -> None:
+    assert EXIT_CODES in header_text("record.sh")
+    skill = " ".join(read(SKILL_MD).split())
+    assert f"`scripts/record.sh build ROLES` ({EXIT_CODES}:" in skill
+    # The three codes are the three the script exits with after the report.
+    script = read(SCRIPTS_DIR / "record.sh")
+    build = script[script.index("\ncmd_build() {") :].split("\n}\n", 1)[0]
+    assert {"rc=10", "rc=0", "rc=11"} <= set(re.findall(r"rc=\d+", build))
+
+
 def test_no_third_person_verb_describes_a_script_outside_the_read_only_claims() -> None:
     for path in text_files():
         text = without_fences(read(path))
@@ -793,6 +822,7 @@ def test_no_third_person_verb_describes_a_script_outside_the_read_only_claims()
 def test_no_number_but_a_wave_number_or_a_cap_and_no_minutes_figure() -> None:
     for path in text_files():
         text = without_fences(read(path))
+        text = text.replace(EXIT_CODES, "").replace(NOT_RUN_MARKER, "")
         text = re.sub(r"<[^>]*>", "", text)  # <40-hex>, <sha7>
         text = re.sub(r"\b[A-Z]\d{1,2}C?\b", "", text)  # row ids
         assert re.findall(r"\d+", text) and all(
@@ -809,6 +839,11 @@ def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
             # "gh api" alone names the tool in a sentence about the form of its path.
             if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
                 continue
+            # The Coder pin line is shown to the owner and never run: it names the Coder
+            # repository, which is not `origin`.
+            if cmd.startswith("gh workflow run "):
+                assert "--repo <coder-repo>" in cmd, (rel(path), cmd)
+                continue
             ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
             assert ok, (rel(path), cmd)
     assert seen >= 4
@@ -825,3 +860,182 @@ def test_the_drop_commands_list_only_open_sub_issues() -> None:
         'gh issue close <P> --repo <R> --reason "not planned"',
     ):
         assert command in text, command
+
+
+# ---------------------------------------------------------------------------
+# The key words of every line form of the text are the key words of the script
+# ---------------------------------------------------------------------------
+
+SKIP_LEAD = ("gh ", "coder ", "/sc:", "git ", "scripts/", "WAIVE")
+
+
+def printing_code(words: tuple[str, ...]) -> list[str]:
+    """The code lines of the scripts that start a quoted string with these words."""
+    phrase = re.escape(" ".join(words))
+    pattern = re.compile(rf"""['"](?:REFUSE )?{phrase}(?:[ '"\\:]|$)""")
+    return [
+        line for name in SCRIPTS for line in code_lines(name) if pattern.search(line)
+    ]
+
+
+def line_form_spans() -> list[tuple[str, str, tuple[str, ...], list[str]]]:
+    """``(file, span, lead words, keys)`` of every backticked line form that holds ``key=``.
+
+    The lead words are the words before the first placeholder or ``key=`` word, so
+    ``RECORD ok commit=<sha> version=X.Y.Z parent=<n>`` has the lead ``RECORD ok`` and
+    the keys ``commit``, ``version`` and ``parent``.
+    """
+    found = []
+    for path in text_files():
+        for span in spans(read(path)):
+            if span.startswith(SKIP_LEAD):
+                continue
+            lead = []
+            for word in span.split():
+                if "<" in word or "=" in word:
+                    break
+                lead.append(word)
+            keys = re.findall(r"(?<![\w-])([A-Za-z_]+)=", span)
+            if lead and keys:
+                found.append((rel(path), span, tuple(lead), keys))
+    return found
+
+
+def test_every_key_word_of_a_line_form_in_the_text_is_a_key_of_the_script_line() -> (
+    None
+):
+    forms = line_form_spans()
+    leads = {lead for _, _, lead, _ in forms}
+    # The gate is not empty: the forms of the three scripts are all in the text.
+    assert {
+        ("PARENT",),
+        ("candidate_open",),
+        ("RECORD", "refuse"),
+        ("MERGED",),
+        ("already_final", "merge"),
+    } <= leads, sorted(leads)
+    for name, span, lead, keys in forms:
+        printed = "\n".join(printing_code(lead))
+        assert printed, (name, span, "no script line starts with these words")
+        for key in keys:
+            assert f"{key}=" in printed, (name, span, key)
+
+
+def test_a_bare_key_word_in_the_text_is_a_key_of_some_script_line() -> None:
+    everything = "\n".join("\n".join(code_lines(name)) for name in SCRIPTS)
+    seen = set()
+    for path in text_files():
+        for span in spans(read(path)):
+            if re.fullmatch(r"[a-z_]+=", span):
+                seen.add(span)
+                assert span in everything, (rel(path), span)
+    assert {"commit=", "version=", "why="} <= seen, sorted(seen)
+
+
+def test_the_changed_key_word_would_fail_the_comparison() -> None:
+    """The comparison is not vacuous: a key the script line lacks is found missing."""
+    printed = "\n".join(printing_code(("RECORD", "ok")))
+    assert "commit=" in printed and "version=" in printed and "parent=" in printed
+    assert "sha=" not in printed and "ver=" not in printed
+
+
+# ---------------------------------------------------------------------------
+# refs/run.md: the evidence refusals, the HANDOFF block, the carried SKILL.md items
+# ---------------------------------------------------------------------------
+
+
+def test_the_evidence_refusals_of_run_md_are_the_refusals_of_record_result() -> None:
+    own = {
+        token
+        for token in refusal_tokens()["record.sh"]
+        if re.search(rf"\brefuse {token}\b", "\n".join(code_lines("record.sh")))
+    }
+    for token in ("bad_form", "safety_floor", "stale_head", "pass_cap"):
+        assert token in own
+        for other in ("promote.sh", "file-tests.sh"):
+            assert token not in refusal_tokens()[other], (token, other)
+        assert f"`REFUSE {token}`" in read(RUN_MD), token
+
+
+def handoff_block() -> str:
+    text = read(RUN_MD)
+    start = text.index("## HANDOFF to release")
+    block = re.search(r"^```\n(.*?)^```", text[start:], flags=re.M | re.S)
+    assert block
+    return block.group(1)
+
+
+def test_the_handoff_block_is_kept_word_for_word_in_run_md() -> None:
+    block = handoff_block()
+    lines = block.splitlines()
+    assert lines[0] == (
+        "HANDOFF: release-testing -> release (the release design cites this block)"
+    )
+    assert [ln[:2] for ln in lines if re.match(r"\d\. ", ln)] == [
+        "1.",
+        "2.",
+        "3.",
+        "4.",
+        "5.",
+    ]
+    assert re.search(
+        r"Exit 0:\s+RECORD ok commit=<sha> version=X\.Y\.Z parent=<n>", block
+    )
+    assert re.search(
+        r"Exit 1:\s+RECORD refuse why=<none\|head_moved\|not_go\|unreadable>", block
+    )
+    assert "Merge only the sha you passed as --head." in block
+    # The block sits last in the file, so the file ends with its closing fence.
+    assert read(RUN_MD).rstrip().endswith("```")
+
+
+@needs_tools
+def test_the_command_line_of_the_handoff_block_is_accepted_by_record_check(
+    tmp_path: Path,
+) -> None:
+    found = re.search(
+        r"~/\.claude/skills/sc-release-testing-protocol/scripts/record\.sh check \\\n\s+(--staging .*)",
+        handoff_block(),
+    )
+    assert found
+    repo = ScratchRepo(tmp_path, random_roles())
+    repo.gh.fail_all()
+    values = placeholder_values(repo, tmp_path)
+    args = concrete(found.group(1).split(), repo, values)
+    assert args[0] == "--staging" and "--repo" in args and "--head" in args
+    result = repo.run(SCRIPTS_DIR / "record.sh", "check", *args)
+    assert result.code == 1, (result.stdout, result.stderr)
+    assert result.stdout.startswith("RECORD refuse why=")
+
+
+def test_the_carried_items_of_the_task_16_reviews_are_in_the_skill_text() -> None:
+    skill = read(SKILL_MD)
+    flat = " ".join(skill.split())
+    # (1) <sha> of `result --commit` is the live staging head; `check --head` takes the
+    # commit that ends the POSTED record line.
+    assert (
+        "`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`"
+        in flat
+    )
+    assert "`<40-hex>` is the commit that ends that line" in flat
+    # (2) no waiver without the owner's own quoted words.
+    will_not = skill[skill.index("## Will Not Do") :]
+    assert "waive any row without the owner's own quoted words" in will_not
+    # (5) E-GH-AUTH comes before any other `gh` call.
+    assert "it runs before any other `gh` call" in flat
+    # (6) the follow-up question only on the QUESTION line, go or no-go on every VERDICT.
+    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
+    assert "`QUESTION follow_up:`" in rows
+    verdict = rows["`VERDICT`"]
+    assert "go or no-go" in verdict and "follow-up" not in verdict
+    # (7) the parent line of the assignees file names a person.
+    assert (
+        "a `parent <login>` line that names a person (the parent line is never `-`)"
+        in flat
+    )
+    # (8) the exit codes of build and the flow-back pull request before a drop.
+    assert EXIT_CODES in flat
+    assert "open the pull request from staging into development" in flat
+    # The run and merge commands of refs/promote.md run in the background.
+    promote = " ".join(read(PROMOTE_MD).split())
+    assert "in the background" in promote and "a rerun is safe" in promote
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 240122537..cc33f4904 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3446,14 +3446,13 @@ def test_the_record_script_posts_and_checks_with_the_exact_words_of_the_handoff(
 # -- the HANDOFF block of D9.2 in refs/run.md -----------------------------------
 
 
-@pytest.mark.skipif(
-    not RUN_MD.exists(),
-    reason="refs/run.md is written by Task 17; Task 17 turns this check on",
-)
 def test_the_handoff_block_in_run_md_names_the_command_the_line_and_the_exit_codes() -> (
     None
 ):
     text = RUN_MD.read_text(encoding="utf-8")
+    assert (
+        "~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check" in text
+    )
     assert "record.sh check" in text
     for flag in ("--staging", "--repo", "--head"):
         assert flag in text, flag

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
