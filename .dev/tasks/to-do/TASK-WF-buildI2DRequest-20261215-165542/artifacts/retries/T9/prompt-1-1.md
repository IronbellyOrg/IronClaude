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
index 56247fd6c..2bd47a9f6 100644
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
+1. Load and check the team file: closed keys, a file larger than the loader accepts or holding a token-shaped value refused, a pointer file followed one level, the shipped example refused as it stands. A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` naming the key path. The refusals are: a value that is a leftover placeholder; an unknown or a missing key; a `schema` that is not the supported one; a time zone that is not an IANA zone; a repository, person, capability tag or feature id that is not unique; a repository owner that is not the organization; not exactly one repository that is the handoff home, or a handoff home that is not in scope; not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver; a person whose `access` map does not name every repository key; a person with the load `light` when there is no `light_profile`; a watched repository when there is no `release` object; a `handoff.folder` without `{iteration}`; a `branch_issue_pattern` without `{number}`; a link write switched on (not allowed before a later increment); and, for a pointer file, any key besides `schema` and `config_path`, a `config_path` that is not absolute or `~/`, and a pointer that names another pointer. The rest are in `lib/config.py`.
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
+- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming each repository and role that is open (after one explanatory line for each). The answer is an approver ruling: `ruling add --run <run dir> --kind branch-role --key <repository key>:<daily|staging|release> --value <branch> --reason <text> --source "<the approver's own words, in double quotes>"` (`--by <approver id>` is optional and, when given, must be the approver), then `intake --run <run dir>` again.
 - The team file changed during a run: `intake --run <run dir> --amend` (`--run` is required; plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`). It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave. `schema`, `organization`, `project_number`, `iteration_field`, `run_root` and every repository key other than `watched` cannot change in a run: that is `E-ITER-CONFIG-INVALID`.
-- `--resume <run-id>` finds the run folder `<run root>/<run-id>`: the run root is the `run_root` of the team file, or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`. An unknown id is `E-ITER-RUN-NOT-FOUND`. Every built verb that has a run prints the absolute run folder as `dir=` (a verb not built in this version prints only `message=`); use that value as `<run dir>`. A second session adds `worker --take-over`.
+- `--resume <run-id>` finds the run folder `<run root>/<run-id>`: the run root is the `run_root` of the team file (a relative `run_root` is taken from the folder the command runs in), or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`. An unknown id is `E-ITER-RUN-NOT-FOUND`. Every built verb that has a run prints the absolute run folder as `dir=` (a verb not built in this version prints only `message=`); use that value as `<run dir>`. A second session adds `worker --take-over`.
 
 ## Ends when
 
@@ -25,4 +25,4 @@ The four files above exist and the `intake` receipt is `ok` (gate G1: config, ac
 
 ## Stops
 
-`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`, `E-ITER-GH-READ` (a live read failed three times, exit 3), `E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run) and `E-ITER-USAGE` (`--amend` without `--run`). Each prints the result block of `refs/return-contract.md`, except `E-ITER-USAGE`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.
+`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`, `E-ITER-GH-READ` (a live read failed three times, exit 3), `E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run), `E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped) and `E-ITER-USAGE` (`--amend` without `--run`). The `intake` verb prints only its `ITERPLAN` line for a stop (`code=` and `message=`) and never the result block: the session gets the block of `refs/return-contract.md` by calling `status --stop <code>` (leave `--run` out when the stop came before any run). `E-ITER-USAGE` has no block even from `status --stop`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index ed6ce2205..2a35bb053 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -695,6 +695,33 @@ REF_PHRASES: dict[str, list[str]] = {
         "A role that neither gives is resolved by an approver `branch-role` ruling",
         "plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`",
         "and every repository key other than `watched` cannot change in a run",
