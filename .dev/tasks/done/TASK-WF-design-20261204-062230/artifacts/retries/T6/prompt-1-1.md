b42138633b53b74d1dcd79a28aa3c80d2ea6b717
Review one task for spec compliance.

Task brief: ## Task 6: Add the drift guard and the watcher-prompt test to `tests/skills/test_issue_prepare.py`

Depends on: Task 3

In `tests/skills/test_issue_prepare.py` add source section 8 cases 15 and 16. Drift guard: the helper's mutation text equals `complete.MOVE_MUTATION`; the helper's items query contains `fieldValueByName(name: "Status")` and `fieldValueByName(name: "Pipeline")` as `github.PROJECT_ITEMS_QUERY` does (`src/superclaude/cli/issue_watch/github.py:111`); the helper's approval projection contains `predicates.APPROVAL_FIELD_NAME` and `predicates.APPROVAL_FIELD_VALUE` (`src/superclaude/cli/issue_watch/predicates.py:20,23`); the helper's level option names equal the non-None keys of `launch.PIPELINE_ARGS` (`src/superclaude/cli/issue_watch/launch.py:82`) and its Status option names equal the keys of `launch.STAGE_OF_STATUS` (`:55`) minus Implement plus `Ready` and `Backlog`. Watcher prompts: for every status and pipeline value `launch.build_claim_prompt` accepts (`launch.py:176`), the returned prompt plus ` --prepare` fails `launch.prompt_allowed` (`launch.py:48`), and `launch.prompt_allowed("/sc:issue --claim 9 --pipeline none --stage research --prepare")` is False.

Acceptance criteria:
T6.AC1: `uv run pytest tests/skills/test_issue_prepare.py -v` passes.
T6.AC2: Editing one character of the helper's mutation text, one level option name, or one Status option name makes the matching drift test fail (checked by a temporary edit, then reverted).
T6.AC3: The watcher-prompt test iterates every Status in `launch.STAGE_OF_STATUS` plus Ready and every key of `launch.PIPELINE_ARGS` that `build_claim_prompt` accepts.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: b42138633b53b74d1dcd79a28aa3c80d2ea6b717
Diff against the start snapshot: --- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -17,6 +17,7 @@
 import pytest
 
 from superclaude.cli.issue_pipeline import complete
+from superclaude.cli.issue_watch import github, launch, predicates
 
 _SCRIPT = (
     Path(__file__).resolve().parents[2]
@@ -645,3 +646,69 @@
     assert world.canary_served  # the fake did hand the text over
     assert CANARY not in "\n".join(lines)
     assert CANARY not in out.read_text()
+
+
+# --- drift guards: the helper's copies still equal the watcher's ------------------------
+
+
+def test_the_mutation_text_equals_the_one_project_writer():
+    assert ip.MOVE_MUTATION == complete.MOVE_MUTATION
+
+
+def test_the_items_query_reads_status_and_pipeline_as_the_watcher_does():
+    for name in ("Status", "Pipeline"):
+        phrase = f'fieldValueByName(name: "{name}")'
+        assert phrase in github.PROJECT_ITEMS_QUERY
+        assert phrase in ip.ITEMS_QUERY
+
+
+def test_the_approval_projection_uses_the_watchers_field_and_option():
+    name = json.dumps(predicates.APPROVAL_FIELD_NAME)
+    value = json.dumps(predicates.APPROVAL_FIELD_VALUE)
+    match = f".issue_field_name == {name} and .single_select_option.name == {value}"
+    assert ip.APPROVAL_FIELD_NAME == predicates.APPROVAL_FIELD_NAME
+    assert ip.APPROVAL_FIELD_VALUE == predicates.APPROVAL_FIELD_VALUE
+    assert match in ip.APPROVAL_JQ
+    assert match in github.REREAD_JQ
+
+
+def test_the_level_words_name_exactly_the_pipeline_options_the_watcher_reads():
+    watcher = {name for name in launch.PIPELINE_ARGS if name is not None}
+    assert set(ip.LEVEL_WORDS.values()) == watcher
+
+
+def test_the_status_words_are_the_acting_set_minus_implement_plus_backlog():
+    acting = (set(launch.STAGE_OF_STATUS) - {"Implement"}) | {launch.READY_STATUS}
+    assert set(ip.STATUS_WORDS.values()) == acting | {"Backlog"}
+
+
+# --- the watcher's closed prompt cannot carry the new flags ------------------------------
+
+
+def accepted_claim_prompts():
+    statuses = [*launch.STAGE_OF_STATUS, launch.READY_STATUS]
+    prompts = []
+    for status in statuses:
+        for (
+            pipeline
+        ) in launch.PIPELINE_ARGS:  # None, "None", Worktree, Full, Full Submit
+            try:
+                prompts.append(launch.build_claim_prompt(9, status, pipeline))
+            except ValueError:
+                continue  # a Ready claim with no Pipeline is never built
+    return prompts
+
+
+def test_every_watcher_prompt_stops_matching_once_the_flags_are_appended():
+    prompts = accepted_claim_prompts()
+    assert len(prompts) >= 20  # every Status with every level, minus Ready with none
+    for prompt in prompts:
+        assert launch.prompt_allowed(prompt)
+        assert not launch.prompt_allowed(prompt + " --prepare")
+        tail = " --prepare --prepare-status research --prepare-level full"
+        assert not launch.prompt_allowed(prompt + tail)
+
+
+def test_a_prepare_flag_on_a_stage_prompt_is_not_allowed():
+    prompt = "/sc:issue --claim 9 --pipeline none --stage research --prepare"
+    assert not launch.prompt_allowed(prompt)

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
