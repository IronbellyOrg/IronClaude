4c843a67134cb1662c2ae57ed778ca1a7e38924c
Review one task for spec compliance.

Task brief: ## Task 8: Update `tests/commands/test_issue_command.py` for the new flags and the version

Depends on: Task 7

Edit `tests/commands/test_issue_command.py` (source section 8, pins in the existing files). Rename and update `test_st3_version_is_1_1_0` (`:82`) to expect `"1.2.0"`. Update `test_st1_options_table_lists_exactly_the_eight_flags` (`:86`) to list eleven flags (add `--prepare`, `--prepare-status`, `--prepare-level`) and rename it. Add pins: the three flags in `argument-hint` and in the usage block; the `--prepare-status` row lists exactly backlog, research, spec, plan, debug, ready and the `--prepare-level` row lists none, worktree, full, full-submit (use a hyphen-aware regex, because `_options_rows` and the existing `[a-z]+` pattern do not match `full-submit`); each of the five STOP codes sits before `## Activation`; the `--pipeline` row text is unchanged; the Will and Will Not sentences of source section 3.1 are present and the old Will Not line is still present; a documented rule says `--claim --prepare` with an explicit `--pipeline worktree` or `full` stops with `E-PREPARE-PIPELINE-CLASH`.

Acceptance criteria:
T8.AC1: `uv run pytest tests/commands/test_issue_command.py -v` passes.
T8.AC2: Removing `E-PREPARE-PIPELINE-CLASH` from `src/superclaude/commands/issue.md` makes the new pin fail (temporary edit, then reverted).
T8.AC3: `test_st11_no_source_tree_path_in_the_command_file` in `tests/skills/test_issue_protocol.py` still passes.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 4c843a67134cb1662c2ae57ed778ca1a7e38924c
Diff against the start snapshot: --- a/tests/commands/test_issue_command.py
+++ b/tests/commands/test_issue_command.py
@@ -79,11 +79,11 @@
     assert "--submit" in fields["argument-hint"]
 
 
-def test_st3_version_is_1_1_0():
-    assert _frontmatter()["version"] == '"1.1.0"'
+def test_st3_version_is_1_2_0():
+    assert _frontmatter()["version"] == '"1.2.0"'
 
 
-def test_st1_options_table_lists_exactly_the_eight_flags():
+def test_st1_options_table_lists_exactly_the_eleven_flags():
     assert sorted(_options_rows()) == sorted(
         [
             "--claim",
@@ -94,6 +94,9 @@
             "--pipeline",
             "--submit",
             "--stage",
+            "--prepare",
+            "--prepare-status",
+            "--prepare-level",
         ]
     )
 
@@ -401,3 +404,121 @@
     copy.write_text(SKILL.read_text(encoding="utf-8").replace(trigger, "removed"))
     problems = agreement_problems(_text(), copy.read_text(encoding="utf-8"))
     assert problems == [f"SKILL.md lacks the trigger {trigger!r}"]
