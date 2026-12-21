7146b884abb09be2b13f32ff52d5dabee7c79520
Review one task for spec compliance.

Task brief: ## Task 5: W2b, the LIVE reactions and the person-step rule in `SKILL.md`, `refs/run.md`, `refs/result.md` and `refs/promote.md`

Depends on: Task 4

In `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`: add `scripts/live-session.sh` to the files table and to the script list of line 17 (it takes no role flag); change the `refs/helpers.md` row to "how a helper agent is briefed and how live sessions are driven"; add the shared parameters `TEST_WORKSPACE` (`clay/rt-staging-1478`) and `TEST_ENVIRONMENT` (`rt-staging-1478`), with no command option; in Wave 2, after reading the build's ending line, on `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` run `scripts/live-session.sh ready --workspace <TEST_WORKSPACE> --environment <TEST_ENVIRONMENT> --head <40-hex> --version <version>` before the first live part (keep the sentence "Before the first `live` row, read the line that ends the build script"); in Wave 3, run `ready` again with each fix round's version, only after every live session of the previous pass is closed; in the reactions table rewrite the `TEMPLATE_BUILD` row (line 104) so its done and resumed text runs `ready` with the `version=` value, dropping both the person step ("a person with template admin rights makes it the active version and updates the test workspace; this session does neither and prints no command for it") and the failure clause "run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver" (a failed build: the live parts cannot run, as for `LIVE not_ready`); add a `LIVE` row (`LIVE ready`: run the live parts; `LIVE not_ready`: the live parts cannot run, each affected group row posts SKIP with the reason and keeps its Tier A and B results in its evidence, A5 stays `MISSING`, and Wave 4 stops for the owner as it does for missing rows); add `LIVE not_ready` and `LIVE refuse` to the error table. Do not write the literal `coder update` in any text file of the skill (the script runs it). In `refs/run.md` "Who runs a row" (lines 7-12): one row per group; its Tier A and B start in Wave 2 as an agent row's do and only its Tier C waits for `LIVE ready` (line 12); Tier C runs as `refs/helpers.md` says; the scripted tiers and reuse entries of G01, G02, G04 and G17 run on the test workspace with the clone block of `refs/helpers.md` (their live parts use `/tmp/d05`, `/tmp/d06`, `/tmp/d08`, which those tiers make); a `[PERSON]` step (line 11) is reported as not run, listed in `human_open`, and never holds its row; in line 9 drop "(its interactive parts are run by hand)" and "the `GnnC` rows"; in the merge reactions row (line 33) delete "making the version active and updating the test workspace is a person's step and is said in words only". In `refs/result.md` the `human_open` row also lists each `[PERSON]` step reported as not run (for example `G17 Step 8`) and says it changes neither `status` nor the verdict. In `refs/promote.md` line 71 replace "a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either" with: release testing moves the test workspace to that version itself (`scripts/live-session.sh ready`), and the template's active version is never changed. In `tests/skills/test_release_testing_protocol.py` delete the asserts that pin the removed text, and only those: lines 1320-1321 ("makes it the active version and updates the test workspace", "prints no command for it"), lines 1032-1035 in `test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_for_run` ("is a person's step and is said in words only"), line 1086 in `test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states` ("a person with template admin rights makes it the active version"), and lines 1048-1051 in `test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule` (D-004: the assert that `refs/run.md` says "A `live` row waits for the ending line of the build of the head it runs on", which the line 12 rewrite removes; its two phrase pins above it stay).

Acceptance criteria:
- T5.AC1: `grep -rn 'template admin\|said in words only\|updates the test workspace' src/superclaude/skills/sc-release-testing-protocol/` prints nothing, and `grep -n "stand-in\|owner.s waiver" src/superclaude/skills/sc-release-testing-protocol/SKILL.md` prints nothing.
- T5.AC2: `grep -rn 'coder update' src/superclaude/skills/sc-release-testing-protocol/ --include=*.md` prints nothing, so `test_no_text_file_holds_a_gh_workflow_run_or_a_coder_update_span` passes unchanged.
- T5.AC3: `SKILL.md` names `scripts/live-session.sh` in its files table, and its reactions table has a `LIVE` row and a `TEMPLATE_BUILD` row whose done and resumed text runs `ready` with the `version=` value; on `LIVE not_ready` it says A5 stays `MISSING`.
- T5.AC4: `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_templates.py tests/commands/test_release_testing_command.py -q` passes after `make sync-dev`, the evidence in `./artifacts/t5-tests.log`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier tasks: Task 1 files one row per group (no GnnC rows); Task 4 added scripts/live-session.sh (verbs ready, setup, check, open, send, close; LIVE lines). Tasks 6 to 10 later rewrite refs/helpers.md, README.md and the step files, so text there that still names the stand-in, GnnC or the owner waiver is not this task's.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 7146b884abb09be2b13f32ff52d5dabee7c79520
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index fe282eb67..157613b8b 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -14,7 +14,7 @@ mcp-servers: []
 
 The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now", and nothing is asked before anything is filed: every issue is filed unassigned. The session waits for pull requests instead of stopping, files an issue for each Medium finding, and posts GO itself on a PASS verdict. The one stop for the owner is the escalation after two failed fix rounds. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
