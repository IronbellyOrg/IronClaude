209fa6fb7b6f32424ff9f645f8216d2432d0abfd
Review one task for spec compliance.

Task brief: ## Task 6: Restore the paragraph of what this skill reads of a planning run in `refs/return-contract.md` (R-4)

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`: add a section `## What this skill reads of a planning run` after `## The contract file`, written only from a census of `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py`. Read `READ_CONTRACT` (about lines 54 to 107, schema `iteration-plan-read/1`) and the readers it feeds (`_waves_ended`, `_approved`, `_facts_iteration`, `plan_hash`, `plan_projection`, `previous_projection`). Layout: one block per file of the planning run folder (`state.json`, `record.md`, `facts.json`, `approvals.tsv`, `config.lock.json`, `keys.tsv`, `plan/map.json`, `handoff/features/*.md` and the files read only for the plan hash), each key written as a backticked token under "read" or under "not read" in that file's block.

- Under "read" list every key flagged `True` in `READ_CONTRACT`, and say for each whether a reader uses it by name or it only enters the plan hash (as `plan/map.json` `iteration` does: the title comes from `facts.json`).
- Under "not read" list every key flagged `False`. Name `handoff/features/*.md` as hashed (its text between BUILT-START and BUILT-END enters the plan hash) with only its S3 text unread.
- Name the schema word `iteration-plan-read/1` and the two refusal codes `E-CLK-PLAN-NOT-READY` and `E-CLK-PLAN-SHAPE`. State nothing from memory: every file and key named comes from the code as read in this task.

Acceptance criteria:
T6.AC1: `refs/return-contract.md` has the new section; every file name of `READ_CONTRACT["files"]` has a block; every key flagged `True` is a backticked token under "read" in its file's block; every key flagged `False` is under "not read" in its file's block; the section holds no claim the code does not back.
T6.AC2: The page `docs/designs/sc-iteration-clickup.md` line 957 and the Files table row of `refs/return-contract.md` in `SKILL.md` stay true (the ref's S9 and `--plan-run` load rule is unchanged).
T6.AC3: `refs/return-contract.md` still passes the scans of `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). The first plan of this increment failed its review; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` and this plan fixes its findings. Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 tests only document it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- Open question on S9 (brief line 14 says to stop and write the question in the result file when the driver is wrong against the design). The design is split: page rows 493, 817, 819 and 821 of `docs/designs/sc-iteration-clickup.md` agree with the driver (only the page cap is a note at S9), and rows 864 to 866 say "stop (in S9 a note only)" for `E-CLK-RATE-LIMITED`, `E-CLK-READ` and the page cap. Brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt. Task 11 writes the question into the result file with both row sets.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 11). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 10 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.
Start sha: 209fa6fb7b6f32424ff9f645f8216d2432d0abfd
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
index 955fb0f4b..e4dfab244 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
@@ -44,3 +44,84 @@ A verb that stops or waits, and `finish` and `status` when they end well, print
 | `stopped` | none (an unexpected end) | `failed` | `unexpected` |
 
 `worker_status` is `succeeded`, `partial` or `failed`.
