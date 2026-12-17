55edebc654fcddfdd52cb6efb0af6d2d9f2c2610
Review one task for spec compliance.

Task brief: ## Task 3: Write the baseline and carry-forward rules into additive-diff.md

Depends on: Task 2

Edit `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`. State: a manifest is a usable baseline only when its `status` is `complete` (a manifest with no `status` key and `schema_version` 1 was written once at the end of its run and counts as complete); a complete manifest that honestly records a red install, an unverified lineage or open gaps stays usable, and an `incomplete` one is never a baseline; the return contract's `partial` means the run finished and recorded everything it could, so its manifest is `complete`. Step 5 (reconcile) keys the old-guide-key rule off `schema_version` 1, sets `schema_version` 2, `status` and `lineage`, and re-opens the open A and B gaps of the baseline as items of this run's worklist (they are not carried forward silently; an item that is still open stays in `gaps`). Name the tie-break and prerelease rules the script applies (Task 6) so a reader of the ref knows them.

Acceptance criteria:
- The ref names the rule "status `complete`, or no status key with `schema_version` 1" for a baseline, the `partial` definition, the re-opening of A and B gaps, and the `schema_version` 1 handling; the line that names `D_user_e2e_guides` stays (it is the one exception the sweep test allows).
- `tests/skills/test_post_release_contract.py` (created here, F-01) pins these rules by reading the ref and fails against the old text.

AC ids: T3.AC1, T3.AC2
T3.AC1 = The ref names the rule "status `complete`, or no status key with `schema_version` 1" for a baseline, the `partial` definition, the re-opening of A and B gaps, and the `schema_version` 1 handling; the line that names `D_user_e2e_guides` stays (it is the one exception the sweep test allows).
T3.AC2 = `tests/skills/test_post_release_contract.py` (created here, F-01) pins these rules by reading the ref and fails against the old text.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 55edebc654fcddfdd52cb6efb0af6d2d9f2c2610
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
index 92025ec54..cd07b40d3 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
@@ -6,6 +6,10 @@ How the **additive** run mode works — the incremental path taken when a prior
 
 Mode detection (in SKILL.md) found a prior manifest. Read it. It tells you the last release's `version`/`tag`, the `install_surface_class`, and — per workstream — the files touched/created, the feature inventory, and the coverage checklist. That prior state is your baseline.
 
+## Which manifest is a baseline
+
+Only a manifest whose `status` is `complete`, or one that has no `status` key and `schema_version` 1 (a schema 1 manifest was written once, at the end of its run), can be the baseline. A complete manifest that records a red install, a `failed` or `unverified` lineage or open gaps stays usable: honest results are the point of the manifest. An `incomplete` manifest, the stub of an interrupted run, is never a baseline. The return contract's `partial` means the run finished and recorded everything it could, so its manifest is `complete`. `scripts/resolve.py baseline` applies these rules: it picks the highest tag strictly below `<version>` (a prerelease tag such as `v6.2.0-rc.1` sorts below its release and above the release before it) and breaks a tie between two manifests of one tag by the later `generated_at`, then by path.
+
 ## Step 1 — Establish the delta
 
 Compute what changed between the previous release and this one from two sources:
@@ -49,7 +53,9 @@ Produce the new `post-release-manifest.json` for `<version>` by evolving the pri
 - Update entries for artifacts you touched.
 - Add entries for artifacts you created.
 - Mark removed capabilities so their now-deleted docs/guides aren't flagged as gaps next time.
-- A manifest written before the guide workstreams were removed may carry `D_user_e2e_guides`, `E_sysop_e2e_guides` and the guide fields of its coverage checklist (any field whose name contains `guide`). Drop them when carrying entries forward; leave earlier guide folders in place as history.
+- A manifest of `schema_version` 1 (written before the guide workstreams were removed) may carry `D_user_e2e_guides`, `E_sysop_e2e_guides` and the guide fields of its coverage checklist (any field whose name contains `guide`). Drop them when carrying entries forward; leave earlier guide folders in place as history.
+- Re-open every gap of workstreams A and B that the baseline still lists as open: each becomes an item of this run's worklist, and it stays in `gaps` until a run closes it. Earlier gaps are not carried forward silently.
+- Set `schema_version` to 2, `status` to `incomplete` while the run works (`scripts/resolve.py finish` makes it `complete`), and `lineage` to the result of the lineage check.
 - Set `previous_version`/`previous_tag` to the baseline you diffed against, `run_mode: "additive"`, and refresh `generated_at`.
 
 The report still summarizes all three workstreams, but each section leads with the delta ("since `<prev_tag>`: 2 new user features, 1 changed flag, install unchanged") so a reader sees at a glance what this release moved.
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
new file mode 100644
index 000000000..bc690ebf7
--- /dev/null
+++ b/tests/skills/test_post_release_contract.py
@@ -0,0 +1,63 @@
+"""Contract of the /sc:post-release skill text: what a reader of SKILL.md and its refs is told.
+
+Behaviour of the git logic is tested against real repositories in test_post_release_resolve.py
+and test_post_release_manifest.py; this file pins the decisions the text hands to the run (issue
+1386). It pins words a reader acts on, never a length.
+"""
+
+from pathlib import Path
+
+_SKILL_DIR = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-post-release-protocol"
+)
+_SKILL = _SKILL_DIR / "SKILL.md"
+_ADDITIVE = _SKILL_DIR / "refs" / "additive-diff.md"
+
+
+def _additive() -> str:
+    return _ADDITIVE.read_text(encoding="utf-8")
+
+
+def test_additive_ref_says_which_manifest_is_a_baseline():
+    text = _additive()
+    assert "## Which manifest is a baseline" in text
+    # Complete status, or the old schema that wrote once at the end of its run.
+    assert "whose `status` is `complete`" in text
+    assert "no `status` key and `schema_version` 1" in text
+
+
+def test_additive_ref_never_takes_an_incomplete_manifest_as_baseline():
+    text = _additive()
+    assert "An `incomplete` manifest" in text
+    assert "is never a baseline" in text
+
+
+def test_additive_ref_keeps_honest_red_results_usable_and_defines_partial():
+    text = _additive()
+    # A complete manifest with a red install, an unverified lineage or open gaps stays usable.
+    assert "stays usable" in text
+    assert "`partial` means the run finished" in text
+
+
+def test_additive_ref_names_the_baseline_ordering_rules():
+    text = _additive()
+    assert "highest tag strictly below" in text
+    assert "`v6.2.0-rc.1`" in text
+    assert "`generated_at`" in text
+
+
+def test_additive_reconcile_step_sets_schema_two_and_reopens_a_and_b_gaps():
+    text = _additive()
+    assert "`schema_version` to 2" in text
+    assert "`status`" in text and "`lineage`" in text
+    assert "Re-open every gap of workstreams A and B" in text
+
+
+def test_additive_ref_still_names_the_old_guide_keys_for_schema_one():
+    # The one line the no-guides sweep allows to name D_user_e2e_guides; it now keys off schema 1.
+    (line,) = [ln for ln in _additive().splitlines() if "D_user_e2e_guides" in ln]
+    assert "`schema_version` 1" in line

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