-`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).
 
 ## Files of this skill
 
@@ -22,7 +22,7 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 |---|---|
 | `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the waits and reactions of `run` and `merge`, the drop commands, flow-back |
 | `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the fix loop and its cap, waivers, Medium findings, the record, `check` |
-| `refs/helpers.md` | wave 2: how a helper agent is briefed and checked, and how a live Tier C session is started and driven |
+| `refs/helpers.md` | wave 2: how a helper agent is briefed and how live sessions are driven |
 | `refs/fix.md` | wave 3: who authors a fix (an agent in an Orca worktree cut from the staging branch), the fix brief, how its pull request is found, where the changelog line goes and the doc edit rule |
 | `refs/result.md` | wave 4: one row per key of the result block: the script line its value comes from, its allowed values, its value when nothing is known |
 | `refs/record.md` | wave 4 (wave 3 points at its rerun rule): what a valid result is, the refusals of `result`, which result counts, the rerun rule, waivers, the verdict and when it is `ESCALATE` |
@@ -39,6 +39,7 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 | `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
 | `scripts/build-template.sh` | wave 1 and wave 3: `run` |
 | `scripts/run-test.sh` | wave 2: `plan`, `run` |
+| `scripts/live-session.sh` | waves 2 and 3: `ready`, `setup`, `check`, `open`, `send`, `close` (the Coder test workspace and its live sessions) |
 | `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion, the prep checkout); each script loads it from its own folder, nothing runs it by hand |
 
 ## Repository and GitHub call rules
@@ -59,6 +60,8 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 | `CODER_REPO` | `IronbellyOrg/Coder` | The Coder repository that holds the staging template workflow. The command option `--coder-repo` replaces it for one run. |
 | `CODER_WORKFLOW` | `coder-staging-template.yml` | The workflow file of `CODER_REPO` that builds the Coder test template. The command option `--coder-workflow` replaces it for one run. |
 | `CODER_REF` | `main` | The branch of `CODER_REPO` that the workflow runs from. It has no command option. |
+| `TEST_WORKSPACE` | `clay/rt-staging-1478` | The Coder test workspace the live parts run on. It has no command option. |
+| `TEST_ENVIRONMENT` | `rt-staging-1478` | The saved Orca environment (the paired Orca server of `TEST_WORKSPACE`). It has no command option. |
 
 ## Waves
 
@@ -79,8 +82,8 @@ Steps of each wave:
    - (a) `scripts/file-tests.sh open --commit <C> ROLES`.
    - (b) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (a). When it prints `WAITING needs_approval pr=<n>`, or refuses `checks_pending`, wait as `refs/promote.md` says and run the same command again.
    - (c) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
-- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it.
-- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). The session finds that pull request, waits for it as `refs/promote.md` says, and merges it with `scripts/promote.sh merge --pr <n> ROLES`, then settles the bug issue with `/sc:closeout <fix PR> --issue <n>`. A fix agent that ends with no pull request, or a fix pull request closed without a merge, is a failed fix round. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (c) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first.
+- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it. On `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`, before the first live part, run `scripts/live-session.sh ready --workspace <TEST_WORKSPACE> --environment <TEST_ENVIRONMENT> --head <40-hex> --version <version>`, with the live staging head and the `version=` value of that line: it moves the test workspace to that template version when its installed commit differs, and the template's active version is never changed.
+- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). The session finds that pull request, waits for it as `refs/promote.md` says, and merges it with `scripts/promote.sh merge --pr <n> ROLES`, then settles the bug issue with `/sc:closeout <fix PR> --issue <n>`. A fix agent that ends with no pull request, or a fix pull request closed without a merge, is a failed fix round. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (c) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first, and then run `scripts/live-session.sh ready` again with that build's version, only after every live session of the previous pass is closed.
 - **Wave 4, record.** Load `refs/result.md` and `refs/record.md`. `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three).
    - On `VERDICT PASS`: file one issue for each Medium finding with `/sc:issue --create`, without asking (two findings with one cause are one issue; `refs/run.md`). Then run `DOCS_DRIFT` once through the Skill tool, with `<40-hex>` and `X.Y.Z` taken from the `head=` and `version=` of the `BUILD` line (`record.sh build` has already fetched the staging branch). It is read-only and writes nothing; show its lines under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run and never changes the verdict (the verdict comes from the rows only). When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and go on. Then post `scripts/record.sh post --decision GO [--follow-up <urls>] ROLES` (`<urls>` are the filed issues, separated by commas; `post` refuses GO over anything but PASS) and follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Nothing is asked.
    - On `VERDICT FAIL` while a `ROW` is `FAIL`: go back to the fix loop of Wave 3. A row named by `ROW <id> MISSING RERUN` is run again first (`refs/run.md`), then `record.sh build` again. When no row is `FAIL`, none is `MISSING RERUN` and only required rows are `MISSING` (a safety row that has no interactive session, or an open `human` row), Wave 3 has nothing to fix: show the missing rows and stop for the owner with a last line `DECISION NEEDED:` (the question: post the missing evidence, waive the non-safety rows one by one, or drop the candidate). After the second failed fix round, or on `ESCALATE`, the run stops for the owner with the open Blocking findings and a last line `DECISION NEEDED:` (the question: drop the candidate, or waive non-safety rows one by one): this is the one decision stop of the skill. A NO-GO is posted only on the owner's word (`scripts/record.sh post --decision NO-GO ROLES`). Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).