+
+## What this skill reads of a planning run
+
+The planning run folder is read, never written. The read contract is `iteration-plan-read/1`; its single source is the table `READ_CONTRACT` in `scripts/lib/inputs.py`, and every file and key below is taken from that table and from the readers that use it (`intake_test`, `plan_projection`, `plan_hash`). A run that fails the intake test is `E-CLK-PLAN-NOT-READY` (the detail names the first failed condition); a file whose shape the contract does not know is `E-CLK-PLAN-SHAPE`.
+
+Each file has one block of two bullets. "read" lists every key the code reads from that file; a key marked "(plan hash only)" is not looked up by name and only enters the plan hash, and every other key is looked up by name. "not read" lists the keys the design asked for that the planning skill does not write or that this skill does not use; the code never reads them. A key appears in exactly one of the two bullets of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.
+
+### `state.json`
+
+- read: `waves.<n>.status`, `qa.plan`
+- not read: `waves.<n>.ended`, `plan_hash`
+
+### `record.md`
+
+- read: `first line`, `wave <n> not built in this version`
+- not read: none
+
+### `facts.json`
+
+- read: `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`
+- not read: none
+
+### `approvals.tsv`
+
+- read: `plan_hash`, `line`
+- not read: none
+
+### `config.lock.json`
+
+- read: `people[].id`, `people[].name`, `people[].role`, `features[].id`, `features[].name`, `time_zone`, `clickup_skill`
+- not read: none
+
+The keys of this file that feed the waves up to the plan approval also enter the plan hash.
+
+### `keys.tsv`
+
+- read: `key`, `repo`, `number`
+- not read: none
+
+The whole file also enters the plan hash.
+
+### `plan/map.json`
+
+- read: `schema`, `features[].id`, `features[].stories`, `tasks[].id`, `tasks[].feature`, `tasks[].person`, `tasks[].themes[].stories`, `stories.<key>.title`, `stories.<key>.task`, `iteration` (plan hash only)
+- not read: `iteration id`, `iteration start`, `iteration end`
+
+The iteration's title and dates come from `facts.json`, not from this file. The whole file also enters the plan hash through `plan/*`.
+
+### `handoff/features/*.md`
+
+- read: `text between BUILT-START and BUILT-END` (plan hash only)
+- not read: `the feature's text for the S3 worker`
+
+These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each enters the plan hash. Only the feature text that the S3 worker would use is unread.
+
+### `rulings.tsv`
+
+- read: `whole file` (plan hash only)
+- not read: none
+
+Its `config-change` rows are left out of the hash.
+
+### `apply-plan.tsv`
+
+- read: `whole file` (plan hash only)
+- not read: none
+
+### `cards/*`
+
+- read: `whole file` (plan hash only)
+- not read: none
+
+### `plan/*`
+
+- read: `whole file` (plan hash only)
+- not read: none
+
+### `handoff/*`
+
+- read: `text between BUILT-START and BUILT-END` (plan hash only)
+- not read: none

Codegraph context
index_state: fresh
checked_at: 2026-12-15T15:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Q2b: unchanged from attempt 1 (readers of the ref: SKILL.md Files table, the four test files, all pass).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
index 6688f81a3..e4dfab244 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
@@ -49,92 +49,79 @@ A verb that stops or waits, and `finish` and `status` when they end well, print
 
 The planning run folder is read, never written. The read contract is `iteration-plan-read/1`; its single source is the table `READ_CONTRACT` in `scripts/lib/inputs.py`, and every file and key below is taken from that table and from the readers that use it (`intake_test`, `plan_projection`, `plan_hash`). A run that fails the intake test is `E-CLK-PLAN-NOT-READY` (the detail names the first failed condition); a file whose shape the contract does not know is `E-CLK-PLAN-SHAPE`.
 
-Each file has one block of three bullets. "read by name" lists the keys a reader looks up by name. "hashed only" lists what enters the plan hash and is not looked up by name. "not read" lists the keys the design asked for that the planning skill does not write or that this skill does not use; the code never reads them. A key appears in exactly one of the three lines of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.
+Each file has one block of two bullets. "read" lists every key the code reads from that file; a key marked "(plan hash only)" is not looked up by name and only enters the plan hash, and every other key is looked up by name. "not read" lists the keys the design asked for that the planning skill does not write or that this skill does not use; the code never reads them. A key appears in exactly one of the two bullets of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.
 
 ### `state.json`
 
-- read by name: `waves.<n>.status`, `qa.plan`
-- hashed only: none
+- read: `waves.<n>.status`, `qa.plan`
 - not read: `waves.<n>.ended`, `plan_hash`
 
 ### `record.md`
 
-- read by name: `first line`, `wave <n> not built in this version`
-- hashed only: none
+- read: `first line`, `wave <n> not built in this version`
 - not read: none
 
 ### `facts.json`
 
