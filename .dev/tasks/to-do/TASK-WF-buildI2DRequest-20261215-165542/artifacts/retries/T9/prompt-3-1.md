147784d175542c53062f16bef4072916a5204790
Review one task for spec compliance.

Task brief: ## Task 9: Read `S/refs/intake.md` against `intake.py`, `config.py` and the intake verb and fix every disagreement

Depends on: Task 8

Edit `S/refs/intake.md`. Code to read: `S/scripts/lib/intake.py`, `config.py`, `state.py`, the `intake` verb and `_main` in `S/scripts/iterplan.py` (near lines 552 to 640). Rows this task owns: B14 (`intake.md:28`: "each prints the result block" is false for the intake verb, which sets no block, only `status` does, so a session prints none and calls `status --stop <code>`; `intake.md:3`: "with `--run` it is the file recorded in the run" is false when a `--config` is given on the command line, which wins), IA-D27 to IA-D32 (`intake.md:5, 10-12, 19, 28`: the config refusals not all listed, namely placeholder text, pointer form, the file size the loader refuses, exactly one approver, the writer is the approver, access map complete, light profile, release object and link write kinds; approver rule results `no` and `unknown` are wider; watcher-ready also needs the three Pipeline levels and the Approved option; a malformed identity file; umask 077 and run folder permissions; `intake --run` re-reads everything), IA-D37 (`intake.md:20`: `run_root` may be relative to the current folder). Run the independent read of the Constraints on `S/refs/intake.md`, fix, repeat. Pin the default run root sentence of `intake.md` (the verification's mutation M10 was not caught) and every added condition with a phrase and a paired negative under the `intake.md` key of `REF_PHRASES`. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/intake.md` states that the intake verb prints no result block, which `--config` wins, every config refusal and watcher-ready condition the code raises, and the run folder rules, as the code does.
- Removing the default run root sentence from a copy of `intake.md` fails the protocol test.
- The ledger section for `intake.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T9.AC1; T9.AC2; T9.AC3; T9.AC4; T9.AC5
T9.AC1: `S/refs/intake.md` states that the intake verb prints no result block, which `--config` wins, every config refusal and watcher-ready condition the code raises, and the run folder rules, as the code does.
T9.AC2: Removing the default run root sentence from a copy of `intake.md` fails the protocol test.
T9.AC3: The ledger section for `intake.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
T9.AC4: Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T9.AC5: No `.py` file outside `tests/` changed.
Global constraints: - `S/` means `src/superclaude/skills/sc-iteration-plan-protocol/`; the refs are `S/refs/<name>.md`, the code is `S/scripts/iterplan.py` and `S/scripts/lib/*.py`, the data is `S/data/*.json`. The command is `src/superclaude/commands/iteration-plan.md`. The protocol test is `tests/skills/test_iteration_plan_protocol.py`.
- Fix the text, never the code. The only Python files that may change are under `tests/`. If a ref disagrees with the code and the code looks wrong against the design, change neither and write the question under "Open questions for the design owner" in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (a stub exists).
- The verifier's rows are in `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-2.md`, section 3: table B (B1 to B16, re-read by the verifier) and table U (reviewer-reported, ids MS-, AL-, IA-). The editing task re-reads the code line of every row it owns and decides whether a table U row holds; a row that holds is fixed, a row that does not is recorded with the reason. A claim about a message, exit code or wave is read at the raise site. A statement the code does not show is deleted or written as "not stated", never guessed.
- No size number anywhere as a limit. A count may appear only as a measured fact. A value that lives in `S/data/*.json` (a deadline, a batch size, `quiet_seconds`) is named by its data key and never copied into a ref.
- Do not edit a finished package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. The ClickUp skill's tests import eight names from the protocol test: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`; each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write. Never stage anything under `.claude/`: edit `src/`, run `make sync-dev`, then `make verify-sync`. `.dev/tasks` is staged. Use `uv run`; ruff is pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`). Plain English, no em dashes, stub-first for every new file.
- Design files: where a design sentence states what a corrected ref or error row says, patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit, by hand, never by re-copy.
- The independent read, for every ref task below (a new fresh read-only `reflect-reviewer` agent for each read, never a continued one). Its prompt names only the file to read and the code files and functions the task lists for that file, and asks it to read every row, cell and sentence of the file against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file, with the text line, the code line and what is wrong, and to say what it compared and found equal. The prompt must not hold the editing task's notes, the verification file or its tables, earlier reads or a list of what was changed. The editing task re-reads the code line of each reported disagreement itself and fixes the ones that hold, in the table or sentence the read named. It repeats with a new agent on the corrected file, three reads at most per ref, until a read finds no disagreement that matters. A disagreement matters when it is a rule table or rule sentence that omits or misstates a condition the code enforces, or a wrong value, order, exit code, wave or error code; wording that changes no condition is a note and never blocks. After the third read it stops and writes down what is left.
- The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a stub exists, first line `Status: STUB`). Each ref task appends one section stub-first and then fills it: the ref, the code read, the number of disagreements each read reported, how many held, for each one that held the text line, the code line, what the text said, what the code does and what changed, what was left after the last read and why. Task 17 sets the first line to `Status: complete`.
- Tests: each condition added to a table or rule sentence gets a named key phrase in the protocol test (`MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES`, or the both-ways error-table check) with a paired negative that removes the phrase from a copy and fails. The phrase states the condition and is not a word that stays when the condition is dropped.
Start sha: 147784d175542c53062f16bef4072916a5204790
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
index 56247fd6c..4f94ab728 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
@@ -1,23 +1,23 @@
 # Wave 0: Intake
 
