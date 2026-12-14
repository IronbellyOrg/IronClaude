df9943bea83e51a0a31a41a0dd0f259de10a2eab
Review one task for spec compliance.

Task brief: ## Task 1: Add the Unattended mode section to the command file

Edit `src/superclaude/commands/spec-panel-stoprule.md` in three places, within the line budget of the Constraints (the added block at most 18 lines, one line per bullet, the file at most 500 lines).

First, the Activation note: replace the sentence "This variant deliberately has no `## Unattended mode` section and does not accept `--unattended`; its base is the 472-line Arm B `spec-panel.md`." with one sentence saying that under `--unattended` the command runs as a worker and applies the `## Unattended mode` section below, keeping the remark about its 472-line Arm B base.

Second, Usage: add one third usage line after the existing second one: `/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> [--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] [--experts "name1,name2"]`. The file's frontmatter has no `argument-hint` key; add none.

Third, insert a new `## Unattended mode` section directly before `## Boundaries`, shaped like the same-named sections in `src/superclaude/commands/spec-panel.md`, `troubleshoot.md` and `workflow.md` (first line: the shared rules are in `~/.claude/WORKER-CONTRACT.md`, read it first), with exactly these bullets, each on one line:

- Switch: applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing applies and no worker contract is written.
- Report directory: `--report-dir <dir>` only, with the WC-4 refusal printed in chat only when it is missing; a directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, one that cannot be created or written, and one that already holds a `return-contract.yaml` or a review report, counts as no usable report directory; the attended `--output <file>` is refused under `--unattended`.
- Input and flags: the specification is one readable `@file` (inline content is refused); `--mode critique` is required and `--mode socratic`, `--mode discussion` or a missing `--mode` is refused before any work with a `failed` contract naming the flag in `reason`; `--improve` is refused; `--re-review <prior report>` and `--baseline <saved copy>` pass through, both or neither; one without the other is refused before any work with a `failed` contract naming the missing flag in `reason`.
- Contract: `<report-dir>/return-contract.yaml` on every outcome with the WC-4 worker fields; `report_path` is `<report-dir>/spec-panel-stoprule-report.md`; `artifacts` lists the specification snapshot, the reply files, the revised copy with its disposition file and the WC-15 handoff files, and paths git ignores are left out (WC-4); a `stoprule:` mapping carries `verdict`, `reason`, `review`, `cap`, `confirmed`, `unconfirmed`, `open_ids`, `spec12`, `check_exit` and `revised_copy`, read from the report's last sentinel line and from `stoprule.py` output and never typed from memory.
- Status: checked first, exit 5, `check` exit 6, reason `incomplete` or `unconfirmed` above 0 is `failed`; then PASS with `check` exit 0 is `succeeded`; FAIL at review 1 or 2 is `blocked` with finding ids and counts (never finding text) in `blocked_question`; FAIL at review 3 is `blocked` naming `## Escalation to the user`; `begin` exit 4 is `blocked` and never starts a review; the full table is in the protocol skill.
- Gates: none; no question is asked, and Behavioral Flow steps 6 to 6d do not run.
- Independence: the review worker is a Task of its own, never the Task that wrote the plan and never the Task that builds it; the Reviser edits only a copy under `<report-dir>/revised/`; the input plan bytes are never changed; the blind graders never see who wrote the plan.
- Nested invocations: none; the protocol skill is this command's own activation, and the graders, the auditor and the Reviser are Agent-tool subagents, not `/sc:` commands.
- Outward actions: stages, commits and pushes nothing; writes only inside the report directory.

Keep the section free of the text `nested/`, of any `src/superclaude/` path, of Orca command names and of the tool name `AskUserQuestion`.