@@ -101,7 +104,8 @@ Which rule wins: a reaction of `refs/run.md` or `refs/promote.md` for a token wi
 | `WAITING needs_approval` | Wait for the pull request as `refs/promote.md` says (in the background), then run the same command again. Nothing is asked of the owner |
 | `REFUSE checks_pending` | The checks had not finished within the bound: run the same command again (safe to repeat) |
 | `PROMOTED` | Run step (c) of Wave 1, then go to Wave 2 |
-| `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), that it is inactive, and that a person with template admin rights makes it the active version and updates the test workspace; this session does neither and prints no command for it. `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `TEMPLATE_BUILD uncertain`, the `why=` in plain words; for `TEMPLATE_BUILD failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; this text states no number), then run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `TEMPLATE_BUILD uncertain` while an earlier start is still running; after a `TEMPLATE_BUILD failed` build it starts a new build. |
+| `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), then run `scripts/live-session.sh ready` with the `version=` value (Wave 2). `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `TEMPLATE_BUILD uncertain`, the `why=` in plain words; for `TEMPLATE_BUILD failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; this text states no number), and then the live parts cannot run, as for `LIVE not_ready`. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `TEMPLATE_BUILD uncertain` while an earlier start is still running; after a `TEMPLATE_BUILD failed` build it starts a new build. |
+| `LIVE` | `LIVE ready`: run the live parts as `refs/helpers.md` says. `LIVE not_ready`: the live parts cannot run: each group row with a Tier C step posts SKIP with the reason and keeps its Tier A and B results in its evidence, row A5 stays `MISSING`, and Wave 4 stops for the owner as it does for missing rows |
 | `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
 | `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`); end with `DECISION NEEDED:` and that question |
 | `MEDIUM` | File the issues of `refs/run.md` ("Medium findings are issues") before the GO; ask nothing |
@@ -155,6 +159,8 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 | `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` | No: the record is posted |
 | `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` | Say it in one plain line; the tests go on; no version is claimed | No |
 | `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the GO is posted as usual | No |
+| `LIVE not_ready why=<reason>`: the test workspace is not on the staging head, or its Orca server does not answer | Say the reason in one plain line; the live parts cannot run, as the reactions table says | No |
+| `LIVE refuse <token>`: `sessions_open`, `not_scratch`, `ssh_failed`, `not_opened` or `orca_failed` | Fix what the text names (close the open sessions before `ready`, a block that must end in a folder under `/tmp/`, a handle this run opened, the connection). A refused `setup` may already have run its block, and a refused `open` or `send` may already have started the session or typed the line: run a new `setup` for a new folder, and read the screen before an `open` or `send` is run again | No |
 
 ## Will Do
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
index 4e16339af..15e763b33 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -68,4 +68,4 @@ The next `check` decides what can run. After `tree_differs` the promotion pull r
 
 ## The Coder test template build
 
-Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The build never delays or changes the promotion: it starts after the promotion is done, runs in the background, and nothing it prints can undo or hold the promotion. The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line. The reactions table of `SKILL.md` says what to tell the owner for each; only `TEMPLATE_BUILD done` and `TEMPLATE_BUILD resumed` carry a version. A new version is inactive: a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either.
+Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The build never delays or changes the promotion: it starts after the promotion is done, runs in the background, and nothing it prints can undo or hold the promotion. The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line. The reactions table of `SKILL.md` says what to tell the owner for each; only `TEMPLATE_BUILD done` and `TEMPLATE_BUILD resumed` carry a version. A new version is inactive: release testing moves the test workspace to that version itself (`scripts/live-session.sh ready`), and the template's active version is never changed.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/result.md b/src/superclaude/skills/sc-release-testing-protocol/refs/result.md
index d5653d1c1..52d89e3b6 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/result.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/result.md
@@ -13,7 +13,7 @@ Loaded in wave 4 of `SKILL.md`. The fixed shape is `templates/result.md`: copy i
 | `verdict` | the `VERDICT` line of the same report | `PASS`, `FAIL` | `none` before `build` ran |
 | `owner_decision` | the decision word of the `POSTED record #<P> <decision> <sha>` line of `record.sh post`, or `decision=` of an `already_final record` line | `GO`, `NO-GO`, `pending` | `pending` until the record is posted |
 | `record_check` | the whole `RECORD ok` or `RECORD refuse` line of `record.sh check` | that line, `not_run` | `not_run` |
-| `human_open` | the ids of the rows whose Runner line is `human` and whose `ROW <id> MISSING` line is in the report | ids separated by commas | `none` |
+| `human_open` | the ids of the rows whose Runner line is `human` and whose `ROW <id> MISSING` line is in the report, and each `[PERSON]` step reported as not run (for example `G17 Step 8`); such a step changes neither `status` nor the verdict | ids and steps separated by commas | `none` |
 | `escalations` | the text after `ESCALATE` in the same report, copied | that sentence | `none` when no `ESCALATE` line came |
 | `stop` | the `<token>` of a `REFUSE` line that stopped the run (its row says `Yes`; a `No` row is not a stop), or `unset` or `orphan` when a `ROWS` line shows that count above 0 | that code, token or word | `none` |
 | `next` | after a `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` line, the words `the release stage is next for X.Y.Z` (with the `version=` value; no command to type) | those words, `none` | `none`, also after any `RECORD refuse` |
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
index c55e60d60..26b69b08e 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
@@ -6,10 +6,10 @@ Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<
 
 - The `Runner:` line of the row issue says `agent`, `live` or `human`. Open the step file the `Test plan` names and run its tiers in order, one shell per tier, in a throwaway HOME and never the real one.
 - Trust: a step file is read from the candidate commit, which `promote.sh` accepts only when it is already in the development history (reviewed code). Its commands run with this session's own access: the throwaway HOME keeps the real HOME files out of the test, it is not a sandbox. Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
