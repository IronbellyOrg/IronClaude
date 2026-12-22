e577e3e366dd313c2958d7c43d0ad2ee9400f923
Review one task for spec compliance.

Task brief: ## Task 7: Update the developer guide for the new carrier set and the new scan

Depends on: Task 3, Task 6

Covers: REQ-1583002

In `docs/developer-guide/review-severity-rule.md` make these edits and no other. Line 65: "Eleven tracked files" to "Ten tracked files", "six of them also carry S5" to "five of them also carry S5", "the QA agent and skill templates" to "the QA agent template". Line 74: the table cell "rf-qa, rf-qa-qualitative agents; QA and skill templates; both MDTM templates" to "rf-qa, rf-qa-qualitative agents; QA agent template; both MDTM templates". Line 99: "eleven-file set" to "ten-file set". Line 101: "52 cap-edit or 25 sweep-edit rows" to "51 cap-edit or 24 sweep-edit rows" and "`len(rows) == 52` and `== 25`" to "`len(rows) == 51` and `== 24`". Line 103: delete the row (g). After the last check row add a row (l): a tracked file naming the retired starter without an explained key, or a fixture or live table naming it, checked by `test_retired_template_names_only_in_history`. Line 115: cite the ten-file set by the symbols `S1_S3_FILES` and `S5_FILES` in `test_review_severity_rule.py` instead of a line range. Line 114 stays as it is (`:69-75`, valid because nothing is inserted above line 75 of the module). Name the retired starter in words in the guide; do not write its file name there.

