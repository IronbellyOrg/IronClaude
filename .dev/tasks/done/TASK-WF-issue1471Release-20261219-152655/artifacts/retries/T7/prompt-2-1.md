281ba72fc21b5b3a50e0dbab8aaed0c4bcec52af
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T7.AC1, T7.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 7: Rewrite the steps of `SKILL.md` for the run without stops

Depends on: Task 2, Task 3, Task 5, Task 6

Edit `<skill>/SKILL.md` (read it in full first; line numbers shift). Required content:
- Front matter and intro: the command's arguments are `--commit`, `--coder-repo` and `--coder-workflow`; running it is the owner's "promote now" and nothing is asked before filing. Remove `--team`, the assignee sentence and the `go or no-go` ask from the description.
- Files table: add `scripts/preflight.sh`; remove `templates/assignees.md` and `file-tests.sh propose`; `templates/catalogue.md` no longer feeds an assignee table.
- Wave 0 is one call: `scripts/preflight.sh [--commit <sha>]` from the repo root; the session reads only its `PREFLIGHT` line (the repository, the three role values for `ROLES`, the version, the commit `C`, the folder to use as `$WORK`) or one `REFUSE` line, which stops the run with `status: stopped` and the token in `stop`. The old Wave 0 and step 0 command lists and the `E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ` rows of the error table become that one refusal row (keep the advice for `no_role`, `gh_auth`, `no_jq` and `prep` in the refusal row of the table in one line each).
- Wave 1: `open --commit <C> ROLES`, then `promote.sh run`, then the Coder build, as today; remove steps (a) and (b). When `promote.sh run` prints `WAITING needs_approval pr=<n>`, the session waits for pull request `<n>` as `refs/promote.md` says, then runs the same command again; `REFUSE checks_pending` is the same (wait, run again); `REFUSE checks_not_green` and `pr_head_moved` stop as today.
- Wave 3: after the fix agent opens its pull request, the session waits for it as `refs/fix.md` and `refs/promote.md` say, then runs `promote.sh merge` again on `WAITING`; a fix agent that ends with no pull request is a failed fix round (`refs/fix.md`).
- Wave 4: after `record.sh build`: on `VERDICT PASS` the session files one issue per Medium cause with `/sc:issue --create` without asking, shows the `DOCS_DRIFT` list as information, runs `record.sh post --decision GO --follow-up <urls>` (no follow-up flag when there is no Medium finding) and then `record.sh check`. On `VERDICT FAIL` it goes to the fix loop; after two failed fix rounds, or on `ESCALATE`, it stops for the owner with the open Blocking findings and a last line `DECISION NEEDED:`. No go or no-go question and no follow-up question remain.
- Reactions and error tables: delete the rows `ASSIGNEES confirmed`, `TEAM ok`, `TEAM missing`, `QUESTION follow_up:`, the `assignee_refused` text of the `REFUSE` row, `no_assignees`, `assignee_refused` and the `VERDICT` row that asks go or no-go; change the `WAITING needs_approval` row to the wait; add `checks_pending`; the `RECORD ok` row sets `next` to words that say the release stage is next and names no command to type. The sentence that lists when the session waits on the owner names only the pull request wait of the escalation, `ESCALATE`, `pass_cap` and a waiver; no row tells a person to run the session again for a wait (F2).
- Will Do: drop "Ask the owner who each issue is assigned to, once, and go or no-go once"; add that the session waits for pull requests, files Medium findings as issues and posts GO on PASS.

Acceptance criteria:
- `SKILL.md` holds no `--team`, `assignee`, `propose`, `QUESTION follow_up`, `ASSIGNEES` or `/sc:release X.Y.Z`, and no sentence that asks a person to run the session or the command again for the approval wait or a slow CI; the stop rows `gh_failed`, `checks_not_green`, `pr_head_moved` and `candidate_open` keep their rerun advice (F2).
- The Wave 0 and step 0 command lists are replaced by the one `preflight.sh` call; Waves 1 to 4 reference `refs/promote.md` for the wait and `refs/fix.md` for the fix agent.
- The file is shorter than before; it restates no script verb by verb.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: 281ba72fc21b5b3a50e0dbab8aaed0c4bcec52af
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index f83b43882..2bbef9c0b 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:release-testing-protocol
-description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release."
+description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one unassigned parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record and post GO when the verdict is PASS, for /sc:release."
 allowed-tools: Read, Write, Edit, Bash, Skill
 ---
 