-- For the Tier A and B steps of a `Gnn` row and for every cross-cutting row except `R1` and `A5` (its interactive parts are run by hand), run `scripts/run-test.sh plan --row <id> --commit <sha> --staging <staging> [--baseline <ref>]` first and read the plan under the trust rule above. Then run the same line with `run --file $WORK/<id>.evidence`, compare each captured output with the step's expected result, replace `{{VERDICT}}` on line 1 with the verdict, add the `FINDING` lines and post as below. The steps the plan lists as not run, every `[PERSON]` step, the `GnnC` rows, `R1` and `A5` are run as before.
-- Tier A and B run in this session or in a helper agent, which `refs/helpers.md` says how to brief and check; only this session posts. Tier C runs in a live interactive session, which `refs/helpers.md` says how to start and drive. A step marked `[NOT RUN: 16 Nov ruling]` is not run.
-- A step marked `[PERSON]` is done by a person: post the evidence they paste. The row stays `MISSING` until it is posted. A `human` row is never run by this session: list it in `human_open`.
-- A `live` row waits for the ending line of the build of the head it runs on (Wave 2 of `SKILL.md`); a row of another runner does not wait for it.
+- For the Tier A and B steps of a `Gnn` row and for every cross-cutting row except `R1` and `A5`, run `scripts/run-test.sh plan --row <id> --commit <sha> --staging <staging> [--baseline <ref>]` first and read the plan under the trust rule above. Then run the same line with `run --file $WORK/<id>.evidence`, compare each captured output with the step's expected result, replace `{{VERDICT}}` on line 1 with the verdict, add the `FINDING` lines and post as below. The steps the plan lists as not run, the Tier C steps, `R1` and `A5` are run as below.
+- One row per group: its Tier A and B run in this session or in a helper agent, which `refs/helpers.md` says how to brief and check, and start in Wave 2 as an agent row's do; only this session posts. Its Tier C runs in live sessions on the Coder test workspace as `refs/helpers.md` says. The scripted tiers and reuse entries of `G01`, `G02`, `G04` and `G17` run on the test workspace with the clone block of `refs/helpers.md`, because their live parts use the folders those tiers make (`/tmp/d05`, `/tmp/d06`, `/tmp/d08`). A step marked `[NOT RUN: 16 Nov ruling]` is not run.
+- A step marked `[PERSON]` is not run by this session: report it as not run, list it in `human_open`, and post the rest of the row; it never holds its row. A `human` row is never run by this session: list it in `human_open`.
+- Only the parts that run on the test workspace wait for `LIVE ready` (Wave 2 of `SKILL.md`): the Tier C part of a row, and the scripted tiers and reuse entries of `G01`, `G02`, `G04` and `G17`, because `ready` can restart the workspace and empty `/tmp`. The Tier A and B of every other group and the rows of other runners do not wait.
 
 ## Evidence and grading
 
@@ -30,7 +30,7 @@ Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<
 | `ROW <id> MISSING RERUN` | Run that row again on the live head and post its result |
 | `never_waived <id>:` | A safety row: tell the owner it cannot be waived; it must pass, or the candidate is dropped |
 | `not_waived <id>:` | A Blocking finding with the basis Safety is never waived, on any row: tell the owner as above |
-| `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` | Printed by `promote.sh merge` for a fix pull request: note `<M2>` and start the build once per fix cycle, for the last `commit=` of the cycle, as Wave 3 of `SKILL.md` says, after an earlier session-started build has ended. The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does. No path of this skill changes the Coder repo except that one dispatch; making the version active and updating the test workspace is a person's step and is said in words only |
+| `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` | Printed by `promote.sh merge` for a fix pull request: note `<M2>` and start the build once per fix cycle, for the last `commit=` of the cycle, as Wave 3 of `SKILL.md` says, after an earlier session-started build has ended. The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does. No path of this skill changes the Coder repo except that one dispatch |
 
 ## The rerun rule
 
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index d0488404c..5e5385f8a 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1029,10 +1029,6 @@ def test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_
         "The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does."
         in text
     )
-    assert (
-        "except that one dispatch" in text
-        and "is a person's step and is said in words only" in text
-    )
     # the key words of the row are still lines that promote.sh prints
     assert printed_in_code("MERGED") and printed_in_code("already_final", "merge")
 
@@ -1045,10 +1041,6 @@ def test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule() -> None:
         "after an earlier session-started build has ended",
     ):
         assert phrase in skill and phrase in run, phrase
-    assert (
-        "A `live` row waits for the ending line of the build of the head it runs on"
-        in run
-    )
 
 
 def test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states() -> (
@@ -1083,7 +1075,6 @@ def test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_st
         "prints the progress line `TEMPLATE_BUILD dispatched` and then one ending line",
     ):
         assert old not in body, old
-    assert "a person with template admin rights makes it the active version" in body
     assert not re.search(
         r"\b(?:30|3600|120|600|20)\b|\b(?:second|seconds|minute|minutes|hour|hours)\b",
         body,
@@ -1317,8 +1308,6 @@ def test_the_reactions_row_names_every_state_the_script_prints_and_claims_no_ver
         in row
     )
     assert "that no version is claimed, and that release testing goes on" in row
