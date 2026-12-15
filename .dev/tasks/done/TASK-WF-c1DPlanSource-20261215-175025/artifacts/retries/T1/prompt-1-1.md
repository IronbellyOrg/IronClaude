617e19f2747a439575c5e428d6d5b99f8cdb0387
Review one task for spec compliance.

Task brief: ## Task 1: Correct the sentences of the read section of `refs/return-contract.md` (R-1, R-2 text, R-6 clause)

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`, section `## What this skill reads of a planning run`. Read first `scripts/lib/inputs.py` (`READ_CONTRACT`, `unwritten_keys`, `_files_under` at about line 325, `plan_hash` at about line 346), `scripts/lib/state.py` (`write_contract`, about line 770: "the only write the skill makes in a planning run folder") and `scripts/iterclick.py` (`_feature_files` at about line 2328 and the text step at about line 2459, where each existing path is passed to the S3 text worker as an input). Then make these changes, and no other:

- The first sentence ("The planning run folder is read, never written.") says the folder is read, except for the one file this skill writes, `clickup/return-contract.yaml` (see `## The contract file`).
- The paragraph that explains the two bullets (about line 52): "read" lists every key `inputs.py` reads from that file; "not read" lists the keys `inputs.py` does not look up, because the planning skill's first increment does not write them (`READ_CONTRACT` flags them False; `unwritten_keys()` lists them) or because another part of this skill, named in that block, uses the file itself. Remove "the code never reads them" and the words "or that this skill does not use".
- The block `handoff/features/*.md`: under "not read" put `the feature's text for the S3 worker` as before (a key of `READ_CONTRACT`; the parser and `test_inputs_contract.py` depend on it) and add a sentence under the block saying exactly: `inputs.py` does not look the feature files up; the driver checks whether `handoff/features/<feature id>.md` exists for each feature item and the S3 text worker is given the path of each file that exists, a missing file being the usual case and no error; the text between `BUILT-START` and `BUILT-END` of each file also enters the plan hash through `handoff/*`. Delete "Only the feature text that the S3 worker would use is unread."
- The blocks `cards/*`, `plan/*` and `handoff/*`: add the clause that a file whose name starts `.tmp-` is left out of the plan hash (`_files_under`). Keep the two bullets and every backticked token of those blocks unchanged.

Acceptance criteria:
T1.AC1: `rg -n 'read, never written|never reads|does not use' src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md` prints nothing, and the file names `clickup/return-contract.yaml` in the first sentence of the section, `S3 text worker` in the `handoff/features/*.md` block and `.tmp-` in each of the three blocks `cards/*`, `plan/*` and `handoff/*`.
T1.AC2: Every file heading and every backticked token of the `- read:` and `- not read:` bullets is byte for byte what it was before this task (`git diff` of the file shows changes only in the lines of the four items above), so `check_read_section` still passes on the ref.
T1.AC3: Every sentence added is backed by a line of `inputs.py`, `state.py` or `iterclick.py` read in this task; the ref still passes the scans of `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`, and the Files table row of `refs/return-contract.md` in `SKILL.md` and page line 957 of `docs/designs/sc-iteration-clickup.md` stay true.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: 617e19f2747a439575c5e428d6d5b99f8cdb0387
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
index e4dfab244..0323b3ae6 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
@@ -47,9 +47,9 @@ A verb that stops or waits, and `finish` and `status` when they end well, print
 
 ## What this skill reads of a planning run
 
-The planning run folder is read, never written. The read contract is `iteration-plan-read/1`; its single source is the table `READ_CONTRACT` in `scripts/lib/inputs.py`, and every file and key below is taken from that table and from the readers that use it (`intake_test`, `plan_projection`, `plan_hash`). A run that fails the intake test is `E-CLK-PLAN-NOT-READY` (the detail names the first failed condition); a file whose shape the contract does not know is `E-CLK-PLAN-SHAPE`.
+The planning run folder is read, except for the one file this skill writes there, `clickup/return-contract.yaml` (see `## The contract file`). The read contract is `iteration-plan-read/1`; its single source is the table `READ_CONTRACT` in `scripts/lib/inputs.py`, and every file and key below is taken from that table and from the readers that use it (`intake_test`, `plan_projection`, `plan_hash`). A run that fails the intake test is `E-CLK-PLAN-NOT-READY` (the detail names the first failed condition); a file whose shape the contract does not know is `E-CLK-PLAN-SHAPE`.
 
-Each file has one block of two bullets. "read" lists every key the code reads from that file; a key marked "(plan hash only)" is not looked up by name and only enters the plan hash, and every other key is looked up by name. "not read" lists the keys the design asked for that the planning skill does not write or that this skill does not use; the code never reads them. A key appears in exactly one of the two bullets of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.
+Each file has one block of two bullets. "read" lists every key the code reads from that file; a key marked "(plan hash only)" is not looked up by name and only enters the plan hash, and every other key is looked up by name. "not read" lists the keys that `inputs.py` does not look up, because the planning skill's first increment does not write them (`READ_CONTRACT` flags them False and `unwritten_keys()` lists them) or because another part of this skill, named in that file's block, handles the file itself. A key appears in exactly one of the two bullets of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.
 
 ### `state.json`
 
@@ -97,7 +97,7 @@ The iteration's title and dates come from `facts.json`, not from this file. The
 - read: `text between BUILT-START and BUILT-END` (plan hash only)
 - not read: `the feature's text for the S3 worker`
 
-These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each enters the plan hash. Only the feature text that the S3 worker would use is unread.
+`inputs.py` does not look the feature files up. The driver checks, for each feature item, whether `handoff/features/<feature id>.md` exists, and the S3 text worker is given the path of each file that exists; a missing file is the usual case and is no error. The text between `BUILT-START` and `BUILT-END` of each file also enters the plan hash through `handoff/*`.
 
 ### `rulings.tsv`
 
@@ -116,12 +116,18 @@ Its `config-change` rows are left out of the hash.
 - read: `whole file` (plan hash only)
 - not read: none
 
+A file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).
+
 ### `plan/*`
 
 - read: `whole file` (plan hash only)
 - not read: none
 
+A file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).
+
 ### `handoff/*`
 
 - read: `text between BUILT-START and BUILT-END` (plan hash only)
 - not read: none
+
+A file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).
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
