b4e3b6d0b2919a5cf5c5cab620719c6633e2cdb5
Review one task for spec compliance.

Task brief: ## Task 3: Update the worker contract for the converted command

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md` (section 5, "Coordinator brief template", and one line of section 1):

- Brief table: add a row `| \`/sc:spec-panel-stoprule\` | \`--report-dir <dir>\`; \`--mode critique\` only; \`--re-review <prior report> --baseline <saved copy>\` for review 2 or 3; its own Task, never the planning or the implement Task |` after the `/sc:spec-panel` row. Change the sentence that ends "so it has 13 rows" to count 14 rows and name `/sc:spec-panel-stoprule` as the command added after P2. Before editing, grep `tests/` for any pin of the old count sentence and update that pin in Task 7.
- Add one bullet after the "From P2 ..." bullet: `/sc:spec-panel-stoprule` accepts `--unattended` too, under the same guard test; it joins the default set only after a live check passes, and until then the coordinator puts the flag on it only when the user's instruction names that command. Keep the "From P2" bullet itself unchanged (a test requires exactly one bullet that starts with "- From P2 ").
- Section 1, the "Person-mode flags are refused" definition: add `--mode socratic` and `--mode discussion` of `/sc:spec-panel-stoprule` to the flag list, as additive wording only (check `RULE_PHRASES` in `tests/skills/test_worker_contract.py` first).

Acceptance criteria:
- The brief table has a row starting with `| \`/sc:spec-panel-stoprule\` |` and the section-5 count sentence says 14 rows.
- The contract text has exactly one bullet starting with "- From P2 " and one new bullet naming `/sc:spec-panel-stoprule` outside the table.
- No other line of section 4 or section 5 changes, so every coordinator rule keeps its wording (the test updates for this text land in Task 7).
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
Start sha: b4e3b6d0b2919a5cf5c5cab620719c6633e2cdb5
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a07695ca5..26533521c 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -11,7 +11,7 @@ The dispatch preamble that Orca gives each worker is the authority for Orca verb
 - **Worker run**: a session that received an Orca preamble carrying a Task ID and a Dispatch ID. Only such a session may send lifecycle messages; a session the user started, inside or outside Orca, is an ordinary session.
 - **Unattended mode**: the behaviour a command switches to when its caller passes `--unattended`. It is the only command-side change the contract asks for besides report files and resume. It names no Orca command, so the same mode serves any caller that has no person at the keyboard. The mode is selected only by the flag (decision D1). No command detects Orca, its preamble or its environment. The worker session separately applies the brief guard (below).
 - **Flag parse rule**: `--unattended` counts only as a standalone argument token outside any quoted argument. The same text inside a quoted prompt or topic (for example `/sc:troubleshoot "the worker ignores --unattended"`) is part of that argument and never switches the mode, so a person's run cannot be changed by the words they type.
-- **Person-mode flags are refused**: under `--unattended`, every command refuses the flags that exist to involve a person: `--interactive`, `--format interactive` (explain), `--mode socratic` (business-panel), `--watch` (test), `--monitor 1` (pr-submit). A refusal is a stop before any work: the command writes its contract with `worker_status: failed` and the refused flag in `reason` (WC-4), or, when no report directory is known, prints the refusal in chat only (WC-4, last sentences). This one rule applies to every command.
+- **Person-mode flags are refused**: under `--unattended`, every command refuses the flags that exist to involve a person: `--interactive`, `--format interactive` (explain), `--mode socratic` (business-panel), `--mode socratic` and `--mode discussion` (spec-panel-stoprule), `--watch` (test), `--monitor 1` (pr-submit). A refusal is a stop before any work: the command writes its contract with `worker_status: failed` and the refused flag in `reason` (WC-4), or, when no report directory is known, prints the refusal in chat only (WC-4, last sentences). This one rule applies to every command.
 - **Report directory**: the directory that holds the worker contract (WC-4). Under `--unattended` the brief passes exactly one: either the command's own existing directory-valued output flag (`--output <dir>` or `--output-dir <dir>`), or the new flag `--report-dir <dir>` (for a command without such a flag, or a brief that does not pass it). An output flag added for worker use is file-valued, so those commands always take `--report-dir`. Passing neither, or both, is refused before any work (WC-4).
 - **Brief guard** (worker session, from P1): it applies only in a session whose current prompt carries a live Orca preamble with Task and Dispatch IDs (see "Worker run"). Before invoking anything, the worker checks every `Command:` line of its brief (section 4, "Brief layout"), and only those lines. It decides case 3 from the command name alone. For the other cases it reads, as plain files, every existing copy of the command file: the project `.claude/commands/sc/<name>.md` in its worktree and `~/.claude/commands/sc/<name>.md`. It refuses, runs nothing, writes no contract, and sends `worker_done --outcome failed` with no `--report-path` and a body starting `guard refused:` when:
   - (case 1) every existing copy has an `## Unattended mode` section and the line lacks a standalone `--unattended`: `guard refused: brief lacks --unattended` followed by the repair `(coordinator: add --unattended and exactly one report directory to this Command: line, then create a new Task)`;