+
+
+# --- /sc:issue --prepare (issue 773, design section 3.1) -----------------------------
+
+PREPARE_GROUP = (
+    "[--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] "
+    "[--prepare-level <none|worktree|full|full-submit>]]"
+)
+PREPARE_STATUSES = ["backlog", "research", "spec", "plan", "debug", "ready"]
+PREPARE_LEVELS = ["none", "worktree", "full", "full-submit"]
+PREPARE_STOPS = (
+    "E-PREPARE-NEEDS-FLAG",
+    "E-PREPARE-STATUS-NOT-SETTABLE",
+    "E-PREPARE-READY-NEEDS-LEVEL",
+    "E-PREPARE-PIPELINE-CLASH",
+)
+PIPELINE_ROW_MEANING = (
+    "How far the coordinator-started agent goes. Omitted means the level is picked "
+    "from the issue: a bug or a simple or medium feature of 16 hours or less gets "
+    "`full`; a complex feature, a feature over 16 hours or an issue that cannot be "
+    "classified gets `worktree` (the rule is in the skill, `refs/claim.md`). "
+    "`worktree` and `full` create the worktree and write a handoff, and the "
+    "coordinator starts the agent in it; `none` creates no worktree and launches no "
+    "agent"
+)
+
+
+def _stop_rules() -> str:
+    text = _text()
+    stops = text.index("## STOP rules")
+    return text[stops : text.index("\n## ", stops + 1)]
+
+
+def test_prepare_flags_are_in_the_argument_hint_and_the_usage_block_for_both_modes():
+    hint = _frontmatter()["argument-hint"]
+    usage = _text().split("## Usage", 1)[1].split("## Options", 1)[0]
+    assert hint.count(PREPARE_GROUP) == 2
+    assert usage.count(PREPARE_GROUP) == 2
+    assert "--pipeline worktree|full|none" in hint  # the old text is kept
+
+
+def test_prepare_option_rows():
+    rows = _options_rows()
+    for flag in ("--prepare", "--prepare-status", "--prepare-level"):
+        assert rows[flag][1] == "both"
+    assert rows["--prepare"][2] == "off"
+    assert rows["--prepare"][3] == "no value"
+    assert rows["--prepare-status"][2] == rows["--prepare-level"][2] == "not requested"
+    status_values = re.findall(r"`([a-z-]+)`", rows["--prepare-status"][3])
+    level_values = re.findall(r"`([a-z-]+)`", rows["--prepare-level"][3])
+    assert status_values == PREPARE_STATUSES
+    assert level_values == PREPARE_LEVELS
+    assert "never sets `Approved`" in rows["--prepare"][4]
+    assert "It is not `--pipeline`" in rows["--prepare-level"][4]
+
+
+def test_the_pipeline_row_text_is_unchanged():
+    assert _options_rows()["--pipeline"][4] == PIPELINE_ROW_MEANING
+
+
+def test_prepare_stop_rules_follow_the_stage_rules_and_come_before_activation():
+    text = _text()
+    rules = _stop_rules()
+    assert text.index("## STOP rules") < text.index("## Activation")
+    stage_value = rules.index("A `--stage` value that is not")
+    needs_flag, not_settable, ready, clash = (rules.index(c) for c in PREPARE_STOPS)
+    usage_rule = rules.index("A `--prepare-status` or `--prepare-level` value outside")
+    assert stage_value < needs_flag < usage_rule < not_settable < ready < clash
+    assert '"--prepare-status and --prepare-level need --prepare"' in rules
+    assert '"a Ready issue with no Pipeline never starts"' in rules
+    assert "the watcher and the coordinator move the others" in rules
+
+
+def test_a_claim_with_prepare_and_an_explicit_worktree_or_full_pipeline_is_refused():
+    rule = next(
+        ln for ln in _stop_rules().splitlines() if "E-PREPARE-PIPELINE-CLASH" in ln
+    )
+    for token in ("`--claim --prepare`", "`--pipeline worktree`", "`--pipeline full`"):
+        assert token in rule
+    assert "`--submit`" in rule
+    assert "`--pipeline none` is accepted" in rule
+
+
+def test_prepare_examples_outputs_and_default_level_are_documented():
+    text = _text()
+    lines = text.splitlines()
+    for example in (
+        '/sc:issue --create "<description>" --mode feature --type cli --prepare '
+        "--prepare-status research --prepare-level worktree",
+        "/sc:issue --claim 773 --prepare --prepare-status research --prepare-level full",
+        "/sc:issue --claim 773 --prepare",
+    ):
+        assert example in lines
+    for mode in ("| claim |", "| create |"):
+        row = next(ln for ln in lines if ln.startswith(mode))
+        assert "`prepare.json`" in row
+    assert "With `--prepare` and no `--pipeline` the claim runs at level `none`" in text
+
+
+def test_prepare_boundaries_keep_every_old_will_not_line():
+    text = _text()
+    will = text.split("**Will:**", 1)[1].split("**Will Not:**", 1)[0]
+    will_not = text.split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
+    assert (
+        "- With `--prepare`: assign the issue, apply the watcher's trigger label"
+        in will
+    )
+    assert "set Status and Pipeline on the issue's existing live Project item" in will
+    assert "- Write any issue field other than Complexity.\n" in will_not
+    assert "- Create labels, issue types, issue fields, ClickUp tasks" in will_not
+    for phrase in (
+        "write the `Approved` field, record a grant row or any approval",
+        "add an issue to a Project",
+        "create a Project field or option",
+        "move a Status that is neither empty nor Backlog",
+        "set Status or Pipeline on an approved issue",
+    ):
+        assert phrase in will_not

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
