63bf3af253af22f075dddff90112dbeafe5f5b6e
Review one task for spec compliance.

Task brief: ## Task 10: Fix the scanner contract, the leftover wording and the install-script reuse sentence

Depends on: Task 8

Edit `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md` (lines 11 and 12): scanners stay read-only and return their inventory in their reply; the controller (the main run) saves each returned inventory to the run's scratch directory before any consolidation, so nothing depends on compaction. Bind scanners to a read-only agent profile as troubleshoot does: `subagent_type` of a profile whose tool list is exactly `Read, Grep, Glob` (in this framework `audit-scanner`), resolved project `.claude/agents/<name>.md` first and `~/.claude/agents/<name>.md` second, definition read before use; if none is installed or its roster has extra tools, no unrestricted agent is substituted: the controller scans inline and the report records "scanner profile unavailable, scanned inline". Edit `src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md` (lines 7, 17, 25) to remove "test guide" and "sysop surface" in favour of the three workstreams. In `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md` (Workstream C) add one repo-neutral sentence: when the host repo ships its own install or end-to-end script, run that script first and do not write a second one.

Acceptance criteria:
- `fan-out-pattern.md` no longer tells scanners to write a file; it names the controller saving step, the `Read, Grep, Glob` roster, the lookup order and the inline fallback.
- The sweep test no longer needs `golden-rule-evidence.md` in its tier-two skip list for the words "test guide" and "sysop"; remove that file from `_SWEEP_SKIP_TIER_TWO` only if the file now passes tier two, and keep `fan-out-pattern.md` there only if its plain-word use of "guide" still needs it.
- The playbook names the host repo's own script rule without naming this repository's script path.

AC ids: T10.AC1, T10.AC2, T10.AC3
T10.AC1 = `fan-out-pattern.md` no longer tells scanners to write a file; it names the controller saving step, the `Read, Grep, Glob` roster, the lookup order and the inline fallback.
T10.AC2 = The sweep test no longer needs `golden-rule-evidence.md` in its tier-two skip list for the words "test guide" and "sysop"; remove that file from `_SWEEP_SKIP_TIER_TWO` only if the file now passes tier two, and keep `fan-out-pattern.md` there only if its plain-word use of "guide" still needs it.
T10.AC3 = The playbook names the host repo's own script rule without naming this repository's script path.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 63bf3af253af22f075dddff90112dbeafe5f5b6e
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md b/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
index 6e27fa161..c15474644 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md
@@ -9,7 +9,8 @@ Every workstream uses the same three-role team: **scanners → consolidator →
 Partition the workstream's surface into non-overlapping slices — by directory (`docs/user-guide/`, `docs/reference/`, …) or by feature area (the `sprint` command, the `roadmap` pipeline, …). Spawn one scanner per slice, **in a single message**, so they run concurrently.
 
 - **Tooling:** read/grep/glob only. Scanners must not write source, docs, or scripts. Read-only is what makes parallelism safe — no two scanners can conflict, and none can mutate the repo you're still auditing.