Acceptance criteria:
- `wc -l src/superclaude/commands/spec-panel-stoprule.md` prints at most 500, and the added block from `## Unattended mode` up to the line before `## Boundaries` is at most 18 lines.
- The file has exactly one line equal to `## Unattended mode`, placed before `## Boundaries`; the old sentence "This variant deliberately has no `## Unattended mode` section" no longer appears.
- The section names `~/.claude/WORKER-CONTRACT.md`, `--report-dir`, `return-contract.yaml`, `--mode critique`, `--re-review`, `--baseline` and the exact phrase `paths git ignores are left out (WC-4)`, and contains none of `src/superclaude/`, `nested/`, an Orca command name matched by `_ORCA_NAME_RE` in `tests/skills/test_worker_contract.py`, or the word `AskUserQuestion`.
- Every attended line of the file is unchanged except the Activation sentence and the one added Usage line (checked by `git diff HEAD -- src/superclaude/commands/spec-panel-stoprule.md`, which shows three hunks) (G6).
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only there, in `tests/`, in the three `plugins/superclaude/` mirrors named in Tasks 4 and 5, and on the five documentation lines named in Task 4 (G8). The development copies under `.claude/` are sync-dev output made by `make sync-dev`; they are never edited by hand and never staged. When the work is later committed, whoever commits stages `.dev/tasks` (`git add .dev/tasks`) together with the `src/`, `plugins/` and `tests/` changes (issue 734, Step 5; the staging line of `./source.md` is a short paraphrase and its Revision 1 section corrects it). No task here commits, pushes or opens a pull request; the coordinator does those later (`/sc:pr-submit --monitor 3`).
- Installed primitives (the command file, the protocol skill, the worker contract, the routing guide) never name a `src/superclaude/` path or an Orca command. They name installed locations only, for example `~/.claude/WORKER-CONTRACT.md` and `~/.claude/rules/prompts/document_review_loop_prompts.md`. `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `_check_unattended_section` in `tests/skills/test_worker_contract.py` enforce this.
- Out of scope, enforced by leaving the files byte-identical (`git diff --quiet HEAD -- <path>` exits 0 before any commit): `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md` (pinned hash prefix `dbc4926c7421`), `refs/canaries.json`, `src/superclaude/agents/finding-grader.md`, the 3-review cap, and every attended path of the command. Also out of scope: any waiver of the `/sc:implement` plan-review gate (issue 733), the coordinator's own rules for consuming the contract, and unattended modes for other commands.
- Reading of the issue that this plan fixes (the issue text points two ways): the worker runs the Reviser itself on a copy under its report directory, ends `blocked`, and the coordinator decides what to do with the copy and starts the next review as a new Task (WC-6). The Reviser never touches the input plan. A review that follows an unattended fix cycle takes the revised copy as its specification and the previous review's saved snapshot as `--baseline`, because `stoprule.py seal` refuses a specification that changed after `begin`. The Reviser is a separate step after S10 and outside Review Loop rule 4 of the command (rule 4 concerns the review run and its `--re-review` mode, which writes no revised specification).
- Stale claim carried from the 2026-11-24 issue comment: the stoprule command, protocol skill, `stoprule.py`, rubric, canaries and grader agent are NOT absent. They already exist under `src/superclaude/` and the mirrors under `plugins/superclaude/` (promotion commit `d31dc295f`). No promotion work is part of this plan.
- Review number rule, to be stated in the skill and never described any other way: `stoprule.py begin` takes the review number from the one prior report's sentinel (prior N plus 1); it does not count earlier reports. A review that ends `failed` keeps the number it was given, and a retry that reuses the same prior report reruns the same review number.
- The command file is a line-pinned variant of the 472-line base fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`, and `make lint-architecture` fails any command file above 500 lines. The file is 481 lines today, so the whole added block (heading through its trailing blank line) is at most 18 lines and the file at most 500 lines. Every new or changed line needs a matching exact rule in `expected_lines` of `tests/skills/test_spec_panel_stoprule.py`, so Task 1 and Task 6 must agree line for line.
- New lines in the command file and the skill must not trip the write-verb audit (`test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`): write "stages, commits and pushes nothing" in plain words and never type a git or gh verb phrase.
- Task order rule: each task's own acceptance check must be able to pass when that task is checked, because `/sc:implement` checks a task's criteria before it starts the next. The sync and mirror copy (Task 5) therefore comes before the tests that compare mirrors (Task 8). A later task that edits the command or the skill repeats the copy of Task 5 and names the equality check in its acceptance.
Start sha: df9943bea83e51a0a31a41a0dd0f259de10a2eab
Diff against the start snapshot: diff --git a/src/superclaude/commands/spec-panel-stoprule.md b/src/superclaude/commands/spec-panel-stoprule.md
index e9830d534..64a1b3a24 100644
--- a/src/superclaude/commands/spec-panel-stoprule.md
+++ b/src/superclaude/commands/spec-panel-stoprule.md
@@ -15,7 +15,7 @@ personas: [technical-writer, system-architect, quality-engineer]
 
 If the skill is missing at both `~/.claude/skills/sc-spec-panel-stoprule-protocol/` and `.claude/skills/sc-spec-panel-stoprule-protocol/` (checked in that order), stop with `E-SKILL-MISSING`; never run the plain `/sc:spec-panel` review loop under this name.
 