@@ -512,10 +512,11 @@ Slot rules:
 - `Local commit:` is `not authorized`, or `authorized` followed by the user's instruction naming a local commit for this Task, quoted word for word (WC-9, decision D4).
 - Put `--unattended` and exactly one report directory on every `Command:` line, for each step and never as a session-wide setting, unless the two-copy test in "Before the first task-create for a command" (section 4) fails for that command. `<report-directory-flag>` in the template is the command's own directory flag where its row in the table below names one (for example `--output <dir>`), else `--report-dir <dir>`; the directory is unique to the Task. The default set is the 13 commands converted in P1 (adversarial, brainstorm, cleanup-audit, graph, impact, init-lite, workflow, analyze, business-panel, design, document, explain, test) until a phase 2 live check passes.
 - From P2 the 10 commands converted in P2 accept `--unattended` too, under the same guard test (auggie-review, cleanup, cli-eval, recommend, research, spec-panel, task, reflect, release-split, troubleshoot). They join the default set only after a phase 2 live check passes; until then the coordinator puts the flag on one of them only when the user's instruction names that command.
+- `/sc:spec-panel-stoprule` accepts `--unattended` too, under the same guard test; it joins the default set only after a live check passes, and until then the coordinator puts the flag on it only when the user's instruction names that command.
 - The flag changes what a command does, so the coordinator reads each report and never treats the flag as free: `/sc:cleanup` skips every approval-required item and lists it as not applied; `/sc:test` ends `succeeded` even when its suite fails (the verdict is in its report); `/sc:research` is forced to `--strategy planning`; `/sc:workflow` skips `--handoff implement`; every push, PR, comment and other outward action is off (WC-9).
 - A command is started through its Skill call (WC-7); reading the command file and following it from memory does not satisfy WC-7. A person-in-the-loop run is not a worker: a run that needs a person at a gate belongs in the person's own session.
 
-Flags the brief must pass, for the 10 commands that are ready with brief constraints. Under `--unattended` the brief passes exactly one report directory (`--report-dir <dir>`, or the command's own directory flag where the row names one); `/sc:init-lite` has no directory flag of its own, so it takes `--report-dir`. The table also lists the three P2 commands with a required brief flag (`/sc:auggie-review`, `/sc:cli-eval`, `/sc:spec-panel`), so it has 13 rows.
+Flags the brief must pass, for the 10 commands that are ready with brief constraints. Under `--unattended` the brief passes exactly one report directory (`--report-dir <dir>`, or the command's own directory flag where the row names one); `/sc:init-lite` has no directory flag of its own, so it takes `--report-dir`. The table also lists the three P2 commands with a required brief flag (`/sc:auggie-review`, `/sc:cli-eval`, `/sc:spec-panel`), and a row for `/sc:spec-panel-stoprule`, converted after P2, so it has 14 rows.
 
 | Command | Brief must pass |
 |---|---|
@@ -530,5 +531,6 @@ Flags the brief must pass, for the 10 commands that are ready with brief constra
 | `/sc:reflect` | `--remediate` is allowed under `--unattended` (the headless rule answers it); `--no-promote` when the coordinator owns folder moves |
 | `/sc:release-split` | spec-shaped input; default `--r1-scope`; never `--interactive`; its gates resolve as blocked under `--unattended` |
 | `/sc:spec-panel` | `--report-dir <dir>`; `--target-release <release>` for TDD inputs |
+| `/sc:spec-panel-stoprule` | `--report-dir <dir>`; `--mode critique` only; `--re-review <prior report> --baseline <saved copy>` for review 2 or 3; its own Task, never the planning or the implement Task |
 | `/sc:troubleshoot` | no `--fix` under `--unattended` (the offer resolves as blocked); a short `--depth deep` input resolves as blocked |
 | `/sc:workflow` | `--handoff none`; `--report-dir <dir>`; its `--output` is retired |

Codegraph context: index_state: fresh; checked_at: 2026-12-14T13:19:01Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b: the diff changes one Markdown file with no indexed symbol; ran on the Grep/Read floor. Dependents outside the touched set: tests/skills/test_worker_contract.py (RULE_PHRASES, brief-table and P2 checks; ran after the edit: only test_unattended_sections_match_the_listed_commands fails, because the command now has an Unattended mode section that Task 7 registers), tests/skills/test_coordinator_protocol.py:680 (an unrelated "13 rows" table cap, not a pin of this sentence).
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
