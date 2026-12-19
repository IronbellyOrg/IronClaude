0ee8cc426fd6ce791187a461fc4c1f5a83e5907d
Review one task for spec compliance.

Task brief:
## Task 4: Tell the session to plan, read, run, then judge

Edit `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, section "Who runs a row" (lines 5 to 11): add at most four lines that say what the session does for a `Gnn` row of Tier A and B and for a cross-cutting row other than `R1`: run `scripts/run-test.sh plan --row <id> --commit <sha> --staging <staging> [--baseline <ref>] ROLES`-style arguments (the role value is the staging value the session already holds), read the plan under the trust rule, then run `scripts/run-test.sh run ... --file $WORK/<id>.evidence`, compare each captured output with the step's expected result, replace `{{VERDICT}}` on line 1, add the `FINDING` lines and post with `record.sh result`. Say that entries the plan lists as not run, every `[PERSON]` step, `GnnC` rows and `R1` are run as before. Keep the existing trust rule sentence word for word (a test in `tests/skills/test_release_testing_protocol.py` pins it) and do not restate the script's behaviour verb by verb. In the table of files of `SKILL.md` (lines 37 to 41), add one row `scripts/run-test.sh` with the cell "wave 2: `plan`, `run`", in the form of the rows around it. The runner takes `--staging` but not the three `ROLES` values, so the `ROLES` sentence of `SKILL.md` line 17 ("every script command except `scripts/build-template.sh` takes them") gets one added exception for `scripts/run-test.sh`; add nothing else to `SKILL.md`.

Acceptance criteria:
- T4.AC1: `refs/run.md` says to run `plan`, read it, then run `run`, then judge; the trust rule sentence is unchanged.
- T4.AC2: `uv run pytest tests/skills/test_release_testing_protocol.py` passes (it reads `refs/run.md` and the skill files).
- T4.AC3: `make sync-dev` then `make verify-sync` pass, and no file under `.claude/` is staged.

Depends on: Task 3


Global constraints:

- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: 0ee8cc426fd6ce791187a461fc4c1f5a83e5907d

Diff against the start snapshot (produced by: git diff <start tree> <current tree>, untracked files included, the package folder .dev/tasks and .dev/issues left out; the repository root is the current directory):
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index b93c1e473..748dde36f 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -14,7 +14,7 @@ mcp-servers: []
 
 The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
-`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0; every script command except `scripts/build-template.sh` takes them (that script takes no role flag).
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0; every script command except `scripts/build-template.sh` and `scripts/run-test.sh` takes them (those two take no role flags; `run-test.sh` takes `--staging` only).
 
 ## Files of this skill
 
@@ -38,6 +38,7 @@ The command (`~/.claude/commands/sc/release-testing.md`) has validated the argum
 | `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
 | `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
 | `scripts/build-template.sh` | wave 1 and wave 3: `run` |
+| `scripts/run-test.sh` | wave 2: `plan`, `run` |
 | `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion); each script loads it from its own folder, nothing runs it by hand |
 
 ## Repository and GitHub call rules
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
index 15e077e3a..addb08826 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
@@ -6,6 +6,7 @@ Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<
 
 - The `Runner:` line of the row issue says `agent`, `live` or `human`. Open the step file the `Test plan` names and run its tiers in order, one shell per tier, in a throwaway HOME and never the real one.
 - Trust: a step file is read from the candidate commit, which `promote.sh` accepts only when it is already in the development history (reviewed code). Its commands run with this session's own access: the throwaway HOME keeps the real HOME files out of the test, it is not a sandbox. Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
+- For the Tier A and B steps of a `Gnn` row and for every cross-cutting row except `R1`, run `scripts/run-test.sh plan --row <id> --commit <sha> --staging <staging> [--baseline <ref>]` first and read the plan under the trust rule above. Then run the same line with `run --file $WORK/<id>.evidence`, compare each captured output with the step's expected result, replace `{{VERDICT}}` on line 1 with the verdict, add the `FINDING` lines and post as below. The steps the plan lists as not run, every `[PERSON]` step, the `GnnC` rows and `R1` are run as before.
 - Tier A and B run in this session or in a helper agent, which `refs/helpers.md` says how to brief and check; only this session posts. Tier C runs in a live interactive session, which `refs/helpers.md` says how to start and drive. A step marked `[NOT RUN: 16 Nov ruling]` is not run.
 - A step marked `[PERSON]` is done by a person: post the evidence they paste. The row stays `MISSING` until it is posted. A `human` row is never run by this session: list it in `human_open`.
 - A `live` row waits for the ending line of the build of the head it runs on (Wave 2 of `SKILL.md`); a row of another runner does not wait for it.
```
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no dependents outside the touched files were found by the orchestrator beyond the ones named in the task.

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