-- **Output:** each scanner returns a structured inventory of its slice — what exists, what each artifact covers, and where a claim diverges from the code (with file:line evidence). Have scanners write their inventory to a working file (e.g. under the run's scratch dir) rather than only returning it in context, so findings survive compaction.
+- **Profile:** bind each scanner to a read-only agent profile, never to an unrestricted agent. Pass as `subagent_type` a profile whose tool list is exactly `Read, Grep, Glob` (in this framework `audit-scanner`). Look it up in the project's `.claude/agents/<name>.md` first and in `~/.claude/agents/<name>.md` second, and read its definition before use to check that the tool list is exactly those three. If no such profile is installed, or its tool list has extra tools, do not substitute an unrestricted agent: the controller scans inline, and the report records "scanner profile unavailable, scanned inline".
+- **Output:** each scanner returns its inventory in its reply, a structured inventory of its slice — what exists, what each artifact covers, and where a claim diverges from the code (with file:line evidence). A read-only scanner cannot write a file, so the controller (the main run) saves each returned inventory to the run's scratch directory before any consolidation; nothing depends on the context surviving compaction.
 - **Count:** scale to the surface. A handful of docs → 2–3 scanners; a large multi-subtree surface → 5–8. Each scanner is told what the others cover so they don't overlap.
 
 ### 2. Consolidator
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md b/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
index 2206f9eda..286be34bd 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md
@@ -4,7 +4,7 @@ This is the non-negotiable spine of the skill. It carries the release "golden ru
 
 ## Why this rule exists
 
-The whole point of post-release follow-through is that a stranger can trust the external surface: the docs match the code, the install actually works, the test guide's "expected result" is what really happens. The instant you fabricate — invent an expected result, claim an e2e pass that didn't run, paper over a broken install — you destroy the one thing the artifacts exist to provide. A confident-looking doc that's wrong is *worse* than an honest "this is missing," because the wrong doc costs the next user hours of confused debugging before they realize the doc lied.
+The whole point of post-release follow-through is that a stranger can trust the external surface: the docs match the code, the install actually works, the documented "expected result" is what really happens. The instant you fabricate — invent an expected result, claim an e2e pass that didn't run, paper over a broken install — you destroy the one thing the artifacts exist to provide. A confident-looking doc that's wrong is *worse* than an honest "this is missing," because the wrong doc costs the next user hours of confused debugging before they realize the doc lied.
 
 So the incentive is inverted from what it feels like: reporting a gap or a red install is you doing your job well, not failing at it.
 
@@ -14,7 +14,7 @@ So the incentive is inverted from what it feels like: reporting a gap or a red i
 2. **Never fabricate an e2e pass.** Workstream C is "done" only with a real green transcript behind it. No transcript, no "validated." A red run is reported as red, with the failure point and the evidence.
 3. **Expected results come from real code, never guesses.** In every workstream, every claim about behavior (an expected result, a usage line) must trace to source — the handler's actual output, the command's real `--help`, the observed behavior. If you can't derive it, mark it `UNVERIFIED` and say why; don't invent a plausible-sounding result.
 4. **Every claim carries evidence.** Doc updates, staleness verdicts, feature inventories, install steps — each cites the source it came from (file:line, `--help` output, a run transcript). "Evidence-based or marked unverified" — there is no third state.
-5. **Gaps are first-class deliverables.** The gap list is not a confession of incompleteness; it's a core output. A run that honestly reports "3 features undocumented, install red at step 4, no sysop surface" is a *successful* run that gives maintainers exactly what they need.
+5. **Gaps are first-class deliverables.** The gap list is not a confession of incompleteness; it's a core output. A run that honestly reports "3 features undocumented, install red at step 4, no install quickstart" is a *successful* run that gives maintainers exactly what they need.
 6. **"None" is a valid, complete answer.** A repo having no-install-surface is a correct outcome stated plainly — never backfilled with invented coverage to look thorough.
 
 ## How to phrase honestly in the report
@@ -22,7 +22,7 @@ So the incentive is inverted from what it feels like: reporting a gap or a red i
 - Good: "Feature `--watch` (added in `<version>`, `cli/watch.py:40`) has no user documentation — **gap**, proposed `docs/user-guide/watch.md`."
 - Good: "Install reached step 3 then failed: `ModuleNotFoundError: app.storage` — transcript at `.../c-e2e-transcript.txt`. Workstream C **not complete**; root cause looks like a missing dependency pin in the package manifest."
 - Bad (fabricated): "All features documented and install validated." — when a cell is `missing` or no transcript exists.
-- Bad (guessed): an expected-result line in a test guide with no code citation behind it.
+- Bad (guessed): an expected-result line in a user doc with no code citation behind it.
 
 ## Self-check before declaring any workstream done
 
diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
index 88101dd6f..fe2c821e7 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
@@ -88,7 +88,7 @@ Record the chosen class in the manifest (`install_surface_class`) and report.
 
 ### Run to green (the evidence)
 
-The rule is identical across classes: **start from a clean state, follow the documented new-user path for `<version>`, reach a working install, capture the transcript.** What differs is only the target.
+The rule is identical across classes: **start from a clean state, follow the documented new-user path for `<version>`, reach a working install, capture the transcript.** What differs is only the target. When the host repo ships its own install or end-to-end script, run that script first and do not write a second one.
 
 - **VM/e2e:** provision/reset the VM per the runbook (get coordinates from the runbook — never hardcode, never store creds in-repo). Build the release artifact for the tag, run the install script(s) clean-state → working, smoke-test the running service, save the transcript. *Worked example (compiled service, e.g. a Go/Rust binary + systemd):* on a clean host, `make build` (or `go build`/`cargo build`) at the tag → run the repo's `deploy/install.sh` (or the deploy runbook's steps) → confirm the service's `--version` reports `<version>` and its start/pre-flight check passes (e.g. `./svc serve --check`, an SSH/HTTP health probe) → capture the transcript. For an N→N+1 release, follow the repo's **upgrade** runbook (signature-verify → drain → swap binary → migration boundary → rollback path) rather than a fresh install.
 - **Local-deploy:** build/run in a clean container or throwaway directory. *Worked example (Docker service):* `docker build` (or `make docker`) the tagged source → `docker compose up` (or run the image) → smoke via the service's `--version`/health endpoint (and any `make docker-verify`) → tear down → save the transcript.
diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index 8ac03da43..913ef31cc 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -43,8 +43,6 @@ _SWEEP_TIER_TWO = [
         r"\bupdate guide\b",
     )
 ]
-# These two files use "test guide" and "guide" as plain words, so tier two skips them.
-_SWEEP_SKIP_TIER_TWO = {"golden-rule-evidence.md", "fan-out-pattern.md"}
 
 
 def _lines() -> list[str]:
@@ -121,11 +119,14 @@ def test_baseline_is_the_tag_of_a_prior_manifest():
     assert "git show <tag>:CHANGELOG.md" in _ADDITIVE.read_text(encoding="utf-8")
 
 
-def _sweep_files(tier_two: bool) -> list[Path]:
-    files = sorted(p for p in _SKILL.parent.rglob("*") if p.is_file()) + [_COMMAND]
-    if tier_two:
-        files = [p for p in files if p.name not in _SWEEP_SKIP_TIER_TWO]
-    return files
+def _sweep_files() -> list[Path]:
+    # Text files only: a compiled __pycache__ file is not source and cannot be read as text.
+    files = sorted(
+        p
+        for p in _SKILL.parent.rglob("*")
+        if p.is_file() and "__pycache__" not in p.parts
+    )
+    return files + [_COMMAND]
 
 
 def test_guides_d_and_e_are_gone():
@@ -134,8 +135,8 @@ def test_guides_d_and_e_are_gone():
     assert not (templates / "user-test-guide.md").exists()
     assert not (templates / "sysop-test-guide.md").exists()
     hits = []
-    for patterns, tier_two in ((_SWEEP_TIER_ONE, False), (_SWEEP_TIER_TWO, True)):
-        for path in _sweep_files(tier_two):
+    for patterns in (_SWEEP_TIER_ONE, _SWEEP_TIER_TWO):
+        for path in _sweep_files():
             for number, line in enumerate(
                 path.read_text(encoding="utf-8").splitlines(), 1
             ):
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index 38e9543de..4fd198734 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -393,3 +393,47 @@ def test_installer_sentence_is_not_part_of_the_distributed_skill_text():
     text = _skill()
     assert "_has_corresponding_command" not in text
     assert "Skill directory MUST be named" not in text
+
+
+# --- refs: scanners stay read-only and the controller saves what they return (findings M7, N3) ---
+
+_REFS = _SKILL_DIR / "refs"
+
+
+def _ref(name: str) -> str:
+    return (_REFS / name).read_text(encoding="utf-8")
+
+
+def test_scanners_are_bound_to_a_read_only_profile_looked_up_project_first():
+    text = _ref("fan-out-pattern.md")
+    assert "exactly `Read, Grep, Glob`" in text and "`audit-scanner`" in text
+    assert text.index(".claude/agents/<name>.md") < text.index(
+        "~/.claude/agents/<name>.md"
+    )
+    assert "read its definition before use" in text
+    assert "do not substitute an unrestricted agent" in text
+    assert "scanner profile unavailable, scanned inline" in text
+
+
+def test_scanners_do_not_write_a_file_the_controller_saves_each_inventory():
+    text = _ref("fan-out-pattern.md")
+    assert "Have scanners write" not in text
+    assert "returns its inventory in its reply" in text
+    assert "controller" in text and "saves each returned inventory" in text
+    assert "before any consolidation" in text
+
+
+def test_golden_rule_ref_names_no_deleted_guide_or_sysop_surface():
+    text = _ref("golden-rule-evidence.md").lower()
+    assert "test guide" not in text and "sysop" not in text
+
+
+def test_playbook_says_to_run_the_host_repos_own_install_script_first():
+    text = _ref("workstream-playbook.md")
+    (line,) = [
+        ln
+        for ln in text.splitlines()
+        if "ships its own install or end-to-end script" in ln
+    ]
+    assert "run that script first" in line and "do not write a second one" in line
+    assert "superclaude" not in line and "src/" not in line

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