@@ -12,42 +12,42 @@ mcp-servers: []
 
 # /sc:release-testing protocol
 
-The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
+The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now", and nothing is asked before anything is filed: every issue is filed unassigned. The session waits for pull requests instead of stopping, files an issue for each Medium finding, and posts GO itself on a PASS verdict. The one stop for the owner is the escalation after two failed fix rounds. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
-`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0; every script command takes them except `scripts/build-template.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).
 
 ## Files of this skill
 
 | Path (skill-relative) | Loaded or used |
 |---|---|
-| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run reactions, the drop commands, flow-back |
-| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the fix loop and its cap, waivers, the record, `check` |
+| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the waits and reactions of `run` and `merge`, the drop commands, flow-back |
+| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the fix loop and its cap, waivers, Medium findings, the record, `check` |
 | `refs/helpers.md` | wave 2: how a helper agent is briefed and checked, and how a live Tier C session is started and driven |
-| `refs/fix.md` | wave 3: who authors a fix (an agent in an Orca worktree cut from the staging branch), the fix brief, where the changelog line goes and the doc edit rule |
+| `refs/fix.md` | wave 3: who authors a fix (an agent in an Orca worktree cut from the staging branch), the fix brief, how its pull request is found, where the changelog line goes and the doc edit rule |
 | `refs/result.md` | wave 4: one row per key of the result block: the script line its value comes from, its allowed values, its value when nothing is known |
 | `refs/record.md` | wave 4 (wave 3 points at its rerun rule): what a valid result is, the refusals of `result`, which result counts, the rerun rule, waivers, the verdict and when it is `ESCALATE` |
-| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1); wave 1 uses its row ids for the assignee table |
+| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1) |
 | `templates/parent-body.md` | template of the candidate parent issue body; never filled by hand |
 | `templates/test-body.md` | template of the body of one test issue; never filled by hand |
 | `templates/record.md` | template of the Release Candidate Record; never filled by hand |
 | `templates/result.md` | wave 4: the fixed shape of the result block |
 | `templates/evidence.md` | stub for wave 2: the evidence file of one row, in the form the post step of `record.sh` accepts; copy it into the private folder |
-| `templates/assignees.md` | stub for wave 1: the assignee table file of step (b), in the form the open step of `file-tests.sh` takes |
 | `templates/waiver.md` | stub for waves 2 to 4: the body of the one `WAIVE` comment of `refs/run.md` |
+| `scripts/preflight.sh` | wave 0: origin, the three roles, `gh`, `jq`, the version, the merged prep pull request, the private folder |
 | `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
-| `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
+| `scripts/file-tests.sh` | wave 1 and wave 2: `open`, `rows` |
 | `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
 | `scripts/build-template.sh` | wave 1 and wave 3: `run` |
 | `scripts/run-test.sh` | wave 2: `plan`, `run` |
-| `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion); each script loads it from its own folder, nothing runs it by hand |
+| `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion, the prep checkout); each script loads it from its own folder, nothing runs it by hand |
 
 ## Repository and GitHub call rules
 
 - `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
 - The one exception is `scripts/build-template.sh`: it starts one run of one workflow in the repository named by `CODER_REPO` and reads that run back, with `--repo <coder-repo>` on every call.
-- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand.
+- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand; the session waits for that (`refs/promote.md`, "Waiting for a pull request").
 - Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
-- Read-only, in the words of the script headers: propose is read-only; check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
+- Read-only, in the words of the script headers: check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
 - A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret.
 - Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.
 
@@ -55,7 +55,7 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 
 | Name | Default | Meaning |
 |---|---|---|
-| `DOCS_DRIFT` | `/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>` | The read-only command that Wave 4 runs through the Skill tool before the go question. `<40-hex>` and `X.Y.Z` come from the `head=` and `version=` of the `BUILD` line of `record.sh build`. |
+| `DOCS_DRIFT` | `/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>` | The read-only command that Wave 4 runs through the Skill tool before it posts the record. `<40-hex>` and `X.Y.Z` come from the `head=` and `version=` of the `BUILD` line of `record.sh build`. |
 | `CODER_REPO` | `IronbellyOrg/Coder` | The Coder repository that holds the staging template workflow. The command option `--coder-repo` replaces it for one run. |
 | `CODER_WORKFLOW` | `coder-staging-template.yml` | The workflow file of `CODER_REPO` that builds the Coder test template. The command option `--coder-workflow` replaces it for one run. |
 | `CODER_REF` | `main` | The branch of `CODER_REPO` that the workflow runs from. It has no command option. |
