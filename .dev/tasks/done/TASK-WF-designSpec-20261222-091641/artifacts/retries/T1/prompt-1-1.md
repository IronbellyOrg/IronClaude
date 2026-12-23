f9043ac4b67999e4e926d24e17b8e46d2d8c1229
Review one task for spec compliance.

Task brief: ## Task 1: Check issue 1572 and open the owner decisions file

Covers: REQ-1583001

Write `./artifacts/owner-decisions.md` with the block for decision 3, the issue 1572 entry gate from `./source.md` section 8: obtain the skill creator's source or its owner's confirmation that it does not load, copy or name `skill_template.md` (absence of source is not an answer about dependence). Directly checked source evidence of the skill creator is a valid answer for this decision: the file and lines read, and what they show. Decisions 1 and 2 of the same section are not recorded here: Task 6 records decision 1 and Task 8 records decision 2, each as its first step, so that Tasks 2 to 5 never wait for an answer they do not need. Decisions 1 and 2 need the owner's own words: in chat, in a dashboard response, or in the coordinator's relay of the owner's quoted words with the coordinator's name and date; an agent's inference, a recommendation or another agent's message is never an answer.

Acceptance criteria:
- T1.AC1: `./artifacts/owner-decisions.md` holds the decision 3 block with the finding and its evidence: the path and lines of the skill creator's source that were read, or the owner's confirmation quoted with channel and date. A block that has neither is not written; the executor ends its message with a `DECISION NEEDED:` line naming decision 3 and one line per answer saying what it would do, and the task stays open.
- T1.AC2: If the skill creator loads, copies or names the old template, the task ends with an open owner decision and nothing is deleted: Task 4, the task that deletes the file, depends on this task.
- T1.AC3: The file ends with the non-blocking owner note, copied word for word from `./source.md` section 8 ("Issue 552 is closed and its stage 4 was on hold ..."), marked as a note for the coordinator to deliver, not a decision.
- T1.AC4: No file of issue 1572 is read for editing or changed, and this task changes no repository file: `git status --porcelain` shows no path other than paths under `.dev/tasks/`, this issue's `.dev/` records and the reflect memory note under `docs/memory/reflect/`.
(AC ids: T1.AC1 to T1.AC4; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
Global constraints: ## Constraints

- Delete, do not replace. No new starter, redirect stub, alias or migration is added. No installer module changes: `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_retired_files.py`, `pyproject.toml` and `Makefile` stay as they are. The retire step covers commands, skills and agents only, so an installed `~/.claude/templates/documents/skill_template.md` on upgraded workspaces stays; that is an accepted risk.
- Files this plan may change: `src/superclaude/templates/documents/skill_template.md` (deleted), `tests/skills/test_review_severity_rule.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml`, `tests/skills/fixtures/review_severity_sweep_edits.yaml`, `tests/unit/test_cli_install.py`, `docs/developer-guide/review-severity-rule.md`; and only with the owner's yes: `.dev/review-severity-rule/cap-edits.yaml`, `.dev/review-severity-rule/sweep-edits.yaml` (owner decision 1) and `CHANGELOG.md` (owner decision 2).
- Not edited: `docs/developer-guide/agent-dispositions.md` (frozen audit snapshot), `docs/releases/v6.1.0.md` (published release record), the six install transcripts under `docs/testing/`, every other `.dev/` record, and the three held stage 4 records of issue 552 (the older and the revised plan `TASK-WF-blockerStage4-20261116-030206` and `TASK-WF-blockerStage4-20261117-170451` and the request `stage4-request.md` of the `BLOCKER-CLASSIFICATION-PROGRAM-20261115` folder): they check text inside the template, their review-cap check already prints 0 on today's tree, and issue 552 is closed with stage 4 held. They stay unchanged; their disposition goes into the reason text of the `.dev/tasks/` scan key and into the retirement evidence file.
- Issue 1572 (the skill creator, assigned to another person) is not touched in any way. Its work in progress could not be read when this plan was written. If it turns out to load, copy or name the old template, stop and record that as an open owner decision; nothing in this plan edits its files.
- Order matters. The new tests are added and run red before the template is deleted. The template is deleted (by `git rm` or plain removal) before the first `make sync-dev` of the implementation, because `make sync-dev` copies but never deletes and a leftover ignored copy `.claude/templates/documents/skill_template.md` makes `make verify-sync` fail (Makefile reverse loop) and with it `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` inside `make test`. Never stage `.claude/` copies.
- The literal `skill_template.md` stays a plain string literal in the scan needle and in the absence test; never build it from pieces, or the exact scan keys of those two files go stale.
- Red evidence must come from assertion failures. An import error, collection error or missing fixture is not a valid red run.
- Test evidence goes under `./artifacts/`, the `artifacts/` folder of this plan's own package (never the project-root `artifacts/` folder). For any full test run keep only the summary line and the failure lines (issue 1591), never a whole verbose log.
- Environment: fix a red gate by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755), then run one full test run alone, in the background. When waiting on that run, wait on the process itself or bound the wait; a wait loop on a marker line must also stop when the test process is gone. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and be named in the evidence file.
- If the session's launch guard blocks a command that names a `.claude` path, check or remove the one generated file through the file tools or end the message with a `DECISION NEEDED:` line naming that exact file; never widen the removal to the directory.
- Plain English, no em or en dashes in any changed text (guide row, changelog bullet, test docstrings and comments).
Start sha: f9043ac4b67999e4e926d24e17b8e46d2d8c1229
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
new file mode 100644
index 000000000..2cbbf0ae3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
@@ -0,0 +1,20 @@
+# Owner decisions for issue 1583
+
+Decisions 1 and 2 are recorded by Task 6 and Task 8, each as the first step of that task. This file is written by Task 1 with decision 3 only.
+
+## Decision 3: the issue 1572 entry gate
+
+- Question: does the skill creator of issue 1572 (assigned to clayphi) load, copy or name `src/superclaude/templates/documents/skill_template.md`?
+- Answer: yes, delete it now, without waiting on issue 1572.
+- Owner's words, quoted: "3) yes delete it"
+- Channel: chat, relayed by the Orca coordinator of this run in a message to this session.
+- Date: 2026-12-22.
+- Scope: the relay says to delete `skill_template.md` without waiting on 1572 and to continue the plan from Task 1. It names no skill creator source and does not say that the skill creator is independent of the starter. So this is an owner ruling to proceed, not a finding about dependence.
+- What was checked directly (read only, issue 1572 work was not touched): issue 1572 is open, assigned to clayphi, label enhancement; its body proposes a new skill under `src/superclaude/skills/`; no pull request is linked, origin has no branch for it, and this checkout holds no skill creator source. Source of the skill creator was therefore not read. The brainstorm found no source caller of the starter (`./source.md` section 1).
+- Open risk, kept honest: if clayphi's unpushed work loads, copies or names the starter, it breaks after this change merges. The remedy is on that issue, not in this plan.
+
+## Note for the coordinator (not a decision)
+
+"Issue 552 is closed and its stage 4 was on hold. Two stage 4 plans and one stage 4 request in `.dev/tasks/to-do/` still check text inside `skill_template.md`, and their check for the review cap already fails today. Issue 1583 leaves them as they are. If you want stage 4 revived, say so and it gets its own issue; otherwise no answer is needed."
+
+Marked as a note for the coordinator to deliver; no answer is needed.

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
