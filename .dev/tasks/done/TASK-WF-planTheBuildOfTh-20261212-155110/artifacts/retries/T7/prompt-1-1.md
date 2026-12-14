7d2fc508728d4f0543a1b2ef8cefe1595133bab0
Review one task for spec compliance.

Task brief: ## Task 7: Align the additive-diff reference with the manifest baseline

Depends on: Task 5

Covers design section 2.3 rows E9, E10 and E11 in `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`.

E9: replace the sentence ending `plus the `<version>` section of `CHANGELOG.md`.` with the E9 text (every changelog section above the baseline up to `<version>`, read from the file at the tag with `git show <tag>:CHANGELOG.md`, headings may omit the leading `v`). E10: add one bullet after the `Mark removed capabilities` bullet in Step 5 that tells the run to drop `D_user_e2e_guides`, `E_sysop_e2e_guides` and any coverage field whose name contains `guide` when carrying entries forward and to leave earlier guide folders in place. E11: remove the D and E mappings from the delta table as the E11 row lists (drop `D (test guide), `, `A (update), D (update guide)` to `A (update)`, `A/D` to `A`, `B and/or E` to `B`, `all five workstreams` to `all three workstreams`).

Acceptance criteria:
- The file contains `git show <tag>:CHANGELOG.md` and the new Step 5 bullet with `D_user_e2e_guides`; that bullet is the only line of the file that contains `D_user_e2e_guides` (the named exception of the sweep).
- The file contains no `update guide`, no `A/D`, no `and/or E`, no `test guide` and no `five workstreams`.

AC ids (task T7):
T7.AC1: The file contains `git show <tag>:CHANGELOG.md` and the new Step 5 bullet with `D_user_e2e_guides`; that bullet is the only line of the file that contains `D_user_e2e_guides` (the named exception of the sweep).
T7.AC2: The file contains no `update guide`, no `A/D`, no `and/or E`, no `test guide` and no `five workstreams`.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 7d2fc508728d4f0543a1b2ef8cefe1595133bab0
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
index 45aae16fd..92025ec54 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
@@ -11,7 +11,7 @@ Mode detection (in SKILL.md) found a prior manifest. Read it. It tells you the l
 Compute what changed between the previous release and this one from two sources:
 
 1. **Code diff:** `git diff <prev_tag>..<this_tag>` (name-only first to scope, then per-file where a workstream needs detail). This is the ground truth for "what actually changed."
-2. **Release intent:** the new version's PRD/TDD/spec under the release directory, plus the `<version>` section of `CHANGELOG.md`. This tells you *why* it changed and which changes are user- vs. sysop- vs. internally-facing.
+2. **Release intent:** the new version's PRD/TDD/spec under the release directory, plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the tag (`git show <tag>:CHANGELOG.md`; the headings may omit the leading `v`). This tells you *why* it changed and which changes are user- vs. sysop- vs. internally-facing.
 
 Cross the two: the code diff catches changes the PRD forgot to mention; the PRD catches intent the diff can't express. Build a **delta feature list** — new capabilities, changed capabilities, removed capabilities — each tagged with the audience(s) it touches (user / sysop / implementer / installer).
 
@@ -21,10 +21,10 @@ For each delta item, decide which workstreams it touches, using the manifest's c
 
 | Delta item type | Workstreams to touch |
 |---|---|
-| New user-facing capability | A (document it), D (test guide), maybe C (if install/config changed) |
-| Changed user-facing behavior/flag | A (update), D (update guide) |
-| Removed capability | A/D (remove or mark deprecated — don't leave dangling docs/guides) |
-| New/changed sysop capability | B and/or E |
+| New user-facing capability | A (document it), maybe C (if install/config changed) |
+| Changed user-facing behavior/flag | A (update) |
+| Removed capability | A (remove or mark deprecated — don't leave dangling docs/guides) |
+| New/changed sysop capability | B |
 | Implementation/architecture change | B (update the affected ADR/runbook/reference) |
 | Install/deploy/packaging change | C (update scripts + **re-run e2e** for the changed path) |
 | No external-surface effect | none — record as "internal only" so the next run knows it was considered |
@@ -49,9 +49,10 @@ Produce the new `post-release-manifest.json` for `<version>` by evolving the pri
 - Update entries for artifacts you touched.
 - Add entries for artifacts you created.
 - Mark removed capabilities so their now-deleted docs/guides aren't flagged as gaps next time.
+- A manifest written before the guide workstreams were removed may carry `D_user_e2e_guides`, `E_sysop_e2e_guides` and the guide fields of its coverage checklist (any field whose name contains `guide`). Drop them when carrying entries forward; leave earlier guide folders in place as history.
 - Set `previous_version`/`previous_tag` to the baseline you diffed against, `run_mode: "additive"`, and refresh `generated_at`.
 
-The report still summarizes all five workstreams, but each section leads with the delta ("since `<prev_tag>`: 2 new user features, 1 changed flag, install unchanged") so a reader sees at a glance what this release moved.
+The report still summarizes all three workstreams, but each section leads with the delta ("since `<prev_tag>`: 2 new user features, 1 changed flag, install unchanged") so a reader sees at a glance what this release moved.
 
 ## Guard against silent drift
 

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