-    assert "makes it the active version and updates the test workspace" in row
-    assert "prints no command for it" in row
     # no lone backticked state word: the word is always inside the full line form
     assert not re.search(r"`(not_started|uncertain|resumed|timeout)`", skill)
 

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): the skill text is read by tests/skills/test_release_testing_protocol.py (in the diff), tests/skills/test_release_testing_promote.py, tests/skills/test_release_testing_templates.py and tests/commands/test_release_testing_command.py (all in the AC test run); refs/helpers.md is named by the new text and is rewritten by Task 6.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 8ac0ef73f..157613b8b 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -160,7 +160,7 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 | `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` | Say it in one plain line; the tests go on; no version is claimed | No |
 | `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the GO is posted as usual | No |
 | `LIVE not_ready why=<reason>`: the test workspace is not on the staging head, or its Orca server does not answer | Say the reason in one plain line; the live parts cannot run, as the reactions table says | No |
-| `LIVE refuse <token>`: `sessions_open`, `not_scratch`, `ssh_failed`, `not_opened` or `orca_failed` | That call changed nothing it refused; fix what the text names (close the open sessions before `ready`, a block that must end in a folder under `/tmp/`, a handle this run opened, the connection), then run it again | No |
+| `LIVE refuse <token>`: `sessions_open`, `not_scratch`, `ssh_failed`, `not_opened` or `orca_failed` | Fix what the text names (close the open sessions before `ready`, a block that must end in a folder under `/tmp/`, a handle this run opened, the connection). A refused `setup` may already have run its block, and a refused `open` or `send` may already have started the session or typed the line: run a new `setup` for a new folder, and read the screen before an `open` or `send` is run again | No |
 
 ## Will Do
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
index c8f08bbcb..26b69b08e 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
@@ -9,7 +9,7 @@ Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<
 - For the Tier A and B steps of a `Gnn` row and for every cross-cutting row except `R1` and `A5`, run `scripts/run-test.sh plan --row <id> --commit <sha> --staging <staging> [--baseline <ref>]` first and read the plan under the trust rule above. Then run the same line with `run --file $WORK/<id>.evidence`, compare each captured output with the step's expected result, replace `{{VERDICT}}` on line 1 with the verdict, add the `FINDING` lines and post as below. The steps the plan lists as not run, the Tier C steps, `R1` and `A5` are run as below.
 - One row per group: its Tier A and B run in this session or in a helper agent, which `refs/helpers.md` says how to brief and check, and start in Wave 2 as an agent row's do; only this session posts. Its Tier C runs in live sessions on the Coder test workspace as `refs/helpers.md` says. The scripted tiers and reuse entries of `G01`, `G02`, `G04` and `G17` run on the test workspace with the clone block of `refs/helpers.md`, because their live parts use the folders those tiers make (`/tmp/d05`, `/tmp/d06`, `/tmp/d08`). A step marked `[NOT RUN: 16 Nov ruling]` is not run.
 - A step marked `[PERSON]` is not run by this session: report it as not run, list it in `human_open`, and post the rest of the row; it never holds its row. A `human` row is never run by this session: list it in `human_open`.
-- Only the Tier C part of a row waits, for `LIVE ready` (Wave 2 of `SKILL.md`); its Tier A and B and the rows of other runners do not wait.
+- Only the parts that run on the test workspace wait for `LIVE ready` (Wave 2 of `SKILL.md`): the Tier C part of a row, and the scripted tiers and reuse entries of `G01`, `G02`, `G04` and `G17`, because `ready` can restart the workspace and empty `/tmp`. The Tier A and B of every other group and the rows of other runners do not wait.
 
 ## Evidence and grading
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/refs/run.md:12 anchor=.dev/issues/1479/design.md:103 chk=n,y,n,n family=live-ordering fix=end line 12 with "except the scripted tiers and reuse entries of G01, G02, G04 and G17, which run on the test workspace after LIVE ready" first=A1 origin=new: run.md:12 says only the Tier C part of a row waits for LIVE ready and that every row's Tier A and B do not wait. The design (design.md:102-103) says only the other groups start before LIVE ready, and G01, G02, G04 and G17 run their scripted tiers after it. run.md:10 sends those four groups' tiers to the test workspace, and `ready` may move the workspace to a new version, which restarts it and empties /tmp. If those tiers run before `ready`, the folders /tmp/d05, /tmp/d06 and /tmp/d08 that their live parts need are wiped.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:163 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:159 chk=n,y,n,n family=refuse-claim fix=delete "That call changed nothing it refused" and add "for open or send, read the screen before running it again" first=A1 origin=new: the new `LIVE refuse` row says a refused call changed nothing and can simply be run again. That is not true for `orca_failed`. `setup` runs the block and writes the settings files (live-session.sh:137-141) before `orca repo add` can refuse at line 159. `send` can type the line and then refuse at line 218, so running it again types the line twice. `open` can start a session whose handle it never records.

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/refs/run.md:12
src/superclaude/skills/sc-release-testing-protocol/SKILL.md:163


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