-This variant deliberately has no `## Unattended mode` section and does not accept `--unattended`; its base is the 472-line Arm B `spec-panel.md`.
+Under `--unattended` this command runs as a worker and applies the `## Unattended mode` section below; its base is the 472-line Arm B `spec-panel.md`.
 
 ## Triggers
 
@@ -29,6 +29,7 @@ This variant deliberately has no `## Unattended mode` section and does not accep
 ```text
 /sc:spec-panel-stoprule [specification_content|@file] [--mode discussion|critique|socratic] [--experts "name1,name2"] [--focus area1,area2,...] [--iterations N] [--format standard|structured|detailed] [--re-review <prior-findings-file> --baseline <saved-copy>]
 /sc:spec-panel-stoprule [specification_content|@file] [--target-release <release>] [--output <file>] [--improve]
+/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> [--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] [--experts "name1,name2"]
 ```
 
 Focus areas (comma-separated, one or more): `requirements`, `architecture`, `testing`, `compliance`, `correctness`
@@ -455,6 +456,20 @@ The following integration points connect spec-panel outputs to downstream SuperC
 - **Dev Workflow Integration**: CI/CD spec validation, VCS spec evolution tracking, IDE inline quality feedback, automated quality-gate enforcement
 - **Learning and Mentoring**: progressive skill tracking, spec-writing pattern teaching, best-practice library sharing, educational/mentoring mode
 
+## Unattended mode
+
+The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:spec-panel-stoprule` resolves itself.
+
+- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.
+- **Report directory.** `--report-dir <dir>` only, with the WC-4 refusal printed in chat only when it is missing; a directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, one that cannot be created or written, and one that already holds a `return-contract.yaml` or a review report, counts as no usable report directory; the attended `--output <file>` is refused under `--unattended`.
+- **Input and flags.** The specification is one readable `@file` (inline content is refused); `--mode critique` is required and `--mode socratic`, `--mode discussion` or a missing `--mode` is refused before any work with a `failed` contract naming the flag in `reason`; `--improve` is refused; `--re-review <prior report>` and `--baseline <saved copy>` pass through, both or neither; one without the other is refused before any work with a `failed` contract naming the missing flag in `reason`.
+- **Contract.** `<report-dir>/return-contract.yaml` on every outcome with the WC-4 worker fields; `report_path` is `<report-dir>/spec-panel-stoprule-report.md`; `artifacts` lists the specification snapshot, the reply files, the revised copy with its disposition file and the WC-15 handoff files, and paths git ignores are left out (WC-4); a `stoprule:` mapping carries `verdict`, `reason`, `review`, `cap`, `confirmed`, `unconfirmed`, `open_ids`, `spec12`, `check_exit` and `revised_copy`, read from the report's last sentinel line and from `stoprule.py` output and never typed from memory.
+- **Status.** Checked first, exit 5, `check` exit 6, reason `incomplete` or `unconfirmed` above 0 is `failed`; then PASS with `check` exit 0 is `succeeded`; FAIL at review 1 or 2 is `blocked` with finding ids and counts (never finding text) in `blocked_question`; FAIL at review 3 is `blocked` naming `## Escalation to the user`; `begin` exit 4 is `blocked` and never starts a review; the full table is in the protocol skill.
+- **Gates.** None; no question is asked, and Behavioral Flow steps 6 to 6d do not run.
+- **Independence.** The review worker is a Task of its own, never the Task that wrote the plan and never the Task that builds it; the Reviser edits only a copy under `<report-dir>/revised/`; the input plan bytes are never changed; the blind graders never see who wrote the plan.
+- **Nested invocations.** None; the protocol skill is this command's own activation, and the graders, the auditor and the Reviser are Agent-tool subagents, not `/sc:` commands.
+- **Outward actions.** It stages, commits and pushes nothing; it writes only inside the report directory.
+
 ## Boundaries
 
 **Will:**

Codegraph context: index_state: fresh; checked_at: 2026-12-14T13:19:01Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b: the diff changes one Markdown file with no indexed symbol; ran on the Grep/Read floor. Dependents outside the touched set: tests/skills/test_spec_panel_stoprule.py (drift pins, updated by Task 6), tests/skills/test_worker_contract.py (Task 7), plugins mirror (Task 5); none is in this task.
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
