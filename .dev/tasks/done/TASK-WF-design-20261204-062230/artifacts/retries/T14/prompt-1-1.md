fe971f0df30080cfc7ccef258f222bc468123be3
Review one task for spec compliance.

Task brief: ## Task 14: Update `tests/skills/test_issue_protocol.py` for the fourth return-contract block and the new pins

Depends on: Task 10, Task 11, Task 12, Task 13

Edit `tests/skills/test_issue_protocol.py`. In `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` (`:698`) change `assert len(blocks) == 3` to 4 and assert the fourth block's keys are exactly `prepare` and `prepare_not_set`, keeping the first three assertions. Add tests: `refs/prepare.md` exists and is listed in the Files table of `SKILL.md`; claim Wave 3b and create step 6b name `refs/prepare.md`; `Write any issue field other than Complexity.` is still in both `SKILL.md` and `commands/issue.md` (the existing pins at `:1273-1293` stay unchanged and green); the `SKILL.md` Will Not list names `Approved`, a grant row, adding to a Project and approved issues; `refs/claim.md` holds the line `Level: none (default: --prepare)`; the five new STOP codes appear in both the command and the skill. Also add `prepare.md` to the six-file reference list of `test_all_five_refs_exist` (`:227-236`, after `labels.md` and before `tiers.md`, keeping sorted order) and change the two assertions `len(list(REFS.glob("*.md"))) == 6` (`:253` and `:297`) to 7.

Acceptance criteria:
T14.AC1: `uv run pytest tests/skills/test_issue_protocol.py -v` passes.
T14.AC2: The reference inventory lists seven files including `prepare.md`, both counting assertions say 7, and `test_spawn_rule_text_present[prepare.md]` passes.
T14.AC3: Deleting the fourth yaml block from `SKILL.md` makes the updated return-contract test fail (temporary edit, then reverted).
T14.AC4: The existing tests at `:744` (`test_skill_will_and_will_not_match_the_command_file`) and `:1286` still pass unchanged.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: fe971f0df30080cfc7ccef258f222bc468123be3
Diff against the start snapshot: --- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -225,13 +225,14 @@
 
 
 def test_all_five_refs_exist():
-    """The name stays; the skill now has six refs (estimate.md joined in issue 721)."""
+    """The name stays; the skill now has seven refs (estimate.md joined in issue 721, prepare.md in issue 773)."""
     assert sorted(p.name for p in REFS.glob("*.md")) == [
         "chains.md",
         "claim.md",
         "create.md",
         "estimate.md",
         "labels.md",
+        "prepare.md",
         "tiers.md",
     ]
 
@@ -250,7 +251,7 @@
     rows = [ln for ln in _text(SKILL).splitlines() if ln.startswith("| `scripts/")]
     assert any(ln.startswith("| `scripts/orca_worktree.py` |") for ln in rows)
     assert (SKILL_DIR / "scripts/orca_worktree.py").is_file()
-    assert len(list(REFS.glob("*.md"))) == 6
+    assert len(list(REFS.glob("*.md"))) == 7
 
 
 def test_st6_preflight_is_in_wave_0_and_worktree_is_wave_7_after_the_posts():
@@ -294,7 +295,7 @@
     rows = [ln for ln in _text(SKILL).splitlines() if ln.startswith("| `templates/")]
     assert any(ln.startswith("| `templates/launch-prompt.md` |") for ln in rows)
     assert LAUNCH_TEMPLATE.is_file()
-    assert len(list(REFS.glob("*.md"))) == 6
+    assert len(list(REFS.glob("*.md"))) == 7
 
 
 LAUNCH_BLOCKS = [
@@ -696,11 +697,12 @@
 
 
 def test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones():
-    """The claim keys stay; create mode adds the three classification keys and the four related-issue keys."""
+    """The claim keys stay; create mode adds the three classification keys and the four related-issue keys; both modes end with the two prepare keys."""
     skill = _text(SKILL)
     section = skill.split("## Return contract", 1)[1].split("## Error handling", 1)[0]
     blocks = re.findall(r"```yaml\n(.*?)```", section, re.S)
-    assert len(blocks) == 3
+    assert len(blocks) == 4
+    assert _yaml_keys(blocks[3]) == ["prepare", "prepare_not_set"]
     assert _yaml_keys(blocks[0]) == [
         "status",
         "mode",
@@ -737,6 +739,69 @@
     assert "Create mode adds these seven fields after the claim block" in section
 
 
+PREPARE_STOPS = (
+    "E-PREPARE-NEEDS-FLAG",
+    "E-PREPARE-STATUS-NOT-SETTABLE",
+    "E-PREPARE-READY-NEEDS-LEVEL",
+    "E-PREPARE-PIPELINE-CLASH",
+)
+
+
+def test_prepare_ref_and_helper_are_listed_in_the_files_table():
+    assert (REFS / "prepare.md").is_file()
+    rows = _text(SKILL).splitlines()
+    assert any(ln.startswith("| `refs/prepare.md` |") for ln in rows)
+    assert any(ln.startswith("| `scripts/issue_prepare.py` |") for ln in rows)
+
+
+def test_claim_wave_3b_and_create_step_6b_load_the_prepare_ref():
+    claim = _text(REFS / "claim.md")
+    assert (
+        claim.index("## Wave 3:") < claim.index("## Wave 3b") < claim.index("## Wave 4")
+    )
+    wave3b = claim.split("## Wave 3b", 1)[1].split("\n## ", 1)[0]
+    assert "`refs/prepare.md`" in wave3b and "--membership-reads 1" in wave3b
+    create = _text(REFS / "create.md")
+    assert create.index("\n6a. ") < create.index("\n6b. ") < create.index("\n7. ")
+    step = next(ln for ln in create.splitlines() if ln.startswith("6b. "))
+    assert "`refs/prepare.md`" in step and "--membership-reads 3" in step
+    skill = _text(SKILL)
+    assert "4b. **Wave 3b, prepare.**" in skill
+    assert "6b. **Wave 5, step 6b, prepare.**" in skill
+
+
+def test_claim_defaults_the_level_to_none_with_prepare():
+    claim = _text(REFS / "claim.md")
+    assert "`Level: none (default: --prepare)`" in claim
+
+
+def test_write_any_issue_field_other_than_complexity_stays_in_both_files():
+    for path in (SKILL, COMMANDS / "issue.md"):
+        assert "- Write any issue field other than Complexity.\n" in _text(path)
+
+
+def test_skill_will_not_names_the_prepare_prohibitions():
+    will_not = _text(SKILL).split("## Will Not", 1)[1]
+    for phrase in (
+        "write the `Approved` field",
+        "record a grant row or any approval",
+        "add an issue to a Project",
+        "set Status or Pipeline on an approved issue",
+    ):
+        assert phrase in will_not
+
+
+@pytest.mark.parametrize("code", PREPARE_STOPS)
+def test_each_prepare_stop_code_is_in_the_command_and_the_skill(code):
+    assert code in _text(COMMANDS / "issue.md")
+    assert code in _text(SKILL)
+
+
+def test_the_prepare_value_rule_is_in_the_command_and_the_skill():
+    for path in (COMMANDS / "issue.md", SKILL):
+        assert "value outside its list" in _text(path)
+
+
 def test_st11_no_source_tree_path_in_the_command_file():
     assert "src/superclaude/" not in _text(COMMANDS / "issue.md")
 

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
