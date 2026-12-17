49508c620f2fc71dece7afa04b1a00a69e672ab6
Review one task for spec compliance.

Task brief: ## Task 17: Add the breaking-change note to the changelog

Depends on: Task 16

Covers design section 2.4 row E24 in `CHANGELOG.md`.

Under `## [Unreleased]` add, as the first subsection, `### Breaking: /sc:post-release no longer writes hand-test guides` with three bullets: workstreams D and E are no longer written (release-testing owns the pre-tag test set; earlier guide folders stay as history); a tag is matched by exact name and a missing tag stops the run (the confirm-a-pre-tag-run route is removed); the additive baseline is the last post-released tag. Keep every other subsection that is already under `[Unreleased]`.

Acceptance criteria:
- The new subsection is the first subsection under `## [Unreleased]` and uses the heading form of its neighbours (`### Breaking:`).
- `git diff CHANGELOG.md` shows only added lines.

AC ids (task T17):
T17.AC1: The new subsection is the first subsection under `## [Unreleased]` and uses the heading form of its neighbours (`### Breaking:`).
T17.AC2: `git diff CHANGELOG.md` shows only added lines.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 49508c620f2fc71dece7afa04b1a00a69e672ab6
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index ed542eac8..1b8c77fc2 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,12 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Breaking: /sc:post-release no longer writes hand-test guides
+
+- Workstreams D and E (the human-run test guides for users and for system operators) are no longer written, and the two guide templates are removed. Release-testing owns the pre-tag test set now. Guide folders written by earlier runs stay where they are as history. `/sc:post-release` now has three workstreams: user docs, technical docs, and install and deploy scripts.
+- A tag is matched by its exact name, and a missing tag stops the run. The route that let a person confirm a run before the tag existed is removed.
+- The additive baseline is the last post-released tag, which is the tag recorded in the previous manifest.
+
 ### ccsession: Muse Ember 1.1 joins Tier 4 (issue 523)
 
 - The ccsession model data (`ccsession-models.json`) is now version `2026-12-10.1`. Tier 4 resolves as GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7, in that order, and `muse-ember-1.1` is added to the picker list (after `glm-5.4`), the 1M context list and the display names ("Muse Ember 1.1"). The review tier data (`review-tiers.default.json`) is version 1.4.0 with the same Tier 4 list and a name and class for the new id. Its `review-seat-5c` seat, the default review panel's third reviewer, still names `muse-ember-1.0` and is not changed. The tests, the packaged golden fixture and the docs that name Tier 4 follow.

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