-One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"] [--session-model <model>]`. No run folder exists yet; the verb makes it under the config's `run_root`. For a new run the default team file is `~/.config/superclaude/iteration-plan.json`, the install default of the config loader; with `--run` it is the file recorded in the run. `--session-model` defaults to the `ANTHROPIC_MODEL` variable, else `not reported`. Nothing is written until every read below has passed.
+One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"] [--session-model <model>]`. No run folder exists yet; the verb makes it under the config's `run_root`. For a new run the default team file is `~/.config/superclaude/iteration-plan.json`, the install default of the config loader; with `--run` and no `--config` it is the file recorded in the run (the pointer file when the run was made through one), and a `--config` on the command line wins over it. `--session-model` defaults to the `ANTHROPIC_MODEL` variable, else `not reported`. Nothing is written until every read below that can stop the run has passed; a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then.
 
-1. Load and check the team file: closed keys, a file larger than the loader accepts or holding a token-shaped value refused, a pointer file followed one level, the shipped example refused as it stands.
-2. Check `gh` is signed in and that its account is the configured writer.
-3. Read each configured repository live: full name, node id, default branch. The owner must be the configured organization, and a repository that is the fork parent of another configured one is refused (both are `E-ITER-REPO-REFUSED`). A renamed repository stops the run, and so does a node id that differs from the one a resumed run recorded (`E-ITER-REPO-RENAMED`).
-4. Read the Project, its fields and its Iteration field. The target is the exact `--iteration` title, else the iteration with the earliest start after today in the team time zone; none is `E-ITER-NO-ITERATION`. Record the choice, and the ending iteration (the one whose dates hold today) in `facts.json`. On `intake --run` the recorded title is reused when `--iteration` is absent.
+1. Load and check the team file: closed keys, a file larger than the loader accepts or holding a token-shaped value refused, a pointer file followed one level, the shipped example refused as it stands. A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` whose message states the rule broken (the printed message does not carry the key path). The refusals are: a value that is a leftover placeholder; an unknown or a missing key; a `schema` that is not the supported one; a time zone that is not an IANA zone; a repository key, person id or login, capability tag or feature id that is not unique; a repository owner that is not the organization; not exactly one repository that is the handoff home, or a handoff home that is not in scope; not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver; a person whose `access` map does not name every repository key; a person with the load `light` when there is no `light_profile`; a watched repository when there is no `release` object; a `handoff.folder` without `{iteration}`; a `branch_issue_pattern` without `{number}`; a link write switched on (not allowed before a later increment); and, for a pointer file, any key besides `schema` and `config_path`, a `config_path` that is not absolute or `~/`, and a pointer that names another pointer. The rest are in `lib/config.py`.
+2. Check that `gh auth status` succeeds (`E-ITER-GH-AUTH`, exit 4, which also covers `gh` missing or timing out; no token scope is checked here, so a missing scope shows up later as an unreadable repository or a failed read) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4).
+3. Read each configured repository live: full name, node id, default branch. The owner must be the configured organization, and a repository that is the fork parent of another configured one is refused (both are `E-ITER-REPO-REFUSED`, exit 4). A repository that cannot be read is `E-ITER-REPO-UNREADABLE` (exit 3). A renamed repository stops the run, and so does a node id that differs from the one a resumed run recorded (`E-ITER-REPO-RENAMED`). Each repository is checked in the order unreadable, owner, rename, node id; the fork-parent check runs once every repository is read.
+4. Read the Project, its fields and its Iteration field (a Project that does not resolve, or an Iteration field that is not an iteration field, is `E-ITER-PROJECT-FIELD`). The target is the exact `--iteration` title, else the iteration with the earliest start after today in the team time zone; none is `E-ITER-NO-ITERATION`. Record the choice, and the ending iteration (the one whose dates hold today) in `facts.json`. On `intake --run` the recorded title is reused when `--iteration` is absent.
 5. Check that `superclaude --version` runs and that `superclaude review --help` lists `merge`, `ledger` and `fixcheck`. The review loop has no fallback.
-6. For each in-scope repository, resolve the `daily` role (and, for the handoff home, the handoff `pr_role` and `read_role`) from the identity file `.github/iteration-plan-identity.json` on the default branch. Only a repository with no identity file uses the `branches` map of the team file (a repository with both is `E-ITER-CONFIG-INVALID`). A role that neither gives is resolved by an approver `branch-role` ruling, and the last ruling for the key wins. A role never comes from the live default branch.
-7. For each watched repository, read the watcher facts and the approver rule: the repository is watcher-ready when the trigger label exists and every configured Status, Pipeline and Approved name resolves live, and the approver rule is `yes`, `no` or `unknown`, read from the approver lists on the daily branch (`unknown` when there is no daily branch or no list can be read). Read each person's live access for the in-scope repositories; a difference from the team file is recorded, not refused.
-8. Make the run folder: `config.lock.json` (a byte copy of the resolved team file), `facts.json`, `record.md` (a stub that lists the unbuilt waves), `state.json` and the run lock. The folder name is a slug of the iteration title and the UTC time; a name that already exists is `E-ITER-RUN-LOCKED`.
+6. For each in-scope repository, resolve the `daily` role (and, for the handoff home, the handoff `pr_role` and `read_role`) from the identity file `.github/iteration-plan-identity.json` on the live default branch (the commit read is recorded; an identity file without a `branch_roles` object is `E-ITER-CONFIG-INVALID`, exit 2, and in it only the words `daily`, `staging` and `release` with a non-empty branch name count). Only a repository with no identity file uses the `branches` map of the team file (a repository with both is `E-ITER-CONFIG-INVALID`). A role that neither gives is resolved by an approver `branch-role` ruling, and the last ruling for the key wins. A role never comes from the live default branch.
+7. For each watched repository, read the watcher facts and the approver rule: the repository is watcher-ready when the trigger label exists in it and every configured name resolves live (the Status field with an option for the planned Status word, the Pipeline field with all three levels the plan writes, and the organization's Approved field with the configured option; a name that does not resolve only makes a watched repository not watcher-ready), and the approver rule is `yes`, `no` or `unknown`, read from the approver lists on the daily branch: `yes` when the writer's account id is on a list read there; `no` when the writer's account is not a user, or every list was read and the id is on none; `unknown` when there is no daily branch, no list file exists there, or a list could not be read and the id is on none of the others. Read each person's live access for the in-scope repositories; a difference from the team file is recorded, not refused.
+8. Make the run folder: `config.lock.json` (a byte copy of the resolved team file), `facts.json`, `record.md` (a stub that lists the unbuilt waves), `state.json` and the run lock. The folder name is a slug of the iteration title and the UTC time; a name that already exists is `E-ITER-RUN-LOCKED`. The driver runs with umask 077, so the folder is closed to other local users and every file in it is private to the owner, and a verb that opens a run takes the group and other permission bits off an older, wider folder.
 
-Print the result line to the person: the iteration, the number of repositories, the watcher-ready repositories, the approver rule of each watched repository, `project_write` (always `unknown`), the review engine, and `run=` and `dir=`.
+Print the result line to the person: the iteration, the number of repositories, the watcher-ready repositories, the approver rule of each watched repository, `project_write` (always `unknown`), the review engine, and `run=` and `dir=` (and `config_changes` after `--amend`, `unresolved_roles` on a wait).
 
 ## Waits and changes
 
-- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming the repository and the role. The answer is an approver ruling: `ruling add --run <run dir> --kind branch-role --key <repository key>:<daily|staging|release> --value <branch> --reason <text> --source "<the approver's own words, in double quotes>"` (`--by <approver id>` is optional and, when given, must be the approver), then `intake --run <run dir>` again.
-- The team file changed during a run: `intake --run <run dir> --amend` (`--run` is required; plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`). It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave. `schema`, `organization`, `project_number`, `iteration_field`, `run_root` and every repository key other than `watched` cannot change in a run: that is `E-ITER-CONFIG-INVALID`.
-- `--resume <run-id>` finds the run folder `<run root>/<run-id>`: the run root is the `run_root` of the team file, or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`. An unknown id is `E-ITER-RUN-NOT-FOUND`. Every built verb that has a run prints the absolute run folder as `dir=` (a verb not built in this version prints only `message=`); use that value as `<run dir>`. A second session adds `worker --take-over`.
+- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming each repository and role that is open (after one explanatory line for each). The answer is an approver ruling: `ruling add --run <run dir> --kind branch-role --key <repository key>:<daily|staging|release> --value <branch> --reason <text> --source "<the approver's own words, in double quotes>"` (`--by <approver id>` is optional and, when given, must be the approver), then `intake --run <run dir>` again.
+- The team file changed during a run: `intake --run <run dir> --amend` (`--run` is required; plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`). It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave. `schema`, `organization`, `project_number`, `iteration_field`, `run_root` and every repository key other than `watched` cannot change in a run (adding or removing a repository entry is refused too): that is `E-ITER-CONFIG-INVALID`. `intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded.
+- `--resume <run-id>` finds the run folder `<run root>/<run-id>`: the run root is the `run_root` of the team file (a relative `run_root` is taken from the folder the command runs in), or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`. An unknown id is `E-ITER-RUN-NOT-FOUND`. Every built verb that has a run prints the absolute run folder as `dir=` (a verb not built in this version prints only `message=`); use that value as `<run dir>`. A second session adds `worker --take-over`.
 
 ## Ends when
 