+        "and a `--config` on the command line wins over it",
+        "a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then",
+        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` naming the key path",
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
     ],
     "snapshot.md": [
         "On a mismatch `pull` reads everything once more by itself",

diff --git a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
index 36b1e511f..c8812d11d 100644
--- a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
@@ -209,7 +209,9 @@ Fixes made after the QA review of this task (a model review that is not one of t
 
 Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.
 
-Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the findings heading may be any level from 1 to 6 in any letter case, and a missing candidate or plan hash line in the stub fails `check qa`; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
+Fixes made after the second and third QA reviews of this task (not independent reads; no independent read followed them): the stub-hash refusal now says a missing hash fails too, the order prefix of the `prepare qa` preflight sentence has its own phrase, the defer step is its own sentence that starts once the approval is recorded, the not-valid-JSON clause has its own phrase, and the findings heading is stated as any level and any letter case. The design files (`docs/designs/sc-iteration-plan.md:615, 782`) say the cap trips on ESCALATE "with rows still blocking"; the code trips on ESCALATE alone (`qa.py:125`). That is looser than the ref and is handled with the design copies in Task 15.
+
+Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
 
 ## refs/cards.md (Task 8)
 
@@ -231,3 +233,40 @@ Fixes made after the QA review of this task (a model review that is not one of t
 
 Left after the last read (notes only): the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
 
+## refs/intake.md (Task 9)
+
+Code read: `scripts/lib/intake.py` (all), `scripts/lib/config.py` (`load`, `validate`, the amend lists), `scripts/lib/branches.py`, `scripts/lib/gh.py` (`auth_status`), `scripts/lib/rulings.py` (`add`, the `branch-role` check), `scripts/lib/state.py` (`create_run`, `open_run`, `tighten`, `hold`, `refuse_if_stopped`, `ends_0`), `scripts/lib/closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`), the `intake`, `status` and `ruling add` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
+
+Verification rows owned: B14 (intake prints no result block, `status --stop <code>` does; with `--run` a `--config` on the command line wins): held, fixed. IA-D27 to D32 (the config refusals, the approver rule results, the watcher-ready conditions, a malformed identity file, umask and run folder permissions, `intake --run` re-reading everything): held, fixed. IA-D37 (a relative `run_root` is taken from the folder the command runs in): held, fixed. M10 (the default run root sentence was pinned by no test): a phrase now pins it with its neighbours. Text lines are the lines of the ref before the fix of that read.
+
+Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| 1 | 6 | `intake.py:53-59`, `gh.py:353-358` | `gh` is signed in "with the scopes this skill needs" | only `gh auth status` is run; no scope is read, and the same code covers `gh` missing or timing out | sentence rewritten |
+
+Fixes made from the notes part of read 1: the per-repository order (unreadable, owner, rename, node id, then the fork parent after the loop); the `DECISION NEEDED:` line names every open repository and role; `E-ITER-OVERWRITE-REFUSED` joined the stop list (`intake --run` on a stopped run).
+
+Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; adding or removing a repository entry is refused too; a failing `intake --run` prints no `dir=`.
+
+## refs/snapshot.md (Task 10)
+
+Code read: `scripts/lib/snapshot.py` (`pull`, `write_pull`, `read_open_issues`, `read_pulls`, `live_open_count`, `read_board`, `read_blocked_by`, `board_rows`, `ongoing_rows`, `carryover_rows`, `pr_link`, `branch_matches`, `read_branches`, `closeout_note`), `scripts/iterplan.py` (`_pull`, `_carryover`, `_ongoing`, `_no_snapshot`, `_main`), `scripts/lib/state.py` (`ends_1`, `hold`, `refuse_if_stopped`), `scripts/lib/gh.py`, `scripts/lib/keys.py`, `scripts/lib/intake.py` (`pick_iteration`), `scripts/lib/tables.py`, `data/tsv-schemas.json`, `data/error-codes.json`.
+
+Verification rows owned: none (no row of table B or U names this ref). The task asked for an independent read and for the three codes the reader needs (`E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-OVERWRITE-REFUSED`); the ref already lists all three.
+
+Disagreements reported by read 1: 0 (one read; it found none that matters, so no edit was made and no second read was run). No row table: nothing changed.
+
+Left after the last read (notes only): a blocker read that fails after three tries is recorded as `unknown` and does not stop the run; the page-spill check applies only to board items that are issues of a configured repository; `E-ITER-RUN-NOT-FOUND` also arises from a missing run folder or `state.json` and from a missing `config.lock.json`; a key table or schema refusal in `pull` prints as `E-ITER-USAGE` with exit 1; the head-branch clause for pull requests uses the same `-` or end-of-name rule as remote branches; `carryover` also gives `E-ITER-SNAPSHOT-COUNT` when `board.tsv` is missing.
+
+## refs/approve.md (Task 12)
+
+Code read: `scripts/iterplan.py` (`_live`, `_plan_writes`, `_brief`, `_ruling_approve`, `_approve`), `scripts/lib/live.py`, `scripts/lib/writeplan.py`, `scripts/lib/brief.py`, `scripts/lib/review.py` (`loop_state`, `blocking_rows`, `refuse_while_blocking`, `open_decision_rows`, `acceptance_problems`), `scripts/lib/qa.py` (`plan_stale`), `scripts/lib/rulings.py`, `scripts/lib/state.py` (`plan_inputs`, `ends_10`), `data/release-pieces.json`, `data/thresholds.json`, `data/error-codes.json`, `data/vocabulary.json`, `templates/build/approval-brief.md`.
+
+Verification rows owned: B2 (the `E-ITER-REVIEW-CAP` wait also counts an unreadable row, `review.py:23-28, 233-268`): held, fixed. B15 (the `E-ITER-LIVE-DRIFT` line carries the count and the first difference only; the full list is in the receipt and `live/<stamp>.json`, `iterplan.py:1770-1780`): held, fixed. IA-D40, the part for `approve.md:10` (links review rows also count at the cap): held, fixed (the `handoffs.md` part is in Task 13).
+
+Disagreements reported by read 1: 0 (one read; it found none that matters). The first edit pass (before read 1) made the changes of the rows above.
+
+Fixes made from the notes part of read 1: the comparison of `apply-plan.tsv` with a fresh plan is stated after the review checks (it comes last in `brief`); a changed map also changes the plan code, so an old line gets `E-ITER-APPROVAL-STALE` first.
+
+Left after the last read (notes only): a story that is already approved, or whose approval cannot be read, is never counted or deferred by the trigger-label cap although it lacks the label (the next bullet says such a story gets no label row).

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