Acceptance criteria:
- T7.AC1: `grep -n -i "eleven\|skill templates\|len(rows) == 52" docs/developer-guide/review-severity-rule.md` prints nothing, and the guide describes ten carriers, five stricter-rule carriers, 51 and 24 rows and no check (g).
- T7.AC2: The new row (l) names `test_retired_template_names_only_in_history`; the guide holds no literal `skill_template.md` (`git grep -l -F skill_template.md -- docs/developer-guide/review-severity-rule.md` prints nothing), so the references are resolved by the decision, not left as live callers.
- T7.AC3: `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` now passes (the guide was the last unexplained hit besides the optional changelog), summary saved in `./artifacts/t7-scan-green.log`.
- T7.AC4: Line 114 of the guide still reads `test_review_severity_rule.py:69-75`, and lines 69 to 75 of that module still hold the `S_OPENINGS` tuple it cites (the function `canonical_rule_bullets` sits at lines 78 to 96, outside that range).
(AC ids: T7.AC1 to T7.AC4; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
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
Start sha: e577e3e366dd313c2958d7c43d0ad2ee9400f923
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t7-scan-green.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t7-scan-green.log
new file mode 100644
index 000000000..04af1acfb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t7-scan-green.log
@@ -0,0 +1 @@
+======================= 1 passed, 56 deselected in 0.77s =======================
diff --git a/docs/developer-guide/review-severity-rule.md b/docs/developer-guide/review-severity-rule.md
index f997a6b2c..6a2cab7aa 100644
--- a/docs/developer-guide/review-severity-rule.md
+++ b/docs/developer-guide/review-severity-rule.md
@@ -62,7 +62,7 @@ Decision R1 (`DECISIONS.md:17`) only replaced a stalled worker during the implem
 - **Output style.** `superclaude install` copies `src/superclaude/output-styles/` to `~/.claude/output-styles/` (`install_output_styles` in `src/superclaude/cli/install_user_setup.py`). A plain install keeps a file that already exists and names it when it differs from the shipped one; `--force` saves a differing file as `<name>.bak.<UTC time>` and then replaces it (`_copy_tree` in `install_user_setup.py`, `backup_if_differs` in `install_keep.py`). An existing installation therefore gets the current rule only after `superclaude install --force`.
 - **SubagentStart hook.** `src/superclaude/hooks/hooks.json:169-177` registers `node "$HOME/.claude/hooks/pragmatic-subagent.js"` (timeout 5 s) on SubagentStart, and `install_hooks.py:66-68` installs the script. The script reads `~/.claude/output-styles/pragmatic-helper.md`, the helper version generated from marked sections of `pragmatic.md` (at most 9,600 characters, because Claude Code cuts hook text over 10,000 characters to a 2,000-character preview), strips its frontmatter and returns it as `additionalContext` prefixed with `PRAGMATIC MODE ACTIVE` (`src/superclaude/hooks/scripts/pragmatic-subagent.js:7-18`). Main sessions keep loading the full `pragmatic.md` through the `outputStyle` setting. The helper version does not carry S1-S5, so a subagent does not get these rules from this hook.
 - **Failure mode.** If the helper style file (`pragmatic-helper.md`) is missing or unreadable, the script writes `Failed to load Pragmatic instructions from <path>` to stderr and exits 1 (`pragmatic-subagent.js:19-21`); the subagent then starts without the rule. The hook needs `node` on `PATH` (`install_hooks.py:67`).
-- **Copies in primitives.** Eleven tracked files carry S1-S3 word for word, and six of them also carry S5, so the rule holds where a primitive is read without the hook (for example by a CLI pipeline): `rf-qa.md`, `rf-qa-qualitative.md`, the QA agent and skill templates, both MDTM task templates, four legacy QA rule prompts, and (added after 5.0.0) `reflect-reviewer.md`, whose grade bullets a separate test pins (`test_c_s1_s3_copied_verbatim` and `test_c_reflect_reviewer_grade_bullets_pinned` in `tests/skills/test_review_severity_rule.py`).
+- **Copies in primitives.** Ten tracked files carry S1-S3 word for word, and five of them also carry S5, so the rule holds where a primitive is read without the hook (for example by a CLI pipeline): `rf-qa.md`, `rf-qa-qualitative.md`, the QA agent template, both MDTM task templates, four legacy QA rule prompts, and (added after 5.0.0) `reflect-reviewer.md`, whose grade bullets a separate test pins (`test_c_s1_s3_copied_verbatim` and `test_c_reflect_reviewer_grade_bullets_pinned` in `tests/skills/test_review_severity_rule.py`).
 
 ## Where the rule applies
 
@@ -71,7 +71,7 @@ The 5.0.0 changelog lists the scope (`CHANGELOG.md`, `[5.0.0]` section, sub-head
 | Area | What changed | Where to look |
 |---|---|---|
 | Pragmatic output style | S1-S5 replace "any issue of ANY severity fails" | `src/superclaude/output-styles/pragmatic.md:318-322` |
-| rf-qa, rf-qa-qualitative agents; QA and skill templates; both MDTM templates | PASS allows minor findings as notes; FAIL needs a blocking finding; fix agents receive, apply and recheck blocking findings only | `CHANGELOG.md` (same sub-heading, the bullet that starts "The rf-qa, rf-qa-qualitative"); copies pinned by `test_c_s1_s3_copied_verbatim` |
+| rf-qa, rf-qa-qualitative agents; QA agent template; both MDTM templates | PASS allows minor findings as notes; FAIL needs a blocking finding; fix agents receive, apply and recheck blocking findings only | `CHANGELOG.md` (same sub-heading, the bullet that starts "The rf-qa, rf-qa-qualitative"); copies pinned by `test_c_s1_s3_copied_verbatim` |
 | At-cap behaviour everywhere | HALT and escalate the open blocking findings instead of turning them into Open Questions and proceeding | `CHANGELOG.md` (same sub-heading, the bullet that starts "At the cap") |
 
 ## The `/sc:implement` exception
@@ -96,14 +96,14 @@ uv run pytest tests/skills/test_review_severity_rule.py -v
 |---|---|---|
 | (b) canonical bullets | S1-S5 missing, out of order, or not directly after the binary-verdict bullet in `pragmatic.md` | `test_b_canonical_bullets_follow_binary_verdict_bullet` (uses `canonical_rule_bullets`) |
 | (a) any-severity wording | Phrases such as "any issue of any severity", "regardless of severity", "must still be fixed" in `src/`, `plugins/`, `commands/`, `agents/` | `test_a_no_any_severity_wording_in_tracked_primitives` |
-| (c) copies | S1-S3 (and S5 where required) not verbatim in the eleven-file set; the `reflect-reviewer.md` grade bullets missing | `test_c_s1_s3_copied_verbatim`, `test_c_reflect_reviewer_grade_bullets_pinned` |
+| (c) copies | S1-S3 (and S5 where required) not verbatim in the ten-file set; the `reflect-reviewer.md` grade bullets missing | `test_c_s1_s3_copied_verbatim`, `test_c_reflect_reviewer_grade_bullets_pinned` |
 | (d) cap text | The canonical cap text or the at-cap HALT clause missing | `test_d_canonical_cap_text_in_style`, `test_d_at_cap_clause_present_where_cap_rows_add_it` |
-| (e), (j) edit tables | Any of the 52 cap-edit or 25 sweep-edit rows (counted by their `old:` keys; the test asserts `len(rows) == 52` and `== 25`; fixtures in `tests/skills/fixtures/review_severity_cap_edits.yaml` and `review_severity_sweep_edits.yaml`) not applied | `test_e_every_cap_edits_row_holds`, `test_j_every_sweep_edits_row_holds` |
+| (e), (j) edit tables | Any of the 51 cap-edit or 24 sweep-edit rows (counted by their `old:` keys; the test asserts `len(rows) == 51` and `== 24`; fixtures in `tests/skills/fixtures/review_severity_cap_edits.yaml` and `review_severity_sweep_edits.yaml`) not applied | `test_e_every_cap_edits_row_holds`, `test_j_every_sweep_edits_row_holds` |
 | (f) old caps | A review-loop cap above 3 ("Max 4 fix cycles", "after 4 failed cycles", ...: the pattern matches 4 to 9) outside `sc-implement-protocol`; the allowlist `CAP_REGRESSION_ALLOW` is empty | `test_f_no_old_cap_numbers_outside_implement_protocol` |
-| (g) verdict suffixes | "Only PASS or FAIL, no conditional pass." removed from the skill template (`src/superclaude/templates/documents/skill_template.md`, the only file the test lists) | `test_g_no_conditional_pass_kept` |
 | (h) plugin twins | `plugins/superclaude/skills/sc-implement-protocol/` not byte-equal to `src/` | `test_h_implement_protocol_plugin_twins_byte_equal` |
 | (i) site sweep | Old fix-loop wordings ("If findings exist", "logged for human review", ...) that would send minor findings to a fix pass | `test_i_no_swept_wording_in_tracked_primitives` |
 | (k) zero tolerance | "zero tolerance" without a qualifier such as fabrication, verification or blocking | `test_k_zero_tolerance_only_with_a_qualifier` |
+| (l) retired starter | A tracked file names the retired skill starter without an explained key in the history map, or a fixture or live edit table names it | `test_retired_template_names_only_in_history` |
 
 ## Open questions
 
@@ -112,7 +112,7 @@ There are no open questions at tag `v6.4.0`. One earlier item is resolved: the `
 ## Changing the rule
 
 1. Edit S1-S5 in `src/superclaude/output-styles/pragmatic.md` and keep each bullet's opening phrase, which the guard test checks (`test_review_severity_rule.py:69-75`).
-2. Update the copies in the eleven-file set (`test_review_severity_rule.py:181-193`), and the edit-table fixtures if a pinned row changes.
+2. Update the copies in the ten-file set (`S1_S3_FILES` and `S5_FILES` in `test_review_severity_rule.py`), and the edit-table fixtures if a pinned row changes.
 3. A new review loop in any primitive states blocking versus minor, caps at 3 fix cycles, and HALTs with the open blocking findings at the cap. A protocol that needs its own severity model says so explicitly, as `/sc:implement` does (`qa.md:93`).
 4. Run `make sync-dev`, `make verify-sync` and `uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_implement_severity_static.py -v`.
 5. Existing installations pick up a changed style only after `superclaude install --force` (see [How the rule reaches every agent](#how-the-rule-reaches-every-agent)).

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
