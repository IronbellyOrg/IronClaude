705d73dea535aabaaa002123d30d24845cff4ec0
Review one task for spec compliance.

Task brief: ## Task 6: Update the stoprule drift test for the new section

Depends on: Task 5

Edit `tests/skills/test_spec_panel_stoprule.py`:

- In `INSERTED_AFTER_TITLE`, replace the last tuple (`("startswith", "This variant deliberately has no `## Unattended mode` section")`) with the exact new Activation sentence written in Task 1.
- Teach `expected_lines` and `drift` the two new insertions: the third Usage line directly after `SECOND_USAGE` (exact string from Task 1), and the `## Unattended mode` block directly before the base line `## Boundaries` (line 449 of the pinned base fixture). The block rule pins every line of the block exactly (a list of the exact lines, or a pinned sha256 of the block text together with the exact heading line); a list of `startswith` prefixes is not enough, because it lets a changed word after the prefix pass.
- Replace `test_variant_has_no_unattended_mode` with `test_variant_has_one_unattended_mode_section`: exactly one `^## Unattended mode\s*$` line, located before `## Boundaries`, and every line containing `--unattended` is either the Activation sentence, the third Usage line or inside the section.
- Keep `test_base_fixture_is_the_472_line_arm_b_file` (the base fixture has no such section and stays byte-identical) and `test_no_new_src_superclaude_paths`.
- Add mutation cases to `test_drift_check_catches_a_changed_inherited_line` or a sibling test: a changed word inside the section, the section duplicated, the section moved after `## Boundaries`, and the third Usage line removed each make `drift(...)` non-empty.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` passes with the edited command file, and a test inside the file shows that the pre-edit command text (rebuilt from the base fixture plus the old Activation sentence) makes `drift` non-empty.
- All ten existing mutation cases (a) to (j) still pass unchanged.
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
Start sha: 705d73dea535aabaaa002123d30d24845cff4ec0
Diff against the start snapshot: diff --git a/tests/skills/test_spec_panel_stoprule.py b/tests/skills/test_spec_panel_stoprule.py
index ff4270f9f..1ce9273c9 100644
--- a/tests/skills/test_spec_panel_stoprule.py
+++ b/tests/skills/test_spec_panel_stoprule.py
@@ -39,6 +39,42 @@ def review_loop_bullets(body):
 # Planned edits are allowed only at these base line numbers (1-based, in the pinned base
 # fixture); the same text anywhere else is drift. Every other base line must appear at its
 # shifted position in the variant, byte for byte.
+# Issue 734: the variant gains an unattended mode. Three insertions, all keyed by base line number:
+# the Activation sentence below, a third Usage line after SECOND_USAGE, and UNATTENDED_BLOCK
+# directly before the base line `## Boundaries`. Every line of the block is pinned exactly.
+ACTIVATION_UNATTENDED = (
+    "Under `--unattended` this command runs as a worker and applies the "
+    "`## Unattended mode` section below; its base is the 472-line Arm B `spec-panel.md`."
+)
+OLD_ACTIVATION = (
+    "This variant deliberately has no `## Unattended mode` section and does not accept "
+    "`--unattended`; its base is the 472-line Arm B `spec-panel.md`."
+)
+THIRD_USAGE = (
+    "/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> "
+    "[--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] "
+    '[--experts "name1,name2"]'
+)
+BOUNDARIES_BASE_LINE = (
+    449  # the base line `## Boundaries`; the block goes directly before it
+)
+UNATTENDED_BLOCK = (
+    "## Unattended mode",
+    "",
+    "The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:spec-panel-stoprule` resolves itself.",
+    "",
+    "- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.",
+    "- **Report directory.** `--report-dir <dir>` only, with the WC-4 refusal printed in chat only when it is missing; a directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, one that cannot be created or written, and one that already holds a `return-contract.yaml` or a review report, counts as no usable report directory; the attended `--output <file>` is refused under `--unattended`.",
+    "- **Input and flags.** The specification is one readable `@file` (inline content is refused); `--mode critique` is required and `--mode socratic`, `--mode discussion` or a missing `--mode` is refused before any work with a `failed` contract naming the flag in `reason`; `--improve` is refused; `--re-review <prior report>` and `--baseline <saved copy>` pass through, both or neither; one without the other is refused before any work with a `failed` contract naming the missing flag in `reason`.",
+    "- **Contract.** `<report-dir>/return-contract.yaml` on every outcome with the WC-4 worker fields; `report_path` is `<report-dir>/spec-panel-stoprule-report.md`; `artifacts` lists the specification snapshot, the reply files, the revised copy with its disposition file and the WC-15 handoff files, and paths git ignores are left out (WC-4); a `stoprule:` mapping carries `verdict`, `reason`, `review`, `cap`, `confirmed`, `unconfirmed`, `open_ids`, `spec12`, `check_exit` and `revised_copy`, read from the report's last sentinel line and from `stoprule.py` output and never typed from memory.",
+    "- **Status.** Checked first, exit 5, `check` exit 6, reason `incomplete` or `unconfirmed` above 0 is `failed`; then PASS with `check` exit 0 is `succeeded`; FAIL at review 1 or 2 is `blocked` with finding ids and counts (never finding text) in `blocked_question`; FAIL at review 3 is `blocked` naming `## Escalation to the user`; `begin` exit 4 is `blocked` and never starts a review; the full table is in the protocol skill.",
+    "- **Gates.** None; no question is asked, and Behavioral Flow steps 6 to 6d do not run.",
+    "- **Independence.** The review worker is a Task of its own, never the Task that wrote the plan and never the Task that builds it; the Reviser edits only a copy under `<report-dir>/revised/`; the input plan bytes are never changed; the blind graders never see who wrote the plan.",
+    "- **Nested invocations.** None; the protocol skill is this command's own activation, and the graders, the auditor and the Reviser are Agent-tool subagents, not `/sc:` commands.",
+    "- **Outward actions.** It stages, commits and pushes nothing; it writes only inside the report directory.",
+    "",
+)
+
 RENAMED = {10, 22, 408, 411, 414, 417, 420}  # title, Usage, Examples
 AFTER_TITLE = 10
 INSERTED_AFTER_TITLE = (
@@ -49,7 +85,7 @@ INSERTED_AFTER_TITLE = (
     "",
     ("startswith", "If the skill is missing at both "),
     "",
-    ("startswith", "This variant deliberately has no `## Unattended mode` section"),
+    ACTIVATION_UNATTENDED,
 )
 BULLETS_2_TO_6 = dict(
     zip(
@@ -91,6 +127,9 @@ def expected_lines(base_text):
     base = base_text.split("\n")
     out = []
     for n, line in enumerate(base, start=1):
+        if n == BOUNDARIES_BASE_LINE:
+            assert line == "## Boundaries", f"base line {n} is not `## Boundaries`"
+            out.extend(UNATTENDED_BLOCK)
         if n == 2:
             out.append("name: spec-panel-stoprule")
         elif n == 3:
@@ -148,6 +187,7 @@ def expected_lines(base_text):
             out.append(line)
         if n == USAGE_AFTER:
             out.append(SECOND_USAGE)
+            out.append(THIRD_USAGE)
         if n == TDD_LINE:
             out.append(TARGET_RELEASE_SENTENCE)
         if n == AFTER_TITLE:
@@ -245,17 +285,43 @@ def test_new_wording_is_present():
         assert line.endswith(RULE) and "**MAJOR** severity minimum" not in line
 
 
-def test_variant_has_no_unattended_mode():
+def test_variant_has_one_unattended_mode_section():
     body = text(VARIANT)
-    assert not re.search(r"^## Unattended mode", body, re.M)
-    lines = [ln for ln in body.splitlines() if "--unattended" in ln]
-    assert len(lines) == 1 and "does not accept `--unattended`" in lines[0]
+    lines = body.splitlines()
+    headings = [
+        n for n, ln in enumerate(lines) if re.match(r"^## Unattended mode\s*$", ln)
+    ]
+    assert len(headings) == 1
+    assert headings[0] < lines.index("## Boundaries")
+    allowed = {ACTIVATION_UNATTENDED, THIRD_USAGE, *UNATTENDED_BLOCK}
+    stray = [ln for ln in lines if "--unattended" in ln and ln not in allowed]
+    assert stray == []
+    assert OLD_ACTIVATION not in body
 
 
 def test_variant_equals_the_base_outside_the_replaced_blocks():
     assert drift(text(VARIANT), text(BASE)) == []
 
 
+def test_the_pre_edit_command_text_drifts():
+    """Rebuild the command as it was before issue 734 (the old Activation sentence, no third
+    Usage line, no section): the drift check must report it."""
+    block = "\n".join(UNATTENDED_BLOCK) + "\n"
+    body = text(VARIANT)
+    assert (
+        ACTIVATION_UNATTENDED in body and THIRD_USAGE + "\n" in body and block in body
+    )
+    pre_edit = (
+        body.replace(ACTIVATION_UNATTENDED, OLD_ACTIVATION, 1)
+        .replace(THIRD_USAGE + "\n", "", 1)
+        .replace(block, "", 1)
+    )
+    assert OLD_ACTIVATION in pre_edit and "## Unattended mode" not in pre_edit.replace(
+        OLD_ACTIVATION, ""
+    )
+    assert drift(pre_edit, text(BASE)) != []
+
+
 ANCHOR = "## Integration Patterns\n"
 
 
@@ -290,12 +356,25 @@ ANCHOR = "## Integration Patterns\n"
             "(experimental variant: computed review-loop verdict)",
             "(experimental variant)",
         ),  # (j) frontmatter wording
+        (
+            "It applies only when `--unattended` is a standalone",
+            "It applies only if `--unattended` is a standalone",
+        ),  # (k) a changed word inside the Unattended mode section
+        ("section-duplicated", None),  # (l) the section copied once more
+        ("section-moved", None),  # (m) the section moved after `## Boundaries`
+        (THIRD_USAGE + "\n", ""),  # (n) the third Usage line removed
     ],
 )
 def test_drift_check_catches_a_changed_inherited_line(tmp_path, case):
     body = text(VARIANT)
     old, new = case
-    if old == "bullet8":
+    block = "\n".join(UNATTENDED_BLOCK) + "\n"
+    if old == "section-duplicated":
+        old, new = block, block + block
+    elif old == "section-moved":
+        old = new = ANCHOR  # identity replace: the move is made on `body` itself
+        body = body.replace(block, "", 1) + "\n" + block
+    elif old == "bullet8":
         old, new = ANCHOR, ANCHOR + "\n" + review_loop_bullets(body)[7] + "\n"
     elif old == "skill-missing":
         line = next(

Implementer check results: uv run pytest tests/skills/test_spec_panel_stoprule.py -q: 29 passed (24 existing tests plus 5 new: mutation cases k, l, m, n and the pre-edit test; the old test_variant_has_no_unattended_mode is replaced by test_variant_has_one_unattended_mode_section). ruff check and ruff format --check pass on the file.

Codegraph context: index_state: fresh; checked_at: 2026-12-14T13:19:01Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b: changed symbols expected_lines, drift, INSERTED_AFTER_TITLE and the renamed test; dependents are only inside this test file (grep for expected_lines and drift found no other test file importing them).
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
