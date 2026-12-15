73d81140a53e77b212fe741fc95f4714e33e1403
Review one task for spec compliance.

Task brief: ## Task 7: Register the command in the worker contract tests

Depends on: Task 6

Edit `tests/skills/test_worker_contract.py`:

- Add `POST_P2_COMMANDS = ("spec-panel-stoprule",)` after `P2_COMMANDS` (line 1015) with a comment that it is the command converted after P2, and add its `UNATTENDED_EXPECT` entry: flags `["--mode critique", "--mode socratic", "--mode discussion", "--re-review", "--baseline"]`, phrases drawn from the Task 1 section (`spec-panel-stoprule-report.md`, `blocked_question`, `## Escalation to the user`, `<report-dir>/revised/`, `paths git ignores are left out (WC-4)`, `never changed`, the refusal wording for `--improve` and `--output`), and `nested: []`.
- `_check_p1_set` (line 2302): widen the upper bound to `set(commands) | set(P2_COMMANDS) | set(POST_P2_COMMANDS)`. `_check_p2_set` (line 2500): accept the post-P2 tuple, require `UNATTENDED_EXPECT` to equal P1 plus P2 plus post-P2, change the count assertion from 23 to 24 and its message, and add the post-P2 command files to the existence loop. Update `_P2_SET_DEFECTS` and the three tests that call `_check_p2_set` (`test_p2_command_set_is_complete`, `test_p2_set_check_fails_on_a_missing_extra_or_repeated_command`, `test_p2_set_check_fails_when_a_command_file_is_missing`) so every defect case still fails for the right reason, and add a defect case for a missing post-P2 entry.
- Add `test_post_p2_brief_row_and_bullet`: the table row for `/sc:spec-panel-stoprule` exists, exactly one bullet starts with "- From P2 ", the new post-P2 bullet exists once, and removing the row or the bullet from a copy of the contract text makes the check fail (same style as `test_p2_brief_check_fails_when_a_row_is_removed`).
- Add `test_post_p2_artifacts_wording`: the new command's section contains `paths git ignores are left out (WC-4)`; the existing F1 check (`:2731`) and `P2_GATES` (`:2604`) cover P2 commands only and stay unchanged.
- Update any pin of the old "13 rows" sentence found by grep in Task 3.
- `test_nested_lists_match_the_p2_nesting` and `EXPECTED_NESTING` stay unchanged because the new entry has no nested command.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_unattended_sections_match_the_listed_commands`, `test_every_write_verb_hit_is_classified` (no new classification entry is needed, or each new one has a one-line reason) and `test_classification_table_has_no_stale_entries`.
- `UNATTENDED_COMMANDS` has 24 members and contains `spec-panel-stoprule`.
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
Start sha: 73d81140a53e77b212fe741fc95f4714e33e1403
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 2c3a75ebd..6a6743f89 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -1025,6 +1025,9 @@ P2_COMMANDS = (
     "troubleshoot",
 )
 
+# The command converted after P2 (issue 734): the plan review loop, run as its own Task.
+POST_P2_COMMANDS = ("spec-panel-stoprule",)
+
 # command -> {"flags": tokens its section must contain (whole tokens),
 #             "phrases": further text it must contain,
 #             "nested": optional list of nested commands that receive --unattended}.
@@ -1247,6 +1250,26 @@ UNATTENDED_EXPECT: dict = {
         ],
         "nested": ["adversarial", "workflow", "impact"],
     },
+    "spec-panel-stoprule": {
+        "flags": [
+            "--mode critique",
+            "--mode socratic",
+            "--mode discussion",
+            "--re-review",
+            "--baseline",
+        ],
+        "phrases": [
+            "spec-panel-stoprule-report.md",
+            "blocked_question",
+            "## Escalation to the user",
+            "<report-dir>/revised/",
+            "paths git ignores are left out (WC-4)",
+            "never changed",
+            "`--improve` is refused",
+            "the attended `--output <file>` is refused under `--unattended`",
+        ],
+        "nested": [],
+    },
 }
 
 # Commands with an `## Unattended mode` section after P2 (./source.md section 6
@@ -2303,8 +2326,9 @@ def _check_p1_set(commands, expect) -> None:
     assert len(commands) == 13, f"P1 lists {len(commands)} commands, not 13"
     assert len(set(commands)) == 13, "P1_COMMANDS has a duplicate"
     # The P2 entries arrive one task at a time, so `expect` may also hold any of
