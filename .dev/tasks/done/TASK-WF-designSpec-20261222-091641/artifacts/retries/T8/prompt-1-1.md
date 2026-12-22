e1c468272677d22fb599ec3a6729b3a25cef14f7
Review one task for spec compliance.

Task brief: ## Task 8: Add the removal note to the changelog (owner decision 2)

Depends on: Task 1, Task 7

Covers: REQ-1583002

First step, before any edit: record owner decision 2 in `./artifacts/owner-decisions.md` (the block holds the answer, the owner's quoted words, the channel and the date). Decision 2: may a `CHANGELOG.md` `[Unreleased]` removal note be added? Recommended yes; `CHANGELOG.md` is outside the issue's eight allowed files. The answer needs the owner's own words (see Task 1). A block that cannot be written from the owner's words is not written: the executor ends its message with a `DECISION NEEDED:` line naming decision 2 and one line per answer saying what it would do, and edits nothing in this task.

If the answer is yes: in `CHANGELOG.md` under `## [Unreleased]` add, in the style of the existing entries (a heading `### Removed: <title> (issue N)` followed by bullets), the heading `### Removed: the old skill starter template (issue 1583)` and one bullet saying that the starter `skill_template.md` is no longer shipped (write the literal file name `skill_template.md` in the bullet: the new scan key needs a hit), that an installed copy under `~/.claude/templates/documents/` is not removed by install or update, and that it can be deleted by hand unless it was edited. Add the exact key `CHANGELOG.md` (reason: the approved `[Unreleased]` removal note) to `_RETIRED_TEMPLATE_HISTORY` in the same change, so the scan has 18 keys. Confirm that the edit does not change the version release prep selects (the `[Unreleased]` block already carries `Changed:`, `Removed:` and `New:` headings). If the answer is no: write no note anywhere (not in `docs/releases/v6.1.0.md` either), add no `CHANGELOG.md` key, and record the undocumented orphan as a residual risk in the evidence file.

Acceptance criteria:
- T8.AC1: `./artifacts/owner-decisions.md` holds the decision 2 block with the answer, the owner's quoted words, the channel and the date, before any edit.
- T8.AC2: With yes: the changelog has exactly one new `### Removed:` heading and one bullet for this removal under `[Unreleased]`, the bullet holds the literal `skill_template.md` (`git grep -c -F skill_template.md -- CHANGELOG.md` prints 1 or more), the scan has the `CHANGELOG.md` key, and `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` passes (the note's hit is explained). With no: `git diff --stat -- CHANGELOG.md` is empty, the key is absent and the scan still passes.
- T8.AC3: The new text uses plain words and no em or en dash, and the bullet names no tool or file other than the starter and the installed path.
- T8.AC4: `git diff -- docs/releases/v6.1.0.md docs/developer-guide/agent-dispositions.md` is empty: both stay as frozen records.
(AC ids: T8.AC1 to T8.AC4; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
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
Start sha: e1c468272677d22fb599ec3a6729b3a25cef14f7
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
index a411aec58..fed212fcd 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
@@ -22,6 +22,15 @@ Decisions 1 and 2 are recorded by Task 6 and Task 8, each as the first step of t
 - Date: 2026-12-22.
 - Scope: delete the same two row blocks (`C-022` and `S-097`) from the two live tables as from the two fixtures, keeping every other byte, so the byte-equality test keeps its meaning.
 
+## Decision 2: a changelog removal note (recorded by Task 8)
+
+- Question: may a `CHANGELOG.md` `[Unreleased]` removal note be added?
+- Answer: no.
+- Owner's words, quoted: "3 iii) no it's not important enough"
+- Channel: chat, relayed by the Orca coordinator of this run in a message to this session.
+- Date: 2026-12-22.
+- Scope: write no note anywhere (`docs/releases/v6.1.0.md` included), add no `CHANGELOG.md` key to the scan, and record the installed copy left without a changelog note as a residual risk in `./artifacts/retirement-evidence.md`.
+
 ## Note for the coordinator (not a decision)
 
 "Issue 552 is closed and its stage 4 was on hold. Two stage 4 plans and one stage 4 request in `.dev/tasks/to-do/` still check text inside `skill_template.md`, and their check for the review cap already fails today. Issue 1583 leaves them as they are. If you want stage 4 revived, say so and it gets its own issue; otherwise no answer is needed."
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t8-no-note.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t8-no-note.log
new file mode 100644
index 000000000..c20f9e7c9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t8-no-note.log
@@ -0,0 +1,5 @@
+decision 2 answer: no (owner-decisions.md)
+git diff --stat -- CHANGELOG.md: []
+git diff -- v6.1.0.md and agent-dispositions.md: []
+CHANGELOG.md key in scan map: 0
+======================= 1 passed, 56 deselected in 0.79s =======================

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
