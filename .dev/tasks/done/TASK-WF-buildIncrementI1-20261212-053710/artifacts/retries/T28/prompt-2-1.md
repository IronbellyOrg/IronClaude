6dbd0db44532ded269c15edc90ae5f626d78c4b9
Review one task for spec compliance.

Task brief: ## Task 28: Create the router skill, its refs and the protocol test

Depends on: Task 27

Create `<skill>/SKILL.md` (frontmatter `name: sc:iteration-plan-protocol`, `allowed-tools: Read, Write, Edit, Bash, Task, Skill`, at most 127 lines, a router only: file-table pointer to `refs/files.md`, rules, wave table of design section 5, the four waits each ending with a `DECISION NEEDED:` line, the 37 error code names only, the result block, Will Do and Will Not Do) and the refs of design section 4 at no more than 60 lines each: `intake.md`, `snapshot.md`, `cards.md`, `themes.md`, `links.md`, `select.md`, `assign.md`, `map.md`, `review.md`, `approve.md`, `return-contract.md`, `dependencies.md`, `errors.md` (full table equal to `data/error-codes.json`) and `files.md` (equal to the folder in both directions, the I-1 file set), plus short refs `handoffs.md`, `apply.md`, `publish.md` and `refresh.md` of at most 25 lines each that say the wave is not built in this version and what the record line and wave 13 report (declared scaffolding, as the design's unbuilt-wave rule). The skill calls no Orca command, names no other skill or command fixed (the publish and ClickUp skills come only from `publish_skill` and `clickup_skill`, defaults in `lib/config.py`), and uses `Skill` only in the wave 12 publish step and wave 13 ClickUp step text, which in I-1 state only that the wave is not built. Create `tests/skills/test_iteration_plan_protocol.py` (modeled on `tests/skills/test_coordinator_protocol.py`) covering design section 14: layout and size caps, both-direction file and error-code tables, no source-tree or home path, no `orca` command (the coordinator's `ORCA_START_RE`), `check_no_literals`, stub-first class A templates (shape of `check_templates_stub_first`), class P no `@@` left, class B no Status line and no unfilled `{{NAME}}`, the rule that a `qa-checks/` line holding an issue key, a count or a name is refused (design-spec.md line 547) with its paired negative, the agent-file checks (exactly the four tools, no `permissionMode`, hook with matcher, command and `onFailure: block`, guard script exists, not in the retired list), the `Skill`-only-in-two-steps rule, and no fixed skill or command name in a ref. Paired negatives: a copy of the agent with `Bash` added fails, a copy without the hook fails, a copy without `onFailure: block` fails, a ref holding a fixed `/sc:` command fails, a third `Skill` call fails, a `qa-checks/` line holding a key fails. The protocol test holds no case about a publish call naming `--base` (that case is I-3, design-spec.md line 927).

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_protocol.py` passes and each paired negative named above fails the check when applied to a copy.
- `wc -l` of `SKILL.md` is at most 127 and of every built ref at most 60 (unbuilt refs at most 25); the first-build line counts are recorded in the result file.
- `tests/skills/test_turn_end_marker.py` passes with the new skill present (the command file arrives in Task 29, and the full suite runs in Task 30).

AC ids (source order):
T28.AC1: `uv run pytest tests/skills/test_iteration_plan_protocol.py` passes and each paired negative named above fails the check when applied to a copy.
T28.AC2: `wc -l` of `SKILL.md` is at most 127 and of every built ref at most 60 (unbuilt refs at most 25); the first-build line counts are recorded in the result file.
T28.AC3: `tests/skills/test_turn_end_marker.py` passes with the new skill present (the command file arrives in Task 29, and the full suite runs in Task 30).
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 6dbd0db44532ded269c15edc90ae5f626d78c4b9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
new file mode 100644
index 000000000..8c1e3750f
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -0,0 +1,97 @@
+---
+name: sc:iteration-plan-protocol
+description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. This version runs waves 0 to 7, the plan review, the live check, the approval brief and the close; it writes nothing to GitHub."
+allowed-tools: Read, Write, Edit, Bash, Task, Skill
+---
+
+<!-- Extended metadata (for documentation, not parsed):
+category: workflow
+complexity: advanced
+mcp-servers: []
+-->
+
+# /sc:iteration-plan protocol
+
+The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file is a router: it holds the rules, the wave table, the waits, the error code names and the result block. Everything else is in a ref, read only when its wave starts. The list of every file is in `refs/files.md`.
+
+`<skill base>` is the directory that holds this file (`~/.claude/skills/sc-iteration-plan-protocol/`, or the project `.claude/skills/sc-iteration-plan-protocol/` copy). Read from the installed copy first.
+
+## Rules
+
+- A person runs this skill, or a coordinator on the person's recorded authorization. Started as a worker it stops with `E-ITER-NOT-A-PERSON-SESSION` and prints no block. There is no `--unattended` mode.
+- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` and exits 0 (done), 1 (a check failed: fix the input, rerun), 2 (usage or config), 3 (a GitHub read failed), 4 (refused by a guard) or 5 (needs a person).
+- Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
+- Every run file the session writes starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete`.
+- A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line.
+- This version reads GitHub and writes only the run folder. Wave 11 (the board write) is not built, so an approval records the go and changes nothing on the board.
+- The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
+- Resume with `--resume <run-id>`: every wave records input and output hashes, and the run continues at the first unfinished or stale wave.
+
+## Waves
+
+Run the waves in order. Read each ref only when the session reaches that wave.
+
+| Wave | Name | Ref | Ends when | Gate |
+|---|---|---|---|---|
+| 0 | Intake | `refs/intake.md` | config valid, auth passed, repositories read, roles resolved, record stub made, review engine present | G1 |
+| 1 | Snapshot and state of work | `refs/snapshot.md` | snapshot equals a second live count; carry-over, ongoing and keys files complete | none |
+| 2 | Cards | `refs/cards.md` | every card passes `check cards` and is quiet | G2 |
+| 3 | Themes and dependencies | `refs/themes.md`, `refs/dependencies.md` | every issue in one theme, every theme in one feature, no cycle | G3 |
+| 4 | Cross-issue analysis | `refs/links.md` | `no-pairs`, or every slice passes and the links ledger holds PASS | G4, G5 |
+| 5 | Selection | `refs/select.md` | in plus out equals all issues, no closed issue is in | G6 |
+| 6 | Assignment | `refs/assign.md` | one owner with access per story | G7 |
+| 7 | Work map and self-check | `refs/map.md` | lanes and tasks built, `check map` passes | G8 |
+| 8 | Handoffs | `refs/handoffs.md` | not built in this version | G9 |
+| 9 | Independent review | `refs/review.md` | the plan ledger holds PASS with no deferred row, or the cap wait is answered | G10 |
+| 10 | Live check and approval | `refs/approve.md` | an approval line carries the current plan hash | G11, G12 |
+| 11 | Apply to the board | `refs/apply.md` | not built in this version | G13 |
+| 12 | Publish brief and messages | `refs/publish.md` | not built in this version | G14 |
+| 13 | Close and return | `refs/return-contract.md` | record says `Status: complete` and the result block is printed | none |
+| R | Refresh | `refs/refresh.md` | not built in this version | none |
+
+An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial`.
+
+## The four waits
+
+A wait prints no result block. A verb that needs a person exits 5 and prints one line that starts exactly `DECISION NEEDED:` followed by the question; end the message with that line unchanged. Nothing else waits on a person.
+
+- Branch role (wave 0): a repository and role that resolved nowhere. DECISION NEEDED: the line names the repository and the role.
+- Review cap (waves 4 and 9): ledger rows still block after three rounds. DECISION NEEDED: the line names the rows and the choices.
+- Approval (wave 10): the brief is shown. DECISION NEEDED: the line gives the exact approval line to send.
+- Publication hand-off (wave 12): not built in this version; once built it ends with its own `DECISION NEEDED:` line.
+
+## Error codes
+
+Names only; the table (wave, when, effect, exit) is in `refs/errors.md` and `data/error-codes.json`.
+
+E-ITER-NOT-A-PERSON-SESSION E-ITER-RUN-NOT-FOUND E-ITER-CONFIG-MISSING E-ITER-CONFIG-INVALID E-ITER-GH-AUTH E-ITER-WRITER
+E-ITER-REPO-REFUSED E-ITER-REPO-UNREADABLE E-ITER-REPO-RENAMED E-ITER-PROJECT-FIELD E-ITER-NO-ITERATION E-ITER-ROLE-UNRESOLVED
+E-ITER-NO-REVIEW-ENGINE E-ITER-RUN-LOCKED E-ITER-GH-READ E-ITER-RULING-INVALID E-ITER-SNAPSHOT-COUNT E-ITER-OVERWRITE-REFUSED
+E-ITER-WORKER-STALLED E-ITER-CYCLE E-ITER-THEME-TOO-LARGE E-ITER-REVIEW-CAP E-ITER-NO-OWNER E-ITER-ROUTE-MISSING
+E-ITER-HAND-EDIT E-ITER-HAND-EDIT-UNVERIFIED E-ITER-LIVE-DRIFT E-ITER-LIVE-STALE E-ITER-REVIEW-STALE E-ITER-NOT-APPROVER
+E-ITER-APPROVAL-REFUSED E-ITER-APPROVAL-STALE E-ITER-NOT-APPROVED E-ITER-KIND-NOT-APPROVED E-ITER-WRITE-FAILED E-ITER-WRITE-DRIFT
+E-ITER-WATCH-NOT-READY
+
+## Result block
+
+Every stop, and `status --final`, prints one block last, once: the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. The form and the rules are in `refs/return-contract.md`. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none.
+
+## Will Do
+
+- Read the team file and live GitHub, and record every fact in the run folder.
+- Start one `iterplan-worker` per job and read only the stub it filled.
+- Let the checker verbs, not the session, decide whether a wave ended.
+- Record every person's ruling as an appended row with their own words.
+- Build the approval brief from run files and show it with the plan code.
+- End each wait with one `DECISION NEEDED:` line.
+- Print the result block last on every stop.
+
+## Will Not Do
+
+- Write to GitHub, ClickUp or any board in this version.
+- Run an Orca command, a git write or a pull request command.
+- Edit a worker's stub, a script, a hook or the team file.
+- Approve a plan, set `Approved` or answer a wait in the person's place.
+- Start a worker for a wave whose preflight refused.
+- Name a person, repository, organization or branch in any file of the skill.
+- Run as a worker or read another session's run.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
new file mode 100644
index 000000000..ec7a152d8
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
@@ -0,0 +1,15 @@
+# Wave 11: Apply to the board
+
+Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.
+
+What happens instead:
+
+- The verbs `apply` (without `links`) and `ready-check` print a not-built line and exit 2. They write nothing, and no GitHub call is made.
+- The wave ends when `record.md` holds the one line `wave 11 not built in this version`.
+- An approval line is still recorded by `ruling approve` and bound to the plan hash, but it has no effect: nothing is written to GitHub, and the approver is told so in the brief.
+- Planned writes stay in `apply-plan.tsv` (rows for writes, re-reads and left-alone pieces), where `plan-writes` put them. No row is a record of a write.
+- Wave 13 reports `outcome: partial` with the escalation `wave 11 is not built`.
+
+`apply links` belongs to wave 4 and is built; it writes plan files in the run folder only.
+
+Do not write any board field, label, assignee or blocked-by link from this skill in this version.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
new file mode 100644
index 000000000..4591b8019
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
@@ -0,0 +1,21 @@
+# Wave 10: Live check and approval
+
+This version reads GitHub and plans the writes, but writes nothing: wave 11 is not built, so an approval records the person's go and changes nothing on any board.
+
+Order, each verb with `--run <run dir>`:
+
+1. `live`: one fresh read-only look at GitHub. It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`. A difference from what the plan stands on is `E-ITER-LIVE-DRIFT` (exit 1): the message lists each difference. Rebuild from the wave the drift touches. `live --require-fresh` reads nothing and refuses with `E-ITER-LIVE-STALE` (exit 4) when the map or the rulings changed after the last live read.
+2. `plan-writes`: writes `apply-plan.tsv`, one row per piece the release would set, from the newest live read. A row is a write (the observed value is empty, or for the Status `Backlog`), a re-read (already at the planned value) or a left-alone row (set to another value; it is never planned over and the brief lists it). Result: rows, writes, re-reads, left-alone, approved rows, deferred stories.
+3. The plan review: `refs/review.md`, target `plan`.
+4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. It refuses a stale live read or write plan (`E-ITER-LIVE-STALE`), an open blocking ledger row, or a plan review that has not passed (`E-ITER-REVIEW-STALE`, exit 4). A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
+5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash.
+
+The brief opens with the plan code, the models used and the reviewer-model choice. It says that approval records the go and that nothing is written to GitHub in this version. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, for each watcher story, the watcher paragraph.
+
+## The approval line
+
+`approved ap-<run id>-plan-<plan code>`, optionally followed by `without <kind>[,<kind>]`, `no-publish` and `accept-findings <target>:<ledger id>[,<target>:<ledger id>]`. It counts only from the approver's own chat message, their dashboard answer, or a coordinator's recorded relay that quotes it exactly (`--channel relay` with `--relayed-by`). Another person: `E-ITER-NOT-APPROVER`. A line for another run, a missing `approved`, or a relay without a name: `E-ITER-APPROVAL-REFUSED`. A line for an old plan code: `E-ITER-APPROVAL-STALE`; read the brief again.
+
+## Ends when
+
+`approvals.tsv` holds a row whose plan hash is the current one, or the changes the approver asked for are recorded as rulings and the waves they feed run again (gates G11 live check and G12 approval).
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
new file mode 100644
index 000000000..e05c940a5
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
@@ -0,0 +1,31 @@
+# Wave 6: Assignment
+
+One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`.
+
+A candidate owner must be active, hold write access to the story's repository (the stricter of the config and the live read; a live read that failed counts as `unknown` and the config decides, and the result lists such pairs as "access not verified"), hold the capabilities the card needs and, for a light person, pass the light profile. A leaving or left person is never a candidate, and nothing is removed from any issue here.
+
+Seven rules, the first match wins:
+
+1. a `person` ruling,
+2. work already picked up (`ongoing.tsv`),
+3. the owner of the story's area,
+4. an eligible GitHub assignee,
+5. the owner of a `same-owner` pair (a link of wave 4),
+6. the owner of the story's theme,
+7. the light rule: the person whose ratio of stories held to their `share` is lowest.
+
+No time or capacity figure is read. `share` only orders the owners.
+
+The verb prints stories, themes, split stories, access-not-verified pairs and start checks. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the message names the first story. Fix the input (a `person` ruling, the card's needs or the config's people) and rerun from wave 5.
+
+## Rulings that change it
+
+`person` (one story, one owner) and `theme-owner` (one theme, one owner), recorded with `ruling add` and the approver's own words. Both are approver rulings. A `person` ruling names a person of the config who holds access.
+
+## Ends when
+
+`assign` exits 0 and `plan/assignment.tsv` exists: every selected story has one owner with write access, no story has a leaving owner, and the light profile holds (gate G7, owner per story).
+
+## Stops
+
+`E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
new file mode 100644
index 000000000..c59fb53fa
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
@@ -0,0 +1,19 @@
+# Wave 2: Cards
+
+One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 3, 4 and 9, so those refs point here.
+
+1. `prepare --root <checkout>`: reads every open in-scope issue and its comments, then writes `inputs/<key>.md`, one stub `cards/batch-NN.md` per batch, one prompt `prompts/card-NN.md` per batch and `manifest.tsv`. It runs the guard preflight first and registers one worker per batch. A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: the guard script absent or not executable, `jq` absent, an agent copy that differs or has the wrong tools or no hook.
+2. For each registered worker, start the `Task` tool with `subagent_type: iterplan-worker`, no `model` parameter and this prompt: `Read <run dir>/prompts/<worker id>.md`. Start the workers of a wave together. Never fill a stub yourself and never use a worker's reply as its result.
+3. When every worker has returned: `worker --wave 2 --end-check --root <checkout>`. It compares each stub with what the driver wrote (a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too) and removes the worker pointers. A driver file that changed outside the stubs is restored and stops the run with `E-ITER-OVERWRITE-REFUSED`.
+4. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave 2 --id <new id> --prompt <new prompt> --stub <stub> --input <input file>` and start one worker on it. A second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
+5. `check cards`: judges every batch file against the card fields and the closed lists of `data/vocabulary.json`. When every file passes and has been unchanged for the quiet time (`quiet`, 90 seconds), the checker flips its first line to `Status: complete`. The worker never does.
+
+A failed check prints its problems. Repair by `prepare --rebuild` (it backs up what a worker started and starts new workers) or by `worker --take-over` after a lost session, never by editing a stub.
+
+## Ends when
+
+`check cards` exits 0 and every `cards/batch-*.md` reads `Status: complete` (gate G2, cards).
+
+## Stops
+
+`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED` (a run file changed outside its one writer, a filled stub changed outside its fill markers, or an installed skill, agent, guard or config file changed during the wave), `E-ITER-RUN-LOCKED`.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/dependencies.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/dependencies.md
new file mode 100644
index 000000000..5628c9c00
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/dependencies.md
@@ -0,0 +1,31 @@
+# Wave 3: The dependency lines
+
+The `## Dependencies` section of `plan/buckets.md` holds one line per dependency, in one of two forms. Fields are separated by ` | `; the story on the left waits for the one on the right.
+
+```
+- <story> -> <prerequisite> | <kind> | <scope or -> | <condition or -> | <evidence>
+- <story> | after-state | <predicate> | <resolver> | <evidence>
+```
+
+A story is a key of the form `<repository key>-<number>`. Every field is filled, with `-` where a scope or condition does not apply, and the evidence names where the worker saw the dependency (a card, a comment or a pull request).
+
+| Kind | Meaning | Constrains order |
+|---|---|---|
+| `hard` | the story cannot start before the prerequisite is done | yes |
+| `partial` | the story needs part of the prerequisite (the scope field says which) | yes |
+| `conditional` | the story needs it only when the condition holds | no |
+| `completion` | the story cannot be finished before the prerequisite is | yes |
+| `planned-order` | the plan places the prerequisite first by choice | yes |
+| `after-state` | the story waits on a state of the world, not on another story; the resolver says who settles it | no |
+
+The word lists live in `data/vocabulary.json` (`dependency_kinds`) and are read by the checker; no ref repeats them as rules.
+
+## What the checks do with them
+
+- A line that does not parse, or names a key the snapshot does not know, fails `check buckets`.
+- A cycle over the order-constraining kinds is `E-ITER-CYCLE` (exit 1, not a stop). The message names the keys on the cycle. Repair the lines in a rebuilt `plan/buckets.md`.
+- Wave 5 puts a story out with `behind-left-out` when its open prerequisite is out, unless the owner added the story or it carried over (`refs/select.md`).
+- Wave 7 builds lanes per owner from the order-constraining edges. An edge between two owners never shares a lane; it becomes a start check "between people".
+- Wave 10 reads each planned story's open blockers live, so a prerequisite that is still open shows in the live check.
+
+A dependency a person adds by hand is a `dependency` ruling, and the next `select` and `build map` read it.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
new file mode 100644
index 000000000..4a5b3ed79
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
@@ -0,0 +1,45 @@
+# Error codes
+
+The 37 codes of this skill, by wave. The same table is in `data/error-codes.json`, and a test compares the two in both directions. Exit codes: 0 done, 1 a check failed (fix the input and rerun), 2 usage or config error, 3 a GitHub read failed three times, 4 refused by a guard, 5 needs a person (a wait). "none" means the command stops and prints no result block.
+
+| Code | Wave | When | Effect | Exit |
+|---|---|---|---|---|
+| `E-ITER-NOT-A-PERSON-SESSION` | before 0 | the command is started as a worker | the command stops; no result block | none |
+| `E-ITER-RUN-NOT-FOUND` | before 0 | a run id names no run folder | usage stop | 2 |
+| `E-ITER-CONFIG-MISSING` | 0 | the team file or a pointer target does not exist | stop | 2 |
+| `E-ITER-CONFIG-INVALID` | 0 | the team file breaks a rule; the key path is named | stop | 2 |
+| `E-ITER-GH-AUTH` | 0 | gh is not signed in or lacks a scope | stop | 4 |
+| `E-ITER-WRITER` | 0 | the gh login is not the configured writer | stop | 4 |
+| `E-ITER-REPO-REFUSED` | 0 | a repository is not one the config names | stop | 4 |
+| `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
+| `E-ITER-REPO-RENAMED` | 0, 10, 11 | a repository's node id no longer matches its name | stop | 4 |
+| `E-ITER-PROJECT-FIELD` | 0 | a Project field or option the config names is missing | stop | 2 |
+| `E-ITER-NO-ITERATION` | 0 | no Iteration can be picked | stop | 2 |
+| `E-ITER-ROLE-UNRESOLVED` | 0 | a branch role has no identity file entry and no ruling | wait for the approver (branch-role ruling) | 5 |
+| `E-ITER-NO-REVIEW-ENGINE` | 0 | superclaude review merge, ledger or fixcheck is not available | stop before any worker starts | 2 |
+| `E-ITER-RUN-LOCKED` | any | another session holds the run lock | stop | 4 |
+| `E-ITER-GH-READ` | any | a GitHub read failed three times | stop | 3 |
+| `E-ITER-RULING-INVALID` | any | a ruling breaks its rule; 4 when the approver quote is missing | stop | 2 |
+| `E-ITER-SNAPSHOT-COUNT` | 1 | the second live count does not match the snapshot | check failed | 1 |
+| `E-ITER-OVERWRITE-REFUSED` | 1-4, 9, R | a run file was changed outside its one writer, or an installed file hash changed | stop | 4 |
+| `E-ITER-WORKER-STALLED` | 2-4, 9, R | a replacement worker also failed, or the guard preflight refused | stop | 4 |
+| `E-ITER-CYCLE` | 3, 7 | the dependency graph has a cycle | not a stop; fix the input and rerun | 1 |
+| `E-ITER-THEME-TOO-LARGE` | 3 | a theme exceeds the size limit | not a stop; fix the input and rerun | 1 |
+| `E-ITER-REVIEW-CAP` | 4, 9, R, 10-12 | the ledger holds 3 rounds with rows still blocking | wait for the approver | 5 |
+| `E-ITER-NO-OWNER` | 6 | a story has no candidate | not a stop; fix the input and rerun | 1 |
+| `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none | not a stop; fix the input and rerun | 1 |
+| `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body | stop | 4 |
+| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits | stop | 3 |
+| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop at 10; a stop inside apply --approved | 1 |
+| `E-ITER-LIVE-STALE` | 10 | the live read or apply-plan.tsv is older than the last build or ruling | stop | 4 |
+| `E-ITER-REVIEW-STALE` | 10 | the review hashes differ from the current plan hash | stop | 4 |
+| `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
+| `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line | stop | 4 |
+| `E-ITER-APPROVAL-STALE` | 10-12 | the approval no longer matches the plan hash | stop | 4 |
+| `E-ITER-NOT-APPROVED` | 11, 12 | no approval is recorded | stop | 4 |
+| `E-ITER-KIND-NOT-APPROVED` | 11, 12 | a write kind is outside the approval | stop | 4 |
+| `E-ITER-WRITE-FAILED` | 11, 12 | a write failed | not a stop; outcome partial | 1 |
+| `E-ITER-WRITE-DRIFT` | 11, 12 | a value changed between write and read-back | not a stop; outcome partial | 1 |
+| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story the watcher would skip | not a stop; outcome partial | 1 |
+
+Every stop prints the result block of `refs/return-contract.md` last, except a wait (exit 5, one `DECISION NEEDED:` line) and the two cases marked "none" or "usage stop".
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
new file mode 100644
index 000000000..0c4410fb3
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
@@ -0,0 +1,26 @@
+# Files of this skill
+
+Every file of the first build, grouped, with what uses it. A test compares this table with the folder in both directions: a file on disk that is not named here, or named here and missing, fails it. Paths are relative to `<skill base>`.
+
+| Files | Used by |
+|---|---|
+| `SKILL.md` | the router, loaded first |
+| `refs/intake.md` `refs/snapshot.md` `refs/cards.md` `refs/themes.md` `refs/dependencies.md` `refs/links.md` `refs/select.md` `refs/assign.md` `refs/map.md` | waves 0 to 7, each read only when its wave starts |
+| `refs/review.md` `refs/approve.md` `refs/return-contract.md` | the review loop of waves 4 and 9, wave 10, wave 13 |
+| `refs/errors.md` `refs/files.md` | the error table (equal to `data/error-codes.json`) and this table |
+| `refs/handoffs.md` `refs/apply.md` `refs/publish.md` `refs/refresh.md` | waves 8, 11, 12 and R: scaffolding, not built in this version |
+| `scripts/iterplan.py` | the one driver, a verb per mechanical step |
+| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the read-only `gh` wrapper, the run folder and its state, TSV files |
+| `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
+| `scripts/lib/intake.py` `scripts/lib/snapshot.py` `scripts/lib/cards.py` `scripts/lib/themes.py` `scripts/lib/links.py` | waves 0 to 4 |
+| `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
+| `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
+| `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
+| `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
+| `data/error-codes.json` | the 37 error codes |
+| `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
+| `templates/prompts/prompt-card.md` `templates/prompts/prompt-merge.md` `templates/prompts/prompt-links.md` `templates/prompts/prompt-qa.md` | class P: worker prompts the driver fills first (`@@NAME@@`) |
+| `templates/prompts/qa-checks/links.txt` `templates/prompts/qa-checks/plan.txt` | the check lists of the two review targets, one check per line |
+| `templates/build/plan-record.md` `templates/build/overview.md` `templates/build/fixmap.md` | class B, built whole: the plan record and overviews (wave 7), the fix map (waves 4 and 9) |
+| `templates/build/approval-brief.md` `templates/build/result.md` `templates/build/status.md` | class B: the brief (wave 10), the result block and the status report (wave 13) |
+| `templates/team.example.json` | the shipped example team file; refused as it stands |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
new file mode 100644
index 000000000..9eac10913
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
@@ -0,0 +1,13 @@
+# Wave 8: Handoffs, owner files and regression check
+
+Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.
+
+What happens instead:
+
+- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing.
+- The wave ends when `record.md` holds the one line `wave 8 not built in this version`. The driver writes it when it takes in the run.
+- Plan files stay in the run folder (`PLAN.md` and `overview/`). The plan hash covers an empty `handoff/` folder, so no approval line changes when this wave is built.
+- Until it is built, the approval brief names each story's launch route; for a manual story it says to claim it by hand.
+- Wave 13 reports `outcome: partial` with the escalation `wave 8 is not built`.
+
+Do not write owner files, feature files or story files by hand, and do not call the generators of a later version.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
new file mode 100644
index 000000000..f9a77e56e
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
@@ -0,0 +1,28 @@
+# Wave 0: Intake
+
+One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"] [--session-model <model>]`. No run folder exists yet; the verb makes it under the config's `run_root`. The default team file is the install default of the config loader. Nothing is written until every read below has passed.
+
+1. Load and check the team file: closed keys, a pointer file followed one level, the shipped example refused as it stands.
+2. Check `gh` is signed in and that its account is the configured writer.
+3. Read each configured repository live: full name, node id, default branch. A name the config does not list is refused, and a renamed repository stops the run.
+4. Read the Project, its fields and the target iteration (`--iteration`, else the next one by start date). Record the choice.
+5. Resolve each repository's branch roles from its identity file. A role never comes from the live default branch.
+6. Read the watcher facts and the approver rule of each watched repository, and each person's live access.
+7. Check that `superclaude --version` runs and that `superclaude review --help` lists `merge`, `ledger` and `fixcheck`. The review loop has no fallback.
+8. Make the run folder: `config.lock.json`, `facts.json`, `record.md` (a stub that lists the unbuilt waves), `state.json` and the run lock.
+
+Print the result line to the person: iteration, repositories, watcher-ready repositories, approver rule, review engine.
+
+## Waits and changes
+
+- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming the repository and the role. The answer is an approver ruling: `ruling add --kind branch-role --key <repository>:<role> --value <branch> --reason <text> --source <the approver's words> --by <person id>`, then `intake --run <run dir>` again.
+- The team file changed during a run: `intake --run <run dir> --amend`. It records one `config-change` ruling per changed key and marks only the waves those keys feed as stale. A change to a repository key the run cannot take in is `E-ITER-CONFIG-INVALID`.
+- `--resume <run-id>` finds the run folder; an unknown id is `E-ITER-RUN-NOT-FOUND`. A second session adds `worker --take-over`.
+
+## Ends when
+
+The four files above exist and the `intake` receipt is `ok` (gate G1: config, access and branch roles).
+
+## Stops
+
+`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`. Each prints the result block of `refs/return-contract.md`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md
new file mode 100644
index 000000000..e7a772361
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md
@@ -0,0 +1,19 @@
+# Wave 4: Cross-issue analysis
+
+Workers judge candidate pairs of issues, one worker per slice of at most the slice size (`data/thresholds.json`). A review of the result follows on the shared review engine. The worker loop is the one of `refs/cards.md`, with wave number 4.
+
+1. `pairs --root <checkout>`: finds the candidate pairs, writes `plan/pairs.tsv`, `plan/links/slices.tsv`, one report stub `plan/links/links-NN.md` and one prompt per slice, and registers the workers. With no pair it records `no-pairs` in `record.md` and the wave needs no worker, review or ledger.
+2. Start the workers, then `worker --wave 4 --end-check --root <checkout>`.
+3. `check links`: judges each report (an ISSUE block per issue, a PAIR block per candidate pair; link types and adjustment forms from `data/vocabulary.json`). It flips each report to `Status: complete` after it has been quiet.
+4. `apply links --dry-run` must change no file; then `apply links` turns the checked reports into plan files. Both are repeat-safe. Nothing reaches GitHub.
+5. The review: `prepare qa --target links --root <checkout>` and the loop of `refs/review.md`, with the worker wave number 4.
+
+The link types are `needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related` and `none`. A gate-lifting sentence in a report ("this lifts the gate") is refused: a gate is only ever lifted by a ruling.
+
+## Ends when
+
+`no-pairs` is recorded; or `check links` and `apply links` passed, `apply links --dry-run` changes nothing and the links ledger holds PASS with no `deferred` row; or the review cap wait was answered and the ledger is "accepted at the cap", which is never PASS (gates G4 links and G5 synthesis review).
+
+## Stops
+
+`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-REVIEW-CAP` (the wait of `refs/review.md`), `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
new file mode 100644
index 000000000..bbfbb0a8b
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
@@ -0,0 +1,29 @@
+# Wave 7: Work map and producer self-check
+
+Two verbs, no worker, both pure functions of the run's files: the same inputs always give the same bytes.
+
+1. `build map --run <run dir>`: refuses unless wave 6 ended. It writes `plan/map.json` (lanes, start lines, tasks and the write intents), `PLAN.md` (the plan record at the run root) and `overview/<person id>.md`, one per owner. Nothing is written when any of them fails. A person who no longer owns a story loses their overview file.
+2. `check map --run <run dir>`: the producer self-check, run before any review. It rebuilds the map in memory and refuses a `plan/map.json` that is older than the run's files ("run `build map` again"), then runs the MAP checks over the map and the two owner-facing texts.
+
+What the map holds:
+
+- Lanes per owner: the connected pieces of one owner's stories over the `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order. An edge between two owners never shares a lane; it becomes a start check "between people".
+- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists only for a person with more stories than `tasks.min_stories` in the config, and only into that person's largest task. A merge takes effect only with the approver's `task-merge` ruling.
+- Write intents: what a later version would write to the board for each story. This version writes none of them.
+- Counts that add up: stories, tasks, features and lanes, repeated in `PLAN.md` and each overview.
+
+Owner-facing text goes through `lib/render.py`: every issue is named as repository, number and title, never as a bare number, and no wide dash is used.
+
+A failed check prints one line per problem, each starting with its check id (`MAP-1` to `MAP-26`) and the first problem in the result line. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.
+
+## Rulings that change it
+
+Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeline`, `release-status`, `launch` and `branch-role`. The session can record `goal`, `route`, `scope`, `note` and `start` with a cited source. `data/vocabulary.json` lists the kinds and who may record each; `ruling add` refuses a value outside its list.
+
+## Ends when
+
+`check map` exits 0 and `plan/map.json` exists (gate G8, producer self-check).
+
+## Stops
+
+`E-ITER-CYCLE` (exit 1, not a stop; also found here), `E-ITER-ROUTE-MISSING` and `E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
new file mode 100644
index 000000000..ecbdad98c
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
@@ -0,0 +1,13 @@
+# Wave 12: Publish brief and messages
+
+Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.
+
+What happens instead:
+
+- The verb `publish-prep` prints a not-built line and exits 2. It writes nothing.
+- The wave ends when `record.md` holds the one line `wave 12 not built in this version`.
+- The fourth wait (the publication hand-off) does not occur, and `published` in the result block stays null.
+- When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names, at the monitor level of `publish_monitor`, and only after the person answers that the session should publish. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
+- Wave 13 reports `outcome: partial` with the escalation `wave 12 is not built`.
+
+Do not open, push or publish anything from this skill in this version.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
new file mode 100644
index 000000000..3bf01eb94
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
@@ -0,0 +1,12 @@
+# Wave R: Refresh
+
+Scaffolding: this wave is not built in this version. It is declared here so that the wave table and the result block stay complete.
+
+What happens instead:
+
+- The command flag `--refresh`, the flag `pull --refresh` and the flag `pairs --new` print a not-built line and exit 2. They change nothing in the run folder.
+- Wave R has no end check of its own and no record line. A run that needs fresh facts is resumed (`--resume <run-id>`): changed inputs make the waves they feed stale, and the waves run again from the first stale one. `live` shows what changed on GitHub since the plan was built.
+- A refresh review (target `refresh`) is not built: `prepare qa --target refresh` prints a not-built line and exits 2.
+- Wave 13 does not report wave R.
+
+Do not rebuild a run by hand-copying files from an older snapshot.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
new file mode 100644
index 000000000..452b1636b
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
@@ -0,0 +1,29 @@
+# Wave 13: Close and return
+
+`status --run <run dir> --final` closes the run and prints the result block last, once. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop (leave `--run` out for a stop before any run). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block, and a usage stop and `E-ITER-NOT-A-PERSON-SESSION` print no block.
+
+## Close
+
+1. Every wave up to 12 has ended, or has the one record line `wave <n> not built in this version`.
+2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)`. That changes no outcome and fails no gate.
+3. `result.md` is written from `templates/build/result.md`, and `record.md` gets `Status: complete` as its first line, last of all. The run lock is released.
+
+## The block
+
+One root key, `iteration_plan_return`, with exactly nine keys, in this order:
+
+| Key | Value |
+|---|---|
+| `run` | the run id, or null |
+| `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
+| `outcome` | `complete`, `partial` or `stopped` |
+| `plan` | the 12 hex plan code, or null |
+| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts |
+| `published` | the publish folder, or null |
+| `escalations` | a list of one sentence each: why it waits on a person and the one next step |
+| `stop` | the E-ITER code of a stop, or null |
+| `next` | one exact next action, or null |
+
+`complete`: nothing waits on a person. `partial`: something does, and each item is in `escalations`; an unbuilt wave adds `wave <n> is not built`, so a run of this version ends `partial`. `stopped`: `stop` holds the code. The block never names an agent or a model, and no bare issue number appears in it.
+
+Print the block once, last, as a fenced yaml block, after every other line of the message.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
new file mode 100644
index 000000000..78f01b2cf
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
@@ -0,0 +1,23 @@
+# Waves 4 and 9: The review loop
+
+A fresh reviewer checks the links (wave 4, target `links`) or the plan (wave 9, target `plan`) against live GitHub. The shared review engine `superclaude review` keeps the ledger; the driver only reads it. The worker wave number is 4 for `links` and 9 for `plan`. The worker loop is the one of `refs/cards.md`. At most three rounds run.
+
+For the `plan` target, first run `live` and `plan-writes` (`refs/approve.md`); a round refuses a plan whose map or rulings changed after them (`E-ITER-LIVE-STALE`, exit 4). Then, per round:
+
+1. `prepare qa --target <target> --root <checkout>`: reads the live files the target needs into `qa/live/<target>/`, joins the candidate into `qa/candidate-<target>-r<n>.md`, writes the stub `qa/<target>-r<n>.md` and the prompt, and registers one reviewer. Its result line gives `ledger=<path>` and `round=<n>`. From round 2 it also writes `qa/<target>-fixmap-<n>.md`. A fourth round is refused with `E-ITER-REVIEW-CAP`.
+2. From round 2: `superclaude review ledger revise --ledger <ledger> --old qa/candidate-<target>-r<n-1>.md --new qa/candidate-<target>-r<n>.md --fixmap qa/<target>-fixmap-<n>.md`.
+3. Start one `iterplan-worker` on the prompt, then `worker --wave <4|9> --end-check --root <checkout>`. A report that fails `check qa` gets one replacement reviewer; a second failure is `E-ITER-WORKER-STALLED`.
+4. `check qa --target <target>`: refuses an anchor that is not in the candidate, a fill marker left, a missing or unclosed `findings-v1` block, a category outside `safety`, `data-loss`, `missing-requirement`, `other`, a non-blocking `safety` or `missing-requirement` finding, and a `prior` line naming no ledger row. Only a passing report is flipped to `Status: complete`.
+5. From the run folder: `superclaude review merge --ledger <ledger> --doc qa/candidate-<target>-r<n>.md --round <n> --report qa=qa/<target>-r<n>.md --out qa/<target>-r<n>-merged.md`, then `superclaude review ledger verdict --ledger <ledger>`. Exit 0 is PASS.
+
+Rows of the ledger carry the category of their strictest member. `safety`, `data-loss` and `missing-requirement` rows must be resolved; only `other` rows (Decision rows) can be accepted. A ledger with any `deferred` row is "accepted at the cap", recorded as such in `record.md`, and is never PASS.
+
+After a verdict that is not PASS, repair the cause: a ruling that names the ledger row (`<target>:<ledger id>`), or a rebuilt earlier wave. A ruling keeps the ledger; an amended team file or a refresh starts a new ledger named by the new input hash. Then run the next round.
+
+## The cap wait
+
+When the ledger holds three rounds, or its verdict is ESCALATE, with rows still blocking, `prepare qa` and `brief` exit 5 with `E-ITER-REVIEW-CAP` and one `DECISION NEEDED:` line naming each blocking row with its category. The approver either accepts the Decision rows (the session then runs `superclaude review ledger defer --ledger <ledger> --lid <id> --reason <text>` for each, only for rows whose strictest category is `other`) or changes an input. Rows of the other three categories are never deferred. While one is open, `brief`, `ruling approve` and every later write step refuse.
+
+## Ends when
+
+Wave 4: the links ledger holds PASS with no `deferred` row, or the wait was answered. Wave 9: the same for the plan ledger (gates G5 and G10).
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
new file mode 100644
index 000000000..91e13d451
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
@@ -0,0 +1,28 @@
+# Wave 5: Selection
+
+One verb, no worker: `select --run <run dir>`. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.
+
+The facts come from the run's own files: the cards, the themes, the link tables, `ongoing.tsv`, the rulings, the config and `facts.json`. Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason.
+
+- Reasons that put an issue in: `owner-added`, `carried-over`, `ready`, `after-dependency`, `answered-in-work`.
+- Reasons that put it out: `closed`, `owner-excluded`, `moved`, `other-iteration`, `release-milestone`, `held-outside-team`, `umbrella`, `close-candidate`, `stale`, `hold`, `too-large`, `not-now`, `question-too-large`, `no-writer`, `behind-left-out`.
+- The word lists are in `data/vocabulary.json` (`select_reasons_in`, `select_reasons_out`); the checker reads them, and this ref does not restate the rules.
+
+What the verb guarantees:
+
+- In plus out equals all: every issue of `keys.tsv` that is open and in scope has exactly one row.
+- No closed issue is in, and a second pass changes nothing.
+- An issue with no person who can own it (write access to its repository and the capabilities its card needs) is out with `no-writer`.
+- An issue whose open prerequisite is out is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.
+
+## Rulings that change it
+
+The approver can record `include`, `exclude`, `move`, `umbrella-real-work`, `gate`, `dependency`, `card` and `answer` rulings with `ruling add`, each with the person's own words. `select` reads them on the next run. A `move` ruling is recorded in this version and writes no Iteration value (that belongs to a later version).
+
+## Ends when
+
+`select` exits 0 and `plan/selection.tsv` exists (gate G6, selection accounting). A failed accounting prints the keys that break it and exits 1.
+
+## Stops
+
+`E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID` (a ruling outside its list, or a missing approver quote), `E-ITER-RUN-LOCKED`.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md
new file mode 100644
index 000000000..952f25366
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md
@@ -0,0 +1,21 @@
+# Wave 1: Snapshot and state of work
+
+Three verbs, in this order, each with `--run <run dir>`:
+
+1. `pull`: reads every configured repository (open issues, plus the pull requests that are open or were merged since the ending iteration began) and the Project's items, then counts again live. Only when the second count agrees does it write `snapshot/<stamp>/`, `keys.tsv`, `known.tsv`, `board.tsv`, `blocked-by.tsv` and, last, `snapshot/current`. A failed or partial pull leaves the earlier snapshot current. A count that disagrees is `E-ITER-SNAPSHOT-COUNT` (exit 1): run `pull` again.
+2. `carryover`: from the current snapshot, finds the issues carried over from the ending iteration and writes `carryover.tsv`. For an issue whose comments hold a closeout not-done note, it copies the "What remains" list and the "Why" into the row and marks "needs status note: no". An issue without the note, or one whose marker names another verdict, gets no copy.
+3. `ongoing`: finds work already picked up, by exact issue number in branch names and pull requests, and writes `ongoing.tsv`.
+
+Every key in these files is `<repository key>-<number>`, resolved only against its own repository. A key never resolves against another repository.
+
+`pull --refresh` belongs to wave R and is not built in this version.
+
+## Ends when
+
+`keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and the latest `pull` receipt is `ok` with the two counts equal. There is no gate.
+
+## Stops
+
+`E-ITER-GH-READ` (a read failed three times, exit 3), `E-ITER-SNAPSHOT-COUNT` (exit 1, not a stop), `E-ITER-RUN-LOCKED`, `E-ITER-OVERWRITE-REFUSED`.
+
+Every call of this wave is a read. A write call through the wrapper is refused, and the tests scan the calls.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
new file mode 100644
index 000000000..bf31d6672
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
@@ -0,0 +1,24 @@
+# Wave 3: Themes and dependencies
+
+One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines. The worker loop is the one of `refs/cards.md`, with wave number 3.
+
+1. `prepare merge --root <checkout>`: writes the stub `plan/buckets.md` (its `## Features` section lists the configured feature ids and the fixed id `other`), the prompt `prompts/merge-*.md` and registers one worker. Start it, then `worker --wave 3 --end-check --root <checkout>`.
+2. `check buckets`: judges the filled file. It flips the first line to `Status: complete` only after the file has been quiet.
+
+What `check buckets` requires:
+
+- Every issue appears in exactly one theme, as a row `- <KEY> | <rank> | <note>`.
+- Every theme carries one `feature` (a configured feature id or `other`) and one `feature_reason`. The worker's reasons are `listed` (the theme name is listed under that feature in the config), `meaning` (it fits the feature's meaning, with an `evidence` line) and `none` (only for `other`). A reason of `approver-choice` comes only from a `feature` ruling.
+- A theme named in the config under one feature is never placed in another. A theme in `other` has the reason `none`.
+- A theme of more than the slice size (`link_slice_size` of `data/thresholds.json`) is split into parts `<name>/1`, `<name>/2`, each with the same feature. A larger one is `E-ITER-THEME-TOO-LARGE` (exit 1, not a stop): split it and run `prepare merge --rebuild`.
+- The `## Dependencies` section parses and has no cycle (`E-ITER-CYCLE`, exit 1, not a stop). The grammar is in `refs/dependencies.md`.
+
+A failed check prints each problem with the line it found. Repair by `prepare merge --rebuild`, never by editing the stub.
+
+## Ends when
+
+`check buckets` exits 0 and `plan/buckets.md` reads `Status: complete` (gate G3, themes and dependencies).
+
+## Stops
+
+`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`).
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
new file mode 100644
index 000000000..71db9e6d9
--- /dev/null
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -0,0 +1,738 @@
+"""Static tests for the sc-iteration-plan-protocol skill and its worker agent (design section 14, rules R4 and R9 to R22).
+
+Every check is a function of a skill folder (or an agent file) that raises AssertionError, so each negative test copies the
+folder to a temporary directory, breaks one thing and asserts that the same checker raises. Nothing here runs the driver or
+touches the network. The tests of the driver, the library and the guard are in tests/skills/iteration_plan/ and tests/hooks/.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+import shutil
+from pathlib import Path
+
+import pytest
+import yaml
+
+from superclaude.cli.install_retired_data import RETIRED_AGENTS
+from tests.skills.test_coordinator_protocol import ORCA_START_RE, WRITE_VERB_RE
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+AGENT = REPO_ROOT / "src" / "superclaude" / "agents" / "iterplan-worker.md"
+GUARD = REPO_ROOT / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
+
+MAX_SKILL_LINES = 127
+MAX_REF_LINES = 60
+MAX_UNBUILT_REF_LINES = 25
+UNBUILT_REFS = {"handoffs", "apply", "publish", "refresh"}
+BUILT_REFS = {
+    "intake", "snapshot", "cards", "themes", "dependencies", "links", "select", "assign", "map",
+    "review", "approve", "return-contract", "errors", "files",
+}  # fmt: skip
+WAVE_NAMES = [str(n) for n in range(14)] + ["R"]
+WORKER_TOOLS = ["Read", "Grep", "Glob", "Edit"]
+GUARD_COMMAND = "~/.claude/hooks/iterplan-worker-guard.sh"
+SKILL_TOOLS = "Read, Write, Edit, Bash, Task, Skill"
+# The one place a `Skill` call may be written: the wave 12 publish step and the wave 13 ClickUp step.
+SKILL_CALL_FILES = {"refs/publish.md", "refs/return-contract.md"}
+
+# The deny-list fixture of REQ 4.4: the current team's names live here, never in the skill.
+DENY_NAMES = ("ryan", "clay", "william", "ironbelly", "ironclaude", "ironflow", "superclaude-org")
+DENY_BRANCHES = ("integration", "master", "main", "develop")
+LITERAL_PATTERNS = {
+    "a repository after --repo": re.compile(r"--repo[ =]+(?![<$\{%\"'\[])[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"),
+    "a branch in backticks": re.compile(r"`(?:%s)`" % "|".join(DENY_BRANCHES)),
+    "an origin branch": re.compile(r"\borigin/[A-Za-z][\w.-]*"),
+}
+FIVE_DIGITS = re.compile(r"(?<![\w.-])\d{5}(?![\w.-])")
+E_TOKEN_RE = re.compile(r"\bE-ITER(?:-[A-Z]+)+\b")
+SOURCE_TREE_RE = re.compile(r"src/superclaude/|(?:^|[\s`\"'(])/(?:home|Users|tmp)/")
+WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
+CHECK_LINE_RE = re.compile(r"^Q-[a-z]+-\d+: (.+)$")
+CHECK_KEY_RE = re.compile(r"#\d+|\b[A-Za-z][A-Za-z0-9]*-\d+\b|\b[\w.-]+/[\w.-]+#\d+")
+PLACEHOLDER_RE = re.compile(r"\{\{RF_PLACEHOLDER:([a-z][a-z0-9_]*)\}\}")
+BRACE_RE = re.compile(r"\{\{([A-Za-z_][A-Za-z0-9_]*)\}\}")
+AT_RE = re.compile(r"@@([A-Z][A-Z0-9_]*)@@")
+SKILL_WORD_RE = re.compile(r"\bSkill\b")
+FIXED_COMMAND_RE = re.compile(r"/sc:(?!iteration-plan\b)[a-z][a-z-]*")
+FIXED_SKILL_WORDS = ("pr-submit", "iteration-clickup")
+
+
+# -- helpers ---------------------------------------------------------------------
+
+
+def _skill_md(skill: Path) -> str:
+    return (skill / "SKILL.md").read_text(encoding="utf-8")
+
+
+def _section(text: str, start: str, end: str | None = "\n## ") -> str:
+    head = text.index(start)
+    tail = text.index(end, head + len(start)) if end else len(text)
+    return text[head:tail]
+
+
+def _files(skill: Path) -> list[Path]:
+    return sorted(p for p in skill.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")
+
+
+def _rel(skill: Path, path: Path) -> str:
+    return path.relative_to(skill).as_posix()
+
+
+def _prose(skill: Path) -> list[Path]:
+    """SKILL.md and every ref: the text an agent reads as instructions."""
+    return [skill / "SKILL.md", *sorted((skill / "refs").glob("*.md"))]
+
+
+def _frontmatter(text: str) -> dict[str, str]:
+    assert text.startswith("---\n"), "no frontmatter"
+    head = text[4:].split("\n---\n", 1)[0]
+    return {k.strip(): v.strip() for k, _, v in (ln.partition(":") for ln in head.splitlines())}
+
+
+def _table_rows(text: str) -> list[list[str]]:
+    rows = []
+    for line in text.splitlines():
+        if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line):
+            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
+    return rows
+
+
+def _waves(skill: Path) -> list[dict[str, str]]:
+    rows = []
+    for cells in _table_rows(_section(_skill_md(skill), "## Waves")):
+        if cells[0] in WAVE_NAMES:
+            assert len(cells) == 5, f"wave row without five cells: {cells}"
+            rows.append(dict(zip(("wave", "name", "ref", "ends", "gate"), cells)))
+    return rows
+
+
+# -- the checkers: layout and size ------------------------------------------------
+
+
+def check_layout(skill: Path) -> None:
+    refs = {p.stem for p in (skill / "refs").glob("*.md")}
+    assert refs == BUILT_REFS | UNBUILT_REFS, f"refs differ: {sorted(refs ^ (BUILT_REFS | UNBUILT_REFS))}"
+    for name in ("scripts/iterplan.py", "scripts/lib/__init__.py"):
+        assert (skill / name).is_file(), f"{name} is missing"
+    for folder in ("templates/prompts/qa-checks", "templates/build", "data"):
+        assert (skill / folder).is_dir(), f"{folder}/ is missing"
+    lines = len(_skill_md(skill).splitlines())
+    assert lines <= MAX_SKILL_LINES, f"SKILL.md has {lines} lines"
+    for path in sorted((skill / "refs").glob("*.md")):
+        text = path.read_text(encoding="utf-8")
+        cap = MAX_UNBUILT_REF_LINES if path.stem in UNBUILT_REFS else MAX_REF_LINES
+        assert len(text.splitlines()) <= cap, f"{path.name}: more than {cap} lines"
+        assert text.startswith("# "), f"{path.name}: no heading"
+        if path.stem in UNBUILT_REFS:
+            assert "Scaffolding" in text and "not built in this version" in text, f"{path.name}: not declared as scaffolding"
+
+
+def check_skill_md(skill: Path) -> None:
+    text = _skill_md(skill)
+    front = _frontmatter(text)
+    assert front["name"] == "sc:iteration-plan-protocol"
+    assert front["allowed-tools"] == SKILL_TOOLS
+    assert front["description"]
+    for heading in ("## Rules", "## Waves", "## The four waits", "## Error codes", "## Result block", "## Will Do", "## Will Not Do"):
+        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
+    assert not re.search(r"^#+\s*Activation", text, re.M | re.I), "Activation is in the command"
+    assert "refs/files.md" in text, "no pointer to the file table"
+    assert "~/.claude/commands/sc/iteration-plan.md" in text and ".claude/commands/sc/iteration-plan.md" in text
+
+
+def check_wave_table(skill: Path) -> None:
+    rows = _waves(skill)
+    assert [r["wave"] for r in rows] == WAVE_NAMES, "waves 0 to 13 and R in order"
+    vocab = json.loads((skill / "data" / "vocabulary.json").read_text(encoding="utf-8"))
+    assert [int(w) for w in WAVE_NAMES[:-1]] == vocab["waves"]
+    for row in rows:
+        refs = re.findall(r"refs/[a-z-]+\.md", row["ref"])
+        assert refs, f"wave {row['wave']}: no ref"
+        for ref in refs:
+            assert (skill / ref).is_file(), f"wave {row['wave']}: {ref} is missing"
+        assert len(row["ends"]) >= 10, f"wave {row['wave']}: no ending check"
+        assert row["gate"], f"wave {row['wave']}: no gate cell"
+        unbuilt = row["wave"] == "R" or int(row["wave"]) in vocab["unbuilt_waves"]
+        assert ("not built in this version" in row["ends"]) == unbuilt, f"wave {row['wave']}: built and unbuilt rows disagree with data/vocabulary.json"
+
+
+def check_waits(skill: Path) -> None:
+    text = _skill_md(skill)
+    waits = [ln for ln in _section(text, "## The four waits").splitlines() if ln.startswith("- ")]
+    assert len(waits) == 4, f"{len(waits)} waits, not four"
+    for line in waits:
+        assert "DECISION NEEDED:" in line, f"a wait without the marker: {line}"
+    for name in ("Branch role", "Review cap", "Approval", "Publication hand-off"):
+        assert any(w.startswith(f"- {name}") for w in waits), name
+
+
+def check_result_block(skill: Path) -> None:
+    keys = re.findall(r"^\s+(\w+): ", (skill / "templates" / "build" / "result.md").read_text(encoding="utf-8"), re.M)
+    assert keys[0] == "run" and len(keys) == 9, "result.md must hold nine keys"
+    skill_block = _section(_skill_md(skill), "## Result block")
+    contract = (skill / "refs" / "return-contract.md").read_text(encoding="utf-8")
+    for key in keys:
+        assert f"`{key}`" in skill_block, f"SKILL.md does not name the key {key}"
+        assert f"| `{key}` |" in contract, f"return-contract.md does not describe the key {key}"
+    assert "iteration_plan_return" in skill_block and "iteration_plan_return" in contract
+
+
+# -- the checkers: tables equal the folder and the data ---------------------------
+
+
+def check_file_table(skill: Path) -> None:
+    table = (skill / "refs" / "files.md").read_text(encoding="utf-8")
+    named: set[str] = set()
+    for cells in _table_rows(table):
+        named |= set(re.findall(r"`([^`]+)`", cells[0]))
+    on_disk = {_rel(skill, p) for p in _files(skill)}
+    assert sorted(n for n in named if n not in on_disk) == [], "a file of the table is missing on disk"
+    assert sorted(on_disk - named) == [], "a file on disk is not in the table"
+    for path in _prose(skill):
+        for ref in re.findall(r"refs/[A-Za-z0-9_.-]+\.md", path.read_text(encoding="utf-8")):
+            assert ref in on_disk, f"{path.name}: names {ref}, which does not exist"
+
+
+def check_error_codes(skill: Path) -> None:
+    data = json.loads((skill / "data" / "error-codes.json").read_text(encoding="utf-8"))["codes"]
+    codes = [c["code"] for c in data]
+    assert len(codes) == len(set(codes)) == 37, f"{len(codes)} codes, not 37"
+    in_router = set(E_TOKEN_RE.findall(_section(_skill_md(skill), "## Error codes")))
+    assert in_router == set(codes), f"SKILL.md and error-codes.json differ: {sorted(in_router ^ set(codes))}"
+    errors_md = (skill / "refs" / "errors.md").read_text(encoding="utf-8")
+    rows = {c[0].strip("`"): c for c in _table_rows(errors_md) if c[0].startswith("`E-")}
+    assert set(rows) == set(codes), f"refs/errors.md and error-codes.json differ: {sorted(set(rows) ^ set(codes))}"
+    for item in data:
+        want = [item["code"], item["wave"], item["when"], item["effect"], "none" if item["exit"] is None else str(item["exit"])]
+        assert [rows[item["code"]][0].strip("`"), *rows[item["code"]][1:]] == want, f"{item['code']}: a cell differs"
+    seen: set[str] = set()
+    for path in [*_prose(skill), *sorted((skill / "templates").rglob("*"))]:
+        if path.is_file():
+            seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
+    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"
+
+
+# -- the checkers: text rules -----------------------------------------------------
+
+
+def check_text_rules(skill: Path) -> None:
+    for path in _files(skill):
+        body = path.read_text(encoding="utf-8")
+        rel = _rel(skill, path)
+        assert not SOURCE_TREE_RE.search(body), f"{rel}: a source-tree, home or temporary path"
+        assert not WIDE_DASH_RE.search(body), f"{rel}: a wide dash"
+        assert not ORCA_START_RE.search(body), f"{rel}: an orca command"
+    for path in _prose(skill):
+        assert not WRITE_VERB_RE.search(path.read_text(encoding="utf-8")), f"{path.name}: a git or gh write verb"
+
+
+def check_no_literals(skill: Path, names: tuple[str, ...] = DENY_NAMES) -> None:
+    name_re = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in names), re.I)
+    for path in _files(skill):
+        rel, body = _rel(skill, path), path.read_text(encoding="utf-8")
+        hit = name_re.search(body)
+        assert not hit, f"{rel}: the name {hit.group(0)!r} of the deny list"
+        for label, pattern in LITERAL_PATTERNS.items():
+            hit = pattern.search(body)
+            assert not hit, f"{rel}: {label}: {hit.group(0)!r}"
+        # Code holds numeric limits (a run of five digits is one); every other file may not hold one.
+        if path.suffix != ".py":
+            hit = FIVE_DIGITS.search(body)
+            assert not hit, f"{rel}: a run of five digits: {hit.group(0)!r}"
+
+
+def check_skill_calls(skill: Path) -> None:
+    """The `Skill` tool is used in exactly two places, the wave 12 publish step and the wave 13 ClickUp step."""
+    found: dict[str, int] = {}
+    body = _skill_md(skill).split("\n---\n", 1)[1]
+    if SKILL_WORD_RE.search(body):
+        found["SKILL.md"] = len(SKILL_WORD_RE.findall(body))
+    for path in sorted((skill / "refs").glob("*.md")):
+        count = len(SKILL_WORD_RE.findall(path.read_text(encoding="utf-8")))
+        if count:
+            found[_rel(skill, path)] = count
+    assert found == {name: 1 for name in SKILL_CALL_FILES}, f"the Skill tool appears in {found}"
+    for name in SKILL_CALL_FILES:
+        text = (skill / name).read_text(encoding="utf-8")
+        assert "not built" in text and "this version" in text, f"{name}: the Skill step does not say it is not built"
+
+
+def check_no_fixed_names(skill: Path) -> None:
+    """No ref or the router fixes a skill or command other than /sc:iteration-plan: the publish and ClickUp skills come from the config."""
+    for path in _prose(skill):
+        body = path.read_text(encoding="utf-8")
+        hit = FIXED_COMMAND_RE.search(body)
+        assert not hit, f"{path.name}: a fixed command {hit.group(0)!r}"
+        for word in FIXED_SKILL_WORDS:
+            assert word not in body, f"{path.name}: the fixed skill name {word!r}"
+    config = (skill / "scripts" / "lib" / "config.py").read_text(encoding="utf-8")
+    assert "DEFAULT_PUBLISH_SKILL" in config and "DEFAULT_CLICKUP_SKILL" in config, "the defaults live in lib/config.py"
+
+
+# -- the checkers: templates ------------------------------------------------------
+
+
+def _script_text(skill: Path) -> str:
+    return "\n".join(p.read_text(encoding="utf-8") for p in sorted((skill / "scripts").rglob("*.py")))
+
+
+def _filled_by_scripts(name: str, scripts: str) -> bool:
+    if f'"{name}"' in scripts:
+        return True
+    numbered = re.fullmatch(r"([A-Z][A-Z0-9]*)_\d+", name)
+    return bool(numbered and f'f"{numbered.group(1)}_{{' in scripts)
+
+
+def check_templates_stub_first(skill: Path) -> None:
+    """Class A (templates/*.md): copied as a stub and filled in place."""
+    for path in sorted((skill / "templates").glob("*.md")):
+        lines = path.read_text(encoding="utf-8").splitlines()
+        body = "\n".join(lines)
+        assert lines[0] == "Status: incomplete", f"{path.name}: first line"
+        assert PLACEHOLDER_RE.search(body), f"{path.name}: no fill marker"
+        assert not AT_RE.search(body) and not BRACE_RE.search(body), f"{path.name}: a marker of another class"
+        assert not WIDE_DASH_RE.search(body), f"{path.name}: a dash"
+        assert not SOURCE_TREE_RE.search(body), f"{path.name}: abs path"
+
+
+def check_templates_prompts(skill: Path) -> None:
+    """Class P (templates/prompts/*.md): every @@NAME@@ is filled by a script, and no stray @@ is left."""
+    scripts = _script_text(skill)
+    for path in sorted((skill / "templates" / "prompts").glob("*.md")):
+        body = path.read_text(encoding="utf-8")
+        assert "@@" not in AT_RE.sub("", body), f"{path.name}: a stray @@"
+        assert not PLACEHOLDER_RE.search(body) and not BRACE_RE.search(body), f"{path.name}: a marker of another class"
+        for name in set(AT_RE.findall(body)):
+            assert _filled_by_scripts(name, scripts), f"{path.name}: nothing fills @@{name}@@"
+
+
+def check_templates_build(skill: Path) -> None:
+    """Class B (templates/build/*.md): no Status line, and every {{NAME}} is a name a script fills."""
+    scripts = _script_text(skill)
+    for path in sorted((skill / "templates" / "build").glob("*.md")):
+        body = path.read_text(encoding="utf-8")
+        assert not re.search(r"^Status: ", body, re.M), f"{path.name}: a Status line"
+        assert not PLACEHOLDER_RE.search(body) and "@@" not in body, f"{path.name}: a marker of another class"
+        for name in set(BRACE_RE.findall(body)):
+            assert re.fullmatch(r"[A-Z][A-Z0-9_]*", name), f"{path.name}: {{{{{name}}}}} is not an upper case name"
+            assert _filled_by_scripts(name, scripts), f"{path.name}: nothing fills {{{{{name}}}}}"
+
+
+def check_qa_checks(skill: Path) -> None:
+    """A check line is a rule for a reviewer: it holds no issue key, no count and no name."""
+    folder = skill / "templates" / "prompts" / "qa-checks"
+    files = sorted(folder.glob("*.txt"))
+    assert {p.stem for p in files} == {"links", "plan"}, "the two built targets only"
+    name_re = re.compile(r"\b(?:%s)\b" % "|".join(DENY_NAMES), re.I)
+    for path in files:
+        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
+            if not line.strip():
+                continue
+            match = CHECK_LINE_RE.match(line)
+            assert match, f"{path.name}:{number}: not a check line"
+            assert line.startswith(f"Q-{path.stem}-"), f"{path.name}:{number}: another target's id"
+            text = match.group(1)
+            assert not CHECK_KEY_RE.search(text), f"{path.name}:{number}: an issue key"
+            assert not re.search(r"\d", text), f"{path.name}:{number}: a count"
+            assert not name_re.search(text), f"{path.name}:{number}: a name"
+
+
+# -- the checkers: the worker agent -----------------------------------------------
+
+
+def check_agent(agent: Path, guard: Path = GUARD) -> None:
+    text = agent.read_text(encoding="utf-8")
+    assert text.startswith("---\n")
+    head = text[4:].split("\n---\n", 1)[0]
+    front = yaml.safe_load(head)
+    assert front["name"] == "iterplan-worker" and front["description"]
+    tools = [t.strip() for t in str(front["tools"]).split(",")]
+    assert tools == WORKER_TOOLS, f"tools are {tools}"
+    assert "permissionMode" not in text, "a permissionMode line"
+    assert "model" in front, "no model line"
+    declared = front.get("hooks") or {}
+    assert list(declared) == ["PreToolUse"], "the guard hook is the only hook"
+    (entry,) = declared["PreToolUse"]
+    assert entry["matcher"].split("|") == tools, "the matcher must equal the tools"
+    (hook,) = entry["hooks"]
+    assert hook["type"] == "command" and hook["command"] == GUARD_COMMAND, "the guard command"
+    assert hook.get("onFailure") == "block", "the guard must fail closed"
+    assert guard.is_file() and os.access(guard, os.X_OK), "the guard script exists and is executable"
+    assert "iterplan-worker" not in RETIRED_AGENTS, "the agent is in the installer's retired list"
+
+
+# -- positive tests ---------------------------------------------------------------
+
+
+def test_layout_and_size_caps() -> None:
+    check_layout(SKILL_DIR)
+
+
+def test_skill_md_frontmatter_headings_and_pointers() -> None:
+    check_skill_md(SKILL_DIR)
+
+
+def test_wave_table_has_fifteen_rows_that_agree_with_the_data() -> None:
+    check_wave_table(SKILL_DIR)
+
+
+def test_four_waits_each_end_with_the_marker() -> None:
+    check_waits(SKILL_DIR)
+
+
+def test_result_block_has_its_nine_keys_in_three_places() -> None:
+    check_result_block(SKILL_DIR)
+
+
+def test_every_listed_file_exists_and_every_file_is_listed() -> None:
+    check_file_table(SKILL_DIR)
+
+
+def test_every_error_code_is_in_the_three_places_and_the_reverse() -> None:
+    check_error_codes(SKILL_DIR)
+
+
+def test_no_source_tree_path_no_wide_dash_no_orca_command_no_write_verb() -> None:
+    check_text_rules(SKILL_DIR)
+
+
+def test_no_literal_of_the_deny_list_in_the_skill_folder() -> None:
+    check_no_literals(SKILL_DIR)
+
+
+def test_skill_tool_is_used_in_two_steps_only() -> None:
+    check_skill_calls(SKILL_DIR)
+
+
+def test_no_ref_fixes_a_skill_or_command_name() -> None:
+    check_no_fixed_names(SKILL_DIR)
+
+
+def test_class_a_templates_are_stub_first() -> None:
+    check_templates_stub_first(SKILL_DIR)
+
+
+def test_class_p_prompts_have_no_stray_marker_and_every_name_is_filled() -> None:
+    check_templates_prompts(SKILL_DIR)
+
+
+def test_class_b_templates_have_no_status_line_and_every_name_is_filled() -> None:
+    check_templates_build(SKILL_DIR)
+
+
+def test_check_lists_hold_no_key_count_or_name() -> None:
+    check_qa_checks(SKILL_DIR)
+
+
+def test_the_worker_agent_is_confined_by_its_guard() -> None:
+    check_agent(AGENT)
+
+
+# -- paired negatives: break one thing in a copy, the same checker must raise -------
+
+
+@pytest.fixture
+def copy(tmp_path: Path) -> Path:
+    target = tmp_path / "skill"
+    shutil.copytree(SKILL_DIR, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
+    return target
+
+
+@pytest.fixture
+def agent_copy(tmp_path: Path) -> Path:
+    target = tmp_path / "iterplan-worker.md"
+    shutil.copy2(AGENT, target)
+    return target
+
+
+def _edit(path: Path, old: str, new: str) -> None:
+    text = path.read_text(encoding="utf-8")
+    assert old in text, f"{old!r} is not in {path.name}"
+    path.write_text(text.replace(old, new, 1), encoding="utf-8")
+
+
+def _append(path: Path, line: str) -> None:
+    path.write_text(path.read_text(encoding="utf-8").rstrip("\n") + "\n" + line + "\n", encoding="utf-8")
+
+
+def test_a_deleted_ref_fails_layout_file_table_and_wave_table(copy: Path) -> None:
+    (copy / "refs" / "select.md").unlink()
+    for check in (check_layout, check_file_table, check_wave_table):
+        with pytest.raises(AssertionError):
+            check(copy)
+
+
+def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
+    (copy / "data" / "extra.json").write_text("{}", encoding="utf-8")
+    with pytest.raises(AssertionError, match="not in the table"):
+        check_file_table(copy)
+
+
+def test_a_listed_file_that_is_gone_fails_the_file_table(copy: Path) -> None:
+    (copy / "scripts" / "lib" / "keys.py").unlink()
+    with pytest.raises(AssertionError, match="missing on disk"):
+        check_file_table(copy)
+
+
+def test_a_ref_over_the_cap_fails(copy: Path) -> None:
+    _append(copy / "refs" / "cards.md", "\n".join("x" for _ in range(MAX_REF_LINES)))
+    with pytest.raises(AssertionError, match="more than 60"):
+        check_layout(copy)
+
+
+def test_an_unbuilt_ref_over_its_cap_fails(copy: Path) -> None:
+    _append(copy / "refs" / "refresh.md", "\n".join("x" for _ in range(MAX_UNBUILT_REF_LINES)))
+    with pytest.raises(AssertionError, match="more than 25"):
+        check_layout(copy)
+
+
+def test_a_router_over_127_lines_fails(copy: Path) -> None:
+    _append(copy / "SKILL.md", "\n".join("x" for _ in range(MAX_SKILL_LINES)))
+    with pytest.raises(AssertionError, match="SKILL.md has"):
+        check_layout(copy)
+
+
+def test_an_unbuilt_ref_that_is_not_declared_as_scaffolding_fails(copy: Path) -> None:
+    _edit(copy / "refs" / "apply.md", "Scaffolding", "Notes")
+    with pytest.raises(AssertionError, match="scaffolding"):
+        check_layout(copy)
+
+
+def test_a_changed_tool_list_fails_the_router_check(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "Task, Skill", "Task")
+    with pytest.raises(AssertionError):
+        check_skill_md(copy)
+
+
+def test_an_activation_heading_in_the_router_fails(copy: Path) -> None:
+    _append(copy / "SKILL.md", "\n## Activation")
+    with pytest.raises(AssertionError, match="Activation"):
+        check_skill_md(copy)
+
+
+def test_a_wave_row_with_a_blank_ending_fails(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "| `refs/select.md` | in plus out equals all issues, no closed issue is in |", "| `refs/select.md` | x |")
+    with pytest.raises(AssertionError, match="no ending check"):
+        check_wave_table(copy)
+
+
+def test_a_built_wave_marked_not_built_fails_the_data_agreement(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "| `refs/select.md` | in plus out", "| `refs/select.md` | not built in this version, in plus out")
+    with pytest.raises(AssertionError, match="vocabulary"):
+        check_wave_table(copy)
+
+
+def test_a_wait_without_the_marker_fails(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "- Approval (wave 10): the brief is shown. DECISION NEEDED:", "- Approval (wave 10): the brief is shown.")
+    with pytest.raises(AssertionError, match="marker"):
+        check_waits(copy)
+
+
+def test_a_result_block_key_missing_from_the_ref_fails(copy: Path) -> None:
+    _edit(copy / "refs" / "return-contract.md", "| `published` |", "| `printed` |")
+    with pytest.raises(AssertionError, match="published"):
+        check_result_block(copy)
+
+
+def test_an_unlisted_error_code_in_a_ref_fails_the_code_check(copy: Path) -> None:
+    _append(copy / "refs" / "select.md", "A stop `E-ITER-MADE-UP` is not in the table.")
+    with pytest.raises(AssertionError, match="outside the table"):
+        check_error_codes(copy)
+
+
+def test_a_code_dropped_from_the_router_fails_the_code_check(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "E-ITER-WATCH-NOT-READY", "")
+    with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
+        check_error_codes(copy)
+
+
+def test_a_changed_cell_in_the_error_table_fails_the_code_check(copy: Path) -> None:
+    _edit(copy / "refs" / "errors.md", "the gh login is not the configured writer", "the login is somebody")
+    with pytest.raises(AssertionError, match="a cell differs"):
+        check_error_codes(copy)
+
+
+def test_a_code_dropped_from_the_data_fails_the_code_check(copy: Path) -> None:
+    path = copy / "data" / "error-codes.json"
+    data = json.loads(path.read_text(encoding="utf-8"))
+    data["codes"] = data["codes"][:-1]
+    path.write_text(json.dumps(data), encoding="utf-8")
+    with pytest.raises(AssertionError):
+        check_error_codes(copy)
+
+
+@pytest.mark.parametrize(
+    "line",
+    ["Read src/superclaude/skills/x.md first.", "Open /home/someone/file.", "Write to /tmp/out.", "Run orca terminal list now.", "Then git push the branch."],
+)
+def test_a_forbidden_text_in_a_ref_fails_the_text_rules(copy: Path, line: str) -> None:
+    _append(copy / "refs" / "select.md", line)
+    with pytest.raises(AssertionError):
+        check_text_rules(copy)
+
+
+def test_a_wide_dash_in_a_ref_fails_the_text_rules(copy: Path) -> None:
+    _append(copy / "refs" / "select.md", "A pause " + chr(0x2014) + " here.")
+    with pytest.raises(AssertionError, match="wide dash"):
+        check_text_rules(copy)
+
+
+def test_an_orca_command_in_a_script_fails_the_text_rules(copy: Path) -> None:
+    _append(copy / "scripts" / "lib" / "keys.py", "# orca worktree list")
+    with pytest.raises(AssertionError, match="orca command"):
+        check_text_rules(copy)
+
+
+@pytest.mark.parametrize(
+    "line",
+    ["Ask Ryan.", "Use `integration` as the base.", "Fetch origin/main first.", "Run gh issue list --repo some-org/some-repo now.", "Project 12345 is the board."],
+)
+def test_a_literal_in_a_ref_fails_the_no_literal_check(copy: Path, line: str) -> None:
+    _append(copy / "refs" / "select.md", line)
+    with pytest.raises(AssertionError):
+        check_no_literals(copy)
+
+
+def test_a_variable_repo_argument_passes_the_no_literal_check(copy: Path) -> None:
+    _append(copy / "refs" / "select.md", "Run gh issue list --repo <repository> and --repo $REPO.")
+    check_no_literals(copy)
+
+
+def test_a_third_skill_call_fails(copy: Path) -> None:
+    _append(copy / "refs" / "select.md", "Then call the Skill tool on the next step.")
+    with pytest.raises(AssertionError, match="Skill tool appears"):
+        check_skill_calls(copy)
+
+
+def test_a_skill_call_in_the_router_fails(copy: Path) -> None:
+    _append(copy / "SKILL.md", "- Call Skill first.")
+    with pytest.raises(AssertionError, match="Skill tool appears"):
+        check_skill_calls(copy)
+
+
+def test_a_skill_call_that_is_gone_fails(copy: Path) -> None:
+    _edit(copy / "refs" / "publish.md", "`Skill`", "`tool`")
+    with pytest.raises(AssertionError, match="Skill tool appears"):
+        check_skill_calls(copy)
+
+
+@pytest.mark.parametrize("line", ["Then run /sc:pr-submit --monitor 3.", "Call the iteration-clickup skill.", "Run /sc:closeout when done."])
+def test_a_fixed_command_or_skill_name_in_a_ref_fails(copy: Path, line: str) -> None:
+    _append(copy / "refs" / "publish.md", line)
+    with pytest.raises(AssertionError, match="fixed"):
+        check_no_fixed_names(copy)
+
+
+def test_the_own_command_is_not_a_fixed_name(copy: Path) -> None:
+    _append(copy / "refs" / "publish.md", "Run /sc:iteration-plan again.")
+    check_no_fixed_names(copy)
+
+
+def test_a_class_a_template_that_is_not_stub_first_fails(copy: Path) -> None:
+    _edit(copy / "templates" / "record.md", "Status: incomplete", "Status: complete")
+    with pytest.raises(AssertionError, match="first line"):
+        check_templates_stub_first(copy)
+
+
+def test_a_class_a_template_with_no_fill_marker_fails(copy: Path) -> None:
+    path = copy / "templates" / "record.md"
+    path.write_text(PLACEHOLDER_RE.sub("text", path.read_text(encoding="utf-8")), encoding="utf-8")
+    with pytest.raises(AssertionError, match="no fill marker"):
+        check_templates_stub_first(copy)
+
+
+def test_a_class_p_prompt_with_a_stray_marker_fails(copy: Path) -> None:
+    _append(copy / "templates" / "prompts" / "prompt-card.md", "A stray @@ is left.")
+    with pytest.raises(AssertionError, match="stray"):
+        check_templates_prompts(copy)
+
+
+def test_a_class_p_prompt_with_a_name_no_script_fills_fails(copy: Path) -> None:
+    _append(copy / "templates" / "prompts" / "prompt-card.md", "Fill @@GHOST_NAME@@ here.")
+    with pytest.raises(AssertionError, match="nothing fills"):
+        check_templates_prompts(copy)
+
+
+def test_a_class_b_template_with_a_status_line_fails(copy: Path) -> None:
+    path = copy / "templates" / "build" / "status.md"
+    path.write_text("Status: incomplete\n" + path.read_text(encoding="utf-8"), encoding="utf-8")
+    with pytest.raises(AssertionError, match="Status line"):
+        check_templates_build(copy)
+
+
+def test_a_class_b_template_with_an_unfilled_name_fails(copy: Path) -> None:
+    _append(copy / "templates" / "build" / "result.md", "{{GHOST_NAME}}")
+    with pytest.raises(AssertionError, match="nothing fills"):
+        check_templates_build(copy)
+
+
+@pytest.mark.parametrize(
+    ("line", "why"),
+    [
+        ("Q-plan-11: Check that PROJ-42 is open.", "an issue key"),
+        ("Q-plan-11: Check the issue #42 is open.", "an issue key"),
+        ("Q-plan-11: Check that exactly 3 stories are planned.", "a count"),
+        ("Q-plan-11: Ask Ryan whether the story is real.", "a name"),
+        ("Check that the story is open.", "not a check line"),
+    ],
+)
+def test_a_check_line_holding_a_key_a_count_or_a_name_fails(copy: Path, line: str, why: str) -> None:
+    _append(copy / "templates" / "prompts" / "qa-checks" / "plan.txt", line)
+    with pytest.raises(AssertionError, match=why):
+        check_qa_checks(copy)
+
+
+def test_an_agent_copy_with_bash_added_fails(agent_copy: Path) -> None:
+    _edit(agent_copy, "tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob, Edit, Bash")
+    with pytest.raises(AssertionError, match="tools are"):
+        check_agent(agent_copy)
+
+
+def test_an_agent_copy_with_a_permission_mode_fails(agent_copy: Path) -> None:
+    _edit(agent_copy, "maxTurns: 40", "maxTurns: 40\npermissionMode: bypassPermissions")
+    with pytest.raises(AssertionError, match="permissionMode"):
+        check_agent(agent_copy)
+
+
+def test_an_agent_copy_without_the_hook_fails(agent_copy: Path) -> None:
+    text = agent_copy.read_text(encoding="utf-8")
+    head, rest = text[4:].split("\n---\n", 1)
+    kept = head.split("hooks:")[0].rstrip("\n")
+    agent_copy.write_text(f"---\n{kept}\n---\n{rest}", encoding="utf-8")
+    with pytest.raises(AssertionError, match="guard hook"):
+        check_agent(agent_copy)
+
+
+def test_an_agent_copy_without_on_failure_block_fails(agent_copy: Path) -> None:
+    _edit(agent_copy, "          onFailure: block\n", "")
+    with pytest.raises(AssertionError, match="fail closed"):
+        check_agent(agent_copy)
+
+
+def test_an_agent_copy_with_another_matcher_fails(agent_copy: Path) -> None:
+    _edit(agent_copy, 'matcher: "Read|Grep|Glob|Edit"', 'matcher: "Read|Edit"')
+    with pytest.raises(AssertionError, match="matcher"):
+        check_agent(agent_copy)
+
+
+def test_an_agent_copy_with_another_guard_command_fails(agent_copy: Path) -> None:
+    _edit(agent_copy, "iterplan-worker-guard.sh", "other-guard.sh")
+    with pytest.raises(AssertionError, match="guard command"):
+        check_agent(agent_copy)
+
+
+def test_a_missing_guard_script_fails(tmp_path: Path) -> None:
+    with pytest.raises(AssertionError, match="guard script"):
+        check_agent(AGENT, tmp_path / "absent.sh")
+
+
+def test_a_guard_script_that_is_not_executable_fails(tmp_path: Path) -> None:
+    guard = tmp_path / "guard.sh"
+    shutil.copy2(GUARD, guard)
+    guard.chmod(0o644)
+    with pytest.raises(AssertionError, match="guard script"):
+        check_agent(AGENT, guard)


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index ce393000c..71db9e6d9 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -432,10 +432,6 @@ def test_the_worker_agent_is_confined_by_its_guard() -> None:
     check_agent(AGENT)
 
 
-def test_no_publish_call_case_belongs_to_this_increment() -> None:
-    assert "--base" not in (SKILL_DIR / "refs" / "publish.md").read_text(encoding="utf-8")
-
-
 # -- paired negatives: break one thing in a copy, the same checker must raise -------
Earlier blocking findings of this start (empty on the first review): F1.1 (blocking, family base-case): a test in tests/skills/test_iteration_plan_protocol.py asserted that --base is absent from refs/publish.md. The fix deleted that test. Probe: artifacts/retries/T28/probe-1-1.md
Saved-probe re-check hit locations (may be empty): Recheck: grep -n -- "--base" over tests/skills/test_iteration_plan_protocol.py, the refs and SKILL.md finds nothing; the remaining tests of the file are untouched.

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