-    # P2_COMMANDS; a name outside both sets, or a missing P1 name, fails.
-    assert set(commands) <= set(expect) <= set(commands) | set(P2_COMMANDS), (
+    # P2_COMMANDS or POST_P2_COMMANDS; a name outside these sets, or a missing P1 name, fails.
+    allowed = set(commands) | set(P2_COMMANDS) | set(POST_P2_COMMANDS)
+    assert set(commands) <= set(expect) <= allowed, (
         f"UNATTENDED_EXPECT and P1_COMMANDS differ: {sorted(set(expect) ^ set(commands))}"
     )
 
@@ -2497,21 +2521,25 @@ def test_nested_lists_match_the_p2_nesting():
 # --- the full P2 set, the nested pin, the gate sentences, the F1 clause (AC-2.1) ---
 
 
-def _check_p2_set(p1, p2, expect) -> None:
+def _check_p2_set(p1, p2, expect, post=POST_P2_COMMANDS) -> None:
     assert len(p2) == 10, f"P2 lists {len(p2)} commands, not 10"
     assert len(set(p2)) == 10, "P2_COMMANDS has a duplicate"
     assert set(p1).isdisjoint(p2), f"P1 and P2 share {sorted(set(p1) & set(p2))}"
-    both = set(p1) | set(p2)
+    assert len(post) == 1 and len(set(post)) == 1, "POST_P2_COMMANDS is not one command"
+    assert set(post).isdisjoint(set(p1) | set(p2)), "POST_P2_COMMANDS repeats P1 or P2"
+    both = set(p1) | set(p2) | set(post)
     assert set(expect) == both, (
-        f"UNATTENDED_EXPECT differs from P1 + P2: {sorted(set(expect) ^ both)}"
+        f"UNATTENDED_EXPECT differs from P1 + P2 + post-P2: {sorted(set(expect) ^ both)}"
     )
-    assert len(expect) == 23, f"UNATTENDED_EXPECT has {len(expect)} entries, not 23"
-    for name in (*p1, *p2):
+    assert len(expect) == 24, f"UNATTENDED_EXPECT has {len(expect)} entries, not 24"
+    for name in (*p1, *p2, *post):
         assert (Path(_THIS.COMMANDS_DIR) / f"{name}.md").exists(), f"{name}: no file"
 
 
 def test_p2_command_set_is_complete():
     _check_p2_set(P1_COMMANDS, P2_COMMANDS, UNATTENDED_EXPECT)
+    assert len(UNATTENDED_COMMANDS) == 24
+    assert "spec-panel-stoprule" in UNATTENDED_COMMANDS
 
 
 _P2_SET_DEFECTS = {
@@ -2533,6 +2561,17 @@ _P2_SET_DEFECTS = {
         {k: v for k, v in UNATTENDED_EXPECT.items() if k != P2_COMMANDS[0]},
     ),
     "stray-entry": (P1_COMMANDS, P2_COMMANDS, dict(UNATTENDED_EXPECT, extra={})),
+    "no-post-p2": (P1_COMMANDS, P2_COMMANDS, UNATTENDED_EXPECT, ()),
+    "no-post-p2-entry": (
+        P1_COMMANDS,
+        P2_COMMANDS,
+        {k: v for k, v in UNATTENDED_EXPECT.items() if k != POST_P2_COMMANDS[0]},
+    ),
+    "post-p2-in-p2-too": (
+        P1_COMMANDS,
+        P2_COMMANDS[:-1] + POST_P2_COMMANDS,
+        UNATTENDED_EXPECT,
+    ),
 }
 
 
@@ -2548,6 +2587,47 @@ def test_p2_set_check_fails_when_a_command_file_is_missing(tmp_path, monkeypatch
         _check_p2_set(P1_COMMANDS, P2_COMMANDS, UNATTENDED_EXPECT)
 
 
+def _post_p2_bullets(text: str, name: str) -> list:
+    return [
+        ln
+        for ln in text.splitlines()
+        if ln.startswith(f"- `/sc:{name}` accepts `--unattended`")
+    ]
+
+
+def _check_post_p2_brief(text: str) -> None:
+    _p2_bullet(text)  # still exactly one bullet that starts with "- From P2 "
+    assert "so it has 14 rows" in text, "the brief table count sentence is not 14 rows"
+    for name in POST_P2_COMMANDS:
+        assert re.search(rf"^\| `/sc:{re.escape(name)}` \|", text, re.M), (
+            f"brief table lacks the {name} row"
+        )
+        assert len(_post_p2_bullets(text, name)) == 1, f"no single {name} bullet"
+
+
+def test_post_p2_brief_row_and_bullet():
+    text = _contract()
+    _check_post_p2_brief(text)
+    for name in POST_P2_COMMANDS:
+        row = next(ln for ln in text.splitlines() if ln.startswith(f"| `/sc:{name}` |"))
+        bullet = _post_p2_bullets(text, name)[0]
+        for broken in (
+            text.replace(row + "\n", ""),
+            text.replace(bullet + "\n", ""),
+            text + "\n" + bullet,
+            text.replace("so it has 14 rows", "so it has 13 rows"),
+            text.replace(_p2_bullet(text), "- From P2 x\n" + _p2_bullet(text)),
+        ):
+            assert broken != text
+            with pytest.raises(AssertionError):
+                _check_post_p2_brief(broken)
+
+
+def test_post_p2_artifacts_wording():
+    for cmd in POST_P2_COMMANDS:
+        _check_f1_clause(_artifacts_clause(_unattended_section(cmd)))
+
+
 def test_expected_nesting_is_the_spec_nesting():
     assert EXPECTED_NESTING == {
         "brainstorm": ["analyze", "adversarial", "research"],

Implementer check results: uv run pytest tests/skills/test_worker_contract.py -q: 1264 passed (including test_unattended_sections_match_the_listed_commands, test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries; no new classification entry was needed). ruff check and ruff format pass on the file. The 3 tests that call _check_p2_set kept their names; _P2_SET_DEFECTS gained three defect cases (no-post-p2, no-post-p2-entry, post-p2-in-p2-too).

Codegraph context: index_state: fresh; checked_at: 2026-12-14T13:19:01Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b: changed symbols _check_p1_set, _check_p2_set (callers: test_p1_command_set_is_complete, test_p1_set_check_fails_..., test_p2_command_set_is_complete, test_p2_set_check_fails_on_a_missing_extra_or_repeated_command, test_p2_set_check_fails_when_a_command_file_is_missing, all in the same file; all ran green).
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