@@ -25,4 +25,4 @@ The four files above exist and the `intake` receipt is `ok` (gate G1: config, ac
 
 ## Stops
 
-`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`, `E-ITER-GH-READ` (a live read failed three times, exit 3), `E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run) and `E-ITER-USAGE` (`--amend` without `--run`). Each prints the result block of `refs/return-contract.md`, except `E-ITER-USAGE`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.
+`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`, `E-ITER-GH-READ` (a live read failed three times, exit 3), `E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run), `E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped) and `E-ITER-USAGE` (`--amend` without `--run`). The `intake` verb prints only its `ITERPLAN` line for a stop (`code=` and `message=`) and never the result block: the session gets the block of `refs/return-contract.md` by calling `status --stop <code>` (leave `--run` out when the stop came before any run). `E-ITER-USAGE` has no block even from `status --stop`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index ed6ce2205..1dd6e277f 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -695,13 +695,62 @@ REF_PHRASES: dict[str, list[str]] = {
         "A role that neither gives is resolved by an approver `branch-role` ruling",
         "plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`",
         "and every repository key other than `watched` cannot change in a run",
+        "and a `--config` on the command line wins over it",
+        "a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then",
+        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` whose message states the rule broken (the printed message does not carry the key path)",
+        "a value that is a leftover placeholder",
+        "a `schema` that is not the supported one",
+        "not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver",
+        "a person whose `access` map does not name every repository key",
+        "a person with the load `light` when there is no `light_profile`",
+        "a watched repository when there is no `release` object",
+        "a `handoff.folder` without `{iteration}`",
+        "a link write switched on (not allowed before a later increment)",
+        "a `config_path` that is not absolute or `~/`, and a pointer that names another pointer",
+        "Check that `gh auth status` succeeds (`E-ITER-GH-AUTH`, exit 4, which also covers `gh` missing or timing out; no token scope is checked here, so a missing scope shows up later as an unreadable repository or a failed read) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
+        "naming each repository and role that is open (after one explanatory line for each)",
+        "Each repository is checked in the order unreadable, owner, rename, node id; the fork-parent check runs once every repository is read",
+        "`E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped)",
+        "A repository that cannot be read is `E-ITER-REPO-UNREADABLE` (exit 3)",
+        "a Project that does not resolve, or an Iteration field that is not an iteration field, is `E-ITER-PROJECT-FIELD`",
+        "an identity file without a `branch_roles` object is `E-ITER-CONFIG-INVALID`, exit 2, and in it only the words `daily`, `staging` and `release` with a non-empty branch name count",
+        "the Pipeline field with all three levels the plan writes",
+        "`no` when the writer's account is not a user, or every list was read and the id is on none; `unknown` when there is no daily branch, no list file exists there, or a list could not be read and the id is on none of the others",
+        "The driver runs with umask 077, so the folder is closed to other local users",
+        "(and `config_changes` after `--amend`, `unresolved_roles` on a wait)",
+        "(a relative `run_root` is taken from the folder the command runs in), or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`",
+        "The `intake` verb prints only its `ITERPLAN` line for a stop (`code=` and `message=`) and never the result block",
+        "the session gets the block of `refs/return-contract.md` by calling `status --stop <code>`",
+        "`E-ITER-USAGE` has no block even from `status --stop`",
+        "an unknown or a missing key",
+        "a time zone that is not an IANA zone",
+        "a repository key, person id or login, capability tag or feature id that is not unique",
+        "a repository owner that is not the organization",
+        "not exactly one repository that is the handoff home, or a handoff home that is not in scope",
+        "a `branch_issue_pattern` without `{number}`",
+        "for a pointer file, any key besides `schema` and `config_path`",
+        "(the pointer file when the run was made through one)",
+        "(both are `E-ITER-REPO-REFUSED`, exit 4)",
+        "the Status field with an option for the planned Status word",
+        "the organization's Approved field with the configured option",
+        "`yes` when the writer's account id is on a list read there",
+        "a verb that opens a run takes the group and other permission bits off an older, wider folder",
+        "(adding or removing a repository entry is refused too)",
+        "(leave `--run` out when the stop came before any run)",
+        "a name that does not resolve only makes a watched repository not watcher-ready",
+        "so the folder is closed to other local users and every file in it is private to the owner",
+        "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
     ],
     "snapshot.md": [
         "On a mismatch `pull` reads everything once more by itself",
         "`keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv` and `known.tsv`",
         "The newest comment that holds the closeout marker with the verdict `not_done`",
-        "a pull request of the snapshot closes or names it by exact number",
-        "`E-ITER-RUN-NOT-FOUND` (the run has no `facts.json`: run intake first)",
+        "a pull request of the snapshot, from the issue's own repository only, closes or names it by exact number",
+        "yes when a merged pull request of the issue's own repository closes or names the issue by number, or has a head branch that holds the repository's branch pattern with the number put in",
+        "`E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run, so check the path; or the run has no readable `config.lock.json` or no `facts.json`: run intake first)",
+        "the latest `pull` receipt that carries wave 1 is `ok` with the two counts equal (a `pull` that stopped with exit 3 or 4 carries no wave, so the end check does not see it)",
+        "followed by `-` or the end of the name (with the pattern `feature/{number}`, a head branch `feature/123-x` does not count for issue 12)",
+        "a board item that is an issue of a configured repository and whose field values spill onto a second page also gives this code, with exit 1; pull request items and items of other repositories are skipped before that check",
     ],
     "cards.md": [
         "needs the wave 1 snapshot",
@@ -802,9 +851,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "writes an empty `plan/pairs.tsv`, skips the guard preflight",
         "when a pair exists the guard preflight runs first (a failure is `E-ITER-WORKER-STALLED`, exit 4, and no plan file is written)",
         "With no pair, `check links` and `apply links` return ok and write none of the five files, `plan/questions.tsv` included",
-        "(four or more letters or digits, not all digits, not stop words)",
+        "(letters or digits, at least the minimum length `title_words` of `lib/links.py` sets, not all digits, not stop words)",
         "they name the same path text (one with a directory part and an extension, written the same way: `./src/a.py` is not `src/a.py`, and a path that follows a slash, dot, hyphen or word character, such as an absolute path or the path inside a URL, is not seen)",
-        "the same backtick-quoted identifier (letters, digits and underscore, starting with a letter or underscore, five characters or more)",
+        "the same backtick-quoted identifier (letters, digits and underscore, starting with a letter or underscore, at least the minimum length `IDENT` of `lib/links.py` sets)",
         "a pair belongs to the slice that holds its first key (the smaller one)",
         "A report fails when the file is missing, still a stub, has no recorded stub or has text outside the fill markers changed (the recorded stub is the file as the wave 4 snapshot saved it: once a links review round has started, that is the filled, flipped report, so any later edit of it fails here), and when its ISSUE blocks are not exactly the slice's issues or its PAIR blocks are not exactly the slice's pairs (a PAIR-block mismatch also skips the judging of that file's pairs; an ISSUE-block mismatch does not)",
         "A type that is not a link type fails too",
@@ -866,7 +915,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
         "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
         "a row counts as unresolved in any status but `resolved`",
-        "It refuses a stale live read first (`E-ITER-LIVE-STALE`, exit 4)",
+        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
         "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
         "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
@@ -896,8 +945,13 @@ REF_PHRASES: dict[str, list[str]] = {
         "or because GitHub's refusal to a write names 403 or 404",
         "A write that times out is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
         "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
-        "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
+        "its message also counts the drifted rows and it wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
         "a story's target is the run's iteration, or the title of its `move` ruling",
+        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
+        "so a clean `ready-check` after a repeat run judges nothing for that story",
+        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
+        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
+        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
         "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
     ],
     "return-contract.md": [
@@ -907,17 +961,32 @@ REF_PHRASES: dict[str, list[str]] = {
         "so a run closed with `--final` cannot be resumed or taken over",
         "or null until `plan/map.json` exists",
         "`stop` holds the code and `escalations` is empty",
+        "A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait)",
+        "and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2)",
+        "`status --stop <E-ITER code>` prints the block for a stop and exits 0",
+        "the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`",
+        "the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`",
+        "The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`)",
+        "only when the run lock exists (a run with none was already closed: no flip and no ClickUp line)",
+        "a stale or unended wave 10 is listed as the approval wait",
+        "(a first stale or unended wave 8 or 12 is not listed;",
+        "(leave `--run` out for a stop before any run, with `--stop` and without `--final`:",
+        "Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
+        "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
+        "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
         "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
         "a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`",
-        "An issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one)",
+        "An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
         "its files are covered the same way, so the plan code then changes",
-        "The hash already covers the fenced body of every file under `handoff/` in this version, so a file put there by hand changes the plan code, and no verb of this version makes one",
+        "The hash already covers the fenced body of every file under `handoff/` in this version (the lines between a line holding `BUILT-START` and one holding `BUILT-END`; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one",
         "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt, and never the wave 8 line",
         "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
     ],
@@ -1026,6 +1095,40 @@ SKILL_PHRASES: list[str] = [
     "raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved",
     "a verb that stops prints only its `ITERPLAN` line",
     "the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block",
+    "ruling names; a Status of `Backlog` counts as not set), never approves",
+    "an `assignee-remove` ruling names (a Status of `Backlog` counts as not set), and `Approved`",
+    "ruling names; a Status of `Backlog` counts as not set), or write to ClickUp",
+    "its result line carries `wave=` and `next=`, and the status report `status/<stamp>.md` it writes says where the run resumes",
+    "(`refs/cards.md` lists every cause of that stop)",
+    "it refuses a person who is not the approver (`E-ITER-NOT-APPROVER`), a relay without a coordinator's name, `--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
+    "(the config loader gives each field a default when it is absent)",
+    "`brief`, `ruling approve` and `apply --approved` raise it while",
+    "for `status --final`, for `status --stop <code>` and for a plain `status --run`",
+    "`gh auth status` fails: gh is not signed in, is missing or timed out (no token scope is checked)",
+    "a repository's live full name differs from the configured one, or its node id differs from the one the run recorded",
+    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field",
+    "the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use)",
+    "or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, a missing stub or one written after the wave started or not starting with `Status: incomplete`, a reused prompt file name, or a path outside the run folder)",
+    "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`",
+    "a `branches` map sits beside an identity file, or an identity file is malformed",
+    "no team file `branches` entry and no ruling",
+    "`carryover` finds the board read incomplete, or `ongoing` writes a row count that differs from the open in-scope issues",
+    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready) | stop | 2 |",
+    "or ended at its cap with no open Decision row to accept; `ruling approve` also refuses when the approval line does not name every open Decision row of a plan review at its cap",
+    "a handoff needs a route and has none (no code raises it in this version)",
+    "a hand edit inside a fenced body (no code raises it in this version)",
+    "a published copy could not be read to verify hand edits (no code raises it in this version)",
+    "The files the driver builds whole (the plan record, overviews, `approval-brief.md`, `result.md`, the status reports, the apply files) carry no such line",
+    "the `gh` wrapper (reads, and the closed list of writes that `apply` and the `Approved` guard make)",
+    "a key or table refusal prints this code too, with exit 1",
+    "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none",
+    "a stub a worker started would be overwritten without `--rebuild`",
+    "(also in `prepare qa --target plan`, wave 9)",
+    "the plan review has not run, has not passed, or went stale after a PASS",
+    "names an `accept-findings` token that is not an open Decision row at its cap",
+    "or `approval-brief.md` is missing or was built for another plan code",
+    "`superclaude --version` does not run",
+    "the run has no lock, or a new run folder name already exists",
 ]
 
 

--- untracked file .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md (new since the start snapshot; the section of this task, in full) ---
## refs/intake.md (Task 9)

Code read: `scripts/lib/intake.py` (all), `scripts/lib/config.py` (`load`, `validate`, the amend lists), `scripts/lib/branches.py`, `scripts/lib/gh.py` (`auth_status`), `scripts/lib/rulings.py` (`add`, the `branch-role` check), `scripts/lib/state.py` (`create_run`, `open_run`, `tighten`, `hold`, `refuse_if_stopped`, `ends_0`), `scripts/lib/closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`), the `intake`, `status` and `ruling add` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.