-- read by name: `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`
-- hashed only: none
+- read: `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`
 - not read: none
 
 ### `approvals.tsv`
 
-- read by name: `plan_hash`, `line`
-- hashed only: none
+- read: `plan_hash`, `line`
 - not read: none
 
 ### `config.lock.json`
 
-- read by name: `people[].id`, `people[].name`, `people[].role`, `features[].id`, `features[].name`, `time_zone`, `clickup_skill`
-- hashed only: none
+- read: `people[].id`, `people[].name`, `people[].role`, `features[].id`, `features[].name`, `time_zone`, `clickup_skill`
 - not read: none
 
 The keys of this file that feed the waves up to the plan approval also enter the plan hash.
 
 ### `keys.tsv`
 
-- read by name: `key`, `repo`, `number`
-- hashed only: none
+- read: `key`, `repo`, `number`
 - not read: none
 
 The whole file also enters the plan hash.
 
 ### `plan/map.json`
 
-- read by name: `schema`, `features[].id`, `features[].stories`, `tasks[].id`, `tasks[].feature`, `tasks[].person`, `tasks[].themes[].stories`, `stories.<key>.title`, `stories.<key>.task`
-- hashed only: `iteration`
+- read: `schema`, `features[].id`, `features[].stories`, `tasks[].id`, `tasks[].feature`, `tasks[].person`, `tasks[].themes[].stories`, `stories.<key>.title`, `stories.<key>.task`, `iteration` (plan hash only)
 - not read: `iteration id`, `iteration start`, `iteration end`
 
 The iteration's title and dates come from `facts.json`, not from this file. The whole file also enters the plan hash through `plan/*`.
 
 ### `handoff/features/*.md`
 
-- read by name: none
-- hashed only: none
+- read: `text between BUILT-START and BUILT-END` (plan hash only)
 - not read: `the feature's text for the S3 worker`
 
 These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each enters the plan hash. Only the feature text that the S3 worker would use is unread.
 
 ### `rulings.tsv`
 
-- read by name: none
-- hashed only: `whole file`
+- read: `whole file` (plan hash only)
 - not read: none
 
 Its `config-change` rows are left out of the hash.
 
 ### `apply-plan.tsv`
 
-- read by name: none
-- hashed only: `whole file`
+- read: `whole file` (plan hash only)
 - not read: none
 
 ### `cards/*`
 
-- read by name: none
-- hashed only: `whole file`
+- read: `whole file` (plan hash only)
 - not read: none
 
 ### `plan/*`
 
-- read by name: none
-- hashed only: `whole file`
+- read: `whole file` (plan hash only)
 - not read: none
 
 ### `handoff/*`
 
-- read by name: none
-- hashed only: `text between BUILT-START and BUILT-END`
+- read: `text between BUILT-START and BUILT-END` (plan hash only)
 - not read: none

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC1 at=src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md:113 anchor=every key flagged `True` is a backticked token under "read" in its file's block chk=amiss:y,false:n,harm:n,constraint:n family=read-line-layout fix=put every key flagged True under a line headed read in its block and mark each as by name or plan hash only first=A1 origin=new: the hashed only bullet sits outside the read line, so True keys of plan/map.json (iteration), rulings.tsv, apply-plan.tsv, cards/*, plan/* and handoff/* are not under read.
F1.2 sev=blocking trigger=B1 ac=T6.AC1 at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py:354-356 anchor=pairs.append((rel, _fenced_body(_text(_bytes(run, rel))).encode())) chk=amiss:y,false:y,harm:n,constraint:n family=handoff-features-hashed fix=name handoff/features/*.md as hashed under read and keep only the S3 text under not read first=A1 origin=new: the handoff/features/*.md block says hashed only none, but the code hashes every file under handoff/.

Saved-probe re-check hit locations (may be empty): probe-1-1 read-line-layout: grep -n -F -e 'hashed only' src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
probe-1-1 handoff-features-hashed: grep -n -F -e 'handoff/' src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
95:### `handoff/features/*.md`
100:These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each ente
124:### `handoff/*`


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