@@ -66,77 +66,69 @@ Run the waves in order. A wave is over only when its Ends when cell is true. A s
 
 | Wave | Ref | Commands | Template | Ends when |
 |---|---|---|---|---|
-| 0 | none | `git remote get-url origin`, then `git config -f .github/branch-roles.conf --get roles.<role>` for `development`, `staging` and `release`, then `gh auth status` and `command -v jq`, then `WORK=$(mktemp -d)` | none | the three role values are known and no stop fired; a stop is `no_origin` (no GitHub owner/repo origin), `upstream_origin` (origin is `superclaude-org/superclaude_framework` in any letter case), `E-NO-ROLE`, `E-GH-AUTH` or `E-NO-JQ` |
-| 1 | `refs/promote.md` | `release_prep.py propose` and `check --pr` (step 0), `file-tests.sh propose`, `file-tests.sh open`, `promote.sh run`, `build-template.sh run` | `templates/catalogue.md`, `templates/parent-body.md`, `templates/assignees.md` | the `PROMOTED` line is shown: the staging branch holds exactly `X` and the parent `<P>` is open, and the Coder build of step (e) is launched in the background |
+| 0 | none | `preflight.sh` | none | the `PREFLIGHT` line is read, or a `REFUSE` line stopped the run |
+| 1 | `refs/promote.md` | `file-tests.sh open`, `promote.sh run`, `build-template.sh run` | `templates/catalogue.md`, `templates/parent-body.md` | the `PROMOTED` line is shown: the staging branch holds exactly `X` and the parent `<P>` is open, and the Coder build of step (c) is launched in the background |
 | 2 | `refs/run.md`, `refs/helpers.md` | `file-tests.sh rows`, `record.sh result` | `templates/test-body.md`, `templates/evidence.md`, `templates/waiver.md` | every `agent` and `live` row has a posted result on the live staging head, or an owner waiver, and the open `human` rows are listed |
 | 3 | `refs/fix.md` | `/sc:issue --create --mode bug`, `/sc:pr-submit --monitor 3`, `promote.sh merge`, `/sc:closeout` | none | no row is left in `FAIL`, or the loop stopped at `ESCALATE` or at the cap of 2 fix cycles (3 passes); skipped when no row failed |
-| 4 | `refs/result.md`, `refs/record.md` | `record.sh build`, `DOCS_DRIFT`, `record.sh post`, `record.sh check` | `templates/record.md`, `templates/result.md` | the owner has been asked go or no-go once, the decision is posted, the `RECORD ok` or `RECORD refuse` line is read and the result block is the last thing shown; while `human` rows are open `status` stays `partial` until they are posted or waived |
+| 4 | `refs/result.md`, `refs/record.md` | `record.sh build`, `DOCS_DRIFT`, `/sc:issue --create`, `record.sh post`, `record.sh check` | `templates/record.md`, `templates/result.md` | on PASS the GO is posted and the `RECORD ok` or `RECORD refuse` line is read; on FAIL or `ESCALATE` the run is back in the fix loop or stopped for the owner; the result block is the last thing shown; while `human` rows are open `status` stays `partial` until they are posted or waived |
 
 Steps of each wave:
 
