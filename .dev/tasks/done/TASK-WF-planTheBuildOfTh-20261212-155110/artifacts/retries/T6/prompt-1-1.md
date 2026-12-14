91e8d670e3d2720e9a171dba572526932bdd5762
Review one task for spec compliance.

Task brief: ## Task 6: Remove the guides and the release gate from the command file

Depends on: Task 5

Covers design section 2.4 row E19 in `src/superclaude/commands/post-release.md`.

Apply E19: the frontmatter description and the Required Input sentence say `release step` and no longer name human-run e2e test guides; the Options row for `--output` says `report and manifest`; the Behavioral Summary says `three workstreams` and lists only A, B and C; the Boundaries line says `three-workstream`. Keep the usage lines, the Activation text and the lines that cite `post-release.md:15,35-36` in place (do not move them), and add no `--base` option.

Acceptance criteria:
- The command file contains no `test guides`, no `release gate`, no `five workstreams`, no `**D`, no `**E`, and no `--base`.
- `uv run pytest tests/skills/test_post_release_base_branch.py -k "command_has_no_base_flag" -q` passes.

AC ids (task T6):
T6.AC1: The command file contains no `test guides`, no `release gate`, no `five workstreams`, no `**D`, no `**E`, and no `--base`.
T6.AC2: `uv run pytest tests/skills/test_post_release_base_branch.py -k "command_has_no_base_flag" -q` passes.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: 91e8d670e3d2720e9a171dba572526932bdd5762
Diff against the start snapshot: diff --git a/src/superclaude/commands/post-release.md b/src/superclaude/commands/post-release.md
index 4d35a347c..368d3644d 100644
--- a/src/superclaude/commands/post-release.md
+++ b/src/superclaude/commands/post-release.md
@@ -1,6 +1,6 @@
 ---
 name: post-release
-description: "Post-release follow-through: synchronize and create a shipped version's entire external surface — user docs, technical docs, install/deploy scripts (validated by real end-to-end runs), and human-run e2e test guides. Runs AFTER the release gate tags a version."
+description: "Post-release follow-through: synchronize and create a shipped version's entire external surface — user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version."
 category: documentation
 complexity: high
 allowed-tools: Read, Glob, Grep, Skill
@@ -12,7 +12,7 @@ personas: [scribe, devops, qa, analyzer]
 
 ## Required Input
 
-- A release `<version>` that has an existing tag (e.g. `v1.4.1`). This command runs **after** the release gate tags the version.
+- A release `<version>` that has an existing tag (e.g. `v1.4.1`). This command runs **after** the release step tags the version.
 
 ```bash
 /sc:post-release <version> [options]
@@ -33,13 +33,13 @@ personas: [scribe, devops, qa, analyzer]
 | Flag | Required | Default | Description |
 |------|----------|---------|-------------|
 | `<version>` | Yes | — | An existing release tag (e.g. `v1.4.1`) |
-| `--output` | No | `docs/testing/<version>/` | Output directory for report, manifest, and test guides |
+| `--output` | No | `docs/testing/<version>/` | Output directory for report and manifest |
 
 ## Behavioral Summary
 
-Drives five workstreams over the tagged release, each following **scan → consolidate → update → create → verify**:
+Drives three workstreams over the tagged release, each following **scan → consolidate → update → create → verify**:
 
-- **A — User documentation**, **B — Technical documentation**, **C — Install & deploy scripts** (proven by a real end-to-end run), **D — User-facing e2e human-test guides**, **E — Sysop-facing e2e human-test guides**.
+- **A — User documentation**, **B — Technical documentation**, **C — Install & deploy scripts** (proven by a real end-to-end run).
 
 Auto-detects **ground-up vs additive** mode from prior manifests, anchors every scan to the **tagged commit** (not the working tree), classifies the install surface into one of four classes (`vm-e2e`, `local-deploy`, `package`, `no-install-surface`), and writes a manifest that makes the next release additive. Honesty is the whole point: a documented gap or a genuinely-failing install is a correct outcome, never fabricated coverage.
 
@@ -74,7 +74,7 @@ The full behavioral specification is in the protocol skill.
 
 **Will Not:**
 
-- Contain the five-workstream protocol body, lazy ref-loading instructions, return-contract fields, or the `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` machine-readable headers — those live only in the protocol skill.
+- Contain the three-workstream protocol body, lazy ref-loading instructions, return-contract fields, or the `SC:POST-RELEASE:RUN` / `SC:POST-RELEASE:RESULT` machine-readable headers — those live only in the protocol skill.
 - Advertise a standalone post-release-update skill.
 - Rename the protocol skill directory to bare `sc-post-release`. The protocol skill MUST live at `sc-post-release-protocol` (the Activation handoff above targets `sc:post-release-protocol`); the installer's `_has_corresponding_command` in `src/superclaude/cli/install_skills.py` strips only the `sc-` prefix, so a bare `sc-post-release` would be silently skipped as "served by the `post-release` command" and never installed standalone.
 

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
