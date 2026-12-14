90ca231e911d12aec49bf9d5a7d57d7588bf4784
Review one task for spec compliance.

Task brief: ## Task 18: Refresh the local mirror and run the design's run line and last check

Depends on: Task 17

Runs after all edits and tests above (Task 13 is done earlier in the order). Covers design section 4.2 step 5, section 4.3 (first paragraph, last sentence) and section 5.

Remove the two stale guide template copies (`user-test-guide.md` and `sysop-test-guide.md`) from the templates folder of this skill in the gitignored mirror that `make sync-dev` writes into the project's `.claude` folder (`make sync-dev` only copies and never prunes, and `make verify-sync` compares whole directories), then run `make sync-dev` and `make verify-sync`. Run the run line of design section 4.2 and the S13 test. Run the last check of section 4.2, `rg -n -i 'human[ -]test|test guides' src docs tests plugins CHANGELOG.md --glob '!docs/testing/**' --glob '!docs/memory/**'`, and read each hit: an allowed hit is the new changelog entry, the stale Step 6 text of `docs/developer-guide/release-procedure.md` (piece 3 owns it), and text of other release pull requests that says release-testing does not write the guides. Record any other hit as a finding and fix it if it is inside the 16 files.

Acceptance criteria:
- `make verify-sync` passes, and `git status` shows no staged path under `.claude/` (that folder stays unstaged).
- `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/docs/test_release_procedure.py -q` passes, then `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13 -q` passes.
- `make lint` passes, and `git diff --name-only origin/integration` lists only paths among the 16 product files plus `.dev/tasks/` files.

AC ids (task T18):
T18.AC1: `make verify-sync` passes, and `git status` shows no staged path under `.claude/` (that folder stays unstaged).
T18.AC2: `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/docs/test_release_procedure.py -q` passes, then `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13 -q` passes.
T18.AC3: `make lint` passes, and `git diff --name-only origin/integration` lists only paths among the 16 product files plus `.dev/tasks/` files.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 90ca231e911d12aec49bf9d5a7d57d7588bf4784
Diff against the start snapshot: diff --git a/tests/skills/test_post_release_base_branch.py b/tests/skills/test_post_release_base_branch.py
index f3b93bf55..ed4aa92ce 100644
--- a/tests/skills/test_post_release_base_branch.py
+++ b/tests/skills/test_post_release_base_branch.py
@@ -156,7 +156,7 @@ def _sweep_files(tier_two: bool) -> list[Path]:
 
 
 def test_guides_d_and_e_are_gone():
-    # Workstreams D and E (the hand-test guides) are deleted from the skill and the command.
+    # Workstreams D and E (the hand-run guides) are deleted from the skill and the command.
     templates = _SKILL.parent / "templates"
     assert not (templates / "user-test-guide.md").exists()
     assert not (templates / "sysop-test-guide.md").exists()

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