-- **Wave 0, intake.** Run the commands of its row in that order. No `origin`, or a URL that is not a GitHub owner/repo, stops before any `gh` call, and so does the upstream, which is never touched. A missing file or role key, or a role value that is not a plain branch name (only letters, digits, `.`, `_`, `-` and `/`, no leading `-` and no `..`: the rule the scripts apply to `--staging`, and the reason no role value reaches a shell command line, a double-quoted prompt included, with a `$`, a backtick or a quote in it), is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. Then make the private working folder with `WORK=$(mktemp -d)` and print its path with `echo "$WORK"`: it is under the system temporary folder, outside the checkout. A shell variable does not last from one command to the next, so write the path that `echo` shows in full wherever a later step says `$WORK`. Every file this session makes during the run (the assignee file, each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A STOP or a refusal here does nothing else and ends with the result block, `status: stopped`, with the code or token in `stop`. Only this wave runs the identity-file line; every script command below except `scripts/build-template.sh` takes the three values as `ROLES`.
-- **Wave 1, promote.** Load `refs/promote.md`. `C` is the owner's `--commit`, else the `commit=` of the prep check (0).
-   - (0) The prep check, once, before anything else of this wave: the commit to test is the merge commit of the merged prep pull request. Run `git fetch --no-tags origin`, then read `V` from the `version = "..."` line of `pyproject.toml` at the owner's `--commit`, else at `origin/<development>` (`git show <ref>:pyproject.toml`). From the repo root run `uv run --no-project python scripts/release_prep.py propose V`. On `PREP_PR_MERGED` take its `pr=<n>` and run `uv run --no-project python scripts/release_prep.py check V --pr <n>` (with `--commit`, `release_prep.py check V --pr <n>` for the `n` of the next bullet). On `PREP_MERGED` the merged pull request holds only the allowed release and docs files, and its `commit=` is the commit to test; when the owner typed a different `--commit`, say so in one line and keep the owner's. Any other result (`PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line) stops the run (error table). Both commands are read-only.
-     - When the owner typed `--commit`, take `n` from the merged pull request whose merge commit it is (`gh api repos/<R>/commits/<C>/pulls`, the one merged into `<development>`), so that a merged fix pull request is checked and not only the first prep pull request, and run `release_prep.py propose V --pr <n>` first; with `--commit`, skip the plain `propose V` call.
-   - (a) `scripts/file-tests.sh propose --commit <C> [--team <file>] ROLES`
-   - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). End that message with a last line `DECISION NEEDED:` and the question. Write the confirmed answer to a file in `$WORK`, from `templates/assignees.md`, of lines `parent <login>` and `<row> <login|->`.
-   - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
-   - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
-   - (e) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
+- **Wave 0, intake.** Run `scripts/preflight.sh [--commit <sha>]` from the repo root, with the owner's `--commit` when typed. It makes every check of the start (origin and the public upstream, the three role values, `gh auth status`, `jq`, the version, the merged prep pull request and the commit to test) and makes the private working folder. Read only its one line: `PREFLIGHT repo=<R> development=<d> staging=<s> release=<r> version=<V> commit=<C> work=<dir>`. `ROLES` is the three role values of the line, `C` is its commit, and `$WORK` is its `work=` folder: write the path in full wherever a later step says `$WORK`, because a shell variable does not last from one command to the next. Every file this session makes during the run (each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A `REFUSE` line ends the run: show its advice in plain words, with the result block, `status: stopped` and the token in `stop`. For `prep`, the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch, then runs this command with `--commit` set to the merge commit of that pull request.
+- **Wave 1, promote.** Load `refs/promote.md`.
+   - (a) `scripts/file-tests.sh open --commit <C> ROLES`.
+   - (b) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (a). When it prints `WAITING needs_approval pr=<n>`, or refuses `checks_pending`, wait as `refs/promote.md` says and run the same command again.
+   - (c) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
 - **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it.
-- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (e) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first.
-- **Wave 4, record.** Load `refs/result.md` and `refs/record.md`. `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three). Then run `DOCS_DRIFT` once through the Skill tool, with `<40-hex>` and `X.Y.Z` taken from the `head=` and `version=` of the `BUILD` line (`record.sh build` has already fetched the staging branch). It is read-only and writes nothing. Show its lines in the go message under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run, never changes the verdict (the verdict comes from the rows only), and is run again only after an `ESCALATE`. When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and ask the go as usual. Go or no-go is asked once, on the first `VERDICT`; open `human` rows do not add a second question, and `status` stays `partial` until they are posted or waived. After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).
+- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). The session finds that pull request, waits for it as `refs/promote.md` says, and merges it with `scripts/promote.sh merge --pr <n> ROLES`, then settles the bug issue with `/sc:closeout <fix PR> --issue <n>`. A fix agent that ends with no pull request, or a fix pull request closed without a merge, is a failed fix round. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (c) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first.
+- **Wave 4, record.** Load `refs/result.md` and `refs/record.md`. `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three).
+   - On `VERDICT PASS`: file one issue for each Medium finding with `/sc:issue --create`, without asking (two findings with one cause are one issue; `refs/run.md`). Then run `DOCS_DRIFT` once through the Skill tool, with `<40-hex>` and `X.Y.Z` taken from the `head=` and `version=` of the `BUILD` line (`record.sh build` has already fetched the staging branch). It is read-only and writes nothing; show its lines under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run and never changes the verdict (the verdict comes from the rows only). When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and go on. Then post `scripts/record.sh post --decision GO [--follow-up <urls>] ROLES` (`<urls>` are the filed issues, separated by commas; `post` refuses GO over anything but PASS) and follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Nothing is asked.
+   - On `VERDICT FAIL`: go back to the fix loop of Wave 3. After the second failed fix round, or on `ESCALATE`, the run stops for the owner with the open Blocking findings and a last line `DECISION NEEDED:` (the question: drop the candidate, or waive non-safety rows one by one): this is the one decision stop of the skill. A NO-GO is posted only on the owner's word (`scripts/record.sh post --decision NO-GO ROLES`). Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).
 
 ## Reactions to a script line
 
 Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.
 
-Each time this session waits on the owner (the assignee table, a pull request approval, `ESCALATE`, the follow-up question, go or no-go), it ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question, in plain text and not inside a code block. `/sc:sweep` finds a waiting session only by that line. When the message also carries the result block of the Return contract, the block comes first and this line follows it as the very last line. The rows below say where it goes.
+The session waits on the owner in one place only, the escalation: `ESCALATE`, a stop after two failed fix rounds, `REFUSE pass_cap`, and a waiver that needs the owner's own words. It then ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question, in plain text and not inside a code block. `/sc:sweep` finds a waiting session only by that line. When the message also carries the result block of the Return contract, the block comes first and this line follows it as the very last line.
 
 Which rule wins: a reaction of `refs/run.md` or `refs/promote.md` for a token wins over the generic `REFUSE <token>` row, and a refusal stops the run only when no ref says to correct and post again. The error table below gives every refusal token its own row and says whether the run stops.
 
 | On the line | Do |
 |---|---|
-| `REFUSE <token>` | Find the token in the error table. Unless its row says to correct and post again or to ask again, stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run the same script again with `--commit <X>`, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again (end with `DECISION NEEDED:` and the question), naming only the logins of the line, rewrite the file and rerun `open` |
-| `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
-| `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`, in the one message of (b), which ends with `DECISION NEEDED:` and the question) |
-| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins (end with `DECISION NEEDED:` and the question); write one line per row id of `templates/catalogue.md`, and a `parent <login>` line that names a person (the parent line is never `-`) |
+| `REFUSE <token>` | Find the token in the error table. Unless its row says to correct and post again or to wait, stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run this command again with `--commit <X>`, or drop it (`refs/promote.md`) |
 | `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
-| `NEXT open_pr` | Run the `/sc:pr-submit` line that follows it (its `--worktree` value is the temporary checkout, so stay where you are), then run (d) again. Under `--worktree` pr-submit skips graph context and the oversized-PR fallback review, so row R1 covers neither |
-| `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand) and end with `DECISION NEEDED:` and the question; when the owner answers, run the same command again |
-| `PROMOTED` | Run step (e) of Wave 1, then go to Wave 2 |
+| `NEXT open_pr` | Run the `/sc:pr-submit` line that follows it (its `--worktree` value is the temporary checkout, so stay where you are), then run (b) again. Under `--worktree` pr-submit skips graph context and the oversized-PR fallback review, so row R1 covers neither |
+| `WAITING needs_approval` | Wait for the pull request as `refs/promote.md` says (in the background), then run the same command again. Nothing is asked of the owner |
+| `REFUSE checks_pending` | The checks had not finished within the bound: run the same command again (safe to repeat) |
+| `PROMOTED` | Run step (c) of Wave 1, then go to Wave 2 |
 | `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), that it is inactive, and that a person with template admin rights makes it the active version and updates the test workspace; this session does neither and prints no command for it. `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `TEMPLATE_BUILD uncertain`, the `why=` in plain words; for `TEMPLATE_BUILD failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; this text states no number), then run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `TEMPLATE_BUILD uncertain` while an earlier start is still running; after a `TEMPLATE_BUILD failed` build it starts a new build. |
 | `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
 | `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`); end with `DECISION NEEDED:` and that question |
