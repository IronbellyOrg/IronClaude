b4c7aaafe2241ce52f58eea747a7edaf15fe952c
Review one task for spec compliance.

Task brief: ## Task 6: Remove the two retired rows from the fixtures and the live tables

Depends on: Task 5, Task 1

Covers: REQ-1583001

First step, before any edit: record owner decision 1 in `./artifacts/owner-decisions.md` (the block holds the answer, the owner's quoted words, the channel and the date). Decision 1: may the two live tables `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml` be edited? Recommended yes; no means the byte-equality test `test_ej_fixtures_are_byte_copies_of_the_plan_tables` must be redesigned first and this plan stops. The answer needs the owner's own words (see Task 1). A block that cannot be written from the owner's words is not written: the executor ends its message with a `DECISION NEEDED:` line naming decision 1 and one line per answer saying what it would do, and edits nothing in this task.

Then delete the whole row `C-022` (the block at lines 144 to 151, `file: src/superclaude/templates/documents/skill_template.md`) from `tests/skills/fixtures/review_severity_cap_edits.yaml` and the whole row `S-097` (lines 159 to 166, the only row of the sweep table's `verdict` group) from `tests/skills/fixtures/review_severity_sweep_edits.yaml`. With the owner's yes, delete the same two blocks at the same lines from `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml`, keeping every other byte. In `tests/skills/test_review_severity_rule.py` change the asserted counts from 52 to 51 (`assert len(rows) == 52` in `test_e_every_cap_edits_row_holds`) and from 25 to 24 (`assert len(rows) == 25` in `test_j_every_sweep_edits_row_holds`), found by that text because Task 5 moved the lines; do not special-case the deleted file in `_failing_rows` and renumber no surviving row. The header block of the sweep fixture (lines 23 to 25) names the now empty `verdict` group; change it only if needed and then identically in the live table so byte equality holds. The stored `line:` values of the two rows (427; 883 and 884) are stale (the text sat at template lines 428 and 890 to 891) and disappear with the rows.

Acceptance criteria:
- T6.AC1: `./artifacts/owner-decisions.md` holds the decision 1 block with the answer yes, the owner's quoted words, the channel and the date, before any row is removed.
- T6.AC2: `grep -c "^  - id:" tests/skills/fixtures/review_severity_cap_edits.yaml` prints 51 and the same on the sweep fixture prints 24; the surviving rows are unchanged (`git diff` of each fixture shows exactly one 8-line row block removed, plus the header line only if it was needed).
- T6.AC3: `cmp tests/skills/fixtures/review_severity_cap_edits.yaml .dev/review-severity-rule/cap-edits.yaml` and the same for the sweep pair print nothing, with both live tables present, so the fixtures and tables reflect the decision and the equality test keeps its meaning.
- T6.AC4: `uv run pytest tests/skills/test_review_severity_rule.py -k "test_c_ or test_d_ or test_e_ or test_j_ or test_ej_" -q` passes with the counts 51 and 24; the summary is saved in `./artifacts/t6-tables.log`.
- T6.AC5: No file of the `.dev/review-severity-rule/` folder other than the two live tables changes; `git diff --stat` for that folder lists only those two files.
(AC ids: T6.AC1 to T6.AC5; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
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
Start sha: b4c7aaafe2241ce52f58eea747a7edaf15fe952c
Diff against the start snapshot: diff --git a/.dev/review-severity-rule/cap-edits.yaml b/.dev/review-severity-rule/cap-edits.yaml
index ab1285c60..6967c2224 100644
--- a/.dev/review-severity-rule/cap-edits.yaml
+++ b/.dev/review-severity-rule/cap-edits.yaml
@@ -141,14 +141,6 @@ rows:
     new: "N+3. **Maximum 3 fix cycles** — After 3 fix cycles (4 reviews), HALT and escalate to the user with the open blocking findings."
     kind: both
     occurrences: 1
-  - id: C-022
-    file: src/superclaude/templates/documents/skill_template.md
-    line: 427
-    group: templates
-    old: "in parallel, max 2 fix cycles, partitioning >6 files."
-    new: "in parallel, max 3 fix cycles, partitioning >6 files."
-    kind: cap
-    occurrences: 1
   - id: C-023
     file: src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md
     line: 102
diff --git a/.dev/review-severity-rule/sweep-edits.yaml b/.dev/review-severity-rule/sweep-edits.yaml
index c5b80e995..6e35ba962 100644
--- a/.dev/review-severity-rule/sweep-edits.yaml
+++ b/.dev/review-severity-rule/sweep-edits.yaml
@@ -156,14 +156,6 @@ rows:
     old: "with fidelity consolidated findings -- apply ALL fidelity fixes"
     new: "with the blocking fidelity consolidated findings (minor findings stay as notes) -- apply ALL blocking fidelity fixes"
     occurrences: 1
-  - id: S-097
-    file: src/superclaude/templates/documents/skill_template.md
-    lines: [883, 884]
-    group: verdict
-    finding: B3-07
-    old: "- PASS: All synth files meet quality standards\n- FAIL: Issues found (list with specific fixes, note which were fixed in-place)"
-    new: "- PASS: All synth files meet quality standards (MINOR issues, if any, listed as notes)\n- FAIL: Blocking issues found (list with specific fixes, note which were fixed in-place); MINOR issues alone are listed as notes and do not fail"
-    occurrences: 1
   - id: S-111
     file: src/superclaude/agents/rf-qa.md
     line: 391
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
index 2cbbf0ae3..a411aec58 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/owner-decisions.md
@@ -13,6 +13,15 @@ Decisions 1 and 2 are recorded by Task 6 and Task 8, each as the first step of t
 - What was checked directly (read only, issue 1572 work was not touched): issue 1572 is open, assigned to clayphi, label enhancement; its body proposes a new skill under `src/superclaude/skills/`; no pull request is linked, origin has no branch for it, and this checkout holds no skill creator source. Source of the skill creator was therefore not read. The brainstorm found no source caller of the starter (`./source.md` section 1).
 - Open risk, kept honest: if clayphi's unpushed work loads, copies or names the starter, it breaks after this change merges. The remedy is on that issue, not in this plan.
 
+## Decision 1: edit the two live tables (recorded by Task 6)
+
+- Question: may the two live tables `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml` be edited?
+- Answer: yes, update both.
+- Owner's words, quoted: "3 ii) update those two internal lists"
+- Channel: chat, relayed by the Orca coordinator of this run in a message to this session.
+- Date: 2026-12-22.
+- Scope: delete the same two row blocks (`C-022` and `S-097`) from the two live tables as from the two fixtures, keeping every other byte, so the byte-equality test keeps its meaning.
+
 ## Note for the coordinator (not a decision)
 
 "Issue 552 is closed and its stage 4 was on hold. Two stage 4 plans and one stage 4 request in `.dev/tasks/to-do/` still check text inside `skill_template.md`, and their check for the review cap already fails today. Issue 1583 leaves them as they are. If you want stage 4 revived, say so and it gets its own issue; otherwise no answer is needed."
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t6-tables.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t6-tables.log
new file mode 100644
index 000000000..2fad96023
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t6-tables.log
@@ -0,0 +1 @@
+====================== 26 passed, 31 deselected in 0.21s =======================
diff --git a/tests/skills/fixtures/review_severity_cap_edits.yaml b/tests/skills/fixtures/review_severity_cap_edits.yaml
index ab1285c60..6967c2224 100644
--- a/tests/skills/fixtures/review_severity_cap_edits.yaml
+++ b/tests/skills/fixtures/review_severity_cap_edits.yaml
@@ -141,14 +141,6 @@ rows:
     new: "N+3. **Maximum 3 fix cycles** — After 3 fix cycles (4 reviews), HALT and escalate to the user with the open blocking findings."
     kind: both
     occurrences: 1
-  - id: C-022
-    file: src/superclaude/templates/documents/skill_template.md
-    line: 427
-    group: templates
-    old: "in parallel, max 2 fix cycles, partitioning >6 files."
-    new: "in parallel, max 3 fix cycles, partitioning >6 files."
-    kind: cap
-    occurrences: 1
   - id: C-023
     file: src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md
     line: 102
diff --git a/tests/skills/fixtures/review_severity_sweep_edits.yaml b/tests/skills/fixtures/review_severity_sweep_edits.yaml
index c5b80e995..6e35ba962 100644
--- a/tests/skills/fixtures/review_severity_sweep_edits.yaml
+++ b/tests/skills/fixtures/review_severity_sweep_edits.yaml
@@ -156,14 +156,6 @@ rows:
     old: "with fidelity consolidated findings -- apply ALL fidelity fixes"
     new: "with the blocking fidelity consolidated findings (minor findings stay as notes) -- apply ALL blocking fidelity fixes"
     occurrences: 1
-  - id: S-097
-    file: src/superclaude/templates/documents/skill_template.md
-    lines: [883, 884]
-    group: verdict
-    finding: B3-07
-    old: "- PASS: All synth files meet quality standards\n- FAIL: Issues found (list with specific fixes, note which were fixed in-place)"
-    new: "- PASS: All synth files meet quality standards (MINOR issues, if any, listed as notes)\n- FAIL: Blocking issues found (list with specific fixes, note which were fixed in-place); MINOR issues alone are listed as notes and do not fail"
-    occurrences: 1
   - id: S-111
     file: src/superclaude/agents/rf-qa.md
     line: 391
diff --git a/tests/skills/test_review_severity_rule.py b/tests/skills/test_review_severity_rule.py
index 623e6daa7..7894e4600 100644
--- a/tests/skills/test_review_severity_rule.py
+++ b/tests/skills/test_review_severity_rule.py
@@ -288,14 +288,14 @@ def _failing_rows(fixture: str) -> list[str]:
 
 def test_e_every_cap_edits_row_holds():
     rows = _rows("review_severity_cap_edits.yaml")
-    assert len(rows) == 52
+    assert len(rows) == 51
     bad = _failing_rows("review_severity_cap_edits.yaml")
     assert not bad, "cap-edits rows not applied:\n" + "\n".join(bad)
 
 
 def test_j_every_sweep_edits_row_holds():
     rows = _rows("review_severity_sweep_edits.yaml")
-    assert len(rows) == 25
+    assert len(rows) == 24
     bad = _failing_rows("review_severity_sweep_edits.yaml")
     assert not bad, "sweep-edits rows not applied:\n" + "\n".join(bad)
 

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