Verification rows owned: B14 (intake prints no result block, `status --stop <code>` does; with `--run` a `--config` on the command line wins): held, fixed. IA-D27 to D32 (the config refusals, the approver rule results, the watcher-ready conditions, a malformed identity file, umask and run folder permissions, `intake --run` re-reading everything): held, fixed. IA-D37 (a relative `run_root` is taken from the folder the command runs in): held, fixed. M10 (the default run root sentence was pinned by no test): a phrase now pins it with its neighbours. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 6 | `intake.py:53-59`, `gh.py:353-358` | `gh` is signed in "with the scopes this skill needs" | only `gh auth status` is run; no scope is read, and the same code covers `gh` missing or timing out | sentence rewritten |

Fixes made from the notes part of read 1: the per-repository order (unreadable, owner, rename, node id, then the fork parent after the loop); the `DECISION NEEDED:` line names every open repository and role; `E-ITER-OVERWRITE-REFUSED` joined the stop list (`intake --run` on a stopped run).

Fixes made after read 2, from the QA reviews of this task (not independent reads; no independent read followed them): the unique-id wording says repository key, person id or login; the amend sentence says adding or removing a repository entry is refused too; a sentence says `intake --run` reads every live fact again and rewrites `facts.json`; eleven added conditions got their own phrases (the line 5 refusals, the Status, Approved and `yes` clauses, the permission tightening, the pointer and exit-4 parentheses, the unresolved-name rule and the `--run` out clause).

Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; a failing `intake --run` prints no `dir=`.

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