-| `QUESTION follow_up:` | Ask the owner once the follow-up question of `refs/run.md`, before go or no-go, ending the message with `DECISION NEEDED:` and the question; ask it on no other line |
-| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first, then the lines of `DOCS_DRIFT` as Wave 4 says; ask the owner for go or no-go in chat once, on the first `VERDICT` (Wave 4), ending the message with `DECISION NEEDED:` and the question |
+| `MEDIUM` | File the issues of `refs/run.md` ("Medium findings are issues") before the GO; ask nothing |
+| `VERDICT` | `VERDICT PASS`: post the GO (Wave 4). `VERDICT FAIL`: the fix loop (Wave 3) |
 | `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`; `<40-hex>` is the commit that ends that line (on `already_final record`, its `commit=` value) |
-| `RECORD ok` | `record_check` is that line; `next` is `/sc:release X.Y.Z` with its `version=` value |
+| `RECORD ok` | `record_check` is that line; `next` says in words that the release stage is next, and names no command to type |
 | `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |
 
 ## Return contract
 
-Print the block of `templates/result.md` last, also after a stop (on a wait, only the `DECISION NEEDED:` line comes after it); every key stays, none is added, and `next` is the last. `refs/result.md` says what each key holds.
+Print the block of `templates/result.md` last, also after a stop (on an escalation wait, only the `DECISION NEEDED:` line comes after it); every key stays, none is added, and `next` is the last. `refs/result.md` says what each key holds.
 
 ## Error handling
 
-A refusal is not a STOP code: it has a token, and the token has its own row below. Only the three STOP codes of Wave 0 are codes. Every row says whether the run stops; a stop ends with the result block, `status: stopped`, and the code or token in `stop`.
+A refusal is not a STOP code: it has a token, and the token has its own row below. Every row says whether the run stops; a stop ends with the result block, `status: stopped`, and the token in `stop`.
 
 | Scenario | Behavior | Stops? |
 |---|---|---|
-| Identity file or role key missing, or a role value that is not a plain branch name | STOP `E-NO-ROLE` (Wave 0); say what to add or which value to correct; nothing else is done | Yes |
-| `gh auth status` fails | STOP `E-GH-AUTH`; it runs before any other `gh` call (the origin check and the role lookups of Wave 0 come first) | Yes |
-| `jq` missing | STOP `E-NO-JQ` | Yes |
-| The prep check (Wave 1 step 0) does not end with `PREP_MERGED`: `PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line | Show the line and its `next:` text in plain words; nothing is promoted; the owner merges the prep pull request, or fixes the leg the line names in a fix pull request into the development branch, then runs this command again with `--commit` set to the merge commit of the fix pull request; `status: stopped`, `stop: none` | Yes |
-| A ref, template or script of the skill cannot be read when its wave needs it | Stop at that wave, name the file, and print the result block with `status: stopped` and `stop` set to `none` (no code names this stop); the owner installs the skill again | Yes |
+| `REFUSE no_role`, `gh_auth`, `no_jq` (preflight) | Say what to add or fix, in the words of the line; nothing else is done | Yes |
+| `REFUSE prep` (preflight): the merged prep pull request is not ready: `PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line | Show the line and its `next:` text in plain words; nothing is promoted | Yes |
+| A ref, template or script of the skill cannot be read when its wave needs it | Stop at that wave, name the file, and print the result block with `status: stopped` and `stop` set to `none`; the owner installs the skill again | Yes |
 | `REFUSE no_origin`: `origin` is missing, or is not a GitHub owner/repo | Ask the owner to point `origin` at their own repository; no `gh` call is made | Yes |
 | `REFUSE upstream_origin`: `origin` is the public upstream project | Nothing is read from or written to the upstream; the owner points `origin` at their own fork | Yes |
 | `REFUSE gh_failed`: a GitHub call, a git call or the read of a file failed | Show the reason of the line; change nothing by hand; once the cause is gone, run the same command again (a script looks at GitHub first and changes it once) | Yes |
 | `REFUSE git_old`: git is too old for `git merge-tree --write-tree` | The owner updates git, then runs again | Yes |
 | `REFUSE candidate_open`: a candidate parent is already open | Tell the owner which parent holds which commit, as the reactions table says; a person closes the extra one when two are open | Yes |
-| `REFUSE no_assignees`: the assignee table is missing, badly formed or lacks a line | Show the line; the next run asks the question of (b) again, or a person adds the missing block to the parent | Yes |
-| `REFUSE assignee_refused`: a named person is not a collaborator with push permission | Ask the owner again, as the reactions table says, naming only the logins of the line; rewrite the file and run `open` again | No: ask again |
-| `REFUSE no_parent`: the issue is not the open candidate parent | Run `open` first (Wave 1 (c)) and take `P` only from its last `PARENT` line | Yes |
+| `REFUSE no_parent`: the issue is not the open candidate parent | Run `open` first (Wave 1 (a)) and take `P` only from its last `PARENT` line | Yes |
 | `REFUSE no_steps`: the step file of a row is missing at the candidate commit | Nothing was created; the owner fetches the commit or adds the step file | Yes |
 | `REFUSE bad_catalogue`: the catalogue names a file that is not a step file, or a row has no valid safety or complexity | Nothing was created; a person fixes the catalogue | Yes |
 | `REFUSE too_many_rows`: the catalogue expands to more rows than one parent can hold | Nothing was created; a person shortens the catalogue (the limit is the one GitHub sets for sub-issues of a parent) | Yes |
@@ -154,28 +146,32 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 | `REFUSE version_not_ready`: release prep is not ready on the commit | Show the `/sc:release-prep` command the line names | Yes |
 | `REFUSE staging_differs`: staging holds changes development lacks | Flow-back first (`refs/promote.md`): a person merges staging into development | Yes |
 | `REFUSE release_not_contained`: the release branch holds changes the commit lacks | The owner merges the release branch into development, then picks a newer commit | Yes |
-| `REFUSE checks_not_green`: the checks of the pull request are not green | Tell the owner; run the same command again when they are (`refs/promote.md`) | Yes |
+| `REFUSE checks_not_green`: a check of the pull request is red | Tell the owner; run the same command again when the cause is fixed (`refs/promote.md`) | Yes |
+| `REFUSE checks_pending`: the checks had not finished within the bound | Run the same command again (the reactions table) | No: wait and run again |
 | `REFUSE pr_head_moved`: a push moved a head | Tell the owner; remove the cause the line names, then run the same command again (`refs/promote.md`) | Yes |
 | `REFUSE tree_differs`: the merged tree is not the tree of the commit | Do not release; the owner decides (`refs/promote.md`) | Yes |
+| A pull request closed without a merge, or gone (the wait of `refs/promote.md`) | Stop the stage with one line naming the pull request; for a fix pull request that round is failed | Yes |
 | A `REFUSE <token>` line with a token no row above names | Show the line; change nothing by hand | Yes |
 | `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` | No: the record is posted |
 | `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` | Say it in one plain line; the tests go on; no version is claimed | No |
-| `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the go is asked as usual | No |
+| `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the GO is posted as usual | No |
 
 ## Will Do
 
-- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/build-template.sh`.
+- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh` and `scripts/build-template.sh`.
 - Read GitHub before every write; rerun safely after an interruption.
-- Ask the owner who each issue is assigned to, once, and go or no-go once.
+- File every issue unassigned, and ask the owner nothing before filing.
+- Wait for pull requests in the background instead of stopping, and run the same command again when one lands.
 - Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
-- Run `DOCS_DRIFT` once before go or no-go and show its list.
-- Print the result block last, also after a stop; on a wait, only the `DECISION NEEDED:` line follows it.
+- File one issue for each Medium cause, and post GO on a PASS verdict.
+- Run `DOCS_DRIFT` once before posting the record and show its list as information.
+- Print the result block last, also after a stop; on an escalation wait, only the `DECISION NEEDED:` line follows it.
 - Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.
 
 ## Will Not Do
 
 - Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
-- Type a branch name of the origin repository, or use the identity file anywhere but Wave 0.
+- Type a branch name of the origin repository, or read the identity file anywhere but in `scripts/preflight.sh`.
 - Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
 - Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
 - Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
```

Delta diff from the previous reviewed tree (empty on the first review): three one-line edits in SKILL.md (the Files row of preflight.sh, the Wave 4 FAIL bullet, the sentence that lists when the session waits on the owner); the full diff above holds the result
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:86 anchor="stops for the owner with the open Blocking findings and a last line `DECISION NEEDED:`" chk=n,n,n,y family=decision-needed-line fix=name the line in the FAIL bullet and the list first=start origin=new: the stop after two failed rounds does not name the last line
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:36 anchor="wave 0 and the prep check of wave 1" chk=n,y,n,n family=stale-wave-label fix=say wave 0 only first=start origin=new: the Files row names a wave 1 prep check that moved to wave 0
Saved-probe re-check hit locations (may be empty): the probes 'stops for the owner' and 'prep check of wave 1' were re-run; the second has no hit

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
